/**
 * Rangement d'un exercice sur ses notions (écart D41) : `#lib/server/exercise-notions.ts`
 * contre la vraie base (policies « prof ET auteur », gardes de l'arbre et des points).
 *
 * - le prof auteur ajoute une notion (principale), puis une deuxième (secondaire) ;
 * - ajout répété : rien ne change ; branche : refus en français ;
 * - changer de principale ; retirer la principale : la suivante le devient ;
 * - retirer une notion dont dépend un point coché : refus qui nomme le point ;
 * - l'exercice d'un autre auteur : refus, rien d'écrit (ajout comme retrait) ;
 * - rangé sans principale (bascule interrompue) : réparé à la relecture ;
 * - la liste du prof marque les non rangés et sait ne montrer qu'eux.
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	addExerciseNotion,
	listExerciseNotions,
	removeExerciseNotion,
	setPrimaryExerciseNotion
} from '#lib/server/exercise-notions.ts';
import { getTeacherExercises } from '#lib/server/exercises.ts';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TAG = `itest-exnotions-${Date.now().toString(36)}`;

const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

// ============================================================================
// VARIABLES
// ============================================================================

let teacherClient: SupabaseClient<Database>;
let teacherId: string;
let adminId: string;

let notionA: string;
let notionB: string;
let subnotionB: string;
let branch: string;
let pointA: string;

const createdExerciseIds: string[] = [];

// ============================================================================
// FONCTIONS
// ============================================================================

async function signedIn(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function insertNode(kind: string, name: string, parentId: string | null): Promise<string> {
	const pg = await getPostgresClient();
	const r = await pg.query<{ id: string }>(
		`insert into public.classification_nodes (kind, name, parent_id) values ($1, $2, $3) returning id`,
		[kind, `${TAG} ${name}`, parentId]
	);
	return r.rows[0].id;
}

async function seedExercise(createdBy: string): Promise<string> {
	const exercise = await TestData.exercise(createdBy).create();
	createdExerciseIds.push(exercise.id);
	return exercise.id;
}

/** Rangement écrit en base sans passer par le module (état de départ d'un test). */
async function placeDirectly(
	exerciseId: string,
	nodeId: string,
	isPrimary: boolean,
	position: number
): Promise<void> {
	const pg = await getPostgresClient();
	await pg.query(
		`insert into public.exercise_classifications (exercise_id, node_id, is_primary, position)
		 values ($1, $2, $3, $4)`,
		[exerciseId, nodeId, isPrimary, position]
	);
}

async function rowsOf(exerciseId: string) {
	const pg = await getPostgresClient();
	const r = await pg.query<{ node_id: string; is_primary: boolean }>(
		`select node_id, is_primary from public.exercise_classifications
		  where exercise_id = $1 order by position`,
		[exerciseId]
	);
	return r.rows;
}

// ============================================================================
// SUITE
// ============================================================================

