/**
 * Lignes et sections d'une fiche : plus de branche « collègue » (M68) — (Supabase local requis)
 * ============================================================================================
 *
 * Migration `20261218061845_fiche_policies_sans_collegue`. La branche « fiche publiée, prof du
 * même établissement » des policies de lecture de `worksheet_exercises` et `worksheet_sections`
 * était morte deux fois : la policy de `worksheets` ne montre au prof que ses fiches, et la base
 * n'admet qu'un compte prof (invariant mono-professeur) : un « collègue prof » ne peut même pas
 * être créé. Elle est retirée.
 *
 * Ce que le test prouve :
 * 1. Les deux policies ne portent plus la branche (rouge sans la migration).
 * 2. Accès inchangés : l'auteur et l'admin lisent la ligne et la section de la fiche publiée.
 *    L'élève (sa version, sa déclinaison) : `versions-fiche-socle.test.ts`, joué avec cette migration.
 * 3. Le rollback écrit en commentaire remet la branche (l'état d'avant la porte : preuve que le
 *    test 1 est rouge sans la migration).
 *
 * Décor écrit par `pg` (superutilisateur) ; chaque lecture par un client CONNECTÉ (la RLS échoue
 * en silence : chaque refus est vérifié sur les lignes rendues).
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
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261218061845_fiche_policies_sans_collegue.sql';
const POLICIES = [
	{ table: 'worksheet_exercises', name: 'Users can view worksheet exercises' },
	{ table: 'worksheet_sections', name: 'Users can view worksheet sections' }
];

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-m68-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let auteur: SupabaseClient;
let admin: SupabaseClient;
let ecoleId: string;
let ficheId: string;
let sectionId: string;
let ligneId: string;

// ============================================================================
// FONCTIONS
// ============================================================================

async function un<T = Record<string, unknown>>(query: string, params: unknown[] = []): Promise<T> {
	const { rows } = await pg.query(query, params);
	expect(rows).toHaveLength(1);
	return rows[0] as T;
}

async function connecte(email: string): Promise<SupabaseClient> {
	const client = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function idsLus(client: SupabaseClient, table: string, id: string): Promise<string[]> {
	const { data, error } = await client.from(table).select('id').eq('id', id);
	expect(error).toBeNull();
	return ((data ?? []) as { id: string }[]).map((r) => r.id);
}

/** Texte de la clause `using` des deux policies */
async function clauses(): Promise<string[]> {
	const { rows } = await pg.query<{ qual: string }>(
		`select qual from pg_policies
		 where schemaname = 'public' and tablename = $1 and policyname = $2`,
		[POLICIES[0].table, POLICIES[0].name]
	);
	const { rows: sections } = await pg.query<{ qual: string }>(
		`select qual from pg_policies
		 where schemaname = 'public' and tablename = $1 and policyname = $2`,
		[POLICIES[1].table, POLICIES[1].name]
	);
	expect(rows).toHaveLength(1);
	expect(sections).toHaveLength(1);
	return [rows[0].qual, sections[0].qual];
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	pg = await getPostgresClient();
	const profA = await TestData.profile().withRole('teacher').create();
	const compteAdmin = await TestData.profile().withRole('admin').create();
	ecoleId = (
		await un<{ id: string }>(
			`insert into public.schools (name, city, country) values ($1, 'Ville ZZ', 'France') returning id`,
			[RUN]
		)
	).id;
	await pg.query(`update public.profiles set school_id = $1 where id = $2`, [ecoleId, profA.id]);

	const exo = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[RUN, profA.id]
	);
	const version = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[exo.id, profA.id]
	);
	ficheId = (
		await un<{ id: string }>(
			`insert into public.worksheets (title, type, status, created_by)
			 values ($1, 'worksheet', 'published', $2) returning id`,
			[RUN, profA.id]
		)
	).id;
	// Version, référence fixe : posées par la base (v1 de la fiche)
	sectionId = (
		await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, title, position)
			 values ($1, 'Partie A', 0) returning id`,
			[ficheId]
		)
	).id;
	ligneId = (
		await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position)
			 values ($1, $2, $3, $4, 0) returning id`,
			[ficheId, sectionId, exo.id, version.id]
		)
	).id;

	auteur = await connecte(profA.email);
	admin = await connecte(compteAdmin.email);
}, 60_000);

afterAll(async () => {
	await pg.query(`delete from public.worksheets where id = $1`, [ficheId]).catch(() => undefined);
	await pg.query(`delete from public.exercises where title = $1`, [RUN]).catch(() => undefined);
	await cleanupAllTestData();
	await pg.query(`delete from public.schools where id = $1`, [ecoleId]).catch(() => undefined);
});

// ============================================================================
// TESTS
// ============================================================================

describe('M68 : lignes et sections d’une fiche, plus de branche « collègue »', () => {
	it('les deux policies ne portent plus la branche « même établissement »', async () => {
		for (const qual of await clauses()) {
			expect(qual).not.toContain('school_id');
			expect(qual).toContain('created_by = auth.uid()');
		}
	});

	it('l’auteur et l’admin lisent la ligne et la section de la fiche publiée', async () => {
		for (const lecteur of [auteur, admin]) {
			expect(await idsLus(lecteur, 'worksheet_exercises', ligneId)).toEqual([ligneId]);
			expect(await idsLus(lecteur, 'worksheet_sections', sectionId)).toEqual([sectionId]);
		}
	});

	it('le rollback écrit en commentaire remet la branche', async () => {
		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			for (const qual of await clauses()) expect(qual).toContain('school_id');
		} finally {
			await pg.query('rollback');
		}
		for (const qual of await clauses()) expect(qual).not.toContain('school_id');
	});
});
