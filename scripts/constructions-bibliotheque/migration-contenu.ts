/**
 * Migrations de contenu des constructions classiques (chantier constructions-bibliotheque)
 * =======================================================================================
 *
 * Décision de David (2026-12-09, journal docs/wip/constructions-bibliotheque-progress.md § 6) :
 * les constructions de la bibliothèque arrivent en prod par une migration, comme les
 * modèles de questions, EN BROUILLON (`is_public = false`).
 *
 * Deux sortes de migrations, générées depuis `src/lib/constructions-library/classiques*.ts` :
 * - **arrivée** d'un lot (`buildMigration`) : insertion, identifiants fixes,
 *   `on conflict (id) do nothing` (une construction déjà là n'est jamais écrasée) ;
 * - **retouche** de scripts déjà en prod (`buildRetouchMigration`) : `update` du script
 *   seul, et seulement si la ligne porte encore le script d'avant (une construction
 *   retouchée par le prof dans l'éditeur n'est jamais écrasée). Le script d'avant est
 *   celui que les migrations commitées ont mis en base (`scriptsAfterMigrations`).
 *
 * L'arrivée du lot 1 (`20261209175744`) est en prod : figée, elle n'est plus régénérée.
 * Celle du lot 4 se régénère avec les scripts qu'elle portait (`lot4AsArrived`) : ses
 * scripts ont changé depuis, par la retouche du lot 4 (zones coloriées).
 * Celle du lot 2 se régénère avec le rang qu'elle portait (la Rotation a changé de rang
 * depuis, par la migration de publication du lot 3).
 *
 * Usage :
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts lot2 <fichier.sql>
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts lot3 <fichier.sql>
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts lot4 <fichier.sql>
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts retouches <fichier.sql>
 *   tsx scripts/constructions-bibliotheque/migration-contenu.ts retouches-lot4 <fichier.sql>
 *   (sans fichier : affiche)
 *
 * `scripts/__tests__/constructions-bibliotheque-migration.test.ts` vérifie que les
 * migrations commitées sont celles que ce script génère, et qu'une fois jouées dans
 * l'ordre elles laissent en base exactement les scripts de la source.
 */

import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import {
	LOT_1_CONSTRUCTIONS,
	type ClassicConstruction
} from '../../src/lib/constructions-library/classiques.ts';
import { LOT_2_CONSTRUCTIONS } from '../../src/lib/constructions-library/classiques-lot2.ts';
import { LOT_3_CONSTRUCTIONS } from '../../src/lib/constructions-library/classiques-lot3.ts';
import { LOT_4_CONSTRUCTIONS } from '../../src/lib/constructions-library/classiques-lot4.ts';

// ============================================================================
// TYPES
// ============================================================================

/** En-tête d'une migration d'arrivée : d'où vient le lot, de quel fichier, ce qu'il demande. */
export interface ArrivalContext {
	/** Lignes qui disent d'où vient le lot (chantier, journal), sans le « -- » de tête. */
	origin: readonly string[];
	/** Fichier source, sous src/lib/constructions-library/. */
	source: string;
	/** Avertissement de livraison (lignes sans « -- »), ou aucune ligne. */
	warning: readonly string[];
}

/** En-tête d'une migration de retouche : titre, d'où elle vient, ce qu'elle demande. */
export interface RetouchContext {
	/** Titre, sans le nombre de scripts qui le précède. */
	headline: string;
	/** Lignes qui disent d'où vient la retouche (chantier, journal, décision), sans « -- ». */
	origin: readonly string[];
	/** Fichier source, sous src/lib/constructions-library/. */
	source: string;
	/** Avertissement de livraison (lignes sans « -- »). */
	warning: readonly string[];
}

