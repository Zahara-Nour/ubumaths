/**
 * /api/teacher/journal/cited-assessments — état pour la classe des contrôles cités
 * ================================================================================
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const mocks = vi.hoisted(() => ({ states: vi.fn() }));

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRoles: async () => ({ user: { id: 'prof-1' }, profile: { role: 'teacher' } })
}));
vi.mock('#lib/server/journal-homework-assessments.ts', () => ({
	readClassAssessmentStates: mocks.states
}));

import { POST } from '../+server';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const CONTROLE = '11111111-1111-4111-8111-111111111111';

async function post(body: unknown) {
	const request = new Request('http://localhost/api/teacher/journal/cited-assessments', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: {} } } as never);
}

beforeEach(() => {
	mocks.states.mockReset().mockResolvedValue({ [CONTROLE]: 'not_given' });
});

describe('POST cited-assessments', () => {
	it('rend l’état de chaque contrôle pour la classe', async () => {
		const response = await post({ classId: CLASSE, assessmentIds: [CONTROLE] });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ states: { [CONTROLE]: 'not_given' } });
		expect(mocks.states).toHaveBeenCalledWith(expect.anything(), CLASSE, [CONTROLE]);
	});

	it('lecture en échec : 500 sans détail', async () => {
		mocks.states.mockRejectedValue(new Error('détail SQL'));
		const response = await post({ classId: CLASSE, assessmentIds: [CONTROLE] });
		expect(response.status).toBe(500);
		expect(await response.json()).toEqual({ error: 'État illisible' });
	});

	it('corps invalide, liste vide ou trop longue, id qui n’est pas un UUID : 400', async () => {
		expect((await post('pas du json')).status).toBe(400);
		expect((await post({ classId: CLASSE, assessmentIds: [] })).status).toBe(400);
		expect((await post({ classId: CLASSE, assessmentIds: ['x'] })).status).toBe(400);
		expect(
			(await post({ classId: CLASSE, assessmentIds: Array.from({ length: 51 }, () => CONTROLE) }))
				.status
		).toBe(400);
		expect(mocks.states).not.toHaveBeenCalled();
	});
});
