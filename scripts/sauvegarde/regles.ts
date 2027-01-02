/**
 * Sauvegarde de nuit de la base : les règles (pures, testées dans scripts/__tests__/sauvegarde.test.ts)
 * ====================================================================================================
 *
 * Ce fichier décide ; ./index.ts lit la prod, chiffre et écrit. Doc :
 * docs/pratiques/sauvegarde-de-nuit.md.
 *
 * Décisions de David (journal docs/wip/sauvegarde-progress.md) : une sauvegarde par nuit, sur le
 * Mac mini seulement, gardée 30 jours, chiffrée par un mot de passe du trousseau ; une répétition
 * de restauration par semaine, dans la pile de test.
 */

// ============================================================================
// Types
// ============================================================================

export interface FichierChiffre {
	octets: number;
	sha256: string;
}

export interface Compartiment {
	nombre: number;
	octets: number;
}

export interface Manifeste {
	version: 1;
	/** Jour de la sauvegarde, AAAA-MM-JJ. */
	date: string;
	/** Instant de la fin de la sauvegarde (ISO). */
	heure: string;
	source: 'prod' | 'local';
	/** Lignes de chaque table du fichier de données, comptées dans le flux : `schema.table`. */
	tables: Record<string, number>;
	/** Colonnes de chaque table hors `public`, lues dans le même flux (version de Supabase). */
	colonnes: Record<string, string[]>;
	/** Fichiers déposés, par compartiment. */
	fichiers: Record<string, Compartiment>;
	/** Objets posés sur `auth` et `storage` par le projet. */
	horsPublic: { declencheurs: number; regles: number };
	/** Tâches `pg_cron` et migrations inscrites à l'historique. */
	taches: number;
	migrations: number;
	/** Les fichiers chiffrés du dossier. */
	chiffres: Record<string, FichierChiffre>;
	/** Ce que le contrôle a trouvé d'anormal ; vide : sauvegarde saine. */
	suspect: string[];
}

export interface Repetition {
	/** Jour de la répétition et jour de la sauvegarde restaurée. */
	date: string;
	sauvegarde: string;
	ok: boolean;
	detail: string;
}

/** Ce que la commande rend à la tâche de nuit (`--json=<fichier>`). */
export interface Resultat {
	ok: boolean;
	/** Lignes du bilan, sans aucune donnée d'élève : des nombres et des noms de tables. */
	lignes: string[];
	/** La cause, quand `ok` est faux. */
	echec?: string;
}

export type Args =
	| { commande: 'etat' }
	| { commande: 'lancer'; essai: boolean; prod: boolean; json: string | null }
	| { commande: 'repeter' }
	| { commande: 'menage' }
	| { commande: 'dans-la-pile'; dossier: string };

// ============================================================================
// Constantes
// ============================================================================

/** Durée de conservation (David, 2026-12-31) : engagement publié dans la politique de confidentialité. */
export const JOURS_GARDES = 30;
export const JOURS_ENTRE_REPETITIONS = 7;
/** Au-delà, une répétition qui n'a pas pu tourner (pile de test occupée) devient une panne. */
export const JOURS_SANS_REPETITION = 14;
/** Part des comptes, des lignes ou des fichiers de la veille en dessous de laquelle on s'inquiète. */
export const PART_MINIMALE = 0.8;
/** Une table de cette taille au moins, retrouvée vide, est dite. */
export const TABLE_NOTABLE = 100;
export const COMPTES = 'auth.users';
export const PROFILS = 'public.profiles';
/** Tables hors `public` sans lesquelles une répétition ne prouve rien. */
export const TABLES_INDISPENSABLES = ['auth.users', 'auth.identities'];

export const FICHIER_STRUCTURE = 'structure.sql.gpg';
export const FICHIER_DONNEES = 'donnees.sql.gpg';
export const FICHIER_HORS_PUBLIC = 'hors-public.sql.gpg';
export const FICHIER_TACHES = 'taches.sql.gpg';
export const FICHIER_MIGRATIONS = 'migrations.txt.gpg';
export const FICHIER_DEPOSES = 'fichiers.zip.gpg';
export const FICHIER_MANIFESTE = 'manifeste.json';
export const FICHIER_REPETITIONS = 'repetitions.json';

