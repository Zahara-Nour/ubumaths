/**
 * V265 — `/python-notebook/[id]` (serveur) : carnet assigné non verrouillé
 * → copie de l'élève (décisions de David, 2026-12-18).
 *
 * Le `load` ne fait que LIRE : il tourne aussi au préchargement d'un lien
 * survolé (`data-sveltekit-preload-data="hover"`). La copie absente est
 * demandée par la page (POST `…/student-copy`), jamais créée ici.
 *
 *   - élève, assignation non verrouillée, copie existante : redirigé vers elle ;
 *   - sans copie : `needsStudentCopy`, carnet du prof en lecture seule ;
 *   - assignation en lecture seule : ni copie ni demande ;
 *   - la copie ouverte par son élève : vérifications sous le carnet d'origine ;
 *     le prof ne l'ouvre pas sur cette page (carnet privé d'élève, inchangé).
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import {
	createMockSupabase,
	type MockSupabaseClient
} from '#tests/helpers/supabase/mock-client.ts';
import { createMockLocals } from '#tests/helpers/supabase/mock-locals.ts';

const copy = vi.hoisted(() => ({
	findStudentCopy: vi.fn(),
	readAssignmentAccess: vi.fn(),
	findOrCreateStudentCopy: vi.fn()
}));
vi.mock('#lib/server/python/notebook-student-copy.ts', () => copy);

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
	copy.findStudentCopy.mockReset();
	copy.readAssignmentAccess.mockReset();
	copy.findOrCreateStudentCopy.mockReset();
});

describe('carnet assigné à l’élève', () => {
	it('assignation non verrouillée, copie existante : redirige vers elle', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findStudentCopy.mockResolvedValueOnce(COPY);

		await expect(run(STUDENT, 'student', ORIGIN)).rejects.toMatchObject({
			status: 303,
			location: `/python-notebook/${COPY}`
		});
		expect(copy.findStudentCopy).toHaveBeenCalledWith(supabase, STUDENT, ORIGIN);
	});

	it('sans copie : la demande à la page, ne crée RIEN (préchargement au survol)', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findStudentCopy.mockResolvedValueOnce(null);

		const data = await run(STUDENT, 'student', ORIGIN);
		expect(copy.findOrCreateStudentCopy).not.toHaveBeenCalled();
		expect(supabase._mockChain.insert).not.toHaveBeenCalled();
		expect(data).toMatchObject({ readonly: true, needsStudentCopy: true });
	});

	it('assignation en lecture seule : ni copie ni demande', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: true });

		const data = await run(STUDENT, 'student', ORIGIN);
		expect(copy.findStudentCopy).not.toHaveBeenCalled();
		expect(data).toMatchObject({ readonly: true, needsStudentCopy: false });
	});

	it('recherche de la copie en panne : erreur 500', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: true, readonly: false });
		copy.findStudentCopy.mockRejectedValueOnce(new Error('panne'));

		await expect(run(STUDENT, 'student', ORIGIN)).rejects.toMatchObject({ status: 500 });
	});

	it('contrôle d’accès en panne : erreur 500, pas un refus', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: notebookRow(), error: null });
		copy.readAssignmentAccess.mockRejectedValueOnce(new Error('panne'));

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
		// La copie n'est pas assignée.
		copy.readAssignmentAccess.mockResolvedValueOnce({ assigned: false, readonly: false });

		const data = await run(STUDENT, 'student', COPY);
		expect(copy.findStudentCopy).not.toHaveBeenCalled();
		expect(data).toMatchObject({
			readonly: false,
			canEdit: true,
			checkpointNotebookId: ORIGIN,
			isStudentCopy: true,
			needsStudentCopy: false
		});
	});

	it('ouverte par le prof : refusée, comme tout carnet privé d’élève (inchangé)', async () => {
		supabase._mockChain.single.mockResolvedValueOnce({ data: copyRow(), error: null });

		await expect(run(TEACHER, 'teacher', COPY)).rejects.toMatchObject({ status: 403 });
	});
});
