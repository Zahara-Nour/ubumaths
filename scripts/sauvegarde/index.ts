/**
 * `pnpm sauvegarde` — la sauvegarde de nuit de la base, et sa répétition de restauration
 * ======================================================================================
 *
 *   pnpm sauvegarde                     l'état : sauvegardes gardées, dernière répétition
 *   pnpm sauvegarde --lancer            fait la sauvegarde du jour (ce que la tâche de nuit lance)
 *   pnpm sauvegarde --lancer --essai    tout le parcours, dans un dossier d'essai effacé à la fin
 *   pnpm sauvegarde repeter             rejoue la répétition sur la dernière sauvegarde
 *
 * Lecture seule de la prod : la structure et les données (`supabase db dump --linked`), les objets
 * posés sur `auth` et `storage`, les tâches `pg_cron`, l'historique des migrations, les fichiers
 * déposés. Tout est chiffré au fil de l'eau (gpg, AES-256) : rien n'est écrit en clair sur le
 * disque. Le mot de passe vit dans le trousseau du Mac mini.
 *
 * La répétition restaure la sauvegarde dans la pile de TEST (jamais la base de dev, jamais la
 * prod), compare table par table, puis reconstruit la pile de zéro.
 *
 * Règles : ./regles.ts. Doc : docs/pratiques/sauvegarde-de-nuit.md.
 */

import { spawn, spawnSync, type ChildProcess } from 'node:child_process';
import { createHash, randomBytes } from 'node:crypto';
import {
	chmodSync,
	createReadStream,
	createWriteStream,
	existsSync,
	mkdirSync,
	mkdtempSync,
	readdirSync,
	readFileSync,
	renameSync,
	rmSync,
	writeFileSync
} from 'node:fs';
import { homedir } from 'node:os';
import { dirname, join, resolve } from 'node:path';
import { Readable } from 'node:stream';
import { StringDecoder } from 'node:string_decoder';
import { fileURLToPath } from 'node:url';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import JSZip from 'jszip';
import pg from 'pg';
import { PORT_DB, PROJET, TABLE_EMPREINTES } from '../pile-de-test/regles';
import {
	CompteurDeLignes,
	controler,
	dernierJour,
	dossiersPerimes,
	ecarts,
	estUnJour,
	FiltreDeTables,
	estUnManifeste,
	FICHIER_DEPOSES,
	FICHIER_DONNEES,
	FICHIER_HORS_PUBLIC,
	FICHIER_MANIFESTE,
	FICHIER_MIGRATIONS,
	FICHIER_REPETITIONS,
	FICHIER_STRUCTURE,
	FICHIER_TACHES,
	JOURS_GARDES,
	lignesDeRequete,
	lireLesArguments,
	lireLesRepetitions,
	phraseDeReussite,
	repetitionDue,
	repetitionEnRetard,
	resume,
	SQL_AVANT_LA_STRUCTURE,
	SQL_HORS_PUBLIC,
	SQL_MIGRATIONS,
	SQL_TACHES,
	SQL_TACHES_PRESENTES,
	sqlAvantLesDonnees,
	sqlDeComptage,
	tablesIncompatibles,
	tablesVides,
	type Compartiment,
	type FichierChiffre,
	type Manifeste,
	type Repetition,
	type Resultat
} from './regles';

// ============================================================================
// Types
// ============================================================================

type IssueDeRepetition =
	| { etat: 'ok'; detail: string }
	| { etat: 'ecart'; detail: string }
	| { etat: 'reportee'; detail: string }
	| { etat: 'echec'; detail: string };

// ============================================================================
// Constantes
// ============================================================================

const ICI = dirname(fileURLToPath(import.meta.url));
/** Le dossier du code qui tourne : le dépôt principal la nuit, un worktree pour un essai. */
const CODE = resolve(ICI, '../..');
const RACINE = process.env.SAUVEGARDE_DOSSIER ?? join(homedir(), 'Sauvegardes/chiphre');
/** `local` : la base de dev du poste, pour essayer sans lire la prod. */
const SOURCE: 'prod' | 'local' = process.env.SAUVEGARDE_SOURCE === 'local' ? 'local' : 'prod';
const CLI = join(CODE, 'node_modules/.bin/supabase');
const TSX = join(CODE, 'node_modules/.bin/tsx');
const PILE_DE_TEST = join(CODE, 'scripts/pile-de-test.sh');
const CONTENEUR_DE_TEST = `supabase_db_${PROJET}`;
const SERVICE_DU_TROUSSEAU = 'chiphre-sauvegarde';
const MOT_DE_PASSE_MINIMAL = 16;
const EN_COURS = '.en-cours';
const ESSAI = 'essai-';
const REPETITIONS_GARDEES = 30;
const MINUTE = 60_000;
const DUMP_MINUTES = 30;
const REPETITION_MINUTES = 40;
const RESET_ESSAIS = 6;
const RESET_PAUSE_MS = 30_000;
const VERROU_PRIS = 2;
const MARQUE_DU_RESULTAT = 'RESULTAT ';
const TAMPON = 64 * 1024 * 1024;
/** launchd part d'un `PATH` minimal : gpg (Homebrew) et docker n'y sont pas. */
const ENV = {
	...process.env,
	PATH: `${process.env.PATH ?? '/usr/bin:/bin'}:/opt/homebrew/bin:/usr/local/bin`
};

