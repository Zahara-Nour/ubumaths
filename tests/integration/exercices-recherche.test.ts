/**
 * L222 : recherche de la banque d'exercices (base locale)
 * ================================================================================
 *
 * Module : src/lib/server/exercises.ts (`getTeacherExercises`, `getExercises`), appelé par la
 * banque du prof (`?search=…`) et par GET /api/exercises.
 * Comportement validé par David (2026-12-19, journal docs/wip/ecarts-exercices-3-progress.md) :
 * la recherche trouve les exercices dont le titre ou la source CONTIENT le texte tapé, sans
 * tenir compte des majuscules ni des accents (« equation » trouve « Équation »). Avant : 500,
 * « column exercises.to_tsvector does not exist ».
 *
 * Aucun accès nouveau : client CONNECTÉ du prof (RLS) ; le décor est posé par `pg`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { getExercises, getTeacherExercises } from '#lib/server/exercises.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;

// ============================================================================
// FUNCTIONS
// ============================================================================

async function exercice(title: string, source: string | null = null): Promise<void> {
	const { rows } = await pg.query<{ id: string }>(
		`insert into public.exercises (title, source, category, created_by, is_public)
		 values ($1, $2, 'automatisme', $3, true) returning id`,
		[title, source, profId]
	);
	// La banque ne montre que les exercices qui ont une version
	await pg.query(
		`insert into public.exercise_versions (exercise_id, number, created_by) values ($1, 1, $2)`,
		[rows[0].id, profId]
	);
}

async function titresDuProf(search: string): Promise<string[]> {
	const r = await getTeacherExercises(prof, profId, { search });
	expect(r.error).toBeNull();
	return (r.data ?? []).map((e) => e.title ?? '').sort();
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	profId = p.id;
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email: p.email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	prof = client;

	await exercice('Équation du second degré');
	await exercice('Théorème de Pythagore', 'Manuel Sésamath 4e');
	await exercice('Fractions et pourcentages');
	await exercice('Réduction de 100 %');
	await exercice('Dériver x^2');
});

afterAll(async () => {
	await pg.query('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
	await pg.end();
});

// ============================================================================
// TESTS
// ============================================================================

describe('L222 — recherche de la banque d’exercices', () => {
	it('« equation » trouve « Équation du second degré » (accents et majuscules ignorés)', async () => {
		expect(await titresDuProf('equation')).toEqual(['Équation du second degré']);
	});

	it('un morceau de mot suffit : « pythag » trouve le théorème', async () => {
		expect(await titresDuProf('pythag')).toEqual(['Théorème de Pythagore']);
	});

	it('la source compte aussi : « sesamath » trouve l’exercice du manuel', async () => {
		expect(await titresDuProf('sesamath')).toEqual(['Théorème de Pythagore']);
	});

	it('« % » est cherché tel quel, pas comme joker', async () => {
		expect(await titresDuProf('100 %')).toEqual(['Réduction de 100 %']);
		expect(await titresDuProf('%')).toEqual(['Réduction de 100 %']);
	});

	it('« x^2 » trouve « Dériver x^2 »', async () => {
		expect(await titresDuProf('x^2')).toEqual(['Dériver x^2']);
	});

	it('aucun résultat : liste vide, pas d’erreur', async () => {
		expect(await titresDuProf('trigonométrie')).toEqual([]);
	});

	it('GET /api/exercises (getExercises) cherche de la même façon', async () => {
		const r = await getExercises(prof, { search: 'ÉQUATION' });
		expect(r.error).toBeNull();
		expect((r.data ?? []).map((e) => e.title)).toContain('Équation du second degré');
	});
});
