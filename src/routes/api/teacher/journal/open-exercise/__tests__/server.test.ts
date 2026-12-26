/**
 * /api/teacher/journal/open-exercise — « L'ouvrir à la classe » (mon-travail PR 8)
 * ================================================================================
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const mocks = vi.hoisted(() => ({ open: vi.fn() }));

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: 'prof-1' }, profile: { role: 'teacher' } })
}));
vi.mock('#lib/server/journal-homework-exercises.ts', () => ({
	openExerciseToClass: mocks.open
}));

import { POST } from '../+server';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const EXERCICE = '11111111-1111-4111-8111-111111111111';

async function post(body: unknown) {
	const request = new Request('http://localhost/api/teacher/journal/open-exercise', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: {} } } as never);
}

beforeEach(() => {
	mocks.open.mockReset().mockResolvedValue({ ok: true, created: true });
});

describe('POST open-exercise', () => {
	it('ouvre l’exercice à la classe, au nom du prof connecté', async () => {
		const response = await post({ classId: CLASSE, exerciseId: EXERCICE });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ state: 'open' });
		expect(mocks.open).toHaveBeenCalledWith(expect.anything(), 'prof-1', CLASSE, EXERCICE);
	});

	it('refus du module (exercice d’un autre) : son statut et son message', async () => {
		mocks.open.mockResolvedValue({ ok: false, status: 404, error: 'Exercice introuvable' });
		const response = await post({ classId: CLASSE, exerciseId: EXERCICE });
		expect(response.status).toBe(404);
		expect(await response.json()).toEqual({ error: 'Exercice introuvable' });
	});

	it('corps invalide ou id qui n’est pas un UUID : 400, rien n’est ouvert', async () => {
		expect((await post('pas du json')).status).toBe(400);
		expect((await post({ classId: CLASSE, exerciseId: 'x' })).status).toBe(400);
		expect((await post({ exerciseId: EXERCICE })).status).toBe(400);
		expect(mocks.open).not.toHaveBeenCalled();
	});
});
