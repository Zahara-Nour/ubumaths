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
	jetonLu,
	lignesDeRequete,
	MARQUE_DU_JETON,
	lireLesArguments,
	lireLesRepetitions,
	masquerLaValeur,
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
	sqlDeComptages,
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
let SOURCE: 'prod' | 'local' = process.env.SAUVEGARDE_SOURCE === 'local' ? 'local' : 'prod';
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
/**
 * Délais internes. Leur somme (deux dumps, requêtes, fichiers, répétition, effacement de la pile)
 * reste sous le délai que la nuit donne à la commande (`SAUVEGARDE_MINUTES`, scripts/nuit/index.ts).
 */
const DUMP_MINUTES = 20;
const REPETITION_MINUTES = 30;
const RESET_ESSAIS = 6;
const RESET_PAUSE_MS = 30_000;
const VERROU_PRIS = 2;
const MARQUE_DU_RESULTAT = 'RESULTAT ';
const TAMPON = 64 * 1024 * 1024;
const APRES_LA_SORTIE_MS = 2000;
const REQUETE_MINUTES = 2;
const FICHIERS_MINUTES = 20;
const JETON_SECONDES = 20;
const VERROU = 'verrou';
/** Le jeton Supabase, une fois lu (`envDeLaCli`). */
let jeton: string | null = null;
/** Ce que le ménage de ce lancement a supprimé : dit dans le bilan même si la suite échoue. */
let lignesDuMenage: string[] = [];
/** Posé avant une répétition, retiré quand la pile de test est reconstruite. */
const REPETITION_EN_COURS = 'repetition-en-cours';
/** Mot de passe tiré au hasard d'un essai, dans son dossier d'essai (effacé avec lui). */
const SECRET_D_ESSAI = 'mot-de-passe-d-essai';
/**
 * launchd part d'un `PATH` minimal : gpg (Homebrew) et docker n'y sont pas. Le jeton Supabase du
 * terminal en est retiré : seule la CLI le reçoit (`envDeLaCli`).
 */
const { SUPABASE_ACCESS_TOKEN: JETON_DU_TERMINAL, ...SANS_JETON } = process.env;
const ENV: NodeJS.ProcessEnv = {
	...SANS_JETON,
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
	const derniere = lignes.at(-1) ?? 'aucune sortie';
	// Le bilan et son JSON sont gardés : si la CLI citait son jeton, il n'y passerait pas.
	return (jeton === null ? derniere : derniere.replaceAll(jeton, '…')).slice(0, 300);
}

/**
 * L'erreur d'un `psql` : sa première ligne `ERROR`, jamais les lignes `DETAIL` ou `CONTEXT`, qui
 * citent les données de la ligne fautive.
 */
function erreurDePsql(sortie: string): string {
	const erreur = sortie.split('\n').find((l) => /\bERROR:/.test(l));
	return masquerLaValeur(erreur ?? 'psql arrêté sans message d’erreur');
}

/**
 * La fin d'un processus. `close` attend que ses tuyaux soient fermés ; un petit-enfant resté en vie
 * les garde ouverts et `close` n'arriverait jamais : passé un court délai après `exit`, on rend la
 * main quand même.
 */
function fini(enfant: ChildProcess): Promise<number> {
	return new Promise((rendre) => {
		enfant.once('error', () => rendre(127));
		enfant.once('close', (code) => rendre(code ?? 1));
		enfant.once('exit', (code) => setTimeout(() => rendre(code ?? 1), APRES_LA_SORTIE_MS));
	});
}

/**
 * Arrête un processus lancé avec `detached` et toute sa descendance (même groupe). La CLI Supabase
 * et `pile-de-test.sh` passent par plusieurs processus : tuer le premier seul laisserait les autres
 * tenir les tuyaux, et le délai ne servirait à rien.
 */
