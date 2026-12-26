/**
 * Migrations des constructions classiques : les migrations commitées sont celles que
 * génère `scripts/constructions-bibliotheque/migration-contenu.ts`, et jouées dans
 * l'ordre elles laissent en base exactement les scripts de la source (un script corrigé
 * sans nouvelle migration partirait en prod dans son ancienne forme).
 */

import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import {
	CLASSIC_CONSTRUCTIONS,
	LOT_1_CONSTRUCTIONS
} from '#lib/constructions-library/classiques.ts';
import { LOT_2_CONSTRUCTIONS } from '#lib/constructions-library/classiques-lot2.ts';
import { LOT_3_CONSTRUCTIONS } from '#lib/constructions-library/classiques-lot3.ts';
import { LOT_4_CONSTRUCTIONS } from '#lib/constructions-library/classiques-lot4.ts';
import {
	ARRIVAL_LOT_1_SUFFIX,
	ARRIVAL_LOT_2_SUFFIX,
	ARRIVAL_LOT_3_SUFFIX,
	ARRIVAL_LOT_4_SUFFIX,
	LOT_2_CONTEXT,
	LOT_3_CONTEXT,
	LOT_4_CONTEXT,
	RETOUCH_LOT_4_CONTEXT,
	RETOUCH_LOT_4_SUFFIX,
	RETOUCH_SUFFIX,
	ROTATION_ARRIVAL_RANK,
	ROTATION_ID,
	buildMigration,
	buildRetouchMigration,
	committedMigrations,
	lot2AsArrived,
	lot4AsArrived,
	pendingRetouches,
	scriptsAfterMigrations
} from '../constructions-bibliotheque/migration-contenu';

// Constantes

const MIGRATIONS = join(process.cwd(), 'supabase/migrations');
const ALL_SUFFIXES = [
	ARRIVAL_LOT_1_SUFFIX,
	ARRIVAL_LOT_2_SUFFIX,
	ARRIVAL_LOT_3_SUFFIX,
	ARRIVAL_LOT_4_SUFFIX,
	RETOUCH_SUFFIX,
	RETOUCH_LOT_4_SUFFIX
];
const PUBLICATION_LOT_3_SUFFIX = '_constructions_bibliotheque_publication_lot3.sql';
const PUBLICATION_LOT_4_SUFFIX = '_constructions_bibliotheque_publication_lot4.sql';

/** Les 3 anciennes constructions converties que le lot 3 remplace (journal § 12). */
const RETIRED_BY_LOT_3 = [
	'7687e832-0069-4299-b05e-c9eabff60bf0', // Axes de symétrie et construction d'un carré
	'2a865958-dfa9-49aa-8157-9605df6efc2a', // Construction d'un parallélogramme
	'aa5b18b9-64dd-4681-9152-39ddd04c3277' // Partage d'un segment en trois parts égales
];

/** Les 5 constructions du lot 1 refaites avec les gestes du lot 2 (journal § 11). */
const RETOUCHED_IDS = [
	'6d4d2b3d-22d1-4940-a05c-290a87d7825f', // Cercle de centre O passant par A
	'6d07626f-67fa-4618-b8a2-f589a2084efd', // Carré de côté donné
	'256db0d4-7c34-4c69-99f7-2c2956ac8a21', // Rectangle de dimensions données
	'260f44db-fc9f-4450-9d2b-ed6a8c0fc45f', // Symétrique d’un point au compas
	'604633bf-8a22-4d1e-a03b-145e7018c6a4' // Symétrique d’un point par rapport à un point
];
const SQUARE_ID = RETOUCHED_IDS[1];

/** Les 5 pages du lot 4 coloriées par `zone(…)` (journal constructions-lot4-couleurs). */
const RETOUCHED_LOT_4_IDS = [
	'aa8b0631-44d4-48f7-930e-fb70e2ef0cd9', // Rosace à six pétales
	'5ef5f17e-afa3-4f7c-bf33-c7a158f66b51', // Ogive (arc brisé équilatéral)
	'faa9449e-b5e8-48bb-8ef0-217e3d62d723', // Rosace trilobée
	'e6cb88ce-ed68-4737-bc5c-35954de0059f', // Triangle de Reuleaux
	'd160231d-45d9-4791-a80c-43d567326482' // Entrelacs de rosaces hexagonales
];

// Functions

function file(suffix: string): string {
	const files = readdirSync(MIGRATIONS).filter((f) => f.endsWith(suffix));
	expect(files, suffix).toHaveLength(1);
	return readFileSync(join(MIGRATIONS, files[0]), 'utf-8');
}

