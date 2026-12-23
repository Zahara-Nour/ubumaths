/**
 * Classement des 93 exercices de 2nde et de 3e (annales-bac, PR 7, lot 7b) — base locale requise
 * ============================================================================
 *
 * Rejoue `supabase/migrations/20261223091032_exercices_classement_seconde.sql` sur des copies
 * qui portent les vrais `slug` et les nœuds relevés en prod le 2026-12-23 (fixture), dans une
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
import releve from './fixtures/exercices-classement-seconde.json';

// ============================================================================
// TYPES
// ============================================================================

interface Copie {
	nodes: string[];
	levels: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261223091032_exercices_classement_seconde.sql';
const COPIES: Record<string, Copie> = releve;
const SLUGS = Object.keys(COPIES);

/** Tout leur contenu se voit en 3e : aucun point de 2nde. */
const EN_TROISIEME = [
	'algebre-k6vxn2sn',
	'algebre-mp6edf35',
	'calcul-mdrban9w',
	'fonctions-8dwf3bfr',
	'fonctions-affines-fsmprk4p',
	'fonctions-affines-j6ytq77h',
	'fonctions-affines-jcsjzyrb'
];

const VRAI_FAUX = ['algebre-47quwm6p', 'algebre-6hp8zggm', 'algebre-ncamrvc8', 'algebre-sbc3uxmt'];

const CHEMINS = `with recursive arbre as (
	select id, name::text as chemin from public.classification_nodes where parent_id is null
	union all
	select n.id, a.chemin || ' › ' || n.name from public.classification_nodes n join arbre a on n.parent_id = a.id
)`;

// ============================================================================
// SUITE
// ============================================================================

describe('classement des exercices de 2nde et de 3e (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function lireEtat() {
		const { rows } = await pg.query(
			`${CHEMINS} select e.slug, e.title, e.format, e.extra_grades,
				array(select a.chemin from public.exercise_classifications c join arbre a on a.id = c.node_id
				       where c.exercise_id = e.id order by a.chemin) as noeuds,
				(select count(*)::int from public.exercise_classifications c
				  where c.exercise_id = e.id and c.is_primary) as principales,
				(select count(*)::int from public.exercise_curriculum_points p where p.exercise_id = e.id) as points,
				(select count(*)::int from public.exercise_theme_links t where t.exercise_id = e.id) as themes,
				(select l.computed_grades from public.exercise_levels l where l.exercise_id = e.id) as niveaux
			 from public.exercises e where e.slug = any($1) order by e.slug`,
			[SLUGS]
		);
		return rows;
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
		await pg.query(`delete from public.exercises where slug = any($1)`, [SLUGS]);
		for (const [slug, copie] of Object.entries(COPIES)) {
			const { rows } = await pg.query<{ id: string }>(
				`insert into public.exercises (slug, title, category, created_by)
				 values ($1, 'Copie de test', 'application', $2) returning id`,
				[slug, authorId]
			);
			const poses = await pg.query(
				`${CHEMINS} insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
				 select $1, a.id, v.rang = 1, v.rang - 1
				   from unnest($2::text[]) with ordinality as v(chemin, rang) join arbre a on a.chemin = v.chemin`,
				[rows[0].id, copie.nodes]
			);
			expect(poses.rowCount, `nœuds de ${slug}`).toBe(copie.nodes.length);
		}
		await pg.query(`set local session_replication_role = origin`);
	}, 60_000);

	afterEach(async () => {
		await pg.query('rollback');
	});

	afterAll(async () => {
		await pg.query('rollback').catch(() => undefined);
	});

	it('chaque exercice a des points, des thèmes, ses nœuds d’avant et le niveau attendu', async () => {
		await pg.query(sql);
		const etat = await lireEtat();
		expect(etat).toHaveLength(93);
		for (const e of etat) {
			expect(e.niveaux, e.slug).toEqual(COPIES[e.slug].levels);
			expect(e.points, e.slug).toBeGreaterThan(0);
			expect(e.themes, e.slug).toBeGreaterThan(0);
			expect(e.principales, e.slug).toBe(1);
			expect(e.noeuds, e.slug).toEqual(expect.arrayContaining(COPIES[e.slug].nodes));
		}
	});

	it('n’ajoute pas la notion quand une de ses sous-notions est posée', async () => {
		await pg.query(sql);
		const { rows } = await pg.query(
			`select e.slug from public.exercises e
			   join public.exercise_classifications c on c.exercise_id = e.id
			   join public.classification_nodes n on n.id = c.node_id
			   join public.exercise_classifications p on p.exercise_id = e.id and p.node_id = n.parent_id
			  where e.slug = any($1)`,
			[SLUGS.filter((s) => COPIES[s].nodes.length === 0)]
		);
		expect(rows).toEqual([]);
	});

	it('ajoute la sous-notion d’un point à côté des notions déjà posées', async () => {
		await pg.query(sql);
		const etat = Object.fromEntries((await lireEtat()).map((e) => [e.slug, e.noeuds]));
		expect(etat['calcul-2dtgsfcp']).toEqual([
			'Algèbre › Calcul littéral › expressions fractionnaires',
			'Fonctions › Généralités sur les fonctions › images et antécédents',
			'Nombres et calculs › Racines carrées : calculs › techniques de calcul'
		]);
		expect(etat['fonctions-affines-qkfuef4f']).toEqual([
			'Fonctions › Fonctions affines › variations et signe'
		]);
	});

	it('laisse en 3e les exercices sans rien de 2nde', async () => {
		await pg.query(sql);
		const troisieme = (await lireEtat()).filter((e) => e.niveaux.includes('3'));
		expect(troisieme.map((e) => e.slug)).toEqual(EN_TROISIEME);
	});

	it('garde les 8 séries d’automatismes possibles aussi en 1re spé, elles seules', async () => {
		await pg.query(sql);
		const aussi = (await lireEtat()).filter((e) => e.extra_grades.length > 0);
		expect(aussi).toHaveLength(8);
		for (const e of aussi) {
			expect(e.slug).toMatch(/^automatismes-/);
			expect(e.extra_grades).toEqual(['1_SPE']);
			expect(e.niveaux).toEqual(['2']);
		}
	});

	it('pose le format « Vrai ou faux » sur quatre exercices seulement', async () => {
		await pg.query(sql);
		const vraiFaux = (await lireEtat()).filter((e) => e.format === 'true_false');
		expect(vraiFaux.map((e) => e.slug)).toEqual(VRAI_FAUX);
	});

	it('le rollback écrit dans la migration rend l’état d’avant', async () => {
		const avant = await lireEtat();
		await pg.query(sql);
		await pg.query(extractRollback(MIGRATION));
		expect(await lireEtat()).toEqual(avant);
	});

	it('refuse de repasser sur un exercice déjà classé', async () => {
		await pg.query(sql);
		await expect(pg.query(sql)).rejects.toThrow(/deja classes/);
	});

	it('refuse un exercice dont « possible aussi en… » a été rempli à la main', async () => {
		await pg.query(
			`update public.exercises set extra_grades = '{1_SPE}' where slug = 'algebre-auwazn7v'`
		);
		await expect(pg.query(sql)).rejects.toThrow(/niveaux ajoutes a la main/);
	});

	it('refuse un exercice dont le format a été changé à la main', async () => {
		await pg.query(`update public.exercises set format = 'mcq' where slug = 'algebre-47quwm6p'`);
		await expect(pg.query(sql)).rejects.toThrow(/formats changes a la main/);
	});
});