function arreter(enfant: ChildProcess): void {
	if (enfant.pid === undefined) return;
	try {
		process.kill(-enfant.pid, 'SIGKILL');
	} catch {
		enfant.kill('SIGKILL');
	}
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
	// L'échec de l'écriture (disque plein) : gardé, puis dit après la fin de gpg. Sans ce
	// gestionnaire posé tout de suite, Node arrêterait le processus sans donner la cause.
	let refus: string | null = null;
	const ecrit = new Promise<void>((rendre) => {
		fichier.once('finish', () => rendre());
		fichier.once('error', (erreur: NodeJS.ErrnoException) => {
			refus = erreur.code ?? 'erreur';
			enfant.kill('SIGKILL');
			rendre();
		});
	});
	let sortiDeja = false;
	const sorti = fini(enfant).then((code) => {
		sortiDeja = true;
		return code;
	});
	stdin.on('error', () => {});
	try {
		for await (const morceau of source) {
			// gpg mort en route : son entrée ne se videra plus, on n'attend pas `drain` sans fin.
			if (sortiDeja) break;
			const tampon = Buffer.isBuffer(morceau) ? morceau : Buffer.from(morceau as string);
			voir?.(tampon);
			if (!stdin.write(tampon)) {
				await Promise.race([new Promise<void>((rendre) => stdin.once('drain', rendre)), sorti]);
			}
		}
	} finally {
		stdin.end();
	}
	const code = await sorti;
	await ecrit;
	if (refus !== null) throw new Echec(`écriture de la sauvegarde en échec (${refus})`);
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
 * L'environnement de la CLI Supabase. Lire la prod demande `SUPABASE_ACCESS_TOKEN`, qui vit dans
 * `~/.zshrc`, que launchd ne lit pas. Sans lui, la CLI cherche son jeton dans le trousseau : la
 * nuit, macOS affiche une demande d'autorisation et la CLI attend un clic sans fin (nuits des
 * 2027-01-01 et 02). On le lit donc par un zsh interactif, et sans jeton on s'arrête aussitôt.
 */
function envDeLaCli(): NodeJS.ProcessEnv {
	if (SOURCE === 'local') return ENV;
	jeton ??= JETON_DU_TERMINAL?.trim() || jetonDeZsh();
	if (jeton === null) {
		throw new Echec(
			'jeton Supabase absent (SUPABASE_ACCESS_TOKEN dans ~/.zshrc) : ' +
				'voir docs/pratiques/sauvegarde-de-nuit.md § Installation'
		);
	}
	return { ...ENV, SUPABASE_ACCESS_TOKEN: jeton };
}

/** Le jeton ne passe que par la sortie de zsh, jamais par des arguments ni par un journal. */
function jetonDeZsh(): string | null {
	const r = spawnSync(
		'/bin/zsh',
		['-ic', `print -r -- "${MARQUE_DU_JETON}$SUPABASE_ACCESS_TOKEN"`],
		{
			encoding: 'utf8',
			stdio: ['ignore', 'pipe', 'ignore'],
			timeout: JETON_SECONDES * 1000,
			killSignal: 'SIGKILL',
			env: ENV
		}
	);
	return jetonLu(r.stdout ?? '');
}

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
		detached: true,
		stdio: ['ignore', 'pipe', 'pipe'],
		env: envDeLaCli()
	});
	let erreurs = '';
	enfant.stderr.on('data', (morceau: Buffer) => {
		erreurs = `${erreurs}${morceau.toString('utf8')}`.slice(-4000);
	});
	const debut = Date.now();
	let horsDelai = false;
	const delai = setTimeout(() => {
		horsDelai = true;
		arreter(enfant);
	}, DUMP_MINUTES * MINUTE);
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
		if (horsDelai) throw new Echec(`lecture de la base arrêtée au bout de ${DUMP_MINUTES} minutes`);
		if (code !== 0)
			throw new Echec(`lecture de la base en échec (code ${code}) : ${cause(erreurs)}`);
		if (!compteur.complet) throw new Echec('lecture de la base coupée avant la fin du dump');
		return { chiffre, tables: compteur.tables, colonnes: compteur.colonnes };
	} finally {
		clearTimeout(delai);
		// Le chiffrement a levé : la lecture ne doit pas rester en vie, bloquée sur un tuyau plein.
		if (enfant.exitCode === null && enfant.signalCode === null) arreter(enfant);
		if (horsDelai || enfant.exitCode !== 0) retirerLesConteneursDeDump(debut);
	}
}

