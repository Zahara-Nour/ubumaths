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
import {
	ARRIVAL_LOT_1_SUFFIX,
	ARRIVAL_LOT_2_SUFFIX,
	RETOUCH_SUFFIX,
	buildMigration,
	buildRetouchMigration,
	committedMigrations,
	pendingRetouches,
	scriptsAfterMigrations
} from '../constructions-bibliotheque/migration-contenu';

// Constantes

const MIGRATIONS = join(process.cwd(), 'supabase/migrations');
const ALL_SUFFIXES = [ARRIVAL_LOT_1_SUFFIX, ARRIVAL_LOT_2_SUFFIX, RETOUCH_SUFFIX];

/** Les 5 constructions du lot 1 refaites avec les gestes du lot 2 (journal § 11). */
const RETOUCHED_IDS = [
	'6d4d2b3d-22d1-4940-a05c-290a87d7825f', // Cercle de centre O passant par A
	'6d07626f-67fa-4618-b8a2-f589a2084efd', // Carré de côté donné
	'256db0d4-7c34-4c69-99f7-2c2956ac8a21', // Rectangle de dimensions données
	'260f44db-fc9f-4450-9d2b-ed6a8c0fc45f', // Symétrique d’un point au compas
	'604633bf-8a22-4d1e-a03b-145e7018c6a4' // Symétrique d’un point par rapport à un point
];
const SQUARE_ID = RETOUCHED_IDS[1];

// Functions

function file(suffix: string): string {
	const files = readdirSync(MIGRATIONS).filter((f) => f.endsWith(suffix));
	expect(files, suffix).toHaveLength(1);
	return readFileSync(join(MIGRATIONS, files[0]), 'utf-8');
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

	it('l’arrivée du lot 2 est celle que génère le script', () => {
		expect(file(ARRIVAL_LOT_2_SUFFIX)).toBe(buildMigration(LOT_2_CONSTRUCTIONS));
	});

	it('la retouche est celle que génère le script, et touche les 5 pages refaites', () => {
		const lot1 = scriptsAfterMigrations([file(ARRIVAL_LOT_1_SUFFIX)]);
		const retouches = pendingRetouches(LOT_1_CONSTRUCTIONS, lot1);
		expect(retouches.map((r) => r.id).sort()).toEqual([...RETOUCHED_IDS].sort());
		expect(file(RETOUCH_SUFFIX)).toBe(buildRetouchMigration(retouches));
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
		const sql = buildMigration(LOT_2_CONSTRUCTIONS);
		expect(sql).toContain('on conflict (id) do nothing;');
		expect(sql).not.toMatch(/'\{\}'::jsonb, true,/);
		// Le rollback (en commentaire) supprime ; le SQL joué, jamais.
		expect(executed(sql)).not.toMatch(/\b(update|delete|drop|truncate)\b/i);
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
