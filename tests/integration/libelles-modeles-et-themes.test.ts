/**
 * Libellés en base : modèles système du tableau blanc et thèmes du dictionnaire (Supabase local requis)
 * ====================================================================================================
 *
 * Migration 20261219202810 (V302, V314), validée par David le 2026-12-19 : migration de données,
 * aucun accès ne change.
 *
 * Les modèles système ne sont pas semés en local (semés en prod avant la base de référence) :
 * le test pose l'état de la prod dans une transaction, rejoue la migration puis son rollback
 * documenté, et annule tout à la fin.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// TYPES
// ============================================================================

interface Etat {
	systeme: string[];
	prof: string[];
	themes: string[];
	/** Les thèmes de l'entrée qui portait déjà les deux écritures. */
	doublon: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION =
	'supabase/migrations/20261219202810_libelles_modeles_tableau_blanc_et_themes_dictionnaire.sql';
const ANCIENS_NOMS = [
	'Papier pointe',
	'Papier ligne',
	'Repere orthonorme',
	'Papier isometrique',
	'Fond creme'
];
const NOUVEAUX_NOMS = [
	'Papier pointé',
	'Papier ligné',
	'Repère orthonormé',
	'Papier isométrique',
	'Fond crème'
];
const ANCIENS_THEMES = ['operations', 'calcul-littéral', 'racines-carrees'];
const NOUVEAUX_THEMES = ['opérations', 'calcul littéral', 'racines carrées'];
const PAGE = JSON.stringify({ elements: [] });
const DOUBLON = `itest-libelles-doublon-${Date.now().toString(36)}`;

// ============================================================================
// FUNCTIONS
// ============================================================================

async function lireEtat(pg: Client): Promise<Etat> {
	const modeles = await pg.query<{ name: string; is_system: boolean }>(
		`select name, is_system from public.whiteboard_templates
		 where name = any($1) order by name`,
		[[...ANCIENS_NOMS, ...NOUVEAUX_NOMS]]
	);
	const themes = await pg.query<{ tag: string }>(
		`select distinct unnest(tags) as tag from public.dictionary_entries order by tag`
	);
	const doublon = await pg.query<{ tags: string[] }>(
		`select tags from public.dictionary_entries where term = $1`,
		[DOUBLON]
	);
	return {
		doublon: doublon.rows[0]?.tags ?? [],
		systeme: modeles.rows.filter((r) => r.is_system).map((r) => r.name),
		prof: modeles.rows.filter((r) => !r.is_system).map((r) => r.name),
		themes: themes.rows.map((r) => r.tag)
	};
}

// ============================================================================
// SUITE
// ============================================================================

describe('Libellés en base (migration 20261219202810)', () => {
	let pg: Client;
	let base: Etat;
	let apres: Etat;
	let annule: Etat;

	beforeAll(async () => {
		pg = await getPostgresClient();
		// La base de test, migration comprise
		base = await lireEtat(pg);

		await pg.query('begin');
		// L'état de la prod avant la migration : thèmes d'origine, modèles système sans accents,
		// et un modèle de prof qui porte un ancien nom (il ne doit pas bouger)
		await pg.query(extractRollback(MIGRATION));
		for (const name of ANCIENS_NOMS) {
			await pg.query(
				`insert into public.whiteboard_templates (name, category, page_data, is_system)
				 values ($1, 'grids', $2::jsonb, true)`,
				[name, PAGE]
			);
		}
		await pg.query(
			`insert into public.whiteboard_templates (name, category, page_data, is_system)
			 values ('Papier pointe', 'grids', $1::jsonb, false)`,
			[PAGE]
		);
		// Une entrée à laquelle le prof aurait déjà ajouté la forme accentuée
		await pg.query(
			`insert into public.dictionary_entries (position, term, grade, tags)
			 values (100500, $1, '6', array['operations', 'géométrie', 'opérations'])`,
			[DOUBLON]
		);
		await pg.query(readFileSync(MIGRATION, 'utf-8'));
		apres = await lireEtat(pg);
		await pg.query(extractRollback(MIGRATION));
		annule = await lireEtat(pg);
	}, 60_000);

	afterAll(async () => {
		await pg.query('rollback');
	});

	it('la base migrée n’a plus de thème écrit sous son nom technique', () => {
		for (const theme of ANCIENS_THEMES) expect(base.themes).not.toContain(theme);
		for (const theme of NOUVEAUX_THEMES) expect(base.themes).toContain(theme);
	});

	it('les modèles système prennent leurs accents', () => {
		expect(apres.systeme.sort()).toEqual([...NOUVEAUX_NOMS].sort());
	});

	it('un modèle de prof n’est jamais renommé', () => {
		expect(apres.prof).toEqual(['Papier pointe']);
	});

	it('les thèmes deviennent lisibles', () => {
		for (const theme of ANCIENS_THEMES) expect(apres.themes).not.toContain(theme);
		for (const theme of NOUVEAUX_THEMES) expect(apres.themes).toContain(theme);
	});

	it('un thème déjà présent sous ses deux écritures n’est pas doublé', () => {
		expect(apres.doublon).toEqual(['opérations', 'géométrie']);
	});

	it('le rollback documenté remet les anciens noms', () => {
		expect(annule.systeme.sort()).toEqual([...ANCIENS_NOMS].sort());
		expect(annule.prof).toEqual(['Papier pointe']);
		for (const theme of ANCIENS_THEMES) expect(annule.themes).toContain(theme);
		for (const theme of NOUVEAUX_THEMES) expect(annule.themes).not.toContain(theme);
	});
});