// ============================================================================
// Fonctions : aides
// ============================================================================

class Echec extends Error {}

function dire(ligne: string): void {
	console.log(ligne);
}

function aujourdhui(): string {
	return new Date().toLocaleDateString('sv-SE');
}

function premiereLigne(texte: string): string {
	return (
		texte
			.split('\n')
			.map((l) => l.trim())
			.find((l) => l !== '') ?? ''
	);
}

/** La dernière ligne d'erreur d'une commande, sans les avis de mise à jour de la CLI. */
function cause(sortie: string): string {
	const lignes = sortie
		.split('\n')
		.map((l) => l.trim())
		.filter((l) => l !== '' && !/new version|recommend updating/i.test(l));
	return (lignes.at(-1) ?? 'aucune sortie').slice(0, 300);
}

/**
 * L'erreur d'un `psql` : sa première ligne `ERROR`, jamais les lignes `DETAIL` ou `CONTEXT`, qui
 * citent les données de la ligne fautive.
 */
function erreurDePsql(sortie: string): string {
	const erreur = sortie.split('\n').find((l) => /\bERROR:/.test(l));
	return (erreur ?? 'psql arrêté sans message d’erreur').trim().slice(0, 300);
}

function fini(enfant: ChildProcess): Promise<number> {
	return new Promise((rendre) => {
		enfant.once('error', () => rendre(127));
		enfant.once('close', (code) => rendre(code ?? 1));
	});
}

/** Le dépôt principal : c'est lui qui porte le lien vers le projet Supabase et le `.env` de la prod. */
function depotPrincipal(): string {
	const r = spawnSync('git', ['rev-parse', '--path-format=absolute', '--git-common-dir'], {
		cwd: CODE,
		encoding: 'utf8'
	});
	if (r.status !== 0) throw new Echec('dépôt principal introuvable (git rev-parse)');
	return dirname(r.stdout.trim());
}

/** Arguments de la CLI qui désignent la base lue. */
function cible(): string[] {
	return SOURCE === 'local' ? ['--local'] : ['--workdir', depotPrincipal(), '--linked'];
}

// ============================================================================
// Fonctions : mot de passe et chiffrement
// ============================================================================

/**
 * Le mot de passe du chiffrement. Essai : tiré au hasard, jamais écrit (le dossier d'essai est
 * effacé à la fin). Sinon : le trousseau du Mac mini, où David seul l'a rangé.
 */
function motDePasse(essai: boolean): string {
	if (essai) return randomBytes(32).toString('base64url');
	const r = spawnSync(
		'/usr/bin/security',
		['find-generic-password', '-s', SERVICE_DU_TROUSSEAU, '-w'],
		{
			encoding: 'utf8'
		}
	);
	const lu = r.status === 0 ? r.stdout.replace(/\n$/, '') : '';
	if (lu === '') {
		throw new Echec(
			`mot de passe absent du trousseau (service « ${SERVICE_DU_TROUSSEAU} ») : ` +
				'voir docs/pratiques/sauvegarde-de-nuit.md § Installation'
		);
	}
	if (lu.length < MOT_DE_PASSE_MINIMAL) {
		throw new Echec(
			`mot de passe du trousseau trop court (moins de ${MOT_DE_PASSE_MINIMAL} caractères)`
		);
	}
	return lu;
}

function motDePassePresent(): boolean {
	return (
		spawnSync('/usr/bin/security', ['find-generic-password', '-s', SERVICE_DU_TROUSSEAU], {
			stdio: 'ignore'
		}).status === 0
	);
}

/**
 * Lance gpg ; le mot de passe passe par un descripteur à part, jamais par les arguments.
 * `entree` : `ignore` quand gpg lit un fichier (une entrée ouverte et jamais fermée retiendrait
 * l'événement `close` du processus : la restauration attendrait sans fin).
 */
function gpg(args: string[], secret: string, entree: 'pipe' | 'ignore'): ChildProcess {
	const enfant = spawn(
		'gpg',
		[
			'--batch',
			'--quiet',
			'--no-tty',
			'--no-symkey-cache',
			'--pinentry-mode',
			'loopback',
			'--passphrase-fd',
			'3',
			...args
		],
		{ stdio: [entree, 'pipe', 'pipe', 'pipe'], env: ENV }
	);
	const canal = enfant.stdio[3];
	if (canal && 'end' in canal) {
		canal.on('error', () => {});
		canal.end(`${secret}\n`);
	}
	return enfant;
}

/**
 * Chiffre un flux vers un fichier. `voir` reçoit chaque morceau en clair avant qu'il ne parte au
 * chiffrement (comptage des lignes). Rend la taille et l'empreinte du fichier chiffré.
 */