const JOUR = /^\d{4}-\d{2}-\d{2}$/;
const JOUR_MS = 86_400_000;
const DEBUT_DE_COPIE = /^COPY "([^"]+)"\."([^"]+)" \((.*)\) FROM stdin;$/;
const NOM_DE_COLONNE = /"((?:[^"]|"")+)"/g;
const FIN_DE_COPIE = '\\.';
const FIN_DU_DUMP = '-- PostgreSQL database dump complete';

/**
 * Objets posés sur `auth` et `storage`, absents du dump de `public` (procedure-restauration.md).
 * Seuls les déclencheurs dont la fonction vit dans `public` sont ceux du projet : ceux de Supabase
 * (`protect_*`, `enforce_*`…) appellent des fonctions de `storage` et ne se rejouent pas.
 * Chaque définition est précédée d'un DROP IF EXISTS : le fichier se rejoue sans risque.
 *
 * `chemin` vide le `search_path` le temps de la requête : sans lui, les définitions sortent avec
 * des noms courts (`EXECUTE FUNCTION handle_new_user()`), que la restauration ne retrouve pas.
 * Une seule commande (la CLI refuse `set …; select …` sur la base locale), et `pg_policy` plutôt
 * que la vue `pg_policies`, dont les expressions seraient écrites avant que `chemin` ne soit lu.
 */
export const SQL_HORS_PUBLIC = `
with chemin as materialized (select set_config('search_path', '', true) as vide)
select genre, sql from (
	select 'declencheur' as genre,
	       format('DROP TRIGGER IF EXISTS %I ON %I.%I;', t.tgname, n.nspname, c.relname) || E'\\n' ||
	       pg_get_triggerdef(t.oid) || ';' as sql
	from chemin, pg_trigger t
	join pg_class c on c.oid = t.tgrelid
	join pg_namespace n on n.oid = c.relnamespace
	join pg_proc p on p.oid = t.tgfoid
	join pg_namespace pn on pn.oid = p.pronamespace
	where chemin.vide is not null
	  and not t.tgisinternal and n.nspname in ('auth', 'storage') and pn.nspname = 'public'
	union all
	select 'regle' as genre,
	       format('DROP POLICY IF EXISTS %I ON %I.%I;', pol.polname, n.nspname, c.relname) || E'\\n' ||
	       format('CREATE POLICY %I ON %I.%I AS %s FOR %s TO %s%s%s;',
	              pol.polname, n.nspname, c.relname,
	              case when pol.polpermissive then 'PERMISSIVE' else 'RESTRICTIVE' end,
	              case pol.polcmd when 'r' then 'SELECT' when 'a' then 'INSERT' when 'w' then 'UPDATE'
	                              when 'd' then 'DELETE' else 'ALL' end,
	              case when pol.polroles = '{0}'::oid[] then 'public'
	                   else (select string_agg(quote_ident(r.rolname), ', ' order by r.rolname)
	                         from pg_roles r where r.oid = any (pol.polroles)) end,
	              coalesce(' USING (' || pg_get_expr(pol.polqual, pol.polrelid) || ')', ''),
	              coalesce(' WITH CHECK (' || pg_get_expr(pol.polwithcheck, pol.polrelid) || ')', '')) as sql
	from chemin, pg_policy pol
	join pg_class c on c.oid = pol.polrelid
	join pg_namespace n on n.oid = c.relnamespace
	where chemin.vide is not null and n.nspname = 'storage'
) objets
order by 1, 2`;

export const SQL_TACHES_PRESENTES = `select to_regclass('cron.job') is not null as present`;
export const SQL_TACHES = `
select format('select cron.schedule(%L, %L, %L);', jobname, schedule, command) as sql
from cron.job order by jobid`;
export const SQL_MIGRATIONS = `
select version || ' ' || coalesce(name, '') as ligne
from supabase_migrations.schema_migrations order by version`;

