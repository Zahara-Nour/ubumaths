/**
 * L198 : la confirmation de suppression d'un exercice nomme les fiches qui le perdront
 * ====================================================================================
 *
 * Module : src/lib/server/exercises.ts (`worksheetsLosingExercise`), appelé par l'action
 * `deletePreview` de la banque (`dashboard/teacher/contenu/exercices`).
 * Comportement validé par David (2026-12-19, journal docs/wip/ecarts-exercices-2-progress.md,
 * choix (a)) : supprimer un exercice d'une fiche au brouillon ou d'une version en préparation
 * l'en retire (cascade, la base laisse passer) ; la confirmation le dit en nommant ces fiches.
 * Version prête d'une fiche publiée : la base refuse déjà (VF014), le refus nomme la fiche.
 *
 * Aucun accès nouveau : lecture par le client CONNECTÉ du prof (RLS) ; décor posé par `pg`.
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
import { worksheetsLosingExercise } from '#lib/server/exercises.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-l198-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;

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

/** Un exercice du prof et sa version 1 */
async function nouvelExercice(suffixe: string): Promise<{ id: string; version: string }> {
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`${RUN}-${suffixe}`, profId]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	return { id: e.id, version: v.id };
}

/** Fiche au brouillon du prof (sa v1 est créée par la base) ; rend la fiche et sa v1 */
async function ficheBrouillon(titre: string): Promise<{ id: string; v1: string }> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[titre, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	return { id: fiche.id, v1: v1.id };
}

async function citer(
	fiche: string,
	version: string,
	exo: { id: string; version: string }
): Promise<void> {
	await sql(
		`insert into public.worksheet_exercises
		   (worksheet_id, worksheet_version_id, exercise_id, exercise_version_id, position, points)
		 values ($1, $2, $3, $4, 0, 1)`,
		[fiche, version, exo.id, exo.version]
	);
}

/** Publie la fiche (v1 prête) puis ouvre une v2 en préparation ; rend la v2 */
async function publierEtPreparerV2(ficheId: string): Promise<string> {
	await sql(`update public.worksheets set status = 'published' where id = $1`, [ficheId]);
	return (
		await un<{ id: string }>(
			`insert into public.worksheet_versions (worksheet_id, number) values ($1, 2) returning id`,
			[ficheId]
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
	profId = p.id;
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email: p.email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	prof = client;
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
	await pg.end();
});

// ============================================================================
// TESTS
// ============================================================================

describe('L198 — fiches qui perdront l’exercice supprimé', () => {
	it('exercice dans aucune fiche : rien à nommer', async () => {
		const exo = await nouvelExercice('seul');
		const { data, error } = await worksheetsLosingExercise(prof, exo.id);
		expect(error).toBeNull();
		expect(data).toEqual({ drafts: [], preparing: [] });
	});

	it('fiche au brouillon : nommée', async () => {
		const exo = await nouvelExercice('brouillon');
		const fiche = await ficheBrouillon(`${RUN} Fiche brouillon`);
		await citer(fiche.id, fiche.v1, exo);

		const { data } = await worksheetsLosingExercise(prof, exo.id);
		expect(data).toEqual({ drafts: [`${RUN} Fiche brouillon`], preparing: [] });
	});

	it('version en préparation d’une fiche publiée : nommée à part', async () => {
		const exo = await nouvelExercice('preparation');
		const fiche = await ficheBrouillon(`${RUN} Fiche publiée`);
		const v2 = await publierEtPreparerV2(fiche.id);
		await citer(fiche.id, v2, exo);

		const { data } = await worksheetsLosingExercise(prof, exo.id);
		expect(data).toEqual({ drafts: [], preparing: [`${RUN} Fiche publiée`] });
	});

	it('version prête seulement : pas nommée (la base refuse, le refus la nomme)', async () => {
		const exo = await nouvelExercice('prete');
		const fiche = await ficheBrouillon(`${RUN} Fiche prête`);
		await citer(fiche.id, fiche.v1, exo);
		await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);

		const { data } = await worksheetsLosingExercise(prof, exo.id);
		expect(data).toEqual({ drafts: [], preparing: [] });
	});

	it('plusieurs fiches au brouillon : chacune une fois, par ordre alphabétique', async () => {
		const exo = await nouvelExercice('plusieurs');
		const b = await ficheBrouillon(`${RUN} B`);
		const a = await ficheBrouillon(`${RUN} A`);
		await citer(b.id, b.v1, exo);
		await citer(a.id, a.v1, exo);
		await sql(
			`insert into public.worksheet_exercises
			   (worksheet_id, worksheet_version_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, $4, 1, 1)`,
			[a.id, a.v1, exo.id, exo.version]
		);

		const { data } = await worksheetsLosingExercise(prof, exo.id);
		expect(data).toEqual({ drafts: [`${RUN} A`, `${RUN} B`], preparing: [] });
	});
});