/** Un script en prod à remplacer : celui d'avant (garde) et celui d'après. */
export interface Retouch {
	id: string;
	title: string;
	before: string;
	after: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const DOLLAR_TAG = '$dsl$';

/** Suffixes des migrations de contenu de la bibliothèque. */
export const ARRIVAL_LOT_1_SUFFIX = '_constructions_bibliotheque_classiques.sql';
export const ARRIVAL_LOT_2_SUFFIX = '_constructions_bibliotheque_lot2.sql';
export const ARRIVAL_LOT_3_SUFFIX = '_constructions_bibliotheque_lot3.sql';
export const ARRIVAL_LOT_4_SUFFIX = '_constructions_bibliotheque_lot4.sql';
export const RETOUCH_SUFFIX = '_constructions_bibliotheque_retouches.sql';
export const RETOUCH_LOT_4_SUFFIX = '_constructions_bibliotheque_retouches_lot4.sql';

/** Rotation (lot 2) : rang 260 à son arrivée, 400 depuis la publication du lot 3. */
export const ROTATION_ID = '36652b8a-f24d-4fe0-bd90-445763bc4199';
export const ROTATION_ARRIVAL_RANK = 260;

export const LOT_2_CONTEXT: ArrivalContext = {
	origin: [
		'Chantier constructions-bibliotheque, PR C du lot 2 (journal',
		'docs/wip/constructions-bibliotheque-progress.md § 8 et § 11).'
	],
	source: 'classiques-lot2.ts',
	warning: [
		'⚠️ Les scripts utilisent les gestes G1 à G4 (#3832) : à jouer en prod seulement',
		'quand ce code y est (deploy:prod).'
	]
};

export const LOT_3_CONTEXT: ArrivalContext = {
	origin: [
		'Chantier constructions-bibliotheque, lot 3 : les constructions du programme de 6e',
		'à 3e (journal docs/wip/constructions-bibliotheque-progress.md § 12).'
	],
	source: 'classiques-lot3.ts',
	warning: [
		'Aucun geste neuf : les scripts n’utilisent que des chorégraphies déjà en prod',
		'(lots 1 et 2).'
	]
};

export const LOT_4_CONTEXT: ArrivalContext = {
	origin: [
		'Chantier constructions-bibliotheque, lot 4 : art, curiosités et constructions rares',
		'(journal docs/wip/constructions-bibliotheque-progress.md § 14).'
	],
	source: 'classiques-lot4.ts',
	warning: [
		'Aucun geste neuf : les scripts n’utilisent que des chorégraphies déjà en prod',
		'(lots 1 et 2). Niveau null = hors programme (« Pour aller plus loin »).'
	]
};

/** Retouche du lot 1 (PR C du lot 2) : le texte de la migration commitée `20261210054756`. */
export const RETOUCH_LOT_1_CONTEXT: RetouchContext = {
	headline: 'scripts du lot 1 refaits avec les gestes du lot 2',
	origin: [
		'Chantier constructions-bibliotheque, PR C du lot 2 (journal',
		'docs/wip/constructions-bibliotheque-progress.md § 8 et § 11) : décision de David',
		'(2026-12-10) de refaire le carré, le rectangle et les pages qui prenaient un',
		'écartement de compas par un « arc de 1° », avec la règle graduée (G1) et le report',
		'au compas (G3).'
	],
	source: 'classiques.ts',
	warning: [
		'⚠️ Ces constructions sont PUBLIÉES et les nouveaux scripts utilisent les gestes',
		'G1 à G4 (#3832) : à jouer en prod seulement quand ce code y est (deploy:prod).'
	]
};

/** Retouche du lot 4 : zones coloriées par `zone(…)` (outil n° 120, #3868). */
export const RETOUCH_LOT_4_CONTEXT: RetouchContext = {
	headline: 'scripts du lot 4 avec des zones coloriées',
	origin: [
		'Chantier constructions-lot4-couleurs (journal docs/wip/constructions-lot4-couleurs-progress.md) :',
		'décision de David de colorier, à la fin de la construction et dans la couleur par',
		'défaut, les pétales des rosaces et de l’entrelacs, les lobes du trilobe, le',
		'triangle de Reuleaux et l’ogive.'
	],
	source: 'classiques-lot4.ts',
	warning: [
		'⚠️ Ces constructions sont PUBLIÉES et les nouveaux scripts utilisent `zone(…)`',
		'(#3868) : à jouer en prod seulement quand ce code y est (deploy:prod).'
	]
};

/** Une ligne de `values` d'une migration d'arrivée : identifiant, puis script entre dollars. */
const ARRIVAL_ROW = /^\t\('([0-9a-f-]{36})',[\s\S]*?\$dsl\$([\s\S]*?)\$dsl\$/gm;

/** Un `update` de migration de retouche : script d'après, identifiant, script d'avant. */
const RETOUCH_UPDATE =
	/^update public\.constructions\nset dsl_script = \$dsl\$([\s\S]*?)\$dsl\$\nwhere id = '([0-9a-f-]{36})'\n\tand dsl_script = \$dsl\$([\s\S]*?)\$dsl\$;$/gm;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Littéral SQL entre apostrophes (les apostrophes sont doublées). */
function quote(value: string): string {
	return `'${value.replaceAll("'", "''")}'`;
}

/** Script entre dollars : aucun échappement, lisible tel quel dans la migration. */
function dollarQuote(value: string): string {
	if (value.includes(DOLLAR_TAG)) {
		throw new Error(`Un script contient ${DOLLAR_TAG} : changer de délimiteur.`);
	}
	return `${DOLLAR_TAG}${value}${DOLLAR_TAG}`;
}

function valuesRow(c: ClassicConstruction): string {
	return [
		`\t(${quote(c.id)}, ${quote(c.title)},`,
		`\t\t${quote(c.description)},`,
		`\t\t'dsl', ${dollarQuote(c.dsl)},`,
		`\t\t'{}'::jsonb, false, ${c.grade === null ? 'null' : quote(c.grade)}, ${c.group === null ? 'null' : quote(c.group)}, ${c.rank})`
	].join('\n');
}

/** Le lot 2 tel qu'il est arrivé en base : la Rotation au rang 260. */
export function lot2AsArrived(): ClassicConstruction[] {
	return LOT_2_CONSTRUCTIONS.map((c) =>
		c.id === ROTATION_ID ? { ...c, rank: ROTATION_ARRIVAL_RANK } : c
	);
}

/**
 * Le lot 4 tel qu'il est arrivé en base : les scripts de sa migration d'arrivée
 * (`arrivalSql`), le reste (titre, rang, niveau…) de la source.
 */
export function lot4AsArrived(arrivalSql: string): ClassicConstruction[] {
	const arrived = scriptsAfterMigrations([arrivalSql]);
	return LOT_4_CONSTRUCTIONS.map((c) => {
		const dsl = arrived.get(c.id);
		if (dsl === undefined) throw new Error(`Lot 4 : ${c.title} absente de son arrivée`);
		return { ...c, dsl };
	});
}

/** Le texte complet d'une migration d'arrivée (lot 2 par défaut). */
export function buildMigration(
	constructions: readonly ClassicConstruction[],
	context: ArrivalContext = LOT_2_CONTEXT
): string {
	const comment = (lines: readonly string[]) => lines.map((l) => `-- ${l}\n`).join('');
	const ids = constructions.map((c) => `--   ${quote(c.id)}`).join(',\n');
	const summary = constructions
		.map((c) => `--   ${String(c.rank).padStart(3)} ${(c.grade ?? '—').padEnd(3)} « ${c.title} »`)
		.join('\n');
	return `-- ============================================================================
-- Bibliothèque de constructions : ${constructions.length} constructions classiques, EN BROUILLON
-- ============================================================================
${comment(context.origin)}--
-- Fichier GÉNÉRÉ par scripts/constructions-bibliotheque/migration-contenu.ts depuis
-- src/lib/constructions-library/${context.source} — ne pas éditer à la main.
--
${comment(context.warning)}--
-- Rang, niveau, titre :
${summary}
--
-- ── ACCÈS ───────────────────────────────────────────────────────────────────
-- Aucune policy ne change. Les lignes sont des BROUILLONS (is_public = false) : lues
-- par le prof seul, comme tout brouillon ; personne ne gagne d'accès. Aucune donnée d'élève.
--
-- ── ADDITIVE ET REJOUABLE ───────────────────────────────────────────────────
-- Insertion seule. Identifiants fixes et « on conflict (id) do nothing » : rejouée,
-- elle n'ajoute rien et n'écrase jamais une construction que le prof a retouchée.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- ⚠️ Supprime ces constructions, même publiées ou retouchées depuis par le prof.
-- delete from public.constructions where id in (
${ids}
-- );
-- ============================================================================

insert into public.constructions
	(id, title, description, format, dsl_script, script, is_public, grade, group_label, rank)
values
${constructions.map(valuesRow).join(',\n')}
on conflict (id) do nothing;
`;
}

function retouchUpdate(r: Retouch): string {
	return [
		`-- « ${r.title} »`,
		'update public.constructions',
		`set dsl_script = ${dollarQuote(r.after)}`,
		`where id = ${quote(r.id)}`,
		`\tand dsl_script = ${dollarQuote(r.before)};`
	].join('\n');
}

/** Le texte complet d'une migration de retouche de scripts déjà en prod. */
export function buildRetouchMigration(
	retouches: readonly Retouch[],
	context: RetouchContext = RETOUCH_LOT_1_CONTEXT
): string {
	const comment = (lines: readonly string[]) => lines.map((l) => `-- ${l}\n`).join('');
	const summary = retouches.map((r) => `--   « ${r.title} »`).join('\n');
	return `-- ============================================================================
-- Bibliothèque de constructions : ${retouches.length} ${context.headline}
-- ============================================================================
${comment(context.origin)}--
-- Fichier GÉNÉRÉ par scripts/constructions-bibliotheque/migration-contenu.ts depuis
-- src/lib/constructions-library/${context.source} — ne pas éditer à la main.
--
${comment(context.warning)}--
-- Constructions retouchées :
${summary}
--
-- ── ACCÈS ───────────────────────────────────────────────────────────────────
-- Aucune policy ne change, aucune ligne ne change de visibilité : seul le script de
-- ces constructions change. Aucune donnée d'élève.
--
-- ── DONNÉES ─────────────────────────────────────────────────────────────────
-- Chaque update ne touche sa ligne que si elle porte encore le script d'avant : une
-- construction retouchée par le prof dans l'éditeur n'est pas écrasée ; rejouée, la
-- migration ne fait rien.
--
-- ── ROLLBACK ────────────────────────────────────────────────────────────────
-- Les mêmes updates, scripts d'avant et d'après échangés.
-- ============================================================================

${retouches.map(retouchUpdate).join('\n\n')}
`;
}

/**
 * Scripts en base après les migrations de contenu données, jouées dans l'ordre :
 * une arrivée insère les lignes absentes, une retouche remplace un script qui est
 * encore celui d'avant. C'est ce que la prod a, ou aura une fois ces migrations jouées.
 */
export function scriptsAfterMigrations(sqls: readonly string[]): Map<string, string> {
	const scripts = new Map<string, string>();
	for (const sql of sqls) {
		for (const [, id, dsl] of sql.matchAll(ARRIVAL_ROW)) {
			if (!scripts.has(id)) scripts.set(id, dsl);
		}
		for (const [, after, id, before] of sql.matchAll(RETOUCH_UPDATE)) {
			if (scripts.get(id) === before) scripts.set(id, after);
		}
	}
	return scripts;
}

/** Retouches à écrire : les constructions dont la source diffère de ce qui est en base. */
export function pendingRetouches(
	constructions: readonly ClassicConstruction[],
	inDatabase: ReadonlyMap<string, string>
): Retouch[] {
	return constructions.flatMap((c) => {
		const before = inDatabase.get(c.id);
		if (before === undefined || before === c.dsl) return [];
		return [{ id: c.id, title: c.title, before, after: c.dsl }];
	});
}

/** Contenu des migrations commitées qui finissent par l'un des suffixes, par horodatage. */
export function committedMigrations(dir: string, suffixes: readonly string[]): string[] {
	return readdirSync(dir)
		.filter((f) => suffixes.some((s) => f.endsWith(s)))
		.sort()
		.map((f) => readFileSync(join(dir, f), 'utf-8'));
}

// ============================================================================
// EXÉCUTION
// ============================================================================

if (import.meta.url === `file://${process.argv[1]}`) {
	const [kind, target] = process.argv.slice(2);
	let sql: string;
	if (kind === 'lot2') {
		sql = buildMigration(lot2AsArrived(), LOT_2_CONTEXT);
	} else if (kind === 'lot3') {
		sql = buildMigration(LOT_3_CONSTRUCTIONS, LOT_3_CONTEXT);
	} else if (kind === 'lot4') {
		// Scripts figés : ceux de l'arrivée commitée (retouchés depuis).
		const [arrival] = committedMigrations(join(process.cwd(), 'supabase/migrations'), [
			ARRIVAL_LOT_4_SUFFIX
		]);
		sql = buildMigration(lot4AsArrived(arrival), LOT_4_CONTEXT);
	} else if (kind === 'retouches') {
		// État de la base avant la retouche : arrivée du lot 1 seule.
		const before = scriptsAfterMigrations(
			committedMigrations(join(process.cwd(), 'supabase/migrations'), [ARRIVAL_LOT_1_SUFFIX])
		);
		sql = buildRetouchMigration(pendingRetouches(LOT_1_CONSTRUCTIONS, before));
	} else if (kind === 'retouches-lot4') {
		// État de la base avant cette retouche : arrivées et retouche du lot 1.
		const before = scriptsAfterMigrations(
			committedMigrations(join(process.cwd(), 'supabase/migrations'), [
				ARRIVAL_LOT_1_SUFFIX,
				ARRIVAL_LOT_2_SUFFIX,
				ARRIVAL_LOT_3_SUFFIX,
				ARRIVAL_LOT_4_SUFFIX,
				RETOUCH_SUFFIX
			])
		);
		sql = buildRetouchMigration(
			pendingRetouches(LOT_4_CONSTRUCTIONS, before),
			RETOUCH_LOT_4_CONTEXT
		);
	} else {
		console.error(
			'Usage : migration-contenu.ts lot2|lot3|lot4|retouches|retouches-lot4 [fichier.sql]'
		);
		process.exit(1);
	}
	if (target) {
		writeFileSync(target, sql);
		console.log(`✅ ${kind} écrit dans ${target}`);
	} else {
		process.stdout.write(sql);
	}
}