// ============================================================================
// Fonctions : lecture du flux de données
// ============================================================================

/**
 * Compte les lignes de chaque table dans un dump `--data-only --use-copy`, au fil du flux : une
 * ligne de données par ligne de texte, entre `COPY "schema"."table" (…) FROM stdin;` et `\.`.
 * Les comptes sont ceux de l'instant du dump, pas ceux de la prod un peu plus tard.
 */
export class CompteurDeLignes {
	private reste = '';
	private table: string | null = null;
	private readonly comptes: Record<string, number> = {};
	private readonly entetes: Record<string, string[]> = {};
	private fini = false;

	ajouter(texte: string): void {
		const lignes = `${this.reste}${texte}`.split('\n');
		this.reste = lignes.pop() ?? '';
		for (const ligne of lignes) this.lire(ligne);
	}

	/** À appeler à la fin du flux : la dernière ligne peut ne pas finir par un saut. */
	terminer(): void {
		if (this.reste !== '') this.lire(this.reste);
		this.reste = '';
	}

	private lire(ligne: string): void {
		if (this.table !== null) {
			if (ligne === FIN_DE_COPIE) this.table = null;
			else this.comptes[this.table] += 1;
			return;
		}
		const debut = DEBUT_DE_COPIE.exec(ligne);
		if (debut) {
			this.table = `${debut[1]}.${debut[2]}`;
			this.comptes[this.table] = this.comptes[this.table] ?? 0;
			if (debut[1] !== 'public') {
				this.entetes[this.table] = [...debut[3].matchAll(NOM_DE_COLONNE)].map((c) =>
					c[1].replaceAll('""', '"')
				);
			}
		} else if (ligne.startsWith(FIN_DU_DUMP)) {
			this.fini = true;
		}
	}

	get tables(): Record<string, number> {
		return { ...this.comptes };
	}

	/** Les colonnes des tables hors `public`, telles que le dump les écrit. */
	get colonnes(): Record<string, string[]> {
		return { ...this.entetes };
	}

	/** Le dump est allé au bout : sa ligne de fin est passée, et aucune table n'est restée ouverte. */
	get complet(): boolean {
		return this.fini && this.table === null;
	}
}

/**
 * Retire d'un dump de données les blocs `COPY` de certaines tables, au fil du flux :
 * - les tables vides : un `COPY` sans ligne ne restaure rien, mais demande le droit d'écrire dans
 *   la table, que le rôle `postgres` n'a pas sur certaines tables de Supabase
 *   (`storage.buckets_vectors`…) ;
 * - à la répétition, les tables de Supabase que la base de test ne peut pas recevoir
 *   (`tablesIncompatibles`).
 */
export class FiltreDeTables {
	private reste = '';
	private saute = false;
	private dansUneTable = false;

	constructor(private readonly aSauter: ReadonlySet<string>) {}

	/** Rend le texte à rejouer pour ce morceau (les lignes complètes seulement). */
	ajouter(texte: string): string {
		const lignes = `${this.reste}${texte}`.split('\n');
		this.reste = lignes.pop() ?? '';
		return lignes
			.filter((ligne) => this.garder(ligne))
			.map((ligne) => `${ligne}\n`)
			.join('');
	}

	terminer(): string {
		const fin = this.reste !== '' && this.garder(this.reste) ? this.reste : '';
		this.reste = '';
		return fin;
	}

	private garder(ligne: string): boolean {
		if (this.saute) {
			if (ligne === FIN_DE_COPIE) this.saute = false;
			return false;
		}
		if (this.dansUneTable) {
			// Une ligne de données, quoi qu'elle contienne, jusqu'à la fin du bloc.
			if (ligne === FIN_DE_COPIE) this.dansUneTable = false;
			return true;
		}
		const debut = DEBUT_DE_COPIE.exec(ligne);
		if (!debut) return true;
		if (this.aSauter.has(`${debut[1]}.${debut[2]}`)) {
			this.saute = true;
			return false;
		}
		this.dansUneTable = true;
		return true;
	}
}

// ============================================================================
// Fonctions : contrôle, ménage, répétition
// ============================================================================

