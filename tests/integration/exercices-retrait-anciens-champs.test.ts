/**
 * Retrait de `topic`, `grades` et `is_primary` (ADR 0058, chantier annales-bac, PR 9b) — base locale requise
 * ==========================================================================================================
 *
 * 1. Après les migrations : ni colonnes, ni index, ni contrainte, ni anciennes fonctions.
 * 2. Dans une transaction annulée, le retour arrière documenté remet la forme et l'étoile, puis la
 *    migration est REJOUÉE depuis son fichier sur un décor : seul un exercice de l'ancien thème
 *    « Suites » SANS thème choisi reçoit « Suites » ; rien d'autre ne bouge.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterEach } from 'vitest';
import { readFileSync } from 'node:fs';
import type { Client } from 'pg';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { extractRollback } from '../helpers/database/migration-rollback';
import { RETRAIT_ANCIENS_CHAMPS as MIGRATION } from '../helpers/database/later-migrations';

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let authorId: string;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Tout ce que la migration retire et qui existe encore. */
async function remains(): Promise<string[]> {
	const { rows } = await pg.query<{ name: string }>(
		`select table_name || '.' || column_name as name from information_schema.columns
		  where table_schema = 'public'
		    and (table_name, column_name) in (('exercises', 'topic'), ('exercises', 'grades'),
		                                      ('exercise_classifications', 'is_primary'))
		 union all
		 select indexname from pg_indexes where schemaname = 'public'
		    and indexname in ('exercise_classifications_one_primary', 'idx_exercises_grades',
		                      'idx_exercises_topic', 'idx_exercises_topic_fulltext')
		 union all
		 select conname from pg_constraint where conname = 'exercises_valid_grades'
		 union all
		 select proname from pg_proc where pronamespace = 'public'::regnamespace
		    and proname in ('get_exercise_by_share_token', 'search_exercises')
		 order by 1`
	);
	return rows.map((r) => r.name);
}

async function insertExercise(topic: string | null, themeKeys: string[] = []): Promise<string> {
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.exercises (title, category, created_by, topic, grades)
		 values ('Retrait ZZ', 'technique', $1, $2, '{1_SPE}') returning id`,
		[authorId, topic]
	);
	const added = await pg.query(
		`insert into public.exercise_theme_links (exercise_id, theme_id)
		 select $1, id from public.exercise_themes where key = any($2)`,
		[rows[0].id, themeKeys]
	);
	expect(added.rowCount).toBe(themeKeys.length);
	return rows[0].id;
}

async function themesOf(exerciseId: string): Promise<string[]> {
	const { rows } = await pg.query<{ key: string }>(
		`select t.key from public.exercise_theme_links l
		   join public.exercise_themes t on t.id = l.theme_id
		  where l.exercise_id = $1 order by t.key`,
		[exerciseId]
	);
	return rows.map((r) => r.key);
}

// ============================================================================
// SUITE
// ============================================================================

describe('retrait des anciens champs de classement', () => {
	beforeAll(async () => {
		pg = await getPostgresClient();
	});

	beforeEach(async () => {
		await pg.query('begin');
		// Auteur fictif, sans compte de connexion : clés étrangères et triggers coupés le temps du décor
		await pg.query('set local session_replication_role = replica');
		authorId = crypto.randomUUID();
		await pg.query(`insert into public.profiles (id, email, role) values ($1, $2, 'teacher')`, [
			authorId,
			`${authorId}@example.test`
		]);
		await pg.query('set local session_replication_role = origin');
	});

	afterEach(async () => {
		await pg.query('rollback');
	});

	it('après les migrations, il ne reste rien', async () => {
		expect(await remains()).toEqual([]);
	});

	it('l’exercice « Suites » sans thème reçoit « Suites », les autres ne changent pas', async () => {
		await pg.query(extractRollback(MIGRATION));
		const bare = await insertExercise('Suites');
		const themed = await insertExercise('Suites', ['recurrence']);
		const other = await insertExercise('Calcul');
		const none = await insertExercise(null);

		await pg.query(readFileSync(MIGRATION, 'utf-8'));

		expect(await themesOf(bare)).toEqual(['suites']);
		expect(await themesOf(themed)).toEqual(['recurrence']);
		expect(await themesOf(other)).toEqual([]);
		expect(await themesOf(none)).toEqual([]);
		expect(await remains()).toEqual([]);
	});

	it('le retour arrière remet la forme, et l’étoile sur la première notion', async () => {
		const { rows: exercise } = await pg.query<{ id: string }>(
			`insert into public.exercises (title, category, created_by)
			 values ('Retrait ZZ', 'technique', $1) returning id`,
			[authorId]
		);
		const { rows: nodes } = await pg.query<{ id: string }>(
			`select id from public.classification_nodes
			  where kind = 'subnotion' and archived_at is null order by id limit 2`
		);
		await pg.query(
			`insert into public.exercise_classifications (exercise_id, node_id, position)
			 values ($1, $2, 1), ($1, $3, 0)`,
			[exercise[0].id, nodes[0].id, nodes[1].id]
		);

		await pg.query(extractRollback(MIGRATION));

		const { rows: starred } = await pg.query<{ node_id: string }>(
			`select node_id from public.exercise_classifications where exercise_id = $1 and is_primary`,
			[exercise[0].id]
		);
		expect(starred).toEqual([{ node_id: nodes[1].id }]);
		// Tout est revenu, sauf `search_exercises` (à rejouer depuis sa migration, dit l'en-tête)
		expect(await remains()).toEqual([
			'exercise_classifications.is_primary',
			'exercise_classifications_one_primary',
			'exercises.grades',
			'exercises.topic',
			'exercises_valid_grades',
			'get_exercise_by_share_token',
			'idx_exercises_grades',
			'idx_exercises_topic',
			'idx_exercises_topic_fulltext'
		]);
	});
});