/**
 * `supabase db dump` lance `pg_dump` dans un conteneur sans nom à lui, retiré à la fin, et lit sa
 * sortie par le journal de Docker : le dump y passe en clair le temps de la lecture. Si la CLI est
 * tuée (délai, échec), le conteneur et son journal resteraient : on retire les conteneurs de
 * l'image Postgres de Supabase nés depuis le début de cette lecture et qui ne sont pas ceux d'une pile.
 */
function retirerLesConteneursDeDump(depuis: number): void {
	const r = spawnSync(
		'docker',
		['ps', '-a', '--format', '{{.ID}}\t{{.Names}}\t{{.Image}}\t{{.CreatedAt}}'],
		{
			encoding: 'utf8',
			env: ENV
		}
	);
	if (r.status !== 0) return;
	const restes = r.stdout
		.split('\n')
		.map((ligne) => ligne.split('\t'))
		.filter(
			([id, nom, image, cree]) =>
				id !== undefined &&
				!nom?.startsWith('supabase_') &&
				/supabase\/postgres/.test(image ?? '') &&
				Date.parse((cree ?? '').replace(/ ([+-]\d{4}) .*$/, '$1').replace(' ', 'T')) >=
					depuis - 5000
		)
		.map(([id]) => id);
	if (restes.length > 0)
		spawnSync('docker', ['rm', '-f', ...restes], { stdio: 'ignore', env: ENV });
}

