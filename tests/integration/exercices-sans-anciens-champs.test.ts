/**
 * Lectures sans `topic`, `grades` ni `is_primary` (ADR 0058, chantier annales-bac, PR 9a) — base locale requise
 * =============================================================================================================
 *
 * Migration `20261224121005_exercices_sans_anciens_champs`. Chaque exercice du décor porte des anciens
 * champs FAUX : s'ils sont encore lus quelque part, le test tombe.
 *
 * 1. Recherche globale (`resources`) : sous-titre = thèmes choisis, niveaux = calculé + exception.
 * 2. Lien de partage (`get_shared_exercise`) : niveau et thèmes, au visiteur porteur du jeton seul.
 * 3. `get_student_exercises` : niveau calculé + exception.
 * 4. Jointures `EXERCISE_THEME_LINKS` : ordre de la liste, sens de `AB`, sous la RLS de l'élève.
 * 5. Accès inchangé : l'élève et le visiteur ne lisent rien d'un exercice privé.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { getExercise } from '#lib/server/exercises.ts';
import { getExerciseByShareToken } from '#lib/server/exercise-share-tokens.ts';
import { exerciseCapitalPairs } from '#lib/questions/capital-pairs.ts';
import { displayedGrades } from '#lib/exercises/level.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };
const TOKEN = `sanschamps${Date.now().toString(36)}abcdefghijkl`.slice(0, 32);

const service = createServiceRoleClient();
const visitor = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);

// ============================================================================
// VARIABLES
// ============================================================================

let teacher: SupabaseClient<Database>;
let student: SupabaseClient<Database>;
let studentId: string;
let publicId: string;
let privateId: string;
/** Noms dans l'ordre de la liste : un thème d'analyse, puis un de matrices */
let names: { analysis: string; matrices: string };

// ============================================================================
// FONCTIONS
// ============================================================================

async function signedIn(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return client;
}

async function must<T>(q: PromiseLike<{ data: T; error: { message: string } | null }>) {
	const { data, error } = await q;
	if (error) throw new Error(error.message);
	return data as NonNullable<T>;
}

/** Premier thème actif d'un groupe */
async function themeOf(groupKey: string) {
	const [theme] = await must(
		service
			.from('exercise_themes')
			.select('id, name, exercise_theme_groups!inner(key)')
			.eq('exercise_theme_groups.key', groupKey)
			.is('archived_at', null)
			.order('position')
			.limit(1)
	);
	return theme;
}

async function insertExercise(title: string, isPublic: boolean, author: string): Promise<string> {
	const { id } = await must(
		service
			.from('exercises')
			.insert({
				title,
				is_public: isPublic,
				created_by: author,
				category: 'technique',
				extra_grades: ['1_SPE'],
				// Anciens champs, faux exprès
				topic: 'Ancien thème libre',
				grades: ['6']
			})
			.select('id')
			.single()
	);
	await must(
		service.from('exercise_versions').insert({
			exercise_id: id,
			number: 1,
			created_by: author,
			variations: [{ label: 'guided', statement_md: 'É', solution_md: 'S' }]
		})
	);
	return id;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	const prof = await TestData.profile().withRole('teacher').create();
	const eleve = await TestData.profile().withRole('student').create();
	studentId = eleve.id;
	[teacher, student] = await Promise.all([signedIn(prof.email), signedIn(eleve.email)]);

	publicId = await insertExercise('Sans champs ZZ public', true, prof.id);
	privateId = await insertExercise('Sans champs ZZ privé', false, prof.id);
	const [analysis, matrices] = await Promise.all([themeOf('analyse'), themeOf('matrices')]);
	names = { analysis: analysis.name, matrices: matrices.name };
	// Posés dans le désordre : la lecture suit l'ordre de la liste
	await must(
		service.from('exercise_theme_links').insert(
			[publicId, privateId].flatMap((exercise_id) => [
				{ exercise_id, theme_id: matrices.id },
				{ exercise_id, theme_id: analysis.id }
			])
		)
	);
	await must(
		service
			.from('exercise_share_tokens')
			.insert({ exercise_id: privateId, token: TOKEN, created_by: prof.id, is_active: true })
	);
});

afterAll(async () => {
	await service.from('exercises').delete().in('id', [publicId, privateId]);
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('recherche globale', () => {
	it('sous-titre = thèmes choisis, niveaux = « possible aussi en… » (ni l’ancien thème, ni les cochés)', async () => {
		const row = await must(
			teacher.from('resources').select('subtitle, grades').eq('id', publicId).single()
		);
		expect(row).toEqual({
			subtitle: `${names.analysis} · ${names.matrices}`,
			grades: ['1_SPE']
		});
	});

	it('se trouve par son thème, plus par l’ancien ; le filtre suit le nouveau niveau', async () => {
		const ids = async (p_query: string, p_grades?: string[]) =>
			(await must(teacher.rpc('search_resources', { p_query, p_grades, p_limit: 50 }))).map(
				(r) => r.id
			);
		expect(await ids(names.matrices, ['1_SPE'])).toContain(publicId);
		expect(await ids('Ancien thème libre')).toEqual([]);
		expect(await ids('Sans champs ZZ', ['6'])).toEqual([]);
		expect((await ids('Sans champs ZZ', ['1_SPE'])).sort()).toEqual([publicId, privateId].sort());
	});

	it('l’élève ne trouve que l’exercice public', async () => {
		const rows = await must(student.rpc('search_resources', { p_query: 'Sans champs ZZ' }));
		expect(rows.map((r) => r.id)).toEqual([publicId]);
	});
});

describe('lien de partage', () => {
	it('le visiteur porteur du jeton reçoit le niveau et les thèmes', async () => {
		const { data, error } = await getExerciseByShareToken(visitor, TOKEN);
		expect(error).toBeNull();
		expect(data?.id).toBe(privateId);
		expect(displayedGrades(data?.level)).toEqual(['1_SPE']);
		expect(data?.themes).toEqual([
			{ name: names.analysis, group_key: 'analyse' },
			{ name: names.matrices, group_key: 'matrices' }
		]);
	});

	it('jeton inconnu, révoqué ou expiré : rien', async () => {
		expect((await getExerciseByShareToken(visitor, `${TOKEN}x`)).data).toBeNull();
		for (const change of [
			{ is_active: false },
			{ is_active: true, expires_at: '2020-01-01T00:00:00Z' }
		]) {
			await must(service.from('exercise_share_tokens').update(change).eq('token', TOKEN).select());
			expect((await getExerciseByShareToken(visitor, TOKEN)).data).toBeNull();
		}
	});
});

describe('élève', () => {
	it('`get_student_exercises` rend le nouveau niveau', async () => {
		const rows = await must(student.rpc('get_student_exercises', { p_student_id: studentId }));
		expect(rows.find((r) => r.exercise_id === publicId)?.grades).toEqual(['1_SPE']);
		expect(rows.map((r) => r.exercise_id)).not.toContain(privateId);
	});

	it('la lecture d’un exercice public joint ses thèmes : `AB` est un produit', async () => {
		const { data } = await getExercise(student, publicId);
		expect(data?.themes.map((t) => t.name)).toEqual([names.analysis, names.matrices]);
		expect(exerciseCapitalPairs(data?.themes)).toBe('product');
	});

	it('exercice privé : ni l’exercice, ni ses thèmes', async () => {
		const links = await must(
			student.from('exercise_theme_links').select('theme_id').eq('exercise_id', privateId)
		);
		expect(links).toEqual([]);
		expect((await getExercise(student, privateId)).data).toBeNull();
	});
});
