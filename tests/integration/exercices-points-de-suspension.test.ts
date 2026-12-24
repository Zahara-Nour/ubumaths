/**
 * \dots → \cdots dans quatre exercices (écart V363) — base locale requise
 * =======================================================================
 *
 * Pose des copies aux vrais `slug`, au texte fictif portant le nombre de « +\dots+ » relevé en
 * production, puis rejoue la migration dans une transaction annulée. Les exercices eux-mêmes
 * n'existent qu'en production.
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

const MIGRATION = 'supabase/migrations/20261224003924_exercices_points_de_suspension.sql';
/** Nombre de « +\dots+ » par texte, relevé en production le 2026-12-24 */
const passages = [
	{ slug: 'automatismes-6zgdcjw7', champ: '{0,solution_md}', fois: 1 },
	{ slug: 'loi-geometrique-vj23a5cr', champ: '{0,statement_md}', fois: 2 },
	{ slug: 'loi-geometrique-vj23a5cr', champ: '{0,solution_md}', fois: 2 },
	{ slug: 'loi-geometrique-vj23a5cr', champ: '{0,translations,en,statement_md}', fois: 2 },
	{ slug: 'loi-geometrique-vj23a5cr', champ: '{0,translations,en,solution_md}', fois: 2 },
	{ slug: 'variables-aleatoires-85peyr4q', champ: '{0,solution_md}', fois: 1 },
	{ slug: 'variables-aleatoires-85peyr4q', champ: '{0,translations,en,solution_md}', fois: 1 },
	{ slug: 'variables-aleatoires-wbxd6cp3', champ: '{0,solution_md}', fois: 2 },
	{ slug: 'variables-aleatoires-wbxd6cp3', champ: '{0,translations,en,solution_md}', fois: 2 }
];
const SLUGS = [...new Set(passages.map((p) => p.slug))];
const CHAMPS = {
	statement_md: '{0,statement_md}',
	solution_md: '{0,solution_md}',
	en_statement_md: '{0,translations,en,statement_md}',
	en_solution_md: '{0,translations,en,solution_md}'
};
const POINTS = { avant: '\\dots', apres: '\\cdots' };
const somme = (points: string) => `Somme fictive $a_1+${points}+a_n$. `;

describe('points de suspension des exercices (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	/** Texte d'un champ : ses sommes avant ou après, ou un texte fictif s'il n'est pas visé. */
	function texte(slug: string, champ: string, version: 'avant' | 'apres'): string {
		const passage = passages.find((p) => p.slug === slug && p.champ === champ);
		return passage ? somme(POINTS[version]).repeat(passage.fois) : 'Texte fictif.';
	}

	function variations(slug: string, version: 'avant' | 'apres') {
		return [
			{
				label: 'guided',
				hints: [],
				statement_md: texte(slug, CHAMPS.statement_md, version),
				solution_md: texte(slug, CHAMPS.solution_md, version),
				translations: {
					en: {
						statement_md: texte(slug, CHAMPS.en_statement_md, version),
						solution_md: texte(slug, CHAMPS.en_solution_md, version)
					}
				}
			}
		];
	}

	async function lireEtat(): Promise<Record<string, unknown>> {
		const { rows } = await pg.query<{ slug: string; variations: unknown }>(
			`select e.slug, v.variations from public.exercises e
			 join public.exercise_versions v on v.exercise_id = e.id where e.slug = any($1)`,
			[SLUGS]
		);
		return Object.fromEntries(rows.map((r) => [r.slug, r.variations]));
	}

	const attendu = (version: 'avant' | 'apres') =>
		Object.fromEntries(SLUGS.map((slug) => [slug, variations(slug, version)]));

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
			`delete from public.exercise_versions where exercise_id in (select id from public.exercises where slug = any($1))`,
			[SLUGS]
		);
		await pg.query(`delete from public.exercises where slug = any($1)`, [SLUGS]);
		for (const slug of SLUGS) {
			await pg.query(
				`with e as (
					insert into public.exercises (slug, title, category, format, created_by)
					values ($1, 'Titre fictif', 'technique', 'classic', $2) returning id
				)
				insert into public.exercise_versions (exercise_id, number, variations, created_by)
				select id, 1, $3::jsonb, $2 from e`,
				[slug, authorId, JSON.stringify(variations(slug, 'avant'))]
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

	it('corrige les 15 sommes des 4 exercices, et rien d’autre', async () => {
		expect(SLUGS).toHaveLength(4);
		expect(passages.reduce((n, p) => n + p.fois, 0)).toBe(15);
		expect(await lireEtat()).toEqual(attendu('avant'));
		await pg.query(sql);
		expect(await lireEtat()).toEqual(attendu('apres'));
	});

	it('le rollback écrit dans la migration rend l’état d’avant', async () => {
		await pg.query(sql);
		await pg.query(extractRollback(MIGRATION));
		expect(await lireEtat()).toEqual(attendu('avant'));
	});

	it.each([
		['retouché', `'"Énoncé réécrit"'::jsonb`],
		['en double', `to_jsonb(repeat(variations #>> '{0,solution_md}', 2))`]
	])('refuse un texte %s depuis le relevé', async (_cas, valeur) => {
		await pg.query(
			`update public.exercise_versions v set variations = jsonb_set(variations, '{0,solution_md}', ${valeur})
			 from public.exercises e where e.id = v.exercise_id and e.slug = 'automatismes-6zgdcjw7'`
		);
		await expect(pg.query(sql)).rejects.toThrow(/textes changes/);
	});

	it('ignore un exercice absent', async () => {
		await pg.query(`delete from public.exercises where slug = 'automatismes-6zgdcjw7'`);
		await pg.query(sql);
		const { 'automatismes-6zgdcjw7': _absent, ...autres } = attendu('apres');
		expect(await lireEtat()).toEqual(autres);
	});
});
