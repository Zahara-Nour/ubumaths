/**
 * L193 : une seule ligne `exercise_completions` par exercice et par élève (base locale)
 * ================================================================================
 *
 * Module : src/lib/server/exercise-assignments.ts (`markExerciseAsViewed`,
 * `markExerciseAsComplete`), qui lisaient puis inséraient : deux appels simultanés
 * créaient deux lignes, et une fois deux lignes présentes, `.maybeSingle()` répondait
 * PGRST116 (« plusieurs lignes »), lu comme « aucune » : chaque appel en ajoutait une.
 * Attendu : la base refuse le doublon (index unique), le code le rattrape (relit et met à jour).
 *
 * Aucun accès nouveau : tout passe par le client CONNECTÉ de l'élève (RLS) ; le décor est
 * posé par `pg`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import {
	completeExerciseForStudent,
	markExerciseAsComplete,
	markExerciseAsViewed
} from '#lib/server/exercise-assignments.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-l193-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let leaId: string;
let lea: SupabaseClient<Database>;

// ============================================================================
// FUNCTIONS
// ============================================================================

async function sql<T = Record<string, unknown>>(
	query: string,
	params: unknown[] = []
): Promise<T[]> {
	return (await pg.query(query, params)).rows as T[];
}

async function un<T = Record<string, unknown>>(query: string, params: unknown[] = []): Promise<T> {
	const rows = await sql<T>(query, params);
	expect(rows).toHaveLength(1);
	return rows[0];
}

async function connecte(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function nouvelExercice(): Promise<string> {
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`Exercice ${RUN}`, profId]
	);
	await sql(
		`insert into public.exercise_versions (exercise_id, number, created_by) values ($1, 1, $2)`,
		[e.id, profId]
	);
	// Donné à Léa : sans affectation, la RLS lui refuse toute ligne
	await sql(
		`insert into public.exercise_assignments
		   (exercise_id, assigned_to_type, student_id, assigned_by, is_active)
		 values ($1, 'student', $2, $3, true)`,
		[e.id, leaId, profId]
	);
	return e.id;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const l = await TestData.profile().withRole('student').create();
	profId = p.id;
	leaId = l.id;

	lea = await connecte(l.email);
});

afterAll(async () => {
	await sql('delete from public.exercise_completions where student_id = $1', [leaId]);
	await sql('delete from public.exercise_assignments where assigned_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.exercise_completions where student_id = $1', [leaId]);
});

// ============================================================================
// TESTS
// ============================================================================

async function lignes(
	exerciceId: string
): Promise<{ view_count: number; completed_at: string | null; assignment_id: string | null }[]> {
	return sql(
		`select view_count, completed_at, assignment_id from public.exercise_completions
		 where exercise_id = $1 and student_id = $2`,
		[exerciceId, leaId]
	);
}

describe('L193 — une seule ligne par exercice et par élève', () => {
	it('la base refuse une deuxième ligne pour le même exercice et le même élève', async () => {
		const exerciceId = await nouvelExercice();
		await sql(`insert into public.exercise_completions (exercise_id, student_id) values ($1, $2)`, [
			exerciceId,
			leaId
		]);

		await expect(
			sql(`insert into public.exercise_completions (exercise_id, student_id) values ($1, $2)`, [
				exerciceId,
				leaId
			])
		).rejects.toMatchObject({ code: '23505' });
	});

	it('Léa ouvre l’exercice dans plusieurs onglets à la fois : une seule ligne', async () => {
		const exerciceId = await nouvelExercice();

		const resultats = await Promise.all(
			Array.from({ length: 6 }, () => markExerciseAsViewed(lea, exerciceId, leaId))
		);

		for (const r of resultats) expect(r.error).toBeNull();
		expect(await lignes(exerciceId)).toHaveLength(1);
	});

	it('Léa coche pendant qu’un autre onglet enregistre une vue : une ligne, complétée', async () => {
		const exerciceId = await nouvelExercice();

		const resultats = await Promise.all([
			markExerciseAsViewed(lea, exerciceId, leaId),
			markExerciseAsComplete(lea, exerciceId, leaId),
			markExerciseAsViewed(lea, exerciceId, leaId),
			markExerciseAsComplete(lea, exerciceId, leaId)
		]);

		for (const r of resultats) expect(r.error).toBeNull();
		const rows = await lignes(exerciceId);
		expect(rows).toHaveLength(1);
		expect(rows[0].completed_at).not.toBeNull();
	});

	it('cocher un exercice déjà ouvert met à jour la ligne existante', async () => {
		const exerciceId = await nouvelExercice();

		await markExerciseAsViewed(lea, exerciceId, leaId);
		const { error } = await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(error).toBeNull();

		const rows = await lignes(exerciceId);
		expect(rows).toHaveLength(1);
		expect(rows[0].view_count).toBe(2);
		expect(rows[0].completed_at).not.toBeNull();
	});
});
