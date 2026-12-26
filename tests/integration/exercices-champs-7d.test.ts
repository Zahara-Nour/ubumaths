/**
 * Champs des exercices existants complétés (annales-bac, lot 7d) — base locale requise
 * ============================================================================
 *
 * Pose des copies aux vrais `slug`, avec les champs relevés en prod le 2026-12-23 (fixture) et un énoncé
 * fictif, puis rejoue `supabase/migrations/20261223111003_exercices_champs_lot_7d.sql` dans une
 * transaction annulée. Les exercices eux-mêmes n'existent qu'en production.
 *
 * @vitest-environment node
 *
 * @migration-de-donnees : hors des PR, rejoué la nuit (scripts/ci-integration-exclusions.sh)
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach, afterEach } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';
import releve from './fixtures/exercices-champs-7d.json';

const MIGRATION = 'supabase/migrations/20261223111003_exercices_champs_lot_7d.sql';
const SLUGS = Object.keys(releve);
const A_CORRIGER = Object.entries(releve).filter(([, r]) => r.solution.length === 1);
const ENONCE = 'Énoncé fictif de $x$.';
const ENONCE_EN = 'Made-up statement about $x$.';

interface Etat {
	slug: string;
	title: string | null;
	title_en: string | null;
	category: string;
	format: string;
	python: boolean;
	enonce: string;
	enonce_en: string | null;
	solution: string;
	solution_en: string | null;
	variations: unknown;
}

describe('champs des exercices, lot 7d (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function lireEtat(): Promise<Record<string, Etat>> {
		const { rows } = await pg.query<Etat>(
			`select e.slug, e.title, e.translations #>> '{en,title}' as title_en, e.category, e.format,
				exists (select 1 from public.resource_tags r join public.tags t on t.id = r.tag_id
					where r.resource_kind = 'exercise' and r.resource_id = e.id and t.slug = 'python') as python,
				v.variations #>> '{0,statement_md}' as enonce,
				v.variations #>> '{0,translations,en,statement_md}' as enonce_en,
				v.variations #>> '{0,solution_md}' as solution,
				v.variations #>> '{0,translations,en,solution_md}' as solution_en, v.variations
			 from public.exercises e join public.exercise_versions v on v.exercise_id = e.id
			 where e.slug = any($1)`,
			[SLUGS]
		);
		return Object.fromEntries(rows.map((r) => [r.slug, r]));
	}

	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	beforeEach(async () => {
		await pg.query('begin');
		// Auteur fictif, sans compte de connexion : clés étrangères et triggers coupés le temps du décor.
		await pg.query(`set local session_replication_role = replica`);
		const authorId = crypto.randomUUID();
		await pg.query(`insert into public.profiles (id, email, role) values ($1, $2, 'teacher')`, [
			authorId,
			`${authorId}@example.test`
		]);
		await pg.query(
			`insert into public.tags (name, created_by) select 'python', $1
			 where not exists (select 1 from public.tags where slug = 'python')`,
			[authorId]
		);
		for (const table of ['exercise_versions', 'exercise_share_tokens']) {
			await pg.query(
				`delete from public.${table} where exercise_id in (select id from public.exercises where slug = any($1))`,
				[SLUGS]
			);
		}
		await pg.query(`delete from public.exercises where slug = any($1)`, [SLUGS]);
		for (const [slug, r] of Object.entries(releve)) {
			const variation = {
				label: 'guided',
				hints: [],
				statement_md: ENONCE,
				solution_md: r.solution,
				...(r.en ? { translations: { en: { statement_md: ENONCE_EN } } } : {})
			};
			await pg.query(
				`with e as (
					insert into public.exercises (slug, title, category, format, created_by)
					values ($1, $2, $3, $4, $5) returning id
				)
				insert into public.exercise_versions (exercise_id, number, variations, created_by)
				select id, 1, $6::jsonb, $5 from e`,
				[slug, r.title, r.category, r.format, authorId, JSON.stringify([variation])]
			);
		}
		await pg.query(`set local session_replication_role = origin`);
	});

	afterEach(async () => {
		await pg.query('rollback');
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
	});

	it('écrit 41 corrections, dont 32 en anglais, sans toucher aux énoncés', async () => {
		expect(A_CORRIGER).toHaveLength(41);
		await pg.query(sql);
		const etat = await lireEtat();
		for (const [slug, r] of A_CORRIGER) {
			expect(etat[slug].solution.length, slug).toBeGreaterThan(100);
			expect(etat[slug].solution_en !== null, slug).toBe(r.en);
		}
		expect(Object.values(etat).filter((e) => e.solution_en)).toHaveLength(32);
		for (const slug of SLUGS) {
			expect(etat[slug].enonce).toBe(ENONCE);
			expect(etat[slug].enonce_en).toBe(releve[slug as keyof typeof releve].en ? ENONCE_EN : null);
		}
		expect(etat['algebre-krppjatv'].solution).toContain(String.raw`$S=\left[-1~;~1\right]$`);
		expect(etat['calcul-qc4uxbng'].solution_en).toContain(
			'Write each number as a product of primes'
		);
	});

	it('laisse les autres corrections intactes', async () => {
		await pg.query(sql);
		const etat = await lireEtat();
		const autres = SLUGS.filter((s) => !A_CORRIGER.some(([slug]) => slug === s));
		for (const slug of autres) expect(etat[slug].solution).toBe('Correction de test');
	});

	it('pose 26 titres dans les deux langues et corrige 4 fautes', async () => {
		await pg.query(sql);
		const etat = await lireEtat();
		expect(Object.values(etat).filter((e) => e.title === null)).toEqual([]);
		expect(Object.values(etat).filter((e) => e.title_en !== null)).toHaveLength(26);
		expect(etat['algebre-munwbz9t']).toMatchObject({
			title: 'Triangles rectangles presque isocèles',
			title_en: 'Almost isosceles right-angled triangles'
		});
		expect(etat['calcul-f4hwecak'].title).toBe('Équations');
		expect(etat['fonctions-6r4ujp37'].title).toBe("Aire d'une figure");
	});

	it('change 29 catégories, un format et 10 tags', async () => {
		const avant = await lireEtat();
		await pg.query(sql);
		const etat = await lireEtat();
		expect(SLUGS.filter((s) => etat[s].category !== avant[s].category)).toHaveLength(29);
		expect(SLUGS.filter((s) => etat[s].format !== avant[s].format)).toEqual(['calcul-usmurgdr']);
		expect(etat['calcul-usmurgdr'].format).toBe('mcq');
		expect(SLUGS.filter((s) => etat[s].python)).toHaveLength(10);
		expect(etat['equations-2ebx2uxp'].category).toBe('technique');
		expect(etat['bac-sgwsgy5r'].category).toBe('synthese');
		expect(etat['suites-7ugxq7vu'].category).toBe('recherche');
	});

	it('le rollback écrit dans la migration rend l’état d’avant', async () => {
		const avant = await lireEtat();
		await pg.query(sql);
		expect(await lireEtat()).not.toEqual(avant);
		await pg.query(extractRollback(MIGRATION));
		expect(await lireEtat()).toEqual(avant);
	});

	it.each([
		[
			'correction',
			`update public.exercise_versions v set variations = jsonb_set(variations, '{0,solution_md}', '"Écrite à la main"') from public.exercises e where e.id = v.exercise_id and e.slug = 'algebre-krppjatv'`,
			/corrections changees/
		],
		[
			'titre',
			`update public.exercises set title = 'Autre' where slug = 'algebre-krppjatv'`,
			/titres changes/
		],
		[
			'catégorie',
			`update public.exercises set category = 'synthese' where slug = 'suites-7ugxq7vu'`,
			/categories changees/
		],
		[
			'format',
			`update public.exercises set format = 'mcq' where slug = 'calcul-usmurgdr'`,
			/format change/
		]
	])('refuse une valeur changée depuis le relevé : %s', async (_champ, retouche, erreur) => {
		await pg.query(retouche);
		await expect(pg.query(sql)).rejects.toThrow(erreur);
	});

	it('ignore un exercice absent', async () => {
		await pg.query(`delete from public.exercises where slug = 'algebre-krppjatv'`);
		await pg.query(sql);
		expect(Object.keys(await lireEtat())).toHaveLength(SLUGS.length - 1);
	});
});
