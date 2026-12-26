/**
 * V265 — présentation d'un carnet assigné non verrouillé : l'élève qui en a
 * une copie présente SA copie ; sans copie, le carnet du prof (rien n'est
 * créé ici, la copie se crée depuis l'éditeur).
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import {
	createMockSupabase,
	type MockSupabaseClient
} from '#tests/helpers/supabase/mock-client.ts';
import { createMockLocals } from '#tests/helpers/supabase/mock-locals.ts';

const copy = vi.hoisted(() => ({
	findStudentCopy: vi.fn(),
	readAssignmentAccess: vi.fn()
}));
vi.mock('#lib/server/python/notebook-student-copy.ts', () => copy);

import { load } from '../+page.server.ts';

const STUDENT = '00000000-0000-4000-8000-0000000000e1';
const TEACHER = '00000000-0000-4000-8000-0000000000f1';
const ORIGIN = '00000000-0000-4000-8000-00000000000a';
const COPY = '00000000-0000-4000-8000-00000000000c';

const row = {
	id: ORIGIN,
	title: 'Carnet ZZ',
	description: null,
	content: { version: '1.0', metadata: {}, cells: [] },
	author_id: TEACHER,
	is_public: false,
	created_at: '2026-12-18T00:00:00Z',
	updated_at: '2026-12-18T00:00:00Z',
	profiles: { firstname: 'Prof', lastname: 'ZZ', role: 'teacher' }
};

let supabase: MockSupabaseClient;

function run() {
	return load({
		locals: createMockLocals(STUDENT, supabase, 'student'),
		params: { id: ORIGIN }
	} as never);
}

beforeEach(() => {
	supabase = createMockSupabase();
	copy.findStudentCopy.mockReset();
	copy.readAssignmentAccess.mockReset();
	supabase._mockChain.single.mockResolvedValueOnce({ data: row, error: null });
});

describe('présentation d’un carnet assigné', () => {
	it('copie existante : redirige vers la présentation de la copie', async () => {
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findStudentCopy.mockResolvedValueOnce(COPY);
		await expect(run()).rejects.toMatchObject({
			status: 303,
			location: `/python-notebook/${COPY}/present`
		});
	});

	it('sans copie : le carnet du prof, rien créé', async () => {
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findStudentCopy.mockResolvedValueOnce(null);
		expect(await run()).toMatchObject({ notebook: { id: ORIGIN } });
		expect(supabase._mockChain.insert).not.toHaveBeenCalled();
	});

	it('assignation en lecture seule : le carnet du prof, sans chercher de copie', async () => {
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: true });
		expect(await run()).toMatchObject({ notebook: { id: ORIGIN } });
		expect(copy.findStudentCopy).not.toHaveBeenCalled();
	});
});