function requete(sql: string): Record<string, unknown>[] {
	const r = spawnSync(CLI, ['db', 'query', ...cible(), '--output-format', 'json', sql], {
		cwd: CODE,
		encoding: 'utf8',
		maxBuffer: TAMPON,
		timeout: REQUETE_MINUTES * MINUTE,
		killSignal: 'SIGKILL',
		env: envDeLaCli()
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
			// Un nom qui sortirait du dossier à la décompression n'entre pas dans l'archive.
			if (chemin.startsWith('/') || chemin.split('/').includes('..')) {
				throw new Echec(
					`nom de fichier refusé dans le compartiment ${name} (chemin relatif « .. »)`
				);
			}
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
	let minuteur: NodeJS.Timeout | undefined;
	const deposes = await Promise.race([
		sauverLesFichiers(join(dossier, FICHIER_DEPOSES), secret),
		new Promise<never>((_, refuser) => {
			minuteur = setTimeout(
				() => refuser(new Echec(`fichiers déposés pas lus en ${FICHIERS_MINUTES} minutes`)),
				FICHIERS_MINUTES * MINUTE
			);
		})
	]).finally(() => clearTimeout(minuteur));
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
	const liberer = prendreLeVerrou();
	let travail: string | null = null;
	try {
		// Restes d'une sauvegarde tuée en route : des fichiers chiffrés incomplets, à nous seuls
		// (le verrou est pris : aucune autre sauvegarde n'écrit dans ces dossiers).
		for (const nom of nomsDeLaRacine()) {
			if (nom.endsWith(EN_COURS) || nom.startsWith(ESSAI)) {
				rmSync(join(RACINE, nom), { recursive: true, force: true });
			}
		}
		// Le ménage d'abord, et quoi qu'il arrive ensuite (mot de passe absent, prod injoignable) :
		// la politique de confidentialité promet 30 jours, pas « 30 jours si tout va bien ».
		if (!essai) lignesDuMenage = faireLeMenage(date);
		// Avant ce qui peut manquer (mot de passe, jeton) : des données réelles ne restent pas dans la
		// pile de test parce que la sauvegarde du jour ne peut pas se faire.
		const reste = await effacerUnReste();
		const secret = motDePasse(essai);
		envDeLaCli();
		travail = essai ? mkdtempSync(join(RACINE, ESSAI)) : `${final}${EN_COURS}`;
		if (!essai) mkdirSync(travail, { mode: 0o700 });

		const manifeste = await ecrireLaSauvegarde(travail, date, secret);
		const precedent = essai ? null : manifestePrecedent(date);
		manifeste.suspect = controler(manifeste, precedent);
		writeFileSync(join(travail, FICHIER_MANIFESTE), `${JSON.stringify(manifeste, null, '\t')}\n`, {
			mode: 0o600
		});
		const dossier = essai ? travail : final;
		if (!essai) renameSync(travail, final);

		const lignes = [...lignesDuMenage, ...(reste === null ? [] : [reste]), resume(manifeste)];
		if (manifeste.suspect.length > 0) {
			// Gardée telle quelle, sans ménage : les sauvegardes d'avant sont peut-être les seules saines.
			return {
				ok: false,
				lignes: [...lignes, ...manifeste.suspect.map((s) => `⚠️ ${s}`)],
				echec: `sauvegarde suspecte, gardée sans ménage : ${manifeste.suspect.join(' ; ')}`
			};
		}
		// La répétition d'abord : une sauvegarde qui ne se restaure pas ne doit pas faire supprimer
		// les anciennes, qui sont peut-être les dernières à se restaurer.
		const repetitions = lireLesRepetitionsDuDisque();
		let issue: IssueDeRepetition | null = null;
		if (essai || repetitionDue(repetitions, date)) {
			if (essai) writeFileSync(join(dossier, SECRET_D_ESSAI), `${secret}\n`, { mode: 0o600 });
			issue = await repeter(dossier);
			if (!essai && issue.etat !== 'reportee') {
				noterLaRepetition({
					date,
					sauvegarde: date,
					ok: issue.etat === 'ok',
					detail: issue.detail
				});
			}
		}
		return issue === null ? { ok: true, lignes } : conclure(lignes, issue, repetitions, date);
	} finally {
		if (travail !== null && (essai || existsSync(travail))) {
			rmSync(travail, { recursive: true, force: true });
		}
		liberer();
	}
}

/**
 * Supprime les sauvegardes de 30 jours et plus. Strict (décision de David, 2026-12-31) : il ne
 * dépend ni de la sauvegarde du jour ni de la répétition. Rend la ligne du bilan, s'il y en a une.
 */
function faireLeMenage(date: string): string[] {
	const perimes = dossiersPerimes(nomsDeLaRacine(), date);
	for (const nom of perimes) rmSync(join(RACINE, nom), { recursive: true, force: true });
	return perimes.length === 0
		? []
		: [`supprimées (${JOURS_GARDES} jours passés) : ${perimes.join(', ')}`];
}

/** Le ménage seul, sous le verrou : pour une nuit où la sauvegarde est coupée. */
function menageSeul(): Resultat {
	if (!existsSync(RACINE)) return { ok: true, lignes: [] };
	const liberer = prendreLeVerrou();
	try {
		return { ok: true, lignes: faireLeMenage(aujourdhui()) };
	} finally {
		liberer();
	}
}

/** Le manifeste lisible le plus récent avant `date` : une veille abîmée ne fait pas sauter le contrôle. */
function manifestePrecedent(date: string): Manifeste | null {
	const jours = nomsDeLaRacine()
		.filter((nom) => estUnJour(nom) && nom < date)
		.sort()
		.reverse();
	for (const jour of jours) {
		const manifeste = lireLeManifeste(join(RACINE, jour));
		if (manifeste !== null) return manifeste;
	}
	return null;
}

/**
 * Une seule sauvegarde à la fois dans `RACINE` (un essai lancé pendant la nuit effacerait son
 * dossier en cours). Le verrou d'un processus disparu est repris. Rend de quoi le relâcher.
 */
function prendreLeVerrou(): () => void {
	const fichier = join(RACINE, VERROU);
	if (existsSync(fichier)) {
		const pid = Number(readFileSync(fichier, 'utf8').trim());
		let vivant = false;
		if (Number.isInteger(pid) && pid > 0) {
			try {
				process.kill(pid, 0);
				vivant = true;
			} catch {
				// Processus disparu : verrou périmé.
			}
		}
		if (vivant) throw new Echec(`une autre sauvegarde tourne déjà (processus ${pid})`);
		rmSync(fichier, { force: true });
	}
	try {
		writeFileSync(fichier, `${process.pid}\n`, { flag: 'wx', mode: 0o600 });
	} catch {
		throw new Echec('une autre sauvegarde tourne déjà');
	}
	return () => rmSync(fichier, { force: true });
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

function lancerSousLaPile(args: string[]): Promise<{ code: number; sortie: string }> {
	return new Promise((rendre) => {
		const enfant = spawn('bash', [PILE_DE_TEST, ...args], {
			cwd: CODE,
			detached: true,
			stdio: ['ignore', 'pipe', 'pipe'],
			env: ENV
		});
		let sortie = '';
		const garder = (morceau: Buffer): void => {
			sortie = `${sortie}${morceau.toString('utf8')}`.slice(-20_000);
		};
		enfant.stdout.on('data', garder);
		enfant.stderr.on('data', garder);
		const delai = setTimeout(() => arreter(enfant), REPETITION_MINUTES * MINUTE);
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
		const r = await lancerSousLaPile(['reset']);
		if (r.code === 0) return null;
		derniere = cause(r.sortie);
		await new Promise((rendre) => setTimeout(rendre, RESET_PAUSE_MS));
	}
	return derniere;
}

/**
 * Une répétition d'avant a-t-elle été tuée en route (délai de la nuit, redémarrage) ? Son marqueur
 * est resté : la pile de test contient peut-être encore les données restaurées. On la reconstruit
 * avant toute autre chose, et on le dit. Rend la ligne du bilan, ou `null`.
 */
async function effacerUnReste(): Promise<string | null> {
	const marqueur = join(RACINE, REPETITION_EN_COURS);
	if (!existsSync(marqueur)) return null;
	const reste = await effacerLaPile();
	if (reste !== null) {
		throw new Echec(
			`une répétition interrompue a laissé les données restaurées dans la pile de test, et elle n’a pas pu être effacée : pnpm db:test:reset (${reste})`
		);
	}
	rmSync(marqueur, { force: true });
	return '⚠️ une répétition interrompue avait laissé les données restaurées dans la pile de test : pile reconstruite';
}

/** Restaure la sauvegarde de `dossier` dans la pile de test, compare, puis efface la pile. */
async function repeter(dossier: string): Promise<IssueDeRepetition> {
	dire('▶ Répétition de restauration dans la pile de test…');
	const marqueur = join(RACINE, REPETITION_EN_COURS);
	writeFileSync(marqueur, `${new Date().toISOString()}\n`, { mode: 0o600 });
	const r = await lancerSousLaPile(['lancer', TSX, join(ICI, 'index.ts'), 'dans-la-pile', dossier]);
	if (r.code === VERROU_PRIS && !r.sortie.includes(MARQUE_DU_RESULTAT)) {
		rmSync(marqueur, { force: true });
		return { etat: 'reportee', detail: 'pile de test occupée par une autre session' };
	}
	const reste = await effacerLaPile();
	if (reste === null) rmSync(marqueur, { force: true });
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

/**
 * Une commande SQL dans le conteneur de la pile de test, par son socket local (aucun mot de passe,
 * aucun port). `role` : `postgres` comme en prod, ou `supabase_admin` pour ce que seul le
 * super-utilisateur peut faire (changer les mots de passe). Le SQL passe par l'entrée standard.
 */
function dansLeConteneur(role: 'postgres' | 'supabase_admin', sql: string): string {
	const r = spawnSync(
		'docker',
		[
			'exec',
			'-i',
			CONTENEUR_DE_TEST,
			'psql',
			'-X',
			'-q',
			'-At',
			'-U',
			role,
			'-d',
			'postgres',
			'-v',
			'ON_ERROR_STOP=1'
		],
		{ input: sql, encoding: 'utf8', maxBuffer: TAMPON, timeout: REQUETE_MINUTES * MINUTE, env: ENV }
	);
	if (r.status !== 0)
		throw new Echec(`commande refusée par la pile de test : ${erreurDePsql(r.stderr ?? '')}`);
	return r.stdout;
}

/** Les lignes d'une requête dans la pile de test, en JSON (une seule valeur en sortie). */
function interroger<T>(sql: string): T[] {
	const sortie = dansLeConteneur(
		'postgres',
		`select coalesce(json_agg(t), '[]'::json) from (${sql}) t;`
	);
	return JSON.parse(sortie) as T[];
}

/** Le mot de passe connu de la pile de test ouvre-t-il encore sa base par le réseau ? */
async function motDePasseConnuAccepte(): Promise<boolean> {
	const db = new pg.Client({
		host: '127.0.0.1',
		port: PORT_DB,
		user: 'postgres',
		password: 'postgres',
		database: 'postgres',
		connectionTimeoutMillis: 10_000
	});
	try {
		await db.connect();
		return true;
	} catch {
		return false;
	} finally {
		await db.end().catch(() => {});
	}
}

/**
 * Ferme la pile de test avant d'y mettre les données réelles. Comme toute pile Supabase locale,
 * elle publie ses ports sur toutes les interfaces de la machine, avec les mots de passe et les
 * clés d'API par défaut de Supabase (audit du 2026-12-31) : sans cela, les données seraient
 * lisibles du réseau pendant la répétition.
 * 1. l'empreinte de la pile est effacée : elle sera reconstruite de zéro à son prochain usage,
 *    même si cette commande est tuée en route ;
 * 2. tous ses conteneurs sauf la base sont arrêtés (plus d'API) ;
 * 3. chaque rôle qui peut se connecter reçoit un mot de passe aléatoire, jamais écrit, et les
 *    connexions ouvertes sont coupées ;
 * 4. on vérifie que le mot de passe connu est refusé ; sinon, rien n'est restauré.
 */
async function fermerLaPile(): Promise<void> {
	dansLeConteneur('postgres', `delete from ${TABLE_EMPREINTES};`);
	const liste = spawnSync(
		'docker',
		['ps', '--filter', `name=_${PROJET}`, '--format', '{{.Names}}'],
		{
			encoding: 'utf8',
			env: ENV
		}
	);
	if (liste.status !== 0) throw new Echec('conteneurs de la pile de test illisibles (docker ps)');
	const autres = liste.stdout
		.split('\n')
		.map((nom) => nom.trim())
		.filter((nom) => nom.endsWith(`_${PROJET}`) && nom !== CONTENEUR_DE_TEST);
	if (autres.length > 0) {
		const arret = spawnSync('docker', ['stop', '-t', '5', ...autres], {
			stdio: 'ignore',
			env: ENV
		});
		if (arret.status !== 0)
			throw new Echec('services de la pile de test pas arrêtés (docker stop)');
	}
	const hasard = randomBytes(32).toString('hex');
	dansLeConteneur(
		'supabase_admin',
		`do $$ declare r record; begin
			for r in select rolname from pg_roles where rolcanlogin loop
				execute format('alter role %I password %L', r.rolname, '${hasard}');
			end loop;
		end $$;
		select count(pg_terminate_backend(pid)) from pg_stat_activity
		where pid <> pg_backend_pid() and backend_type = 'client backend';`
	);
	if (await motDePasseConnuAccepte()) {
		throw new Echec(
			'la pile de test accepte encore son mot de passe connu : rien n’est restauré (base joignable du réseau)'
		);
	}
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
 * (verrou `supabase-test`). Le mot de passe du chiffrement est relu ici (trousseau, ou fichier du
 * dossier d'essai) : il ne passe ni par les arguments ni par une entrée standard que d'autres
 * commandes de la pile hériteraient.
 */
async function restaurerDansLaPile(dossier: string): Promise<number> {
	if (
		process.env.SUPABASE_DB_PORT !== String(PORT_DB) ||
		process.env.SUPABASE_DB_HOST !== '127.0.0.1'
	) {
		throw new Echec('`dans-la-pile` ne se lance que par scripts/pile-de-test.sh (pile de test)');
	}
	const fichierDEssai = join(dossier, SECRET_D_ESSAI);
	const secret = existsSync(fichierDEssai)
		? readFileSync(fichierDEssai, 'utf8').trim()
		: motDePasse(false);
	const manifeste = lireLeManifeste(dossier);
	if (manifeste === null) throw new Echec(`manifeste absent ou illisible dans ${dossier}`);
	const problemes: string[] = [];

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

	// Avant toute donnée réelle : la pile n'est plus joignable que par son conteneur.
	await fermerLaPile();

	const tables = (): Set<string> =>
		new Set(
			interroger<{ nom: string }>(
				`select table_schema || '.' || table_name as nom from information_schema.tables where table_type = 'BASE TABLE'`
			).map((l) => l.nom)
		);
	const colonnesIci = new Map<string, Set<string>>();
	for (const { nom, colonne } of interroger<{ nom: string; colonne: string }>(
		`select table_schema || '.' || table_name as nom, column_name as colonne
		 from information_schema.columns where table_schema <> 'public'`
	)) {
		colonnesIci.set(nom, (colonnesIci.get(nom) ?? new Set<string>()).add(colonne));
	}
	const avant = tables();
	const incompatibles = tablesIncompatibles(manifeste, colonnesIci);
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

	const apres = tables();
	const presentes = Object.keys(manifeste.tables).filter((table) => apres.has(table));
	const restaures: Record<string, number | null> = {};
	for (const table of Object.keys(manifeste.tables)) restaures[table] = null;
	for (const { nom, n } of interroger<{ nom: string; n: number }>(sqlDeComptages(presentes))) {
		restaures[nom] = Number(n);
	}
	problemes.push(...ecarts(manifeste.tables, restaures, incompatibles));

	const objets = interroger<{ genre: string }>(`select genre from (${SQL_HORS_PUBLIC}) objets`);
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
		if (lignes !== attendu) {
			problemes.push(`${nom} : ${attendu} lignes sauvegardées, ${lignes} relues`);
		}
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
	const avant = await effacerUnReste();
	motDePasse(false);
	const issue = await repeter(join(RACINE, jour));
	const date = aujourdhui();
	if (issue.etat !== 'reportee') {
		noterLaRepetition({ date, sauvegarde: jour, ok: issue.etat === 'ok', detail: issue.detail });
	}
	return conclure(avant === null ? [] : [avant], issue, [], date);
}

async function main(): Promise<number> {
	const args = lireLesArguments(process.argv.slice(2));
	if (args === null) {
		console.error(
			'Usage : pnpm sauvegarde [--lancer [--essai [--prod]] [--json=<fichier>] | --menage | repeter]'
		);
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
		// Un essai lit la base locale de dev, sauf demande explicite (`--prod`).
		if (args.commande === 'lancer' && args.essai) SOURCE = args.prod ? 'prod' : 'local';
		resultat =
			args.commande === 'menage'
				? menageSeul()
				: args.commande === 'lancer'
					? await lancer(args.essai)
					: await repeterLaDerniere();
	} catch (erreur) {
		const detail = erreur instanceof Error ? premiereLigne(erreur.message) : String(erreur);
		resultat = { ok: false, lignes: lignesDuMenage, echec: detail };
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
