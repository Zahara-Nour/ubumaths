/**
 * Catégorie et format d'un exercice (ADR 0058, PR 1) — base locale requise
 * ============================================================================
 *
 * - Catégorie : « Technique » s'écrit `technique`. Le temps de la transition, la base
 *   accepte encore `automatisme` (le code de prod l'écrit jusqu'au `deploy:prod`) ; le
 *   renommage des lignes et la contrainte réduite aux quatre valeurs viennent ensuite.
 * - Format : `classic` par défaut, `mcq`, `true_false` ; toute autre valeur est refusée.
 *
 * Accès : personne ne gagne ni ne perd d'accès. Le format suit les droits de la ligne
 * (policies d'`exercises` inchangées) : seul l'auteur l'écrit — vérifié avec un élève.
 * La RLS échoue en SILENCE : `.select()` sur chaque écriture, relecture par le service.
 *
 * Doit échouer sans la migration 20261221094543 (colonne `format` absente, `technique`
 * refusée par la contrainte).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	TEST_SERVICE_ROLE_KEY
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type LocalClient = SupabaseClient<Database>;
type ExerciseInsert = Database['public']['Tables']['exercises']['Insert'];

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const clientOptions = { auth: { persistSession: false, autoRefreshToken: false } };

/** Service : décor et relecture seulement, jamais pour une assertion d'accès. */
const service: LocalClient = createClient<Database>(
	SUPABASE_URL,
	TEST_SERVICE_ROLE_KEY,
	clientOptions
);

async function clientFor(email: string): Promise<LocalClient> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, clientOptions);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function stored(exerciseId: string) {
	const { data, error } = await service
		.from('exercises')
		.select('category, format')
		.eq('id', exerciseId)
		.single();
	if (error) throw new Error(`relecture impossible : ${error.message}`);
	return data;
}

describe('exercises.category et exercises.format', () => {
	let teacherId: string;
	let teacher: LocalClient;
	let student: LocalClient;

	/** Un exercice créé par le prof lui-même (policy d'INSERT réelle). */
	async function insertByTeacher(fields: Partial<ExerciseInsert>) {
		return teacher
			.from('exercises')
			.insert({
				created_by: teacherId,
				category: 'application',
				title: 'Exercice de test',
				is_public: true,
				...fields
			})
			.select('id, category, format')
			.single();
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacherProfile = await TestData.profile().withRole('teacher').create();
		const studentProfile = await TestData.profile().withRole('student').create();
		teacherId = teacherProfile.id;
		teacher = await clientFor(teacherProfile.email);
		student = await clientFor(studentProfile.email);
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('accepte la catégorie « technique »', async () => {
		const { data, error } = await insertByTeacher({ category: 'technique' });
		expect(error).toBeNull();
		expect(data?.category).toBe('technique');
	});

	it.each(['application', 'synthese', 'recherche'])('accepte la catégorie « %s »', async (c) => {
		const { error } = await insertByTeacher({ category: c });
		expect(error).toBeNull();
	});

	// Après le renommage des lignes (PR 1 bis), plus aucune ancienne valeur n'entre en base
	it.each([
		'automatisme',
		'adaptation',
		'tache_complexe',
		'situation_probleme',
		'challenge',
		'mission'
	])('refuse l’ancienne catégorie « %s »', async (c) => {
		const { error } = await insertByTeacher({ category: c });
		expect(error?.code).toBe('23514');
	});

	it('refuse une catégorie inconnue', async () => {
		const { error } = await insertByTeacher({ category: 'facile' });
		expect(error?.code).toBe('23514');
	});

	it('un exercice sans format est « classic »', async () => {
		const { data, error } = await insertByTeacher({});
		expect(error).toBeNull();
		expect(data?.format).toBe('classic');
	});

	it.each(['mcq', 'true_false'])('accepte le format « %s »', async (f) => {
		const { data, error } = await insertByTeacher({ format: f });
		expect(error).toBeNull();
		expect(data?.format).toBe(f);
	});

	it('refuse un format inconnu', async () => {
		const { error } = await insertByTeacher({ format: 'qcm' });
		expect(error?.code).toBe('23514');
	});

	it('l’auteur change le format', async () => {
		const { data: created } = await insertByTeacher({});
		const { data, error } = await teacher
			.from('exercises')
			.update({ format: 'mcq' })
			.eq('id', created!.id)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect((await stored(created!.id)).format).toBe('mcq');
	});

	it('un élève ne change pas le format (zéro ligne, rien ne bouge)', async () => {
		const { data: created } = await insertByTeacher({});
		const { data } = await student
			.from('exercises')
			.update({ format: 'true_false' })
			.eq('id', created!.id)
			.select('id');
		expect(data ?? []).toHaveLength(0);
		expect((await stored(created!.id)).format).toBe('classic');
	});

	describe('par save_exercise_with_version (chemin de l’éditeur)', () => {
		/** Exercice du prof avec une première version, comme après la création dans l'éditeur. */
		async function exerciseWithVersion(): Promise<string> {
			const { data: created } = await insertByTeacher({});
			const { error } = await service.from('exercise_versions').insert({
				exercise_id: created!.id,
				number: 1,
				created_by: teacherId,
				variations: [{ label: 'default', statement_md: 'Q', solution_md: 'R' }] as never
			});
			if (error) throw new Error(`version impossible : ${error.message}`);
			return created!.id;
		}

		it('l’auteur change le format et la catégorie', async () => {
			const id = await exerciseWithVersion();
			const { error } = await teacher.rpc('save_exercise_with_version', {
				p_exercise_id: id,
				p_identity: { format: 'true_false', category: 'technique' },
				p_content: {}
			});
			expect(error).toBeNull();
			expect(await stored(id)).toEqual({ category: 'technique', format: 'true_false' });
		});

		it('un format inconnu est refusé, rien ne bouge', async () => {
			const id = await exerciseWithVersion();
			const { error } = await teacher.rpc('save_exercise_with_version', {
				p_exercise_id: id,
				p_identity: { format: 'qcm' },
				p_content: {}
			});
			expect(error?.code).toBe('23514');
			expect((await stored(id)).format).toBe('classic');
		});

		it('un élève ne change pas le format', async () => {
			const id = await exerciseWithVersion();
			await student.rpc('save_exercise_with_version', {
				p_exercise_id: id,
				p_identity: { format: 'mcq' },
				p_content: {}
			});
			expect((await stored(id)).format).toBe('classic');
		});
	});
});
