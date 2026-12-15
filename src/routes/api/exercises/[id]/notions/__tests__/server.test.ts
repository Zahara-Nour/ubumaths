/**
 * /api/exercises/[id]/notions (D41) : entrées validées, auteur seul, réponse `{ notions }`.
 * Les règles de la base (branche, point coché, RLS) sont prouvées par
 * tests/integration/exercice-notions.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { error } from '@sveltejs/kit';
import { createFakeSupabase, type Call } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const TEACHER_ID = '11111111-1111-4111-8111-111111111111';
const auth = vi.hoisted(() => ({ requireRole: vi.fn() }));
vi.mock('#lib/server/middleware/auth.ts', () => auth);

import { DELETE, PATCH, POST } from '../+server';

// ============================================================================
// Constantes
// ============================================================================

const EXERCISE_ID = '22222222-2222-4222-8222-222222222222';
const NODE_ID = '33333333-3333-4333-8333-333333333333';

// ============================================================================
// Fonctions
// ============================================================================

function fakeWith(author: string | null, notions: unknown[] = []) {
	return createFakeSupabase((table: string, calls: Call[]) => {
		if (table === 'exercises') return { data: author ? { created_by: author } : null };
		const methods = calls.map((c) => c.method);
		if (methods.includes('insert') || methods.includes('delete') || methods.includes('update')) {
			return { data: [{ node_id: NODE_ID, is_primary: true, position: 0 }] };
		}
		return { data: notions };
	});
}

function post(fake: ReturnType<typeof fakeWith>, body: unknown, id = EXERCISE_ID) {
	const request = new Request('http://localhost', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ params: { id }, request, locals: { supabase: fake.client } } as never);
}

// ============================================================================
// Tests
// ============================================================================

beforeEach(() => {
	auth.requireRole.mockReset();
	auth.requireRole.mockResolvedValue({ user: { id: TEACHER_ID } });
});

describe('POST /api/exercises/[id]/notions', () => {
	it('pas prof (élève, admin) : 403 de `requireRole`, rien lu ni écrit', async () => {
		auth.requireRole.mockImplementation(async () => {
			error(403, 'Accès refusé');
		});
		const fake = fakeWith(TEACHER_ID);
		await expect(post(fake, { node_id: NODE_ID })).rejects.toMatchObject({ status: 403 });
		expect(auth.requireRole).toHaveBeenCalledWith(expect.anything(), 'teacher');
		expect(fake.on('exercises')).toEqual([]);
		expect(fake.on('exercise_classifications')).toEqual([]);
	});

	it('auteur, notion valide : 200 et la liste à jour', async () => {
		const fake = fakeWith(TEACHER_ID);
		const response = await post(fake, { node_id: NODE_ID });
		expect(response.status).toBe(200);
		const inserted = fake
			.on('exercise_classifications')
			.flatMap((q) => q.calls)
			.find((c) => c.method === 'insert');
		expect(inserted?.args[0]).toEqual({
			exercise_id: EXERCISE_ID,
			node_id: NODE_ID,
			is_primary: true,
			position: 0
		});
	});

	it.each([
		['corps illisible', 'pas du json'],
		['node_id absent', {}],
		['node_id qui n’est pas un UUID', { node_id: 'x' }],
		['champ en trop', { node_id: NODE_ID, is_primary: true }]
	])('%s : 400, rien d’écrit', async (_label, body) => {
		const fake = fakeWith(TEACHER_ID);
		const response = await post(fake, body);
		expect(response.status).toBe(400);
		expect(fake.on('exercise_classifications')).toEqual([]);
	});

	it('identifiant d’exercice invalide : 400', async () => {
		const response = await post(fakeWith(TEACHER_ID), { node_id: NODE_ID }, 'abc');
		expect(response.status).toBe(400);
	});

	it('exercice introuvable : 404', async () => {
		const response = await post(fakeWith(null), { node_id: NODE_ID });
		expect(response.status).toBe(404);
	});

	it('exercice d’un autre auteur : 403, rien d’écrit', async () => {
		const fake = fakeWith('44444444-4444-4444-8444-444444444444');
		const response = await post(fake, { node_id: NODE_ID });
		expect(response.status).toBe(403);
		expect(fake.on('exercise_classifications')).toEqual([]);
	});
});

describe('PATCH et DELETE /api/exercises/[id]/notions', () => {
	it('PATCH sur une notion absente de l’exercice : 404', async () => {
		const fake = fakeWith(TEACHER_ID, []);
		const request = new Request('http://localhost', {
			method: 'PATCH',
			body: JSON.stringify({ node_id: NODE_ID })
		});
		const response = await PATCH({
			params: { id: EXERCISE_ID },
			request,
			locals: { supabase: fake.client }
		} as never);
		expect(response.status).toBe(404);
	});

	it('DELETE sans node_id valide : 400', async () => {
		const fake = fakeWith(TEACHER_ID);
		const response = await DELETE({
			params: { id: EXERCISE_ID },
			url: new URL('http://localhost/?node_id=x'),
			locals: { supabase: fake.client }
		} as never);
		expect(response.status).toBe(400);
	});

	it('DELETE : la suppression relit ses lignes (refus RLS jamais pris pour un succès)', async () => {
		const fake = fakeWith(TEACHER_ID);
		const response = await DELETE({
			params: { id: EXERCISE_ID },
			url: new URL(`http://localhost/?node_id=${NODE_ID}`),
			locals: { supabase: fake.client }
		} as never);
		expect(response.status).toBe(200);
		const deleteQuery = fake
			.on('exercise_classifications')
			.find((q) => q.calls.some((c) => c.method === 'delete'));
		expect(deleteQuery?.calls.map((c) => c.method)).toContain('select');
	});
});