describe('Rangement d’un exercice sur ses notions (D41)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		const teacher = await TestData.profile().withRole('teacher').create();
		// Mono-professeur : l'autre auteur possible est l'admin.
		const admin = await TestData.profile().withRole('admin').create();
		teacherId = teacher.id;
		adminId = admin.id;
		teacherClient = await signedIn(teacher.email);

		branch = await insertNode('branch', 'branche', null);
		notionA = await insertNode('notion', 'notion A', branch);
		notionB = await insertNode('notion', 'notion B', branch);
		subnotionB = await insertNode('subnotion', 'sous-notion B', notionB);

		const pg = await getPostgresClient();
		const r = await pg.query<{ id: string }>(
			`insert into public.curriculum_points (code, name, kind, grade, node_id)
			 values ($1, $2, 'savoir_faire', '2', $3) returning id`,
			[`${TAG}-PA`, `${TAG} point A`, notionA]
		);
		pointA = r.rows[0].id;
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		if (createdExerciseIds.length) {
			await pg.query('delete from public.exercises where id = any($1::uuid[])', [
				createdExerciseIds
			]);
		}
		await pg.query('delete from public.curriculum_points where id = $1', [pointA]);
		for (const kind of ['subnotion', 'notion', 'branch']) {
			await pg
				.query('delete from public.classification_nodes where kind = $1 and name like $2', [
					kind,
					`${TAG}%`
				])
				.catch(() => undefined);
		}
		await cleanupAllTestData();
	});

	it('première notion principale, deuxième secondaire ; ajout répété sans effet', async () => {
		const exercise = await seedExercise(teacherId);

		const first = await addExerciseNotion(teacherClient, exercise, notionA);
		expect(first).toMatchObject({ ok: true });
		const second = await addExerciseNotion(teacherClient, exercise, subnotionB);
		expect(second).toMatchObject({ ok: true });
		const again = await addExerciseNotion(teacherClient, exercise, subnotionB);
		expect(again).toMatchObject({ ok: true });

		expect(await rowsOf(exercise)).toEqual([
			{ node_id: notionA, is_primary: true },
			{ node_id: subnotionB, is_primary: false }
		]);
	});

	it('une branche ne se range pas : refus en français, rien d’écrit', async () => {
		const exercise = await seedExercise(teacherId);
		const result = await addExerciseNotion(teacherClient, exercise, branch);
		expect(result).toEqual({
			ok: false,
			status: 400,
			message: 'Choisissez une notion ou une sous-notion : une branche ne se range pas.'
		});
		expect(await rowsOf(exercise)).toEqual([]);
	});

	it('changer de principale', async () => {
		const exercise = await seedExercise(teacherId);
		await addExerciseNotion(teacherClient, exercise, notionA);
		await addExerciseNotion(teacherClient, exercise, notionB);

		const result = await setPrimaryExerciseNotion(teacherClient, exercise, notionB);
		expect(result).toMatchObject({ ok: true });
		expect(await rowsOf(exercise)).toEqual([
			{ node_id: notionA, is_primary: false },
			{ node_id: notionB, is_primary: true }
		]);
	});

	it('retirer la principale : la suivante le devient ; retirer la dernière : hors programme', async () => {
		const exercise = await seedExercise(teacherId);
		await addExerciseNotion(teacherClient, exercise, notionA);
		await addExerciseNotion(teacherClient, exercise, notionB);

		const removed = await removeExerciseNotion(teacherClient, exercise, notionA);
		expect(removed).toMatchObject({ ok: true });
		expect(await rowsOf(exercise)).toEqual([{ node_id: notionB, is_primary: true }]);

		const last = await removeExerciseNotion(teacherClient, exercise, notionB);
		expect(last).toEqual({ ok: true, notions: [] });
		expect(await listExerciseNotions(teacherClient, exercise)).toEqual([]);
	});

	it('retirer une notion dont dépend un point coché : refus qui nomme le point', async () => {
		const exercise = await seedExercise(teacherId);
		await addExerciseNotion(teacherClient, exercise, notionA);
		const tag = await teacherClient
			.from('exercise_curriculum_points')
			.insert({ exercise_id: exercise, point_id: pointA })
			.select('point_id');
		expect(tag.error).toBeNull();

		const result = await removeExerciseNotion(teacherClient, exercise, notionA);
		expect(result).toEqual({
			ok: false,
			status: 409,
			message: `Le point ${TAG}-PA est coché sur cette notion : décochez-le d’abord.`
		});
		expect(await rowsOf(exercise)).toEqual([{ node_id: notionA, is_primary: true }]);
	});

	it('l’exercice d’un autre auteur : refus, rien d’écrit', async () => {
		const exercise = await seedExercise(adminId);
		const result = await addExerciseNotion(teacherClient, exercise, notionA);
		expect(result).toMatchObject({ ok: false, status: 403 });
		expect(await rowsOf(exercise)).toEqual([]);
	});

	it('retrait sur l’exercice public d’un autre auteur : zéro ligne, notion toujours là → refus', async () => {
		// Public : le prof lit ses rangements, mais ne peut pas les supprimer.
		// (Un exercice qu'il ne lit pas passe pour « déjà retiré » : rien n'est révélé.)
		const exercise = await seedExercise(adminId);
		const pg = await getPostgresClient();
		await pg.query('update public.exercises set is_public = true where id = $1', [exercise]);
		await placeDirectly(exercise, notionA, true, 0);

		const result = await removeExerciseNotion(teacherClient, exercise, notionA);
		expect(result).toMatchObject({ ok: false, status: 403 });
		expect(await rowsOf(exercise)).toEqual([{ node_id: notionA, is_primary: true }]);
	});

	it('rangé sans principale (bascule interrompue) : la relecture répare, la première le devient', async () => {
		const exercise = await seedExercise(teacherId);
		await placeDirectly(exercise, notionA, false, 0);
		await placeDirectly(exercise, notionB, false, 1);

		// Retrait d'une notion absente : rien à retirer, mais la relecture finale répare.
		const result = await removeExerciseNotion(teacherClient, exercise, subnotionB);
		expect(result).toMatchObject({ ok: true });
		expect(await rowsOf(exercise)).toEqual([
			{ node_id: notionA, is_primary: true },
			{ node_id: notionB, is_primary: false }
		]);
	});

	it('ajout sur un exercice rangé sans principale : la notion ajoutée le devient', async () => {
		const exercise = await seedExercise(teacherId);
		await placeDirectly(exercise, notionA, false, 0);

		const result = await addExerciseNotion(teacherClient, exercise, notionB);
		expect(result).toMatchObject({ ok: true });
		expect(await rowsOf(exercise)).toEqual([
			{ node_id: notionA, is_primary: false },
			{ node_id: notionB, is_primary: true }
		]);
	});

	it('liste du prof : `ranked` sur chaque ligne, filtre « non rangées »', async () => {
		const ranked = await seedExercise(teacherId);
		const unranked = await seedExercise(teacherId);
		await addExerciseNotion(teacherClient, ranked, notionA);

		const all = await getTeacherExercises(teacherClient, teacherId, {}, { limit: 100 });
		const flags = new Map((all.data ?? []).map((e) => [e.id, e.ranked]));
		expect(flags.get(ranked)).toBe(true);
		expect(flags.get(unranked)).toBe(false);

		const only = await getTeacherExercises(
			teacherClient,
			teacherId,
			{ unranked: true },
			{ limit: 100 }
		);
		expect(only.error).toBeNull();
		const ids = (only.data ?? []).map((e) => e.id);
		expect(ids).toContain(unranked);
		expect(ids).not.toContain(ranked);
		expect(only.count).toBe(ids.length);
	});
});
