/**
 * Réponses de David sur le lot 7a (annales-bac) — base locale requise
 * ============================================================================
 *
 * Pose des copies aux vrais `slug`, les classe avec la migration du lot 7a, puis rejoue
 * `supabase/migrations/20261223083701_exercices_reponses_lot_7a.sql`, dans une transaction annulée.
 * Textes des deux exercices réécrits : relevés en prod le 2026-12-23 (fixture).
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
import { treeOfItsTime } from '../helpers/database/later-migrations';
import lot7a from './fixtures/exercices-classement-terminale.json';
import textes from './fixtures/exercices-reponses-7a.json';

const LOT_7A = 'supabase/migrations/20261223065731_exercices_classement_terminale.sql';
const MIGRATION = 'supabase/migrations/20261223083701_exercices_reponses_lot_7a.sql';
const ARBRE = 'loi-binomiale-2gbw7s2y';
const CHEMINS_COMPTES = 'loi-binomiale-tq2vwx8r';
const DICHOTOMIE = 'continuite-fghns62g';
const GEOMETRIQUES = Object.keys(lot7a).filter((s) => s.startsWith('loi-geometrique-'));
const SLUGS = [...GEOMETRIQUES, ARBRE, CHEMINS_COMPTES, DICHOTOMIE];

interface Etat {
	slug: string;
	title: string;
	niveaux: string[];
	points: string[];
	noeuds: string[];
	themes: string[];
	tags: string[];
	variations: unknown;
}

describe('réponses de David sur le lot 7a (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function lireEtat(): Promise<Record<string, Etat>> {
		const { rows } = await pg.query<Etat>(
			`select e.slug, e.title,
				(select l.computed_grades from public.exercise_levels l where l.exercise_id = e.id) as niveaux,
				array(select p.code from public.exercise_curriculum_points x join public.curriculum_points p on p.id = x.point_id
				       where x.exercise_id = e.id order by p.code) as points,
				array(select n.name || case when c.is_primary then ' *' else '' end
				        from public.exercise_classifications c join public.classification_nodes n on n.id = c.node_id
				       where c.exercise_id = e.id order by c.position) as noeuds,
				array(select t.key from public.exercise_theme_links l join public.exercise_themes t on t.id = l.theme_id
				       where l.exercise_id = e.id order by t.key) as themes,
				array(select t.slug from public.resource_tags r join public.tags t on t.id = r.tag_id
				       where r.resource_kind = 'exercise' and r.resource_id = e.id) as tags,
				(select v.variations from public.exercise_versions v where v.exercise_id = e.id) as variations
			 from public.exercises e where e.slug = any($1)`,
			[SLUGS]
		);
		return Object.fromEntries(rows.map((r) => [r.slug, r]));
	}

	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	beforeEach(async () => {
		await pg.query('begin');
		await treeOfItsTime(pg, LOT_7A);
		// Auteur fictif, sans compte de connexion : clés étrangères et triggers coupés le temps du décor.
		await pg.query(`set local session_replication_role = replica`);
		const authorId = crypto.randomUUID();
		await pg.query(`insert into public.profiles (id, email, role) values ($1, $2, 'teacher')`, [
			authorId,
			`${authorId}@example.test`
		]);
		await pg.query(`delete from public.exercises where slug = any($1)`, [Object.keys(lot7a)]);
		for (const slug of SLUGS) {
			const texte = slug === ARBRE || slug === CHEMINS_COMPTES ? textes[slug].variations : [];
			await pg.query(
				`with e as (
					insert into public.exercises (slug, title, category, created_by) values ($1, $2, 'application', $3) returning id
				)
				insert into public.exercise_versions (exercise_id, number, variations, created_by)
				select id, 1, $4::jsonb, $3 from e`,
				[
					slug,
					slug === ARBRE ? "Arbre d'un schéma de Bernoulli" : 'Copie de test',
					authorId,
					JSON.stringify(texte)
				]
			);
		}
		await pg.query(
			`insert into public.tags (name, created_by)
			 select 'python', $1 where not exists (select 1 from public.tags where slug = 'python')`,
			[authorId]
		);
		await pg.query(`set local session_replication_role = origin`);
		await pg.query(readFileSync(LOT_7A, 'utf-8'));
	}, 60_000);

	afterEach(async () => {
		await pg.query('rollback');
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
	});

	it('réserve les 16 exercices de loi géométrique à la Tle complémentaires', async () => {
		await pg.query(sql);
		const etat = await lireEtat();
		expect(GEOMETRIQUES).toHaveLength(16);
		for (const slug of GEOMETRIQUES) {
			expect(etat[slug].niveaux, slug).toEqual(['T_COMP']);
			expect(
				etat[slug].points.filter((p) => p.startsWith('TSPE-')),
				slug
			).toEqual([]);
			expect(
				etat[slug].noeuds.filter((n) => n.endsWith(' *')),
				slug
			).toHaveLength(1);
			expect(etat[slug].themes, slug).toContain('loi-geometrique');
		}
		// Le nœud qui ne venait que d'un point de Tle spé part avec lui
		expect(etat['loi-geometrique-bbcg66ab'].noeuds).toEqual(['loi géométrique *', 'seuil']);
	});

	it('passe les deux exercices à trois épreuves en 1re spé', async () => {
		await pg.query(sql);
		const etat = await lireEtat();
		expect(etat[ARBRE]).toMatchObject({
			title: 'Arbre de trois épreuves de Bernoulli',
			niveaux: ['1_SPE'],
			noeuds: ['épreuves indépendantes successives *', "loi d'une variable aléatoire"],
			themes: ['probabilites-conditionnelles', 'variables-aleatoires']
		});
		expect(etat[CHEMINS_COMPTES]).toMatchObject({
			title: 'Copie de test',
			niveaux: ['1_SPE'],
			noeuds: ['épreuves indépendantes successives *'],
			themes: ['probabilites-conditionnelles']
		});
	});

	it('retire « schéma de Bernoulli » des textes, français et anglais', async () => {
		await pg.query(sql);
		const etat = await lireEtat();
		for (const slug of [ARBRE, CHEMINS_COMPTES]) {
			const texte = JSON.stringify(etat[slug].variations);
			expect(texte, slug).not.toMatch(/schéma|process/);
		}
		const arbre = JSON.stringify(etat[ARBRE].variations);
		expect(arbre).toContain("Construire l'arbre pondéré qui représente ces trois épreuves.");
		expect(arbre).toContain('"On répète la même épreuve de Bernoulli de façon indépendante');
	});

	it('pose le tag python sur la dichotomie, sans toucher à son classement', async () => {
		const avant = (await lireEtat())[DICHOTOMIE];
		await pg.query(sql);
		expect((await lireEtat())[DICHOTOMIE]).toEqual({ ...avant, tags: ['python'] });
	});

	it('le rollback écrit dans la migration rend l’état d’avant', async () => {
		const avant = await lireEtat();
		await pg.query(sql);
		expect(await lireEtat()).not.toEqual(avant);
		await pg.query(extractRollback(MIGRATION));
		expect(await lireEtat()).toEqual(avant);
	});

	it('refuse un classement retouché depuis', async () => {
		await pg.query(
			`delete from public.exercise_theme_links where exercise_id = (select id from public.exercises where slug = $1)`,
			[CHEMINS_COMPTES]
		);
		await expect(pg.query(sql)).rejects.toThrow(/classement retouche/);
	});

	it('refuse un texte ou un titre retouché depuis', async () => {
		await pg.query(`savepoint retouche`);
		await pg.query(`update public.exercises set title = 'Autre' where slug = $1`, [ARBRE]);
		await expect(pg.query(sql)).rejects.toThrow(/titre retouche/);
		await pg.query(`rollback to savepoint retouche`);
		await pg.query(
			`update public.exercise_versions set variations = '[{"statement_md":"Autre"}]'
			  where exercise_id = (select id from public.exercises where slug = $1)`,
			[CHEMINS_COMPTES]
		);
		await expect(pg.query(sql)).rejects.toThrow(/texte retouche/);
	});

	it('ignore les exercices absents', async () => {
		await pg.query(`delete from public.exercises where slug = any($1)`, [SLUGS]);
		await expect(pg.query(sql)).resolves.toBeDefined();
	});
});