function total(nombres: Iterable<number>): number {
	let somme = 0;
	for (const n of nombres) somme += n;
	return somme;
}

function nombreDeFichiers(m: Manifeste): number {
	return total(Object.values(m.fichiers).map((c) => c.nombre));
}

/**
 * La sauvegarde est-elle vide ou amputée ? Rend ce qui est anormal, en phrases. `precedent` : la
 * sauvegarde d'avant, saine ou non (après un effacement voulu, la suivante redevient la référence).
 */
export function controler(m: Manifeste, precedent: Manifeste | null): string[] {
	const anomalies: string[] = [];
	const comptes = m.tables[COMPTES] ?? 0;
	const lignes = total(Object.values(m.tables));
	if (comptes === 0) anomalies.push('aucun compte dans la sauvegarde');
	if ((m.tables[PROFILS] ?? 0) === 0) anomalies.push('aucun profil dans la sauvegarde');
	if (precedent === null) return anomalies;

	const comptesAvant = precedent.tables[COMPTES] ?? 0;
	if (comptes > 0 && comptes < comptesAvant * PART_MINIMALE) {
		anomalies.push(`comptes : ${comptesAvant} le ${precedent.date}, ${comptes} cette nuit`);
	}
	const lignesAvant = total(Object.values(precedent.tables));
	if (lignes < lignesAvant * PART_MINIMALE) {
		anomalies.push(`lignes : ${lignesAvant} le ${precedent.date}, ${lignes} cette nuit`);
	}
	const fichiers = nombreDeFichiers(m);
	const fichiersAvant = nombreDeFichiers(precedent);
	if (fichiers < fichiersAvant * PART_MINIMALE) {
		anomalies.push(
			`fichiers déposés : ${fichiersAvant} le ${precedent.date}, ${fichiers} cette nuit`
		);
	}
	const videes = Object.entries(precedent.tables)
		.filter(([table, avant]) => avant >= TABLE_NOTABLE && m.tables[table] === 0)
		.map(([table, avant]) => `${table} (${avant} lignes le ${precedent.date})`)
		.sort();
	if (videes.length > 0) anomalies.push(`tables vidées : ${videes.join(', ')}`);
	return anomalies;
}

export function estUnJour(nom: string): boolean {
	if (!JOUR.test(nom)) return false;
	const instant = Date.parse(nom);
	// `Date.parse('2026-02-30')` rend le 2 mars : un jour n'est bon que s'il se relit à l'identique.
	return !Number.isNaN(instant) && new Date(instant).toISOString().slice(0, 10) === nom;
}

function joursEntre(de: string, a: string): number {
	return Math.round((Date.parse(a) - Date.parse(de)) / JOUR_MS);
}

/**
 * Les dossiers de sauvegarde à supprimer : ceux qui ont plus de `JOURS_GARDES` jours. Le ménage
 * n'est fait qu'après une sauvegarde saine (./index.ts) : tant qu'elle échoue, les anciennes restent.
 */
export function dossiersPerimes(noms: readonly string[], aujourdhui: string): string[] {
	return noms.filter((nom) => estUnJour(nom) && joursEntre(nom, aujourdhui) >= JOURS_GARDES).sort();
}

/** La sauvegarde la plus récente avant `avant` (ou la plus récente tout court). */
export function dernierJour(noms: readonly string[], avant?: string): string | null {
	const jours = noms.filter((nom) => estUnJour(nom) && (avant === undefined || nom < avant)).sort();
	return jours.at(-1) ?? null;
}

/**
 * Une répétition est due quand la dernière réussie a 7 jours au moins (ou qu'il n'y en a pas), et
 * dès la nuit suivante quand la dernière a échoué.
 */
export function repetitionDue(repetitions: readonly Repetition[], aujourdhui: string): boolean {
	const reussie = derniereReussie(repetitions);
	return (
		!derniereJoueeReussie(repetitions) ||
		reussie === null ||
		joursEntre(reussie, aujourdhui) >= JOURS_ENTRE_REPETITIONS
	);
}

