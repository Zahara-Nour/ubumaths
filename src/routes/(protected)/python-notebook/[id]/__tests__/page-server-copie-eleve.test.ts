/**
 * V265 — `/python-notebook/[id]` (serveur) : carnet assigné non verrouillé
 * → copie de l'élève (décisions de David, 2026-12-18).
 *
 *   - élève, assignation non verrouillée : redirigé vers sa copie ;
 *   - élève, assignation en lecture seule : le carnet du prof, en lecture seule,
 *     aucune copie ;
 *   - élève à 50 carnets : le carnet du prof en lecture seule, avec le drapeau
 *     `copyLimitReached` ;
 *   - la copie ouverte par son élève : vérifications sous le carnet d'origine ;
 *     le prof ne l'ouvre pas sur cette page (carnet privé d'élève, inchangé).
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import {
	createMockSupabase,
	type MockSupabaseClient
} from '#tests/helpers/supabase/mock-client.ts';
import { createMockLocals } from '#tests/helpers/supabase/mock-locals.ts';

const findOrCreateStudentCopy = vi.hoisted(() => vi.fn());
vi.mock('#lib/server/python/notebook-student-copy.ts', () => ({ findOrCreateStudentCopy }));

import { load } from '../+page.server.ts';

const STUDENT = '00000000-0000-4000-8000-0000000000e1';
const TEACHER = '00000000-0000-4000-8000-0000000000f1';
const ORIGIN = '00000000-0000-4000-8000-00000000000a';
const COPY = '00000000-0000-4000-8000-00000000000c';

function notebookRow(over: Record<string, unknown> = {}) {
	return {
		id: ORIGIN,
		title: 'Carnet ZZ',
		description: null,
		content: { version: '1.0', metadata: {}, cells: [] },
		author_id: TEACHER,
		is_public: false,
		source_notebook_id: null,
		created_at: '2026-12-18T00:00:00Z',
		updated_at: '2026-12-18T00:00:00Z',
		profiles: { firstname: 'Prof', lastname: 'ZZ', role: 'teacher' },
		...over
	};
}

let supabase: MockSupabaseClient;

function run(userId: string, role: 'student' | 'teacher', id: string) {
	const locals = createMockLocals(userId, supabase, role);
	return load({ locals, params: { id } } as never);
}

beforeEach(() => {
	supabase = createMockSupabase();
	findOrCreateStudentCopy.mockReset();
});

describe('carnet assigné à l’élève', () => {
	it('assignation non verrouillée : redirige vers la copie de l’élève', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({
			data: { id: 'a1', readonly: false },
			error: null
		});
		findOrCreateStudentCopy.mockResolvedValueOnce({ kind: 'copy', id: COPY });

		await expect(run(STUDENT, 'student', ORIGIN)).rejects.toMatchObject({
			status: 303,
			location: `/python-notebook/${COPY}`
		});
		expect(findOrCreateStudentCopy).toHaveBeenCalledWith(
			supabase,
			STUDENT,
			expect.objectContaining({ id: ORIGIN, title: 'Carnet ZZ' })
		);
	});

	it('assignation en lecture seule : aucune copie, carnet en lecture seule', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({
			data: { id: 'a1', readonly: true },
			error: null
		});

		const data = await run(STUDENT, 'student', ORIGIN);
		expect(findOrCreateStudentCopy).not.toHaveBeenCalled();
		expect(data).toMatchObject({ readonly: true, copyLimitReached: false });
	});

	it('élève à 50 carnets : carnet en lecture seule, limite signalée', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({
			data: { id: 'a1', readonly: false },
			error: null
		});
		findOrCreateStudentCopy.mockResolvedValueOnce({ kind: 'limit' });

		const data = await run(STUDENT, 'student', ORIGIN);
		expect(data).toMatchObject({ readonly: true, copyLimitReached: true });
	});

	it('copie introuvable ni créable (panne) : erreur 500', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({
			data: { id: 'a1', readonly: false },
			error: null
		});
		findOrCreateStudentCopy.mockRejectedValueOnce(new Error('panne'));

		await expect(run(STUDENT, 'student', ORIGIN)).rejects.toMatchObject({ status: 500 });
	});
});

describe('la copie de l’élève', () => {
	const copyRow = () =>
		notebookRow({
			id: COPY,
			author_id: STUDENT,
			source_notebook_id: ORIGIN,
			profiles: { firstname: 'Élève', lastname: 'ZZ', role: 'student' }
		});

	it('ouverte par son élève : modifiable, vérifications sous le carnet d’origine', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: copyRow(), error: null });
		// La copie n'est pas assignée : aucune assignation trouvée.
		supabase._mockChain.maybeSingle.mockResolvedValueOnce({ data: null, error: null });

		const data = await run(STUDENT, 'student', COPY);
		expect(findOrCreateStudentCopy).not.toHaveBeenCalled();
		expect(data).toMatchObject({
			readonly: false,
			canEdit: true,
			checkpointNotebookId: ORIGIN,
			isStudentCopy: true
		});
	});

	it('ouverte par le prof : refusée, comme tout carnet privé d’élève (inchangé)', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: copyRow(), error: null });

		await expect(run(TEACHER, 'teacher', COPY)).rejects.toMatchObject({ status: 403 });
	});
});
