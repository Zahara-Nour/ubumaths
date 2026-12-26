/**
 * /api/teacher/journal/cited-exercises — état pour la classe des exercices cités (mon-travail PR 8)
 * ===============================================================================================
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const mocks = vi.hoisted(() => ({ states: vi.fn() }));

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: 'prof-1' }, profile: { role: 'teacher' } })
}));
vi.mock('#lib/server/journal-homework-exercises.ts', () => ({
	readClassExerciseStates: mocks.states
}));

import { POST } from '../+server';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const EXERCICE = '11111111-1111-4111-8111-111111111111';

async function post(body: unknown) {
	const request = new Request('http://localhost/api/teacher/journal/cited-exercises', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: {} } } as never);
}

beforeEach(() => {
	mocks.states.mockReset().mockResolvedValue({ [EXERCICE]: 'closed' });
});

describe('POST cited-exercises', () => {
	it('rend l’état de chaque exercice pour la classe, lu pour CE prof', async () => {
		const response = await post({ classId: CLASSE, exerciseIds: [EXERCICE] });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ states: { [EXERCICE]: 'closed' } });
		expect(mocks.states).toHaveBeenCalledWith(expect.anything(), 'prof-1', CLASSE, [EXERCICE]);
	});

	it('lecture en échec : 500 sans détail', async () => {
		mocks.states.mockRejectedValue(new Error('détail SQL'));
		const response = await post({ classId: CLASSE, exerciseIds: [EXERCICE] });
		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({ error: 'État illisible' });
	});

	it('corps invalide, liste vide ou trop longue, id qui n’est pas un UUID : 400', async () => {
		expect((await post('pas du json')).status).toBe(400);
		expect((await post({ classId: CLASSE, exerciseIds: [] })).status).toBe(400);
		expect((await post({ classId: CLASSE, exerciseIds: ['x'] })).status).toBe(400);
		expect(
			(await post({ classId: CLASSE, exerciseIds: Array.from({ length: 51 }, () => EXERCICE) }))
				.status
		).toBe(400);
		expect(mocks.states).not.toHaveBeenCalled();
	});
});
