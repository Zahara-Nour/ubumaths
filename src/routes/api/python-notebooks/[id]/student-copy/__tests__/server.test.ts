/**
 * POST /api/python-notebooks/[id]/student-copy — V265 (décisions de David,
 * 2026-12-18). La création de la copie ne passe que par ce POST. Refus : pas
 * élève, carnet illisible, carnet à soi, non assigné, en lecture seule.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import {
	createMockSupabase,
	type MockSupabaseClient
} from '#tests/helpers/supabase/mock-client.ts';
import { createMockLocals } from '#tests/helpers/supabase/mock-locals.ts';

vi.mock('#lib/server/middleware/auth.ts', async (importActual) =>
	(await import('#tests/helpers/garde-auth-locals.ts')).gardeAuthDepuisLocals(importActual)
);

const copy = vi.hoisted(() => ({
	readAssignmentAccess: vi.fn(),
	findOrCreateStudentCopy: vi.fn()
}));
vi.mock('#lib/server/python/notebook-student-copy.ts', () => copy);

import { POST } from '../+server.ts';

const STUDENT = '00000000-0000-4000-8000-0000000000e1';
const TEACHER = '00000000-0000-4000-8000-0000000000f1';
const ORIGIN = '00000000-0000-4000-8000-00000000000a';
const COPY = '00000000-0000-4000-8000-00000000000c';

const origin = {
	id: ORIGIN,
	title: 'Carnet ZZ',
	description: null,
	content: { version: '1.0', metadata: {}, cells: [] },
	author_id: TEACHER
};

let supabase: MockSupabaseClient;

function post(userId: string, role: 'student' | 'teacher', id = ORIGIN) {
	const locals = createMockLocals(userId, supabase, role);
	return POST({ locals, params: { id } } as never);
}

beforeEach(() => {
	supabase = createMockSupabase();
	copy.readAssignmentAccess.mockReset();
	copy.findOrCreateStudentCopy.mockReset();
});

describe('POST student-copy', () => {
	it('élève, assignation non verrouillée : rend la copie', async () => {
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({ data: origin, error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findOrCreateStudentCopy.mockResolvedValueOnce({ kind: 'copy', id: COPY });

		const res = await post(STUDENT, 'student');
		expect(res.status).toBe(200);
		expect(await res.json()).toEqual({ kind: 'copy', id: COPY });
		expect(copy.findOrCreateStudentCopy).toHaveBeenCalledWith(supabase, STUDENT, origin);
	});

	it('50 carnets : rend la limite', async () => {
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({ data: origin, error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findOrCreateStudentCopy.mockResolvedValueOnce({ kind: 'limit' });

		expect(await (await post(STUDENT, 'student')).json()).toEqual({ kind: 'limit' });
	});

	it('prof : refusé, rien créé', async () => {
		await expect(post(TEACHER, 'teacher')).rejects.toMatchObject({ status: 403 });
		expect(copy.findOrCreateStudentCopy).not.toHaveBeenCalled();
	});

	it('carnet illisible (RLS) : 404, rien créé', async () => {
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({ data: null, error: null });
		await expect(post(STUDENT, 'student')).rejects.toMatchObject({ status: 404 });
		expect(copy.findOrCreateStudentCopy).not.toHaveBeenCalled();
	});

	it('carnet de l’élève lui-même : 400, rien créé', async () => {
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({
			data: { ...origin, author_id: STUDENT },
			error: null
		});
		await expect(post(STUDENT, 'student')).rejects.toMatchObject({ status: 400 });
		expect(copy.findOrCreateStudentCopy).not.toHaveBeenCalled();
	});

	it('carnet non assigné (public lisible) : 403, rien créé', async () => {
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({ data: origin, error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: false, readonly: false });
		await expect(post(STUDENT, 'student')).rejects.toMatchObject({ status: 403 });
		expect(copy.findOrCreateStudentCopy).not.toHaveBeenCalled();
	});

	it('assignation en lecture seule : 403, rien créé', async () => {
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({ data: origin, error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: true });
		await expect(post(STUDENT, 'student')).rejects.toMatchObject({ status: 403 });
		expect(copy.findOrCreateStudentCopy).not.toHaveBeenCalled();
	});

	it('identifiant invalide : 400', async () => {
		await expect(post(STUDENT, 'student', 'pas-un-uuid')).rejects.toMatchObject({ status: 400 });
	});
});
