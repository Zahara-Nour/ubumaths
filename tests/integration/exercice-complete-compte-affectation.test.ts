/**
 * V285 : « complété » par l'élève compte sur la page « Donner » du prof (base locale)
 * ================================================================================
 *
 * Module : src/lib/server/exercise-assignments.ts (`completeExerciseForStudent`,
 * `getAssignmentCompletionStats`), appelé par POST /api/exercises/[id]/complete.
 * Comportement validé par David (2026-12-19, journal docs/wip/ecarts-exercices-2-progress.md) :
 * quand l'élève coche, son marquage est rattaché à l'affectation qui le concerne ; c'est le
 * serveur qui la retrouve (la sienne, sinon celle de sa classe), jamais l'élève qui la donne.
 *
 * Aucun accès nouveau : tout passe par les clients CONNECTÉS (RLS) ; le décor est posé par `pg`.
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
	getAssignmentCompletionStats,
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

const RUN = `itest-v285-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let leaId: string;
let lea: SupabaseClient<Database>;
let hugoId: string;
let classeId: string;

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
	return e.id;
}

/** Affectation active de l'exercice à la classe de Léa et Hugo */
async function donnerALaClasse(exerciceId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.exercise_assignments
			   (exercise_id, assigned_to_type, class_id, assigned_by, is_active)
			 values ($1, 'class', $2, $3, true) returning id`,
			[exerciceId, classeId, profId]
		)
	).id;
}

/** Affectation active de l'exercice à Léa seule */
async function donnerALea(exerciceId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.exercise_assignments
			   (exercise_id, assigned_to_type, student_id, assigned_by, is_active)
			 values ($1, 'student', $2, $3, true) returning id`,
			[exerciceId, leaId, profId]
		)
	).id;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const l = await TestData.profile().withRole('student').create();
	const h = await TestData.profile().withRole('student').create();
	profId = p.id;
	leaId = l.id;
	hugoId = h.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($1, $3, now() - interval '30 days')`,
		[classeId, leaId, hugoId]
	);

	prof = await connecte(p.email);
	lea = await connecte(l.email);
});

afterAll(async () => {
	await sql('delete from public.exercise_completions where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
	await sql('delete from public.exercise_assignments where assigned_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	await sql('delete from public.exercise_completions where student_id = any($1::uuid[])', [
		[leaId, hugoId]
	]);
});

// ============================================================================
// TESTS
// ============================================================================

describe('V285 — « complété » compte sur la page « Donner »', () => {
	it('Léa coche un exercice donné à sa classe : 1 élève sur 2 a terminé', async () => {
		const exerciceId = await nouvelExercice();
		const affectationId = await donnerALaClasse(exerciceId);

		const { error } = await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(error).toBeNull();

		const stats = await getAssignmentCompletionStats(prof, affectationId);
		expect(stats?.total_target_students).toBe(2);
		expect(stats?.students_completed).toBe(1);
	});

	it('Léa a ouvert l’exercice avant de le cocher : il compte aussi', async () => {
		const exerciceId = await nouvelExercice();
		const affectationId = await donnerALaClasse(exerciceId);

		// Vue enregistrée sans affectation (ancien appel, ou page ouverte autrement)
		await markExerciseAsViewed(lea, exerciceId, leaId);
		const { error } = await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(error).toBeNull();

		const stats = await getAssignmentCompletionStats(prof, affectationId);
		expect(stats?.students_completed).toBe(1);
	});

	it('Exercice donné à Léa seule ET à sa classe : rattaché au sien', async () => {
		const exerciceId = await nouvelExercice();
		const affectationClasse = await donnerALaClasse(exerciceId);
		const affectationLea = await donnerALea(exerciceId);

		await completeExerciseForStudent(lea, exerciceId, leaId);

		expect((await getAssignmentCompletionStats(prof, affectationLea))?.students_completed).toBe(1);
		// Léa a bien terminé l'exercice : elle compte aussi pour l'affectation de sa classe
		expect((await getAssignmentCompletionStats(prof, affectationClasse))?.students_completed).toBe(
			1
		);
	});

	it('Léa a terminé l’exercice AVANT qu’il soit donné à sa classe : il compte', async () => {
		const exerciceId = await nouvelExercice();
		await sql('update public.exercises set is_public = true where id = $1', [exerciceId]);

		// Marquage sans affectation (exercice public), puis le prof le donne à la classe
		const { error } = await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(error).toBeNull();
		const affectationId = await donnerALaClasse(exerciceId);

		const stats = await getAssignmentCompletionStats(prof, affectationId);
		expect(stats?.total_target_students).toBe(2);
		expect(stats?.students_viewed).toBe(1);
		expect(stats?.students_completed).toBe(1);
		expect(stats?.completion_rate).toBe(50);
	});

	it('Hugo hors de la classe ciblée ne compte pas, même s’il a terminé', async () => {
		const exerciceId = await nouvelExercice();
		await sql('update public.exercises set is_public = true where id = $1', [exerciceId]);
		await completeExerciseForStudent(lea, exerciceId, leaId);
		await sql(
			`insert into public.exercise_completions (exercise_id, student_id, completed_at, view_count)
			 values ($1, $2, now(), 1)`,
			[exerciceId, hugoId]
		);

		const affectationLea = await donnerALea(exerciceId);
		const stats = await getAssignmentCompletionStats(prof, affectationLea);
		expect(stats?.total_target_students).toBe(1);
		expect(stats?.students_completed).toBe(1);
		expect(stats?.completion_rate).toBe(100);
	});

	it('Un terminé sur un AUTRE exercice ne compte pas', async () => {
		const autreId = await nouvelExercice();
		await sql('update public.exercises set is_public = true where id = $1', [autreId]);
		await completeExerciseForStudent(lea, autreId, leaId);

		const exerciceId = await nouvelExercice();
		const affectationId = await donnerALaClasse(exerciceId);
		const stats = await getAssignmentCompletionStats(prof, affectationId);
		expect(stats?.students_completed).toBe(0);
		expect(stats?.students_viewed).toBe(0);
	});

	it('Exercice public jamais donné : le marquage réussit, sans affectation', async () => {
		const exerciceId = await nouvelExercice();
		await sql('update public.exercises set is_public = true where id = $1', [exerciceId]);

		const { data, error } = await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(error).toBeNull();
		expect(data?.completed_at).toBeTruthy();
		const ligne = await un<{ assignment_id: string | null }>(
			'select assignment_id from public.exercise_completions where exercise_id = $1 and student_id = $2',
			[exerciceId, leaId]
		);
		expect(ligne.assignment_id).toBeNull();
	});
});
