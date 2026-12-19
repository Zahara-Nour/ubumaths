/**
 * L223 : un élève ne rattache son marquage qu'à une affectation qui le vise (base locale)
 * ================================================================================
 *
 * Table `exercise_completions`, colonne `assignment_id`. Avant : les policies d'écriture ne
 * contrôlaient que `student_id` ; un élève pouvait, par PostgREST, rattacher sa ligne à
 * n'importe quelle affectation et gonfler le compte « X élèves ont terminé » d'une autre.
 * Validé par David (2026-12-19, journal docs/wip/ecarts-exercices-3-progress.md) : la base
 * refuse une affectation d'un autre exercice ou qui ne vise pas l'élève (lui, une de ses
 * classes, ou publique). Contrôle seulement quand le rattachement CHANGE : une affectation
 * désactivée plus tard ne bloque pas les vues suivantes.
 *
 * Écritures par le client CONNECTÉ de l'élève (RLS) ; décor posé par `pg`.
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

const RUN = `itest-l223-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let leaId: string;
let lea: SupabaseClient<Database>;
let hugoId: string;
let classeId: string;
let autreClasseId: string;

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

/** Affectation active de l'exercice à une autre classe, où Léa n'est pas */
async function donnerAUneAutreClasse(exerciceId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.exercise_assignments
			   (exercise_id, assigned_to_type, class_id, assigned_by, is_active)
			 values ($1, 'class', $2, $3, true) returning id`,
			[exerciceId, autreClasseId, profId]
		)
	).id;
}

/** Affectation active de l'exercice à Hugo seul */
async function donnerAHugo(exerciceId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.exercise_assignments
			   (exercise_id, assigned_to_type, student_id, assigned_by, is_active)
			 values ($1, 'student', $2, $3, true) returning id`,
			[exerciceId, hugoId, profId]
		)
	).id;
}

/** Affectation publique de l'exercice */
async function donnerATous(exerciceId: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.exercise_assignments
			   (exercise_id, assigned_to_type, assigned_by, is_active)
			 values ($1, 'public', $2, true) returning id`,
			[exerciceId, profId]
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
	autreClasseId = ((await TestData.class().create()) as { id: string }).id;
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($3, $4, now() - interval '30 days')`,
		[classeId, leaId, autreClasseId, hugoId]
	);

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
	await sql('delete from public.exercise_completions where student_id = $1', [leaId]);
});

// ============================================================================
// TESTS
// ============================================================================

/** Léa écrit elle-même sa ligne, par PostgREST, avec l'affectation de son choix */
async function leaInsere(exerciceId: string, assignmentId: string) {
	return lea
		.from('exercise_completions')
		.insert({ exercise_id: exerciceId, student_id: leaId, assignment_id: assignmentId })
		.select();
}

async function leaRattache(exerciceId: string, assignmentId: string) {
	return lea
		.from('exercise_completions')
		.update({ assignment_id: assignmentId })
		.eq('exercise_id', exerciceId)
		.eq('student_id', leaId)
		.select();
}

async function rattachement(exerciceId: string): Promise<string | null> {
	return (
		await un<{ assignment_id: string | null }>(
			`select assignment_id from public.exercise_completions
			 where exercise_id = $1 and student_id = $2`,
			[exerciceId, leaId]
		)
	).assignment_id;
}

describe('L223 — refusé : une affectation qui ne vise pas Léa', () => {
	it('celle d’une autre classe, à la création de sa ligne', async () => {
		const exerciceId = await nouvelExercice();
		await donnerALaClasse(exerciceId);
		const autre = await donnerAUneAutreClasse(exerciceId);

		const { error } = await leaInsere(exerciceId, autre);
		expect(error).not.toBeNull();
	});

	it('celle de Hugo, en modifiant sa ligne', async () => {
		const exerciceId = await nouvelExercice();
		await donnerALaClasse(exerciceId);
		const deHugo = await donnerAHugo(exerciceId);
		await markExerciseAsViewed(lea, exerciceId, leaId);

		const { error } = await leaRattache(exerciceId, deHugo);
		expect(error).not.toBeNull();
		expect(await rattachement(exerciceId)).toBeNull();
	});

	it('celle d’un autre exercice, même donné à Léa', async () => {
		const exerciceId = await nouvelExercice();
		await donnerALaClasse(exerciceId);
		const autreExercice = await nouvelExercice();
		const autre = await donnerALea(autreExercice);

		const { error } = await leaInsere(exerciceId, autre);
		expect(error).not.toBeNull();
	});
});

describe('L223 — refusé : changer d’exercice en gardant l’affectation', () => {
	it('sa ligne passe sur un exercice public, l’affectation de l’autre exercice reste', async () => {
		const exerciceId = await nouvelExercice();
		const deClasse = await donnerALaClasse(exerciceId);
		const exercicePublic = await nouvelExercice();
		await sql('update public.exercises set is_public = true where id = $1', [exercicePublic]);
		await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(await rattachement(exerciceId)).toBe(deClasse);

		const { error } = await lea
			.from('exercise_completions')
			.update({ exercise_id: exercicePublic })
			.eq('exercise_id', exerciceId)
			.eq('student_id', leaId)
			.select();
		expect(error).not.toBeNull();
	});
});

describe('L223 — accepté : une affectation qui vise Léa', () => {
	it('la sienne, celle de sa classe, une publique', async () => {
		const exerciceId = await nouvelExercice();
		const deClasse = await donnerALaClasse(exerciceId);
		const aElle = await donnerALea(exerciceId);
		const publique = await donnerATous(exerciceId);

		expect((await leaInsere(exerciceId, deClasse)).error).toBeNull();
		expect((await leaRattache(exerciceId, aElle)).error).toBeNull();
		expect((await leaRattache(exerciceId, publique)).error).toBeNull();
		expect(await rattachement(exerciceId)).toBe(publique);
	});

	it('cocher par l’appli rattache toujours à son affectation', async () => {
		const exerciceId = await nouvelExercice();
		const deClasse = await donnerALaClasse(exerciceId);

		const { error } = await completeExerciseForStudent(lea, exerciceId, leaId);
		expect(error).toBeNull();
		expect(await rattachement(exerciceId)).toBe(deClasse);
	});

	it('affectation désactivée après coup : les vues suivantes passent', async () => {
		const exerciceId = await nouvelExercice();
		const deClasse = await donnerALaClasse(exerciceId);
		const aElle = await donnerALea(exerciceId);
		await markExerciseAsViewed(lea, exerciceId, leaId, aElle);
		await sql('update public.exercise_assignments set is_active = false where id = $1', [aElle]);

		// Léa voit toujours l'exercice par sa classe
		expect(deClasse).toBeTruthy();
		const { error } = await markExerciseAsViewed(lea, exerciceId, leaId);
		expect(error).toBeNull();
		expect(await rattachement(exerciceId)).toBe(aElle);
	});
});
