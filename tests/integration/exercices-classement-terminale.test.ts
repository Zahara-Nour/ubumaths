/**
 * Classement des 98 exercices de Terminale (annales-bac, PR 7, lot 7a) — base locale requise
 * ============================================================================
 *
 * Rejoue `supabase/migrations/20261223065731_exercices_classement_terminale.sql` sur des copies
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
import releve from './fixtures/exercices-classement-terminale.json';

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

const MIGRATION = 'supabase/migrations/20261223065731_exercices_classement_terminale.sql';
const COPIES: Record<string, Copie> = releve;
const SLUGS = Object.keys(COPIES);

/** Titre et source d'avant des 8 annales : la migration refuse un titre retouché. */
const ANNALES: Record<string, [string, string]> = {
	'bac-ry32qua5': ['BAC Mars 2021 sujet2 Ex 2', 'BAC Mars 2021 sujet2'],
	'bac-kjd4ypz6': ['BAC Mai 2021 Amérique du Nord Ex 2', 'BAC Mai 2021 Amérique du Nord'],
	'bac-2vufdae2': ['BAC Juin 2024 Centres étrangers J2 Ex 2', 'BAC Juin 2024 Centres étrangers J2'],
	'bac-4brapqpg': ['BAC Juin 2025 Asie J1 Ex 3', 'BAC Juin 2025 Asie J1'],
	'fonctions-bepaa898': ['BAC Juin 2025 Asie J1 Ex 4', 'BAC Juin 2025 Asie J1'],
	'bac-bqsrzwav': ['BAC Juin 2025 Métropole J1 Ex 2', 'BAC Juin 2025 Métropole J1'],
	'bac-sgwsgy5r': ['BAC Juin 2024 suede J1 Ex 2 (modifié)', 'BAC Juin 2024 suede J1'],
	'concours-general-accqmnrt': ['Concours général 2024 Problème 1', 'Concours général 2024']
};

const CHEMINS = `with recursive arbre as (
	select id, name::text as chemin from public.classification_nodes where parent_id is null
	union all
	select n.id, a.chemin || ' › ' || n.name from public.classification_nodes n join arbre a on n.parent_id = a.id
)`;

// ============================================================================
// SUITE
// ============================================================================

describe('classement des exercices de Terminale (migration de données)', () => {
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
		expect(etat).toHaveLength(98);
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

	it('relie six annales à leur sujet, garde un texte libre aux deux autres', async () => {
		await pg.query(sql);
		const sources = Object.fromEntries((await lireEtat()).map((e) => [e.slug, e.source]));
		expect(sources).toMatchObject({
			'bac-ry32qua5': 'Bac 2021 mars J2 · exercice 2',
			'bac-kjd4ypz6': 'Bac 2021 Amérique du Nord mai · exercice 2',
			'bac-2vufdae2': 'Bac 2024 Centres étrangers juin J2 · exercice 2',
			'bac-4brapqpg': 'Bac 2025 Asie juin J1 · exercice 3',
			'fonctions-bepaa898': 'Bac 2025 Asie juin J1 · exercice 4',
			'bac-bqsrzwav': 'Bac 2025 Métropole juin J1 · exercice 2',
			'bac-sgwsgy5r': 'Bac 2024 Suède juin J1 · exercice 2 (modifié)',
			'concours-general-accqmnrt': 'Concours général 2024 · problème 1'
		});
	});

	it('donne aux annales leur titre et leur numéro dans le sujet', async () => {
		await pg.query(sql);
		const annales = (await lireEtat())
			.filter((e) => e.slug in ANNALES)
			.map((e) => [e.slug, e.title, e.exam_exercise_number]);
		expect(annales).toEqual([
			['bac-2vufdae2', 'Une exponentielle sur x − 1', 2],
			['bac-4brapqpg', 'Une dose de médicament toutes les heures', 3],
			['bac-bqsrzwav', 'Une courbe et ses deux tangentes', 2],
			['bac-kjd4ypz6', 'Une espèce menacée sur une île', 2],
			['bac-ry32qua5', 'Deux suites pour approcher √2', 2],
			['bac-sgwsgy5r', 'Services au volley-ball', null],
			['concours-general-accqmnrt', 'Une suite avec racine carrée', null],
			['fonctions-bepaa898', 'Une exponentielle de racine carrée', 4]
		]);
	});

	it('ajoute la sous-notion d’un point à côté de la notion déjà posée', async () => {
		await pg.query(sql);
		const suite = (await lireEtat()).find((e) => e.slug === 'continuite-548ce358');
		expect(suite?.noeuds).toEqual([
			'Fonctions › Continuité',
			'Suites › Suites récurrentes › point fixe'
		]);
		const epidemie = (await lireEtat()).find((e) => e.slug === 'convexite-au3yq8cb');
		expect(epidemie?.noeuds).toEqual([
			'Fonctions › Convexité',
			"Fonctions › Convexité › point d'inflexion",
			'Fonctions › Dérivation › nombre dérivé'
		]);
	});

	it('pose le format « Vrai ou faux » sur deux exercices seulement', async () => {
		await pg.query(sql);
		const vraiFaux = (await lireEtat()).filter((e) => e.format === 'true_false');
		expect(vraiFaux.map((e) => e.slug)).toEqual(['continuite-z3vd9cas', 'convexite-7tkyjdhu']);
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

	it('refuse une annale dont la source a été retouchée', async () => {
		await pg.query(`update public.exercises set source = 'Autre' where slug = 'bac-ry32qua5'`);
		await expect(pg.query(sql)).rejects.toThrow(/annales retouchees/);
	});

	it('refuse une annale dont le titre a été retouché', async () => {
		await pg.query(`update public.exercises set title = 'Autre' where slug = 'bac-ry32qua5'`);
		await expect(pg.query(sql)).rejects.toThrow(/annales retouchees/);
	});
});