/** Rang qu'une migration d'arrivée donne à une construction, ou undefined. */
function arrivalRank(sql: string, id: string): number | undefined {
	const row = new RegExp(
		`^\\t\\('${id}',[\\s\\S]*?\\$dsl\\$[\\s\\S]*?\\$dsl\\$,\\n\\t\\t'\\{\\}'::jsonb, false, (?:null|'[^']*'), (?:null|'(?:[^']|'')*'), (\\d+)\\)`,
		'm'
	).exec(sql);
	return row ? Number(row[1]) : undefined;
}

/** Identifiants d'un `update … where id in (…)` de la migration de publication, par valeur posée. */
function idsSetTo(sql: string, value: 'true' | 'false'): string[] {
	const block = new RegExp(`set is_public = ${value}\\nwhere id in \\(([^;]*)\\);`).exec(sql);
	return block ? [...block[1].matchAll(/'([0-9a-f-]{36})'/g)].map((m) => m[1]) : [];
}

/** Le SQL joué : sans commentaires ni scripts entre dollars. */
function executed(sql: string): string {
	return sql
		.split('\n')
		.filter((l) => !l.startsWith('--'))
		.join('\n')
		.replace(/\$dsl\$[\s\S]*?\$dsl\$/g, '');
}

// Tests

describe('migrations des constructions classiques', () => {
	it('jouées dans l’ordre, elles laissent en base les scripts de la source', () => {
		const inDatabase = scriptsAfterMigrations(committedMigrations(MIGRATIONS, ALL_SUFFIXES));
		expect([...inDatabase.keys()].sort()).toEqual(CLASSIC_CONSTRUCTIONS.map((c) => c.id).sort());
		for (const c of CLASSIC_CONSTRUCTIONS) expect(inDatabase.get(c.id), c.title).toBe(c.dsl);
	});

	it('l’arrivée du lot 2 est celle que génère le script (Rotation à son rang d’arrivée)', () => {
		expect(file(ARRIVAL_LOT_2_SUFFIX)).toBe(buildMigration(lot2AsArrived(), LOT_2_CONTEXT));
		// Seule la Rotation a changé de rang depuis : le reste du lot 2 est la source.
		const arrived = lot2AsArrived();
		const changed = LOT_2_CONSTRUCTIONS.filter((c, i) => c.rank !== arrived[i].rank);
		expect(changed.map((c) => c.id)).toEqual([ROTATION_ID]);
	});

	it('l’arrivée du lot 3 est celle que génère le script', () => {
		expect(file(ARRIVAL_LOT_3_SUFFIX)).toBe(buildMigration(LOT_3_CONSTRUCTIONS, LOT_3_CONTEXT));
	});

	it('l’arrivée du lot 4 est celle que génère le script, hors programme sans niveau', () => {
		const sql = file(ARRIVAL_LOT_4_SUFFIX);
		// Scripts figés à l'arrivée (retouchés depuis) ; le reste vient de la source.
		expect(sql).toBe(buildMigration(lot4AsArrived(sql), LOT_4_CONTEXT));
		const withoutGrade = LOT_4_CONSTRUCTIONS.filter((c) => c.grade === null);
		expect(withoutGrade.length).toBeGreaterThan(0);
		for (const c of withoutGrade) {
			expect(sql, c.title).toMatch(
				new RegExp(`^\\t\\('${c.id}',[\\s\\S]*?'\\{\\}'::jsonb, false, null, `, 'm')
			);
		}
	});

	it('jouées dans l’ordre, les migrations laissent chaque construction à son rang de la source', () => {
		const arrivals = [
			ARRIVAL_LOT_1_SUFFIX,
			ARRIVAL_LOT_2_SUFFIX,
			ARRIVAL_LOT_3_SUFFIX,
			ARRIVAL_LOT_4_SUFFIX
		].map(file);
		const publication = file(PUBLICATION_LOT_3_SUFFIX);
		for (const c of CLASSIC_CONSTRUCTIONS) {
			const ranks = arrivals.map((sql) => arrivalRank(sql, c.id)).filter((r) => r !== undefined);
			expect(ranks, c.title).toHaveLength(1);
			if (c.id === ROTATION_ID) {
				expect(ranks[0]).toBe(ROTATION_ARRIVAL_RANK);
				expect(executed(publication)).toContain(
					`set rank = ${c.rank}\nwhere id = '${ROTATION_ID}'\n\tand rank = ${ROTATION_ARRIVAL_RANK};`
				);
			} else {
				expect(ranks[0], c.title).toBe(c.rank);
			}
		}
	});

	it('la publication du lot 3 publie ses 27 brouillons, dépublie les 3 anciennes, et rien d’autre', () => {
		const sql = executed(file(PUBLICATION_LOT_3_SUFFIX));
		expect(idsSetTo(sql, 'true').sort()).toEqual(LOT_3_CONSTRUCTIONS.map((c) => c.id).sort());
		expect(idsSetTo(sql, 'false').sort()).toEqual([...RETIRED_BY_LOT_3].sort());
		expect(sql.match(/^update public\.constructions$/gm)).toHaveLength(3);
		expect(sql).not.toMatch(/\b(insert|delete|drop|truncate|dsl_script|title)\b/i);
	});

	it('la publication du lot 4 publie ses 21 brouillons, et rien d’autre', () => {
		const sql = executed(file(PUBLICATION_LOT_4_SUFFIX));
		expect(idsSetTo(sql, 'true').sort()).toEqual(LOT_4_CONSTRUCTIONS.map((c) => c.id).sort());
		expect(sql.match(/^update public\.constructions$/gm)).toHaveLength(1);
		expect(sql).not.toMatch(/\b(insert|delete|drop|truncate|dsl_script|title|rank)\b/i);
	});

	it('la retouche est celle que génère le script, et touche les 5 pages refaites', () => {
		const lot1 = scriptsAfterMigrations([file(ARRIVAL_LOT_1_SUFFIX)]);
		const retouches = pendingRetouches(LOT_1_CONSTRUCTIONS, lot1);
		expect(retouches.map((r) => r.id).sort()).toEqual([...RETOUCHED_IDS].sort());
		expect(file(RETOUCH_SUFFIX)).toBe(buildRetouchMigration(retouches));
	});

	it('la retouche du lot 4 est celle que génère le script, et touche les 5 pages coloriées', () => {
		const before = scriptsAfterMigrations(
			committedMigrations(MIGRATIONS, [
				ARRIVAL_LOT_1_SUFFIX,
				ARRIVAL_LOT_2_SUFFIX,
				ARRIVAL_LOT_3_SUFFIX,
				ARRIVAL_LOT_4_SUFFIX,
				RETOUCH_SUFFIX
			])
		);
		const retouches = pendingRetouches(LOT_4_CONSTRUCTIONS, before);
		expect(retouches.map((r) => r.id).sort()).toEqual([...RETOUCHED_LOT_4_IDS].sort());
		const sql = file(RETOUCH_LOT_4_SUFFIX);
		expect(sql).toBe(buildRetouchMigration(retouches, RETOUCH_LOT_4_CONTEXT));
		const run = executed(sql);
		expect(run).not.toMatch(/\b(insert|delete|drop|truncate|is_public|title)\b/i);
		expect(run.match(/^update public\.constructions$/gm)).toHaveLength(5);
		expect(run.match(/^\tand dsl_script = ;$/gm)).toHaveLength(5);
	});

	it('plus aucun script ne prend un écartement par un arc de 1°', () => {
		const hardArc = /arc\(\w+, rayon=[\d.]+, debut=(-?[\d.]+), fin=(-?[\d.]+)\)/g;
		for (const c of CLASSIC_CONSTRUCTIONS) {
			for (const [text, start, end] of c.dsl.matchAll(hardArc)) {
				expect(Number(end) - Number(start), `${c.title} : ${text}`).toBeGreaterThan(5);
			}
		}
	});

	it('l’arrivée insère en brouillon, sans jamais écraser', () => {
		for (const sql of [ARRIVAL_LOT_2_SUFFIX, ARRIVAL_LOT_3_SUFFIX, ARRIVAL_LOT_4_SUFFIX].map(
			file
		)) {
			expect(sql).toContain('on conflict (id) do nothing;');
			expect(sql).not.toMatch(/'\{\}'::jsonb, true,/);
			// Le rollback (en commentaire) supprime ; le SQL joué, jamais.
			expect(executed(sql)).not.toMatch(/\b(update|delete|drop|truncate)\b/i);
		}
	});

	it('la retouche ne change que le script, et seulement s’il est encore celui d’avant', () => {
		const sql = executed(file(RETOUCH_SUFFIX));
		expect(sql).not.toMatch(/\b(insert|delete|drop|truncate|is_public|title)\b/i);
		expect(sql.match(/^update public\.constructions$/gm)).toHaveLength(RETOUCHED_IDS.length);
		expect(sql.match(/^set dsl_script = $/gm)).toHaveLength(RETOUCHED_IDS.length);
		expect(sql.match(/^\tand dsl_script = ;$/gm)).toHaveLength(RETOUCHED_IDS.length);
	});

	it('simulation : un script retouché par le prof n’est pas écrasé', () => {
		// Le prof a changé le carré avant la retouche : une arrivée fictive le pose en premier.
		const byTeacher = `\t('${SQUARE_ID}', 'x',\n\t\t'dsl', $dsl$script du prof$dsl$,`;
		const after = scriptsAfterMigrations([
			byTeacher,
			file(ARRIVAL_LOT_1_SUFFIX),
			file(RETOUCH_SUFFIX)
		]);
		expect(after.get(SQUARE_ID)).toBe('script du prof');
	});
});