/**
 * La dernière répétition jouée a-t-elle réussi (ou aucune n'a-t-elle encore été jouée) ? Sinon elle
 * est rejouée dès la nuit suivante.
 */
export function derniereJoueeReussie(repetitions: readonly Repetition[]): boolean {
	const derniere = [...repetitions].sort((a, b) => a.date.localeCompare(b.date)).at(-1);
	return derniere === undefined || derniere.ok;
}

/**
 * Un message d'erreur de Postgres sans la valeur qu'il cite : `invalid input syntax for type
 * uuid: "…"` porte une donnée de la ligne fautive. Les noms (`column "x" of relation "y"`) restent.
 */
export function masquerLaValeur(ligne: string): string {
	return ligne
		.trim()
		.replace(/: ".*$/, ' : (valeur masquée)')
		.slice(0, 300);
}

/** Répétition reportée (pile de test occupée) : une panne seulement quand le retard dure. */
export function repetitionEnRetard(
	repetitions: readonly Repetition[],
	premiereSauvegarde: string | null,
	aujourdhui: string
): boolean {
	const depuis = derniereReussie(repetitions) ?? premiereSauvegarde;
	return depuis !== null && joursEntre(depuis, aujourdhui) >= JOURS_SANS_REPETITION;
}

function derniereReussie(repetitions: readonly Repetition[]): string | null {
	return (
		repetitions
			.filter((r) => r.ok)
			.map((r) => r.date)
			.sort()
			.at(-1) ?? null
	);
}

// ============================================================================
// Fonctions : restauration de répétition
// ============================================================================

function nomSql(table: string): string {
	return table
		.split('.')
		.map((partie) => `"${partie.replaceAll('"', '""')}"`)
		.join('.');
}

/** Remet `public` à nu avant la structure : même commande que pour la prod (procedure-restauration.md). */
export const SQL_AVANT_LA_STRUCTURE =
	'drop schema public cascade;\ncreate schema public authorization pg_database_owner;\n';

/**
 * Vide, avant les données, les tables hors `public` que le fichier de données remplit (`auth`,
 * `storage`…) : elles ne sont pas recréées par la structure, leurs lignes feraient des doublons.
 * Les tables vides de la sauvegarde ne sont pas nommées (le rôle `postgres` n'a pas le droit de
 * vider certaines tables de Supabase) : la cascade vide celles qui dépendent des comptes, et la
 * comparaison dit celles qui garderaient des lignes. `existantes` : les tables que la base cible
 * possède (une table de la prod absente ici est dite par la comparaison, pas par une erreur).
 */
export function sqlAvantLesDonnees(
	tables: Record<string, number>,
	existantes: ReadonlySet<string>,
	incompatibles: readonly string[] = []
): string {
	const horsPublic = Object.keys(tables)
		.filter(
			(table) =>
				!table.startsWith('public.') &&
				tables[table] > 0 &&
				existantes.has(table) &&
				!incompatibles.includes(table)
		)
		.sort();
	return horsPublic.length === 0 ? '' : `truncate ${horsPublic.map(nomSql).join(', ')} cascade;\n`;
}

export function tablesVides(tables: Record<string, number>): Set<string> {
	return new Set(Object.keys(tables).filter((table) => tables[table] === 0));
}

/**
 * Les tables hors `public` de la sauvegarde que la base de la répétition ne peut pas recevoir :
 * absentes, ou sans l'une des colonnes sauvegardées. La prod suit les versions de Supabase avant la
 * pile locale (`auth.one_time_tokens.link_token_hash`, 2026-12-31) ; `public`, lui, est recréé par
 * le fichier de structure. `colonnesIci` : les colonnes de chaque table de la base cible.
 */
export function tablesIncompatibles(
	m: Pick<Manifeste, 'tables' | 'colonnes'>,
	colonnesIci: ReadonlyMap<string, ReadonlySet<string>>
): string[] {
	return Object.entries(m.colonnes)
		.filter(([table, colonnes]) => {
			if ((m.tables[table] ?? 0) === 0) return false;
			const ici = colonnesIci.get(table);
			return ici === undefined || colonnes.some((colonne) => !ici.has(colonne));
		})
		.map(([table]) => table)
		.sort();
}

/** Une seule requête qui compte les lignes de chaque table : `nom`, `n`. */
export function sqlDeComptages(tables: readonly string[]): string {
	if (tables.length === 0) return `select null::text as nom, 0 as n where false`;
	return tables
		.map(
			(table) =>
				`select '${table.replaceAll("'", "''")}' as nom, (select count(*) from ${nomSql(table)}) as n`
		)
		.join('\nunion all\n');
}

/**
 * Les écarts entre les comptes de la sauvegarde et ceux de la base restaurée ; `null` : table
 * absente. Les tables `incompatibles`, pas rejouées, ne se comparent pas ; mais sans les comptes,
 * la répétition ne prouve rien : c'est un écart.
 */
export function ecarts(
	attendus: Record<string, number>,
	restaures: Record<string, number | null>,
	incompatibles: readonly string[] = []
): string[] {
	const manquantes = incompatibles
		.filter((table) => TABLES_INDISPENSABLES.includes(table))
		.map((table) => `${table} : pas rejouée, ses colonnes diffèrent dans la base de test`);
	const differentes = Object.entries(attendus)
		.filter(([table, n]) => {
			if (incompatibles.includes(table)) return false;
			const lu = restaures[table];
			// Table vide dans la sauvegarde et absente ici (Supabase plus récent en prod) : rien à rendre.
			if (n === 0 && (lu === null || lu === undefined)) return false;
			return lu !== n;
		})
		.map(([table, n]) => {
			const lu = restaures[table];
			return `${table} : ${n} dans la sauvegarde, ${lu === null || lu === undefined ? 'table absente' : lu} après restauration`;
		});
	return [...manquantes, ...differentes].sort();
}

/** La phrase d'une répétition réussie ; les tables de Supabase pas rejouées y sont nommées. */
export function phraseDeReussite(m: Manifeste, incompatibles: readonly string[]): string {
	const comparees = Object.keys(m.tables).length - incompatibles.length;
	const base = `sauvegarde du ${m.date} restaurée, ${comparees} tables identiques`;
	return incompatibles.length === 0
		? base
		: `${base} ; pas rejouées (colonnes de Supabase différentes dans la base de test) : ${incompatibles.join(', ')}`;
}

// ============================================================================
// Fonctions : lecture des sorties et des fichiers
// ============================================================================

function estUnObjet(valeur: unknown): valeur is Record<string, unknown> {
	return typeof valeur === 'object' && valeur !== null && !Array.isArray(valeur);
}

/** Devant le jeton dans la sortie de zsh : `.zshrc` peut afficher autre chose avant ou après. */
export const MARQUE_DU_JETON = 'JETON=';

/** Le jeton Supabase dans la sortie de zsh, ou `null` s'il n'y est pas. */
export function jetonLu(sortie: string): string | null {
	const debut = sortie.lastIndexOf(MARQUE_DU_JETON);
	if (debut === -1) return null;
	const jeton = sortie
		.slice(debut + MARQUE_DU_JETON.length)
		.split('\n')[0]
		.trim();
	return jeton === '' ? null : jeton;
}

/** Les lignes d'un `supabase db query --output-format json` : `{ rows: […] }`, ou le tableau seul. */
export function lignesDeRequete(sortie: string): Record<string, unknown>[] | null {
	let valeur: unknown;
	try {
		valeur = JSON.parse(sortie);
	} catch {
		return null;
	}
	const lignes = estUnObjet(valeur) ? valeur.rows : valeur;
	return Array.isArray(lignes) && lignes.every(estUnObjet) ? lignes : null;
}

function estUnDecompte(valeur: unknown): valeur is Record<string, number> {
	return estUnObjet(valeur) && Object.values(valeur).every((n) => typeof n === 'number');
}

/** Un manifeste relu du disque : un fichier abîmé ne sert pas de référence. */
export function estUnManifeste(valeur: unknown): valeur is Manifeste {
	return (
		estUnObjet(valeur) &&
		valeur.version === 1 &&
		typeof valeur.date === 'string' &&
		estUnJour(valeur.date) &&
		typeof valeur.heure === 'string' &&
		(valeur.source === 'prod' || valeur.source === 'local') &&
		estUnDecompte(valeur.tables) &&
		estUnObjet(valeur.colonnes) &&
		Object.values(valeur.colonnes).every(
			(c) => Array.isArray(c) && c.every((nom) => typeof nom === 'string')
		) &&
		estUnObjet(valeur.fichiers) &&
		Object.values(valeur.fichiers).every(
			(c) => estUnObjet(c) && typeof c.nombre === 'number' && typeof c.octets === 'number'
		) &&
		estUnObjet(valeur.horsPublic) &&
		typeof valeur.horsPublic.declencheurs === 'number' &&
		typeof valeur.horsPublic.regles === 'number' &&
		typeof valeur.taches === 'number' &&
		typeof valeur.migrations === 'number' &&
		estUnObjet(valeur.chiffres) &&
		Object.values(valeur.chiffres).every(
			(f) => estUnObjet(f) && typeof f.octets === 'number' && typeof f.sha256 === 'string'
		) &&
		Array.isArray(valeur.suspect) &&
		valeur.suspect.every((s) => typeof s === 'string')
	);
}

export function lireLesRepetitions(texte: string): Repetition[] {
	let valeur: unknown;
	try {
		valeur = JSON.parse(texte);
	} catch {
		return [];
	}
	if (!Array.isArray(valeur)) return [];
	return valeur.filter(
		(r): r is Repetition =>
			estUnObjet(r) &&
			typeof r.date === 'string' &&
			typeof r.sauvegarde === 'string' &&
			typeof r.ok === 'boolean' &&
			typeof r.detail === 'string'
	);
}

/** Un résultat relu par la tâche de nuit. */
export function estUnResultat(valeur: unknown): valeur is Resultat {
	return (
		estUnObjet(valeur) &&
		typeof valeur.ok === 'boolean' &&
		Array.isArray(valeur.lignes) &&
		valeur.lignes.every((l) => typeof l === 'string') &&
		(valeur.echec === undefined || typeof valeur.echec === 'string')
	);
}

// ============================================================================
// Fonctions : affichage
// ============================================================================

export function tailleLisible(octets: number): string {
	if (octets < 1024 * 1024) return `${Math.max(1, Math.round(octets / 1024))} Ko`;
	return `${(octets / 1024 / 1024).toFixed(1).replace('.', ',')} Mo`;
}

/** La ligne qui résume une sauvegarde : des nombres, jamais une donnée. */
export function resume(m: Manifeste): string {
	const tables = Object.keys(m.tables).length;
	const lignes = total(Object.values(m.tables));
	const octets = total(Object.values(m.chiffres).map((f) => f.octets));
	return (
		`${m.date} : ${m.tables[COMPTES] ?? 0} comptes, ${tables} tables, ${lignes} lignes, ` +
		`${nombreDeFichiers(m)} fichiers déposés, ${tailleLisible(octets)} chiffrés`
	);
}

export function lireLesArguments(args: readonly string[]): Args | null {
	if (args.length === 0) return { commande: 'etat' };
	const [premier, ...reste] = args;
	if (premier === 'repeter' && reste.length === 0) return { commande: 'repeter' };
	if (premier === '--menage' && reste.length === 0) return { commande: 'menage' };
	if (premier === 'dans-la-pile' && reste.length === 1) {
		return { commande: 'dans-la-pile', dossier: reste[0] };
	}
	if (premier !== '--lancer') return null;
	let essai = false;
	let prod = false;
	let json: string | null = null;
	for (const arg of reste) {
		if (arg === '--essai') essai = true;
		else if (arg === '--prod') prod = true;
		else if (arg.startsWith('--json=') && arg.length > '--json='.length) {
			json = arg.slice('--json='.length);
		} else return null;
	}
	// `--prod` ne vaut que pour un essai : la vraie sauvegarde lit toujours la prod.
	if (prod && !essai) return null;
	return { commande: 'lancer', essai, prod, json };
}
