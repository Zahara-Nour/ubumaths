/**
 * Soumission d'un exercice Python et maîtrise qui en découle
 * ==========================================================
 *
 * Défaut réparé par la migration `python_maitrise_trigger_definer` : le
 * déclencheur `update_python_mastery_on_submission` (AFTER INSERT sur
 * `python_exercise_submissions`) écrivait `python_exercise_mastery` avec les
 * droits de l'élève, et cette table n'a aucune policy d'écriture. Toute
 * soumission échouait donc, pour tout élève (zéro soumission en production
 * depuis l'origine).
 *
 * Comportements validés par David (phase 0, 2026-12-09) :
 *   1. réponse juste → soumission enregistrée, exercice « maîtrisé » ;
 *   2. première réponse fausse → « à revoir » ;
 *   3. réponse fausse après une juste → reste « maîtrisé » ;
 *   4. (élève archivé : `archived-member-python-access.test.ts`) ;
 *   5. l'élève ne peut pas écrire lui-même sa maîtrise.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const service = createServiceRoleClient();

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`sign-in failed for ${email}: ${error.message}`);
	return client;
}

async function createPublicExercise(authorId: string, title: string): Promise<string> {
	const { data, error } = await service
		.from('python_exercises')
		.insert({
			title,
			solution_code: 'print(1)',
			validation_config: {},
			author_id: authorId,
			is_public: true
		})
		.select('id')
		.single();
	if (error) throw new Error(`python_exercises: ${error.message}`);
	return data.id;
}

describe('soumission Python — la maîtrise suit la soumission', () => {
	let student: SupabaseClient<Database>;
	let studentId: string;
	let otherStudentId: string;
	let exerciseCorrectFirst: string;
	let exerciseWrongFirst: string;
	let exerciseForged: string;
	let exerciseMasteredForUpdate: string;
	let exerciseReviewForUpdate: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacher = await TestData.profile().withRole('teacher').create();
		const profile = await TestData.profile().withRole('student').create();
		studentId = profile.id;
		student = await clientFor(profile.email);
		otherStudentId = (await TestData.profile().withRole('student').create()).id;

		exerciseCorrectFirst = await createPublicExercise(teacher.id, 'Exo juste ZZ');
		exerciseWrongFirst = await createPublicExercise(teacher.id, 'Exo faux ZZ');
		exerciseForged = await createPublicExercise(teacher.id, 'Exo forgé ZZ');
		exerciseMasteredForUpdate = await createPublicExercise(teacher.id, 'Exo maj maîtrisé ZZ');
		exerciseReviewForUpdate = await createPublicExercise(teacher.id, 'Exo maj à revoir ZZ');
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	async function submit(exerciseId: string, isCorrect: boolean, attempt: number) {
		return student
			.from('python_exercise_submissions')
			.insert({
				exercise_id: exerciseId,
				student_id: studentId,
				code: 'print(1)',
				validation_result: {},
				is_correct: isCorrect,
				attempt_number: attempt
			})
			.select('id')
			.single();
	}

	async function masteryStatus(exerciseId: string, who = studentId): Promise<string | null> {
		const { data, error } = await service
			.from('python_exercise_mastery')
			.select('status')
			.eq('student_id', who)
			.eq('exercise_id', exerciseId);
		expect(error).toBeNull();
		expect((data ?? []).length).toBeLessThanOrEqual(1);
		return data?.[0]?.status ?? null;
	}

	it('1. une réponse juste est enregistrée et rend l’exercice « maîtrisé »', async () => {
		const { data, error } = await submit(exerciseCorrectFirst, true, 1);
		expect(error).toBeNull();
		expect(data?.id).toBeTruthy();
		expect(await masteryStatus(exerciseCorrectFirst)).toBe('mastered');
	});

	it('2. une première réponse fausse est enregistrée et rend l’exercice « à revoir »', async () => {
		const { data, error } = await submit(exerciseWrongFirst, false, 1);
		expect(error).toBeNull();
		expect(data?.id).toBeTruthy();
		expect(await masteryStatus(exerciseWrongFirst)).toBe('needs_review');
	});

	it('2 bis. une réponse juste ensuite le fait passer à « maîtrisé »', async () => {
		const { error } = await submit(exerciseWrongFirst, true, 2);
		expect(error).toBeNull();
		expect(await masteryStatus(exerciseWrongFirst)).toBe('mastered');
	});

	it('3. une réponse fausse après une juste le laisse « maîtrisé »', async () => {
		const { error } = await submit(exerciseCorrectFirst, false, 2);
		expect(error).toBeNull();
		expect(await masteryStatus(exerciseCorrectFirst)).toBe('mastered');
	});

	it('l’élève lit sa propre maîtrise', async () => {
		const { data, error } = await student
			.from('python_exercise_mastery')
			.select('status')
			.eq('exercise_id', exerciseCorrectFirst);
		expect(error).toBeNull();
		expect(data).toEqual([{ status: 'mastered' }]);
	});

	it('5. l’élève ne peut pas s’écrire « maîtrisé » sans rien rendre', async () => {
		const { error } = await student
			.from('python_exercise_mastery')
			.insert({ student_id: studentId, exercise_id: exerciseForged, status: 'mastered' });
		expect(error?.code).toBe('42501');
		expect(error?.message).toContain(
			'row-level security policy for table "python_exercise_mastery"'
		);
		expect(await masteryStatus(exerciseForged)).toBeNull();
	});

	it('5 bis. ni changer sa maîtrise par une mise à jour, dans un sens ou dans l’autre', async () => {
		// Lignes créées ici même : le test ne dépend pas des précédents
		expect((await submit(exerciseMasteredForUpdate, true, 1)).error).toBeNull();
		expect((await submit(exerciseReviewForUpdate, false, 1)).error).toBeNull();

		for (const [exerciseId, forged, expected] of [
			[exerciseMasteredForUpdate, 'needs_review', 'mastered'],
			[exerciseReviewForUpdate, 'mastered', 'needs_review']
		] as const) {
			const { data, error } = await student
				.from('python_exercise_mastery')
				.update({ status: forged })
				.eq('exercise_id', exerciseId)
				.select('id');
			// La RLS refuse en silence : zéro ligne rendue, aucune erreur
			expect(error).toBeNull();
			expect(data).toEqual([]);
			expect(await masteryStatus(exerciseId)).toBe(expected);
		}
	});

	it('5 ter. ni soumettre au nom d’un autre élève (et donc lui écrire une maîtrise)', async () => {
		const { error } = await student.from('python_exercise_submissions').insert({
			exercise_id: exerciseForged,
			student_id: otherStudentId,
			code: 'print(1)',
			validation_result: {},
			is_correct: true,
			attempt_number: 1
		});
		expect(error?.code).toBe('42501');
		expect(error?.message).toContain(
			'row-level security policy for table "python_exercise_submissions"'
		);
		expect(await masteryStatus(exerciseForged, otherStudentId)).toBeNull();
	});
});
