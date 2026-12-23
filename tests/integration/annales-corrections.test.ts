/**
 * Trois annales du bac corrigées (annales-bac) — base locale requise
 * ============================================================================
 *
 * Rejoue `supabase/migrations/20261223070807_annales_corrections_contenu.sql` sur des copies qui
 * portent les vrais `slug` et le vrai texte relevé en prod le 2026-12-23 (fixture), dans une
 * transaction annulée à la fin. Les exercices eux-mêmes n'existent qu'en production.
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
import releve from './fixtures/annales-corrections.json';

const MIGRATION = 'supabase/migrations/20261223070807_annales_corrections_contenu.sql';
const SLUGS = Object.keys(releve);

interface Etat {
	slug: string;
	md5: string;
	statement: string;
	solution: string;
}

describe('corrections de trois annales (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function lireEtat(): Promise<Record<string, Etat>> {
		const { rows } = await pg.query<Etat>(
			`select e.slug, md5(v.variations::text) as md5, v.variations -> 0 ->> 'statement_md' as statement,
				v.variations -> 0 ->> 'solution_md' as solution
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
			`delete from public.exercise_versions where exercise_id in (select id from public.exercises where slug = any($1))`,
			[SLUGS]
		);
		await pg.query(`delete from public.exercises where slug = any($1)`, [SLUGS]);
		for (const [slug, copie] of Object.entries(releve)) {
			await pg.query(
				`with e as (
					insert into public.exercises (slug, title, category, created_by)
					values ($1, 'Copie de test', 'application', $2) returning id
				)
				insert into public.exercise_versions (exercise_id, number, variations, created_by)
				select id, 1, $3::jsonb, $2 from e`,
				[slug, authorId, JSON.stringify(copie.variations)]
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

	// Empreintes égales à la prod le 2026-12-23, sauf bac-bqsrzwav : dossier de l'image rendu fictif
	it('part du texte relevé en prod (empreintes)', async () => {
		const etat = await lireEtat();
		for (const [slug, copie] of Object.entries(releve)) expect(etat[slug].md5).toBe(copie.md5);
	});

	it('Asie 2025 : programme du sujet, hérédité, S₂ et S₃₉', async () => {
		await pg.query(sql);
		const e = (await lireEtat())['bac-4brapqpg'];
		expect(e.statement).toContain('s = 10 - 40/n + (40*0.8**n)/n\n');
		expect(e.solution).toContain(
			String.raw`& =10-8\times0.8^{n}\quad\text{c'est l'égalité }P_{n+1}`
		);
		expect(e.solution).toContain(String.raw`\dfrac{2+3.6}{2}=2.8$`);
		expect(e.solution).toContain(String.raw`$S_{39} \approx 8,97$`);
	});

	it('Amérique du Nord 2021 : « Un biologiste », u₁₁ et tableau de variations', async () => {
		await pg.query(sql);
		const e = (await lireEtat())['bac-kjd4ypz6'];
		expect(e.statement).toMatch(/^Un biologiste s'intéresse/);
		expect(e.solution).toContain(String.raw`$u_{11}\approx0.019$`);
		expect(e.solution).toContain('variation: f(x)\n     0: 0, bottom\n     1: 0.6375, top');
	});

	it('Métropole 2025 : question B.3 en a, b, c, avec la tangente', async () => {
		await pg.query(sql);
		const e = (await lireEtat())['bac-bqsrzwav'];
		const partieB = e.solution.split('### Partie B')[1].split('### Partie C')[0];
		expect(partieB.match(/^\d+\. /gm)).toEqual(['1. ', '2. ', '3. ']);
		expect(partieB.match(/^ {3}\d+\. /gm)).toEqual(['   1. ', '   2. ', '   3. ']);
		expect(partieB).toContain("c'est l'abscisse du point d'inflexion");
		expect(partieB).toContain(String.raw`au-dessus de la tangente $T_{\mathrm{B}}$`);
	});

	it('le rollback écrit dans la migration rend le texte d’avant', async () => {
		const avant = await lireEtat();
		await pg.query(sql);
		expect(await lireEtat()).not.toEqual(avant);
		await pg.query(extractRollback(MIGRATION));
		expect(await lireEtat()).toEqual(avant);
	});

	it('refuse un texte retouché depuis le relevé', async () => {
		await pg.query(
			`update public.exercise_versions v set variations = jsonb_set(variations, '{0,statement_md}', '"Autre"')
			 from public.exercises e where e.id = v.exercise_id and e.slug = 'bac-kjd4ypz6'`
		);
		await expect(pg.query(sql)).rejects.toThrow(/annale retouchee/);
	});

	it('ignore un exercice absent', async () => {
		await pg.query(`delete from public.exercises where slug = 'bac-kjd4ypz6'`);
		await pg.query(sql);
		expect(Object.keys(await lireEtat()).sort()).toEqual(['bac-4brapqpg', 'bac-bqsrzwav']);
	});
});
