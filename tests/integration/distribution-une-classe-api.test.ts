/**
 * Distribuer une fiche : une distribution par classe cochée, ou une pour des élèves choisis
 * (ADR 0054, points 4 et 5 ; nécessite une base locale)
 * ========================================================================================
 *
 * Les routes du prof, appelées avec sa vraie session :
 * - POST /api/worksheets/[id]/assignments : plusieurs classes cochées → une distribution par
 *   classe, mêmes réglages ; une classe ET des élèves → 400 ;
 * - PATCH /api/worksheets/assignments/[assignmentId] : une classe au plus ; passer d'une classe à
 *   des élèves choisis (et retour) est permis ;
 * - ajouter des élèves à une distribution qui vise une classe → 400 (pas un 500).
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
import { POST as postStudents } from '../../src/routes/api/worksheets/assignments/[assignmentId]/students/+server';
import { POST as postStudentsOfWorksheet } from '../../src/routes/api/worksheets/[id]/assignments/[assignmentId]/students/+server';

// ============================================================================
// TYPES
// ============================================================================

interface Reponse {
	status: number;
	body: Record<string, unknown>;
}

interface Cibles {
	classes: string[];
	eleves: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-une-classe-api-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let ficheId: string;
let classeA: string;
let classeB: string;
let classeC: string;
let eleveHorsClasse: string;
let classeFermee: string;

// ============================================================================
// FONCTIONS
// ============================================================================

async function sql<T = Record<string, unknown>>(
	query: string,
	params: unknown[] = []
): Promise<T[]> {
	return (await pg.query(query, params)).rows as T[];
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

/** Appelle une route en prof connecté ; une erreur levée (`error(…)`) devient sa réponse */
async function appel(
	route: (event: never) => Response | Promise<Response>,
	params: Record<string, string>,
	body: unknown,
	method = 'POST'
): Promise<Reponse> {
	const user = { id: profId } as User;
	const locals = {
		supabase: prof as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
	const url = new URL('http://localhost/test');
	const request = new Request(url, { method, body: JSON.stringify(body) });
	try {
		const response = await route({ locals, params, url, request } as never);
		return { status: response.status, body: (await response.json()) as Record<string, unknown> };
	} catch (thrown) {
		const e = thrown as { status?: number; body?: { message?: string } };
		if (typeof e.status !== 'number') throw thrown;
		return { status: e.status, body: { message: e.body?.message ?? '' } };
	}
}

/** Les distributions de la fiche, avec leurs classes et leurs élèves choisis */
async function distributions(): Promise<Map<string, Cibles & { guidage: string; titre: string }>> {
	const lignes = await sql<{
		id: string;
		guidance_level: string;
		title: string | null;
		classes: string[] | null;
		eleves: string[] | null;
	}>(
		`select wa.id, wa.guidance_level, wa.title,
			(select array_agg(class_id) from public.worksheet_assignment_classes where assignment_id = wa.id) classes,
			(select array_agg(student_id) from public.worksheet_assignment_students where assignment_id = wa.id) eleves
		 from public.worksheet_assignments wa where wa.worksheet_id = $1 and wa.status = 'active'`,
		[ficheId]
	);
	return new Map(
		lignes.map((l) => [
			l.id,
			{
				classes: l.classes ?? [],
				eleves: l.eleves ?? [],
				guidage: l.guidance_level,
				titre: l.title ?? ''
			}
		])
	);
}

async function viderDistributions(): Promise<void> {
	await sql('delete from public.worksheet_assignments where worksheet_id = $1', [ficheId]);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	profId = p.id;
	classeA = ((await TestData.class().withName('4e A api ZZ').create()) as { id: string }).id;
	classeB = ((await TestData.class().withName('4e B api ZZ').create()) as { id: string }).id;
	classeC = ((await TestData.class().withName('4e C api ZZ').create()) as { id: string }).id;
	eleveHorsClasse = (await TestData.profile().withRole('student').create()).id;
	classeFermee = (
		(await TestData.class().withName('4e D fermée ZZ').archived().create()) as { id: string }
	).id;

	const [fiche] = await sql<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'published', $2) returning id`,
		[RUN, profId]
	);
	ficheId = fiche.id;
	await sql(`update public.worksheet_versions set status = 'ready' where worksheet_id = $1`, [
		ficheId
	]);

	prof = await connecte(p.email);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('POST : distribuer', () => {
	it('trois classes cochées → trois distributions, une classe chacune, mêmes réglages', async () => {
		await viderDistributions();
		const r = await appel(
			postAssignment,
			{ id: ficheId },
			{
				class_ids: [classeA, classeB, classeC],
				title: 'Fiche du lundi',
				guidance_level: 'autonomous'
			}
		);
		expect(r.status).toBe(200);
		expect(r.body.assignments).toHaveLength(3);

		const toutes = [...(await distributions()).values()];
		expect(toutes).toHaveLength(3);
		expect(toutes.map((d) => d.classes).sort()).toEqual([[classeA], [classeB], [classeC]].sort());
		for (const d of toutes) {
			expect(d.eleves).toEqual([]);
			expect(d.guidage).toBe('autonomous');
			expect(d.titre).toBe('Fiche du lundi');
		}
	});

	it('une classe → une distribution', async () => {
		await viderDistributions();
		const r = await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		expect(r.status).toBe(200);
		expect([...(await distributions()).values()].map((d) => d.classes)).toEqual([[classeA]]);
	});

	it('des élèves choisis → une distribution, sans classe', async () => {
		await viderDistributions();
		const r = await appel(postAssignment, { id: ficheId }, { student_ids: [eleveHorsClasse] });
		expect(r.status).toBe(200);
		const toutes = [...(await distributions()).values()];
		expect(toutes).toHaveLength(1);
		expect(toutes[0]).toMatchObject({ classes: [], eleves: [eleveHorsClasse] });
	});

	it('une classe ET des élèves → 400, rien de créé', async () => {
		await viderDistributions();
		const r = await appel(
			postAssignment,
			{ id: ficheId },
			{
				class_ids: [classeA],
				student_ids: [eleveHorsClasse]
			}
		);
		expect(r.status).toBe(400);
		expect((await distributions()).size).toBe(0);
	});
});

describe('POST : cas limites', () => {
	it('une classe cochée deux fois → une seule distribution', async () => {
		await viderDistributions();
		const r = await appel(postAssignment, { id: ficheId }, { class_ids: [classeA, classeA] });
		expect(r.status).toBe(200);
		expect([...(await distributions()).values()].map((d) => d.classes)).toEqual([[classeA]]);
	});

	it('statut brouillon demandé → deux brouillons, aucun activé', async () => {
		await viderDistributions();
		const r = await appel(
			postAssignment,
			{ id: ficheId },
			{
				class_ids: [classeA, classeB],
				status: 'draft'
			}
		);
		expect(r.status).toBe(200);
		const statuts = await sql<{ status: string }>(
			'select status from public.worksheet_assignments where worksheet_id = $1',
			[ficheId]
		);
		expect(statuts.map((l) => l.status)).toEqual(['draft', 'draft']);
	});
});

describe('PATCH : modifier les destinataires', () => {
	it('deux classes → 400', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(
			patchAssignment,
			{ assignmentId: id },
			{ class_ids: [classeA, classeB] },
			'PATCH'
		);
		expect(r.status).toBe(400);
		expect((await distributions()).get(id)?.classes).toEqual([classeA]);
	});

	it('une classe ET des élèves → 400', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(
			patchAssignment,
			{ assignmentId: id },
			{ class_ids: [classeA], student_ids: [eleveHorsClasse] },
			'PATCH'
		);
		expect(r.status).toBe(400);
		expect((await distributions()).get(id)).toMatchObject({ classes: [classeA], eleves: [] });
	});

	it('vers une classe fermée → 400, comme au POST', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(
			patchAssignment,
			{ assignmentId: id },
			{ class_ids: [classeFermee] },
			'PATCH'
		);
		expect(r.status).toBe(400);
		expect((await distributions()).get(id)?.classes).toEqual([classeA]);
	});

	it('changer de classe', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(patchAssignment, { assignmentId: id }, { class_ids: [classeB] }, 'PATCH');
		expect(r.status).toBe(200);
		expect((await distributions()).get(id)?.classes).toEqual([classeB]);
	});

	it('passer d’une classe à des élèves choisis', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(
			patchAssignment,
			{ assignmentId: id },
			{ class_ids: [], student_ids: [eleveHorsClasse] },
			'PATCH'
		);
		expect(r.status).toBe(200);
		expect((await distributions()).get(id)).toMatchObject({
			classes: [],
			eleves: [eleveHorsClasse]
		});
	});

	it('passer d’élèves choisis à une classe', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { student_ids: [eleveHorsClasse] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(
			patchAssignment,
			{ assignmentId: id },
			{ class_ids: [classeA], student_ids: [] },
			'PATCH'
		);
		expect(r.status).toBe(200);
		expect((await distributions()).get(id)).toMatchObject({ classes: [classeA], eleves: [] });
	});
});

describe('ajouter des élèves à une distribution qui vise une classe', () => {
	it('POST …/assignments/[assignmentId]/students → 400', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(postStudents, { assignmentId: id }, { student_ids: [eleveHorsClasse] });
		expect(r.status).toBe(400);
		expect((await distributions()).get(id)?.eleves).toEqual([]);
	});

	it('POST /api/worksheets/[id]/assignments/[assignmentId]/students → 400', async () => {
		await viderDistributions();
		await appel(postAssignment, { id: ficheId }, { class_ids: [classeA] });
		const [id] = [...(await distributions()).keys()];
		const r = await appel(
			postStudentsOfWorksheet,
			{ id: ficheId, assignmentId: id },
			{ student_ids: [eleveHorsClasse] }
		);
		expect(r.status).toBe(400);
		expect((await distributions()).get(id)?.eleves).toEqual([]);
	});
});
