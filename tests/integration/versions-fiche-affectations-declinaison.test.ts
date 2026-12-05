/**
 * Déclinaison d'une affectation, par les routes — (Supabase local requis)
 * =======================================================================
 *
 * ADR 0050 point 11, chantier versions-fiches, PR 2c-2 (Q31). Aucune migration : la colonne
 * `worksheet_assignments.worksheet_track_id` et sa clé composée (même fiche, B14) viennent de la 2a.
 *
 * Ce que le test prouve :
 * 1. POST : sans déclinaison, la principale ; une déclinaison de la fiche, écrite ; une
 *    déclinaison d'une autre fiche ou inconnue, 400 et rien d'écrit.
 * 2. PATCH : changer de déclinaison, seule ou avec la version (une seule requête) ; une
 *    déclinaison d'une autre fiche, 400 et rien d'écrit.
 *
 * Décor par `pg` (superutilisateur) ; appels du prof par un client CONNECTÉ.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { POST as postAssignment } from '../../src/routes/api/worksheets/[id]/assignments/+server';
import { PATCH as patchAssignment } from '../../src/routes/api/worksheets/assignments/[assignmentId]/+server';

// ============================================================================
// TYPES
// ============================================================================

interface Fiche {
	id: string;
	v1: string;
	principale: string;
}

interface Reponse {
	status: number;
	body: Record<string, unknown>;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-affectation-declinaison-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let classeId: string;
let autreClasseId: string;
let exo: { id: string; version: string };

// ============================================================================
// FONCTIONS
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

async function connecte(email: string): Promise<SupabaseClient> {
	const client = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function nouvelExercice(): Promise<{ id: string; version: string }> {
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[RUN, profId]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	return { id: e.id, version: v.id };
}

/** Une fiche publiée à une ligne ; sa v1 et sa déclinaison principale */
async function nouvelleFiche(): Promise<Fiche> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'published', $2) returning id`,
		[RUN, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const principale = await un<{ id: string }>(
		'select id from public.worksheet_tracks where worksheet_id = $1 and is_main',
		[fiche.id]
	);
	await sql(
		`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
		 values ($1, $2, $3, 0, 2)`,
		[fiche.id, exo.id, exo.version]
	);
	return { id: fiche.id, v1: v1.id, principale: principale.id };
}

async function nouvelleDeclinaison(ficheId: string, nom: string): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.worksheet_tracks (worksheet_id, name, position)
			 values ($1, $2, 1) returning id`,
			[ficheId, nom]
		)
	).id;
}

/** « Nouvelle version » par le prof connecté, marquée prête */
async function nouvelleVersionPrete(ficheId: string): Promise<string> {
	const { data, error } = await prof
		.rpc('create_worksheet_version', { p_worksheet_id: ficheId })
		.single();
	if (error || !data) throw new Error(`nouvelle version impossible : ${error?.message}`);
	const id = (data as { id: string }).id;
	await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [id]);
	return id;
}

async function affectationDe(
	id: string
): Promise<{ worksheet_version_id: string; worksheet_track_id: string }> {
	return un(
		'select worksheet_version_id, worksheet_track_id from public.worksheet_assignments where id = $1',
		[id]
	);
}

async function nombreAffectations(ficheId: string): Promise<number> {
	return (
		await un<{ n: number }>(
			'select count(*)::int as n from public.worksheet_assignments where worksheet_id = $1',
			[ficheId]
		)
	).n;
}

/** Appelle une route en prof connecté ; une erreur levée (`error(…)`) devient sa réponse */
async function appel(
	route: (event: never) => Response | Promise<Response>,
	params: Record<string, string>,
	options: { query?: string; body?: unknown; method?: string } = {}
): Promise<Reponse> {
	const user = { id: profId } as User;
	const locals = {
		supabase: prof as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
	const url = new URL(`http://localhost/test${options.query ?? ''}`);
	const request = new Request(url, {
		method: options.method ?? (options.body === undefined ? 'GET' : 'POST'),
		...(options.body === undefined ? {} : { body: JSON.stringify(options.body) })
	});
	try {
		const response = await route({ locals, params, url, request } as never);
		return { status: response.status, body: (await response.json()) as Record<string, unknown> };
	} catch (thrown) {
		const e = thrown as { status?: number; body?: { message?: string } };
		if (typeof e.status !== 'number') throw thrown;
		return { status: e.status, body: { message: e.body?.message ?? '' } };
	}
}

function corps(extra: Record<string, unknown> = {}): Record<string, unknown> {
	return { class_ids: [classeId], ...extra };
}

function idDe(reponse: Reponse): string {
	return (reponse.body.assignment as { id: string }).id;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const s = await TestData.profile().withRole('student').create();
	profId = p.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2)', [
		classeId,
		s.id
	]);
	autreClasseId = ((await TestData.class().create()) as { id: string }).id;
	exo = await nouvelExercice();
	prof = await connecte(p.email);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. POST