async function chiffrer(
	source: Readable,
	destination: string,
	secret: string,
	voir?: (morceau: Buffer) => void
): Promise<FichierChiffre> {
	const enfant = gpg(
		['--symmetric', '--cipher-algo', 'AES256', '--s2k-digest-algo', 'SHA512', '-z', '6'],
		secret,
		'pipe'
	);
	const { stdin, stdout, stderr } = enfant;
	if (!stdin || !stdout || !stderr) throw new Echec('gpg non lancé');
	const empreinte = createHash('sha256');
	let octets = 0;
	let erreurs = '';
	const fichier = createWriteStream(destination, { mode: 0o600 });
	stdout.on('data', (morceau: Buffer) => {
		empreinte.update(morceau);
		octets += morceau.length;
	});
	stdout.pipe(fichier);
	stderr.on('data', (morceau: Buffer) => {
		erreurs = `${erreurs}${morceau.toString('utf8')}`.slice(-2000);
	});
	const ecrit = new Promise<void>((rendre, refuser) => {
		fichier.once('finish', () => rendre());
		fichier.once('error', refuser);
	});
	const sorti = fini(enfant);
	stdin.on('error', () => {});
	try {
		for await (const morceau of source) {
			const tampon = Buffer.isBuffer(morceau) ? morceau : Buffer.from(morceau as string);
			voir?.(tampon);
			if (!stdin.write(tampon)) await new Promise<void>((rendre) => stdin.once('drain', rendre));
		}
	} finally {
		stdin.end();
	}
	const code = await sorti;
	await ecrit;
	if (code !== 0) throw new Echec(`chiffrement en échec (gpg, code ${code}) : ${cause(erreurs)}`);
	return { octets, sha256: empreinte.digest('hex') };
}

/** Déchiffre un fichier : rend le processus, dont la sortie est le clair (jamais écrit sur le disque). */
function dechiffrer(fichier: string, secret: string): ChildProcess {
	return gpg(['--decrypt', fichier], secret, 'ignore');
}

async function dechiffrerEnMemoire(fichier: string, secret: string): Promise<Buffer> {
	const enfant = dechiffrer(fichier, secret);
	const morceaux: Buffer[] = [];
	enfant.stdout?.on('data', (m: Buffer) => morceaux.push(m));
	enfant.stderr?.resume();
	const code = await fini(enfant);
	if (code !== 0) throw new Echec(`déchiffrement en échec (gpg, code ${code})`);
	return Buffer.concat(morceaux);
}

async function empreinteDe(fichier: string): Promise<string> {
	const empreinte = createHash('sha256');
	for await (const morceau of createReadStream(fichier)) empreinte.update(morceau as Buffer);
	return empreinte.digest('hex');
}

// ============================================================================
// Fonctions : lire la base
// ============================================================================

/**
 * Un `supabase db dump`, chiffré au fil de l'eau. Le dump doit aller à sa ligne de fin : un flux
 * coupé (réseau, délai) ne devient jamais une sauvegarde.
 */
async function dumper(
	options: string[],
	destination: string,
	secret: string
): Promise<{
	chiffre: FichierChiffre;
	tables: Record<string, number>;
	colonnes: Record<string, string[]>;
}> {
	const enfant = spawn(CLI, ['db', 'dump', ...cible(), ...options], {
		cwd: CODE,
		stdio: ['ignore', 'pipe', 'pipe'],
		env: ENV
	});
	let erreurs = '';
	enfant.stderr.on('data', (morceau: Buffer) => {
		erreurs = `${erreurs}${morceau.toString('utf8')}`.slice(-4000);
	});
	const delai = setTimeout(() => enfant.kill('SIGKILL'), DUMP_MINUTES * MINUTE);
	const sorti = fini(enfant);
	const compteur = new CompteurDeLignes();
	const decodeur = new StringDecoder('utf8');
	try {
		const chiffre = await chiffrer(enfant.stdout, destination, secret, (morceau) =>
			compteur.ajouter(decodeur.write(morceau))
		);
		compteur.ajouter(decodeur.end());
		compteur.terminer();
		const code = await sorti;
		if (code !== 0)
			throw new Echec(`lecture de la base en échec (code ${code}) : ${cause(erreurs)}`);
		if (!compteur.complet) throw new Echec('lecture de la base coupée avant la fin du dump');
		return { chiffre, tables: compteur.tables, colonnes: compteur.colonnes };
	} finally {
		clearTimeout(delai);
	}
}

function requete(sql: string): Record<string, unknown>[] {
	const r = spawnSync(CLI, ['db', 'query', ...cible(), '--output-format', 'json', sql], {
		cwd: CODE,
		encoding: 'utf8',
		maxBuffer: TAMPON,
		env: ENV
	});
	if (r.status !== 0) throw new Echec(`requête en échec : ${cause(`${r.stdout}\n${r.stderr}`)}`);
	const lignes = lignesDeRequete(r.stdout);
	if (lignes === null) throw new Echec('réponse de la base illisible (supabase db query)');
	return lignes;
}

function texteDe(lignes: Record<string, unknown>[], colonne: string): string {
	return lignes.map((l) => `${String(l[colonne])}\n`).join('');
}

// ============================================================================
// Fonctions : fichiers déposés
// ============================================================================

