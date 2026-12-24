/**
 * Classement de 134 exercices de 1re spé (annales-bac, PR 7, lot 7c, seconde moitié) — base locale requise
 * ============================================================================
 *
 * Rejoue `supabase/migrations/20261223102229_exercices_classement_premiere_2.sql` sur des copies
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
import { treeOfItsTime } from '../helpers/database/later-migrations';
import releve from './fixtures/exercices-classement-premiere-2.json';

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

const MIGRATION = 'supabase/migrations/20261223102229_exercices_classement_premiere_2.sql';
const COPIES: Record<string, Copie> = releve;
const SLUGS = Object.keys(COPIES);

/** Tout leur contenu se voit en 2nde ou avant : aucun point de 1re. */
const EN_SECONDE = [
	'probabilites-edrfxvby',
	'probabilites-n97v4zqg',
	'variables-aleatoires-6zstmr2c',
	'variables-aleatoires-rupju366',
	'variables-aleatoires-v3hvmb7t'
];

const VRAI_FAUX = ['fonctions-trigonometriques-mz68c2hs'];

/** Titre et source d'avant de l'annale : la migration refuse une annale retouchée. */
const ANNALES: Record<string, [string, string]> = {
	'probabilites-zemf53fp': ['EAM Juin 2026 Antilles Ex 2', 'EAM Juin 2026 Antilles']
};

const CHEMINS = `with recursive arbre as (
	select id, name::text as chemin from public.classification_nodes where parent_id is null
	union all
	select n.id, a.chemin || ' › ' || n.name from public.classification_nodes n join arbre a on n.parent_id = a.id
)`;

// ============================================================================
// SUITE
// ============================================================================

describe('classement des exercices de 1re spé, seconde moitié (migration de données)', () => {
	let pg: Client;
	const sql = readFileSync(MIGRATION, 'utf-8');

	async function lireEtat() {
		const { rows } = await pg.query(
			`${CHEMINS} select e.slug, e.title, e.source, e.format, e.exam_exercise_number,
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
		await treeOfItsTime(pg, MIGRATION);
		// Auteur fictif, sans compte de connexion : clés étrangères et triggers coupés le temps du décor.
		await pg.query(`set local session_replication_role = replica`);
		const authorId = crypto.randomUUID();
		await pg.query(`insert into public.profiles (id, email, role) values ($1, $2, 'teacher')`, [
			authorId,
			`${authorId}@example.test`
		]);
		await pg.query(`delete from public.exercises where slug = any($1)`, [SLUGS]);
		for (const [slug, copie] of Object.entries(COPIES)) {
			const [title, source] = ANNALES[slug] ?? ['Copie de test', null];
			const { rows } = await pg.query<{ id: string }>(
				`insert into public.exercises (slug, title, source, category, created_by)
				 values ($1, $2, $3, 'application', $4) returning id`,
				[slug, title, source, authorId]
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
		expect(etat).toHaveLength(134);
		for (const e of etat) {
			expect([...e.niveaux].sort(), e.slug).toEqual(COPIES[e.slug].levels);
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
		expect(etat['optimisation-rgv6dpsp']).toEqual([
			'Algèbre › Équations : second degré › discriminant',
			'Algèbre › Inéquations : second degré',
			'Fonctions › Dérivation › variations et extremums',
			'Fonctions › Second degré › variations'
		]);
	});

	it('laisse en 2nde les exercices sans rien de 1re', async () => {
		await pg.query(sql);
		const seconde = (await lireEtat()).filter((e) => e.niveaux.includes('2'));
		expect(seconde.map((e) => e.slug).sort()).toEqual(EN_SECONDE);
	});

	it('pose le format « Vrai ou faux » sur un seul exercice', async () => {
		await pg.query(sql);
		const horsClassique = (await lireEtat()).filter((e) => e.format !== 'classic');
		expect(horsClassique.map((e) => [e.slug, e.format])).toEqual(
			VRAI_FAUX.map((slug) => [slug, 'true_false'])
		);
	});

	it('donne à l’annale son titre, son sujet et son numéro', async () => {
		await pg.query(sql);
		const annales = (await lireEtat())
			.filter((e) => e.slug in ANNALES)
			.map((e) => [e.slug, e.title, e.source, e.exam_exercise_number]);
		expect(annales).toEqual([
			[
				'probabilites-zemf53fp',
				'Jeunes et abonnés au cinéma',
				'Épreuve anticipée 2026 Antilles juin · exercice 2',
				2
			]
		]);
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

	it('refuse un exercice dont le format a été changé à la main', async () => {
		await pg.query(
			`update public.exercises set format = 'mcq' where slug = 'fonctions-trigonometriques-mz68c2hs'`
		);
		await expect(pg.query(sql)).rejects.toThrow(/formats changes a la main/);
	});

	it('refuse une annale dont le titre a été retouché', async () => {
		await pg.query(
			`update public.exercises set title = 'Autre' where slug = 'probabilites-zemf53fp'`
		);
		await expect(pg.query(sql)).rejects.toThrow(/annales retouchees/);
	});
});