// ============================================================================

describe('POST : choisir la déclinaison d’une affectation neuve', () => {
	it('sans déclinaison : la principale', async () => {
		const fiche = await nouvelleFiche();
		await nouvelleDeclinaison(fiche.id, 'Soutien');

		const r = await appel(postAssignment, { id: fiche.id }, { body: corps() });
		expect(r.status).toBe(200);
		expect((await affectationDe(idDe(r))).worksheet_track_id).toBe(fiche.principale);
	});

	it('une déclinaison de la fiche : écrite, et rendue par la route', async () => {
		const fiche = await nouvelleFiche();
		const soutien = await nouvelleDeclinaison(fiche.id, 'Soutien');

		const r = await appel(
			postAssignment,
			{ id: fiche.id },
			{ body: corps({ worksheet_track_id: soutien }) }
		);
		expect(r.status).toBe(200);
		expect((r.body.assignment as { worksheet_track_id: string }).worksheet_track_id).toBe(soutien);
		expect((await affectationDe(idDe(r))).worksheet_track_id).toBe(soutien);
	});

	it('une déclinaison d’une autre fiche, ou inconnue : 400, rien d’écrit', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		const etrangere = await nouvelleDeclinaison(autre.id, 'Soutien');

		const r = await appel(
			postAssignment,
			{ id: fiche.id },
			{ body: corps({ worksheet_track_id: etrangere }) }
		);
		expect(r.status).toBe(400);
		expect(r.body.message).toMatch(/déclinaison/);

		const inconnue = await appel(
			postAssignment,
			{ id: fiche.id },
			{ body: corps({ worksheet_track_id: crypto.randomUUID() }) }
		);
		expect(inconnue.status).toBe(400);
		expect(await nombreAffectations(fiche.id)).toBe(0);
	});
});

// ============================================================================
// 2. PATCH
// ============================================================================

describe('PATCH : changer la déclinaison d’une affectation', () => {
	it('déclinaison seule, puis retour à la principale', async () => {
		const fiche = await nouvelleFiche();
		const soutien = await nouvelleDeclinaison(fiche.id, 'Soutien');
		const affectation = idDe(await appel(postAssignment, { id: fiche.id }, { body: corps() }));
		const patch = (track: string): Promise<Reponse> =>
			appel(
				patchAssignment,
				{ assignmentId: affectation },
				{ body: { worksheet_track_id: track }, method: 'PATCH' }
			);

		expect((await patch(soutien)).status).toBe(200);
		expect((await affectationDe(affectation)).worksheet_track_id).toBe(soutien);

		expect((await patch(fiche.principale)).status).toBe(200);
		expect((await affectationDe(affectation)).worksheet_track_id).toBe(fiche.principale);
	});

	it('version et déclinaison dans la même requête (une seule confirmation, Q31)', async () => {
		const fiche = await nouvelleFiche();
		const soutien = await nouvelleDeclinaison(fiche.id, 'Soutien');
		const affectation = idDe(
			await appel(
				postAssignment,
				{ id: fiche.id },
				{ body: corps({ worksheet_version_id: fiche.v1 }) }
			)
		);
		const v2 = await nouvelleVersionPrete(fiche.id);

		const r = await appel(
			patchAssignment,
			{ assignmentId: affectation },
			{ body: { worksheet_version_id: v2, worksheet_track_id: soutien }, method: 'PATCH' }
		);
		expect(r.status).toBe(200);
		expect(await affectationDe(affectation)).toEqual({
			worksheet_version_id: v2,
			worksheet_track_id: soutien
		});
	});

	it('une déclinaison d’une autre fiche : 400, rien d’écrit (version et classes comprises)', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		const etrangere = await nouvelleDeclinaison(autre.id, 'Soutien');
		const affectation = idDe(
			await appel(
				postAssignment,
				{ id: fiche.id },
				{ body: corps({ worksheet_version_id: fiche.v1 }) }
			)
		);
		const v2 = await nouvelleVersionPrete(fiche.id);

		const r = await appel(
			patchAssignment,
			{ assignmentId: affectation },
			{
				body: {
					worksheet_version_id: v2,
					worksheet_track_id: etrangere,
					class_ids: [autreClasseId]
				},
				method: 'PATCH'
			}
		);
		expect(r.status).toBe(400);
		expect(await affectationDe(affectation)).toEqual({
			worksheet_version_id: fiche.v1,
			worksheet_track_id: fiche.principale
		});
		// Refus avant toute écriture : les classes de l'affectation n'ont pas bougé
		const classes = await sql<{ class_id: string }>(
			'select class_id from public.worksheet_assignment_classes where assignment_id = $1',
			[affectation]
		);
		expect(classes.map((c) => c.class_id)).toEqual([classeId]);
	});
});