function lireEnv(fichier: string): Record<string, string> {
	const valeurs: Record<string, string> = {};
	if (!existsSync(fichier)) return valeurs;
	for (const ligne of readFileSync(fichier, 'utf8').split('\n')) {
		const trouve = /^([A-Z0-9_]+)=(.*)$/.exec(ligne.trim());
		if (trouve) valeurs[trouve[1]] = trouve[2].replace(/^(['"])(.*)\1$/, '$2');
	}
	return valeurs;
}

/**
 * Le client de service du stockage. Prod : l'adresse et la clé du `.env` du dépôt principal, et
 * l'adresse doit être celle du projet lié (la base et les fichiers viennent du même projet).
 */
function stockage(): SupabaseClient {
	const depot = SOURCE === 'local' ? CODE : depotPrincipal();
	const env = lireEnv(join(depot, SOURCE === 'local' ? '.env.local' : '.env'));
	const url = env.PUBLIC_SUPABASE_URL ?? '';
	const cle = env.SUPABASE_SERVICE_ROLE_KEY ?? '';
	if (url === '' || cle === '')
		throw new Echec('adresse ou clé de service absente du fichier .env');
	const locale = /^https?:\/\/(127\.0\.0\.1|localhost)[:/]/.test(url);
	if (SOURCE === 'local' && !locale) throw new Echec('.env.local ne désigne pas la base locale');
	if (SOURCE === 'prod') {
		const projet = join(depot, 'supabase/.temp/project-ref');
		const ref = existsSync(projet) ? readFileSync(projet, 'utf8').trim() : '';
		if (ref === '' || !url.includes(`//${ref}.`)) {
			throw new Echec('le .env ne désigne pas le projet Supabase lié : fichiers déposés non lus');
		}
	}
	return createClient(url, cle, { auth: { persistSession: false, autoRefreshToken: false } });
}

async function listerUnCompartiment(
	client: SupabaseClient,
	compartiment: string,
	dossier: string
): Promise<string[]> {
	const chemins: string[] = [];
	const PAGE = 1000;
	for (let depuis = 0; ; depuis += PAGE) {
		const { data, error } = await client.storage
			.from(compartiment)
			.list(dossier, { limit: PAGE, offset: depuis, sortBy: { column: 'name', order: 'asc' } });
		if (error) throw new Echec(`liste du compartiment ${compartiment} en échec : ${error.message}`);
		for (const entree of data) {
			const chemin = dossier === '' ? entree.name : `${dossier}/${entree.name}`;
			// Une entrée sans identifiant est un dossier.
			if (entree.id === null)
				chemins.push(...(await listerUnCompartiment(client, compartiment, chemin)));
			else chemins.push(chemin);
		}
		if (data.length < PAGE) return chemins;
	}
}

/** Tous les fichiers déposés, dans une archive chiffrée : `<compartiment>/<chemin>`. */
async function sauverLesFichiers(
	destination: string,
	secret: string
): Promise<{ chiffre: FichierChiffre; fichiers: Record<string, Compartiment> }> {
	const client = stockage();
	const { data: compartiments, error } = await client.storage.listBuckets();
	if (error) throw new Echec(`liste des compartiments en échec : ${error.message}`);
	const archive = new JSZip();
	const fichiers: Record<string, Compartiment> = {};
	for (const { name } of compartiments) {
		const chemins = await listerUnCompartiment(client, name, '');
		let octets = 0;
		for (const chemin of chemins) {
			const { data, error: refus } = await client.storage.from(name).download(chemin);
			if (refus) throw new Echec(`fichier illisible dans ${name} : ${refus.message}`);
			const contenu = Buffer.from(await data.arrayBuffer());
			octets += contenu.length;
			archive.file(`${name}/${chemin}`, contenu);
		}
		fichiers[name] = { nombre: chemins.length, octets };
	}
	const contenu = await archive.generateAsync({ type: 'nodebuffer', compression: 'STORE' });
	const chiffre = await chiffrer(Readable.from([contenu]), destination, secret);
	return { chiffre, fichiers };
}

// ============================================================================
// Fonctions : la sauvegarde
// ============================================================================

function nomsDeLaRacine(): string[] {
	return existsSync(RACINE) ? readdirSync(RACINE) : [];
}

function lireLeManifeste(dossier: string): Manifeste | null {
	try {
		const valeur: unknown = JSON.parse(readFileSync(join(dossier, FICHIER_MANIFESTE), 'utf8'));
		return estUnManifeste(valeur) ? valeur : null;
	} catch {
		return null;
	}
}

/** Écrit tous les fichiers d'une sauvegarde dans `dossier`, et rend son manifeste (pas encore contrôlé). */
async function ecrireLaSauvegarde(
	dossier: string,
	date: string,
	secret: string
): Promise<Manifeste> {
	const chiffres: Record<string, FichierChiffre> = {};
	const texte = async (nom: string, contenu: string): Promise<void> => {
		chiffres[nom] = await chiffrer(Readable.from([contenu]), join(dossier, nom), secret);
	};

	dire('▶ Structure…');
	chiffres[FICHIER_STRUCTURE] =
		// `--keep-comments` : sans lui, la ligne de fin du dump est retirée, et un flux coupé passerait.
		(await dumper(['--keep-comments'], join(dossier, FICHIER_STRUCTURE), secret)).chiffre;
	dire('▶ Données…');
	const donnees = await dumper(
		['--data-only', '--use-copy'],
		join(dossier, FICHIER_DONNEES),
		secret
	);
	chiffres[FICHIER_DONNEES] = donnees.chiffre;

	dire('▶ Objets hors public, tâches, migrations…');
	const horsPublic = requete(SQL_HORS_PUBLIC);
	await texte(FICHIER_HORS_PUBLIC, texteDe(horsPublic, 'sql'));
	const taches = requete(SQL_TACHES_PRESENTES)[0]?.present === true ? requete(SQL_TACHES) : [];
	await texte(FICHIER_TACHES, texteDe(taches, 'sql'));
	const migrations = requete(SQL_MIGRATIONS);
	await texte(FICHIER_MIGRATIONS, texteDe(migrations, 'ligne'));

	dire('▶ Fichiers déposés…');
	const deposes = await sauverLesFichiers(join(dossier, FICHIER_DEPOSES), secret);
	chiffres[FICHIER_DEPOSES] = deposes.chiffre;

	return {
		version: 1,
		date,
		heure: new Date().toISOString(),
		source: SOURCE,
		tables: donnees.tables,
		colonnes: donnees.colonnes,
		fichiers: deposes.fichiers,
		horsPublic: {
			declencheurs: horsPublic.filter((l) => l.genre === 'declencheur').length,
			regles: horsPublic.filter((l) => l.genre === 'regle').length
		},
		taches: taches.length,
		migrations: migrations.length,
		chiffres,
		suspect: []
	};
}

function lireLesRepetitionsDuDisque(): Repetition[] {
	const fichier = join(RACINE, FICHIER_REPETITIONS);
	return existsSync(fichier) ? lireLesRepetitions(readFileSync(fichier, 'utf8')) : [];
}

function noterLaRepetition(repetition: Repetition): void {
	const toutes = [...lireLesRepetitionsDuDisque(), repetition].slice(-REPETITIONS_GARDEES);
	writeFileSync(join(RACINE, FICHIER_REPETITIONS), `${JSON.stringify(toutes, null, '\t')}\n`, {
		mode: 0o600
	});
}

/** Fait la sauvegarde du jour, la contrôle, fait le ménage, et joue la répétition si elle est due. */
async function lancer(essai: boolean): Promise<Resultat> {
	const date = aujourdhui();
	mkdirSync(RACINE, { recursive: true, mode: 0o700 });
	chmodSync(RACINE, 0o700);
	const final = join(RACINE, date);
	if (!essai && existsSync(final)) {
		throw new Echec(`la sauvegarde du ${date} est déjà faite (${final})`);
	}
	// Restes d'une sauvegarde tuée en route : des fichiers chiffrés incomplets, à nous seuls.
	for (const nom of nomsDeLaRacine()) {
		if (nom.endsWith(EN_COURS) || nom.startsWith(ESSAI)) {
			rmSync(join(RACINE, nom), { recursive: true, force: true });
		}
	}
	const secret = motDePasse(essai);
	const travail = essai ? mkdtempSync(join(RACINE, ESSAI)) : `${final}${EN_COURS}`;
	if (!essai) mkdirSync(travail, { mode: 0o700 });

	try {
		const manifeste = await ecrireLaSauvegarde(travail, date, secret);
		const veille = essai ? null : dernierJour(nomsDeLaRacine(), date);
		const precedent = veille === null ? null : lireLeManifeste(join(RACINE, veille));
		manifeste.suspect = controler(manifeste, precedent);
		writeFileSync(join(travail, FICHIER_MANIFESTE), `${JSON.stringify(manifeste, null, '\t')}\n`, {
			mode: 0o600
		});
		const dossier = essai ? travail : final;
		if (!essai) renameSync(travail, final);

		const lignes = [resume(manifeste)];
		if (manifeste.suspect.length > 0) {
			// Gardée telle quelle, sans ménage : les sauvegardes d'avant sont peut-être les seules saines.
			return {
				ok: false,
				lignes: [...lignes, ...manifeste.suspect.map((s) => `⚠️ ${s}`)],
				echec: `sauvegarde suspecte, gardée sans ménage : ${manifeste.suspect.join(' ; ')}`
			};
		}
		if (!essai) {
			const perimes = dossiersPerimes(nomsDeLaRacine(), date);
			for (const nom of perimes) rmSync(join(RACINE, nom), { recursive: true, force: true });
			if (perimes.length > 0) {
				lignes.push(`supprimées (${JOURS_GARDES} jours passés) : ${perimes.join(', ')}`);
			}
		}

		const repetitions = lireLesRepetitionsDuDisque();
		if (!essai && !repetitionDue(repetitions, date)) return { ok: true, lignes };
		const issue = await repeter(dossier, secret);
		if (!essai && issue.etat !== 'reportee') {
			noterLaRepetition({ date, sauvegarde: date, ok: issue.etat === 'ok', detail: issue.detail });
		}
		return conclure(lignes, issue, repetitions, date);
	} finally {
		if (essai || existsSync(travail)) rmSync(travail, { recursive: true, force: true });
	}
}

function conclure(
	lignes: string[],
	issue: IssueDeRepetition,
	repetitions: Repetition[],
	date: string
): Resultat {
	if (issue.etat === 'ok') {
		return { ok: true, lignes: [...lignes, `répétition de restauration : ${issue.detail}`] };
	}
	if (issue.etat === 'reportee') {
		const premiere = nomsDeLaRacine().filter(estUnJour).sort().at(0) ?? null;
		const ligne = `répétition de restauration reportée : ${issue.detail}`;
		return repetitionEnRetard(repetitions, premiere, date)
			? { ok: false, lignes: [...lignes, `⚠️ ${ligne}`], echec: `sauvegarde faite, ${ligne}` }
			: { ok: true, lignes: [...lignes, ligne] };
	}
	const ligne = `répétition de restauration en échec : ${issue.detail}`;
	return { ok: false, lignes: [...lignes, `⚠️ ${ligne}`], echec: `sauvegarde faite, ${ligne}` };
}

// ============================================================================
// Fonctions : la répétition (côté lanceur)
// ============================================================================

function lancerSousLaPile(
	args: string[],
	secret: string | null
): Promise<{ code: number; sortie: string }> {
	return new Promise((rendre) => {
		const enfant = spawn('bash', [PILE_DE_TEST, ...args], {
			cwd: CODE,
			stdio: ['pipe', 'pipe', 'pipe'],
			env: ENV
		});
		let sortie = '';
		const garder = (morceau: Buffer): void => {
			sortie = `${sortie}${morceau.toString('utf8')}`.slice(-20_000);
		};
		enfant.stdout.on('data', garder);
		enfant.stderr.on('data', garder);
		enfant.stdin.on('error', () => {});
		enfant.stdin.end(secret === null ? '' : `${secret}\n`);
		const delai = setTimeout(() => enfant.kill('SIGKILL'), REPETITION_MINUTES * MINUTE);
		void fini(enfant).then((code) => {
			clearTimeout(delai);
			rendre({ code, sortie });
		});
	});
}

/**
 * Remet la pile de test à neuf. Elle a reçu les données réelles : tant qu'elle n'est pas
 * reconstruite, elles y sont en clair. Verrou pris par une autre session : on attend son tour.
 */
async function effacerLaPile(): Promise<string | null> {
	let derniere = '';
	for (let essai = 0; essai < RESET_ESSAIS; essai += 1) {
		const r = await lancerSousLaPile(['reset'], null);
		if (r.code === 0) return null;
		derniere = cause(r.sortie);
		await new Promise((rendre) => setTimeout(rendre, RESET_PAUSE_MS));
	}
	return derniere;
}

/** Restaure la sauvegarde de `dossier` dans la pile de test, compare, puis efface la pile. */
async function repeter(dossier: string, secret: string): Promise<IssueDeRepetition> {
	dire('▶ Répétition de restauration dans la pile de test…');
	const r = await lancerSousLaPile(
		['lancer', TSX, join(ICI, 'index.ts'), 'dans-la-pile', dossier],
		secret
	);
	if (r.code === VERROU_PRIS && !r.sortie.includes(MARQUE_DU_RESULTAT)) {
		return { etat: 'reportee', detail: 'pile de test occupée par une autre session' };
	}
	const reste = await effacerLaPile();
	if (reste !== null) {
		return {
			etat: 'echec',
			detail: `la pile de test n’a pas pu être effacée, elle contient les données restaurées : pnpm db:test:reset (${reste})`
		};
	}
	const marque = r.sortie.split('\n').find((l) => l.startsWith(MARQUE_DU_RESULTAT));
	if (marque === undefined) {
		return { etat: 'echec', detail: `restauration arrêtée (code ${r.code}) : ${cause(r.sortie)}` };
	}
	try {
		const lu = JSON.parse(marque.slice(MARQUE_DU_RESULTAT.length)) as {
			ok: boolean;
			detail: string;
		};
		return { etat: lu.ok ? 'ok' : 'ecart', detail: lu.detail };
	} catch {
		return { etat: 'echec', detail: 'résultat de la restauration illisible' };
	}
}

// ============================================================================
// Fonctions : la répétition (dans la pile de test, sous son verrou)
// ============================================================================

function lireLEntree(): Promise<string> {
	return new Promise((rendre) => {
		let texte = '';
		process.stdin.setEncoding('utf8');
		process.stdin.on('data', (morceau: string) => (texte += morceau));
		process.stdin.on('end', () => rendre(texte.replace(/\n$/, '')));
	});
}

/** Les colonnes de chaque table hors `public` de la base de test. */
async function colonnesDeLaBase(db: pg.Client): Promise<Map<string, Set<string>>> {
	const { rows } = await db.query<{ nom: string; colonne: string }>(
		`select table_schema || '.' || table_name as nom, column_name as colonne
		 from information_schema.columns where table_schema <> 'public'`
	);
	const colonnes = new Map<string, Set<string>>();
	for (const { nom, colonne } of rows) {
		colonnes.set(nom, (colonnes.get(nom) ?? new Set<string>()).add(colonne));
	}
	return colonnes;
}

async function tablesDeLaBase(db: pg.Client): Promise<Set<string>> {
	const { rows } = await db.query<{ nom: string }>(
		`select table_schema || '.' || table_name as nom from information_schema.tables where table_type = 'BASE TABLE'`
	);
	return new Set(rows.map((r) => r.nom));
}

/** Rejoue dans `psql` (conteneur de la pile de test) la suite de la restauration, d'un seul trait. */
async function rejouer(
	parties: Array<string | (() => ChildProcess)>,
	aSauter: ReadonlySet<string>
): Promise<void> {
	const psql = spawn(
		'docker',
		[
			'exec',
			'-i',
			CONTENEUR_DE_TEST,
			'psql',
			'-X',
			'-q',
			'-U',
			'postgres',
			'-d',
			'postgres',
			'-v',
			'ON_ERROR_STOP=1'
		],
		{ stdio: ['pipe', 'ignore', 'pipe'], env: ENV }
	);
	let erreurs = '';
	psql.stderr.on('data', (morceau: Buffer) => {
		erreurs = `${erreurs}${morceau.toString('utf8')}`.slice(-8000);
	});
	psql.stdin.on('error', () => {});
	const sorti = fini(psql);
	const ecrire = async (morceau: Buffer | string): Promise<void> => {
		if (!psql.stdin.write(morceau)) {
			await Promise.race([new Promise<void>((rendre) => psql.stdin.once('drain', rendre)), sorti]);
		}
	};
	try {
		for (const source of parties) {
			if (typeof source === 'string') {
				await ecrire(source);
				continue;
			}
			// Lancé à son tour seulement : un gpg lancé d'avance resterait bloqué sur un tuyau plein.
			const partie = source();
			partie.stderr?.resume();
			const clair = fini(partie);
			const decodeur = new StringDecoder('utf8');
			const filtre = new FiltreDeTables(aSauter);
			if (partie.stdout) {
				for await (const morceau of partie.stdout) {
					await ecrire(filtre.ajouter(decodeur.write(morceau as Buffer)));
				}
			}
			await ecrire(`${filtre.ajouter(decodeur.end())}${filtre.terminer()}\n`);
			const code = await clair;
			if (code !== 0) throw new Echec(`déchiffrement en échec (gpg, code ${code})`);
		}
	} finally {
		psql.stdin.end();
	}
	const code = await sorti;
	if (code !== 0) throw new Echec(`restauration en échec : ${erreurDePsql(erreurs)}`);
}

/**
 * La restauration elle-même, lancée par `pile-de-test.sh lancer` : la pile est démarrée, à nous
 * (verrou `supabase-test`). Le mot de passe arrive par l'entrée standard.
 */
async function restaurerDansLaPile(dossier: string): Promise<number> {
	if (
		process.env.SUPABASE_DB_PORT !== String(PORT_DB) ||
		process.env.SUPABASE_DB_HOST !== '127.0.0.1'
	) {
		throw new Echec('`dans-la-pile` ne se lance que par scripts/pile-de-test.sh (pile de test)');
	}
	const secret = await lireLEntree();
	const manifeste = lireLeManifeste(dossier);
	if (manifeste === null) throw new Echec(`manifeste absent ou illisible dans ${dossier}`);
	const problemes: string[] = [];
	let incompatibles: string[] = [];

	for (const [nom, attendu] of Object.entries(manifeste.chiffres)) {
		const fichier = join(dossier, nom);
		if (!existsSync(fichier)) problemes.push(`${nom} : fichier absent`);
		else if ((await empreinteDe(fichier)) !== attendu.sha256) {
			problemes.push(`${nom} : fichier modifié depuis la sauvegarde`);
		}
	}
	if (problemes.length > 0) {
		dire(`${MARQUE_DU_RESULTAT}${JSON.stringify({ ok: false, detail: problemes.join(' ; ') })}`);
		return 0;
	}

	const db = new pg.Client({
		host: '127.0.0.1',
		port: PORT_DB,
		user: 'postgres',
		password: 'postgres',
		database: 'postgres'
	});
	await db.connect();
	try {
		// D'abord : sans son empreinte, la pile est reconstruite de zéro à son prochain usage,
		// même si cette commande est tuée en route.
		await db.query(`delete from ${TABLE_EMPREINTES}`);
		const avant = await tablesDeLaBase(db);
		incompatibles = tablesIncompatibles(manifeste, await colonnesDeLaBase(db));
		await rejouer(
			[
				SQL_AVANT_LA_STRUCTURE,
				() => dechiffrer(join(dossier, FICHIER_STRUCTURE), secret),
				() => dechiffrer(join(dossier, FICHIER_HORS_PUBLIC), secret),
				sqlAvantLesDonnees(manifeste.tables, avant, incompatibles),
				() => dechiffrer(join(dossier, FICHIER_DONNEES), secret)
			],
			new Set([...tablesVides(manifeste.tables), ...incompatibles])
		);

		const apres = await tablesDeLaBase(db);
		const restaures: Record<string, number | null> = {};
		for (const table of Object.keys(manifeste.tables)) {
			if (!apres.has(table)) {
				restaures[table] = null;
				continue;
			}
			const { rows } = await db.query<{ n: string }>(sqlDeComptage(table));
			restaures[table] = Number(rows[0].n);
		}
		problemes.push(...ecarts(manifeste.tables, restaures, incompatibles));

		const { rows: objets } = await db.query<{ genre: string }>(
			`select genre from (${SQL_HORS_PUBLIC}) objets`
		);
		const declencheurs = objets.filter((o) => o.genre === 'declencheur').length;
		const regles = objets.filter((o) => o.genre === 'regle').length;
		if (declencheurs !== manifeste.horsPublic.declencheurs) {
			problemes.push(
				`déclencheurs sur auth et storage : ${manifeste.horsPublic.declencheurs} sauvegardés, ${declencheurs} après restauration`
			);
		}
		if (regles !== manifeste.horsPublic.regles) {
			problemes.push(
				`règles d’accès du stockage : ${manifeste.horsPublic.regles} sauvegardées, ${regles} après restauration`
			);
		}
	} finally {
		await db.end().catch(() => {});
	}

	const archive = await JSZip.loadAsync(
		await dechiffrerEnMemoire(join(dossier, FICHIER_DEPOSES), secret)
	);
	for (const [compartiment, attendu] of Object.entries(manifeste.fichiers)) {
		const lus = Object.values(archive.files).filter(
			(f) => !f.dir && f.name.startsWith(`${compartiment}/`)
		).length;
		if (lus !== attendu.nombre) {
			problemes.push(
				`fichiers de ${compartiment} : ${attendu.nombre} sauvegardés, ${lus} dans l’archive`
			);
		}
	}
	for (const nom of [FICHIER_TACHES, FICHIER_MIGRATIONS]) {
		const lignes = (await dechiffrerEnMemoire(join(dossier, nom), secret))
			.toString('utf8')
			.split('\n')
			.filter((l) => l !== '').length;
		const attendu = nom === FICHIER_TACHES ? manifeste.taches : manifeste.migrations;
		if (lignes !== attendu)
			problemes.push(`${nom} : ${attendu} lignes sauvegardées, ${lignes} relues`);
	}

	const detail =
		problemes.length === 0
			? phraseDeReussite(manifeste, incompatibles)
			: `${problemes.length} écart(s) : ${problemes.slice(0, 10).join(' ; ')}`;
	dire(`${MARQUE_DU_RESULTAT}${JSON.stringify({ ok: problemes.length === 0, detail })}`);
	return 0;
}

// ============================================================================
// Fonctions : commandes
// ============================================================================

function etat(): void {
	const jours = nomsDeLaRacine().filter(estUnJour).sort();
	if (jours.length === 0) {
		dire(`Aucune sauvegarde (${RACINE}).`);
	} else {
		dire(`${jours.length} sauvegarde(s) dans ${RACINE}, du ${jours[0]} au ${jours.at(-1)}`);
		for (const jour of jours.slice(-5)) {
			const m = lireLeManifeste(join(RACINE, jour));
			if (m === null) dire(`  ⚠️ ${jour} : manifeste illisible`);
			else dire(`  ${m.suspect.length > 0 ? '⚠️ suspecte, ' : ''}${resume(m)}`);
		}
	}
	const derniere = lireLesRepetitionsDuDisque().at(-1);
	dire(
		derniere === undefined
			? 'Aucune répétition de restauration jouée.'
			: `Dernière répétition : ${derniere.date}, ${derniere.ok ? 'réussie' : 'en échec'} (${derniere.detail})`
	);
	if (!motDePassePresent()) {
		dire(
			`⚠️ Mot de passe absent du trousseau (service « ${SERVICE_DU_TROUSSEAU} ») : aucune sauvegarde ne peut être faite.`
		);
	}
}

async function repeterLaDerniere(): Promise<Resultat> {
	const jour = dernierJour(nomsDeLaRacine());
	if (jour === null) throw new Echec(`aucune sauvegarde à restaurer (${RACINE})`);
	const issue = await repeter(join(RACINE, jour), motDePasse(false));
	const date = aujourdhui();
	if (issue.etat !== 'reportee') {
		noterLaRepetition({ date, sauvegarde: jour, ok: issue.etat === 'ok', detail: issue.detail });
	}
	return conclure([], issue, [], date);
}

async function main(): Promise<number> {
	const args = lireLesArguments(process.argv.slice(2));
	if (args === null) {
		console.error('Usage : pnpm sauvegarde [--lancer [--essai] [--json=<fichier>] | repeter]');
		return 2;
	}
	if (args.commande === 'etat') {
		etat();
		return 0;
	}
	if (args.commande === 'dans-la-pile') return restaurerDansLaPile(args.dossier);

	const json = args.commande === 'lancer' ? args.json : null;
	let resultat: Resultat;
	try {
		resultat = args.commande === 'lancer' ? await lancer(args.essai) : await repeterLaDerniere();
	} catch (erreur) {
		const detail = erreur instanceof Error ? premiereLigne(erreur.message) : String(erreur);
		resultat = { ok: false, lignes: [], echec: detail };
	}
	for (const ligne of resultat.lignes) dire(ligne);
	if (!resultat.ok) console.error(`⛔ ${resultat.echec ?? 'échec'}`);
	if (json !== null) writeFileSync(json, `${JSON.stringify(resultat, null, '\t')}\n`);
	if (args.commande === 'lancer' && args.essai)
		dire('(essai : dossier d’essai effacé, rien de gardé)');
	return resultat.ok ? 0 : 1;
}

main()
	.then((code) => process.exit(code))
	.catch((erreur) => {
		console.error(`⛔ ${erreur instanceof Error ? premiereLigne(erreur.message) : String(erreur)}`);
		process.exit(1);
	});
