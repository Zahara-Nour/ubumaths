/**
 * /api/teacher/journal/give-assessment — « Le donner à la classe » (mon-travail PR 6)
 * ===================================================================================
 *
 * Zod (UUID), refus de l'autorisation (403 d'un autre prof, 400 brouillon), idempotence : pas de
 * notification quand rien n'est ajouté.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const mocks = vi.hoisted(() => ({ give: vi.fn(), notify: vi.fn(), role: 'teacher' }));

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRoles: async () => ({
		user: { id: 'prof-1' },
		profile: { role: mocks.role, firstname: 'Camille', lastname: 'Martin' }
	})
}));
vi.mock('#lib/server/journal-homework-assessments.ts', () => ({
	giveAssessmentToClass: mocks.give
}));
vi.mock('#lib/server/auto-notifications.ts', () => ({ notifyNewAssessment: mocks.notify }));

import { POST } from '../+server';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const CONTROLE = '11111111-1111-4111-8111-111111111111';

async function post(body: unknown) {
	const request = new Request('http://localhost/api/teacher/journal/give-assessment', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: {} } } as never);
}

beforeEach(() => {
	mocks.role = 'teacher';
	mocks.give.mockReset().mockResolvedValue({ ok: true, created: true, title: 'Contrôle' });
	mocks.notify.mockReset().mockResolvedValue(undefined);
});

describe('POST give-assessment', () => {
	it('donne le contrôle à la classe et prévient les élèves', async () => {
		const response = await post({ classId: CLASSE, assessmentId: CONTROLE });
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({ state: 'given' });
		expect(mocks.give).toHaveBeenCalledWith(
			expect.anything(),
			{ id: 'prof-1', isAdmin: false },
			CLASSE,
			CONTROLE
		);
		expect(mocks.notify).toHaveBeenCalledWith(
			expect.objectContaining({ assessmentId: CONTROLE, classIds: [CLASSE] })
		);
	});

	it('un admin agit comme admin', async () => {
		mocks.role = 'admin';
		await post({ classId: CLASSE, assessmentId: CONTROLE });
		expect(mocks.give).toHaveBeenCalledWith(
			expect.anything(),
			{ id: 'prof-1', isAdmin: true },
			CLASSE,
			CONTROLE
		);
	});

	it('déjà donné à la classe : réponse ok, aucune notification', async () => {
		mocks.give.mockResolvedValue({ ok: true, created: false, title: 'Contrôle' });
		expect((await post({ classId: CLASSE, assessmentId: CONTROLE })).status).toBe(200);
		expect(mocks.notify).not.toHaveBeenCalled();
	});

	it('refus du service (403 autre prof, 400 brouillon) : le statut et le message passent, rien n’est notifié', async () => {
		mocks.give.mockResolvedValue({ ok: false, status: 403, error: 'autre professeur' });
		const forbidden = await post({ classId: CLASSE, assessmentId: CONTROLE });
		expect(forbidden.status).toBe(403);
		expect(await forbidden.json()).toEqual({ error: 'autre professeur' });

		mocks.give.mockResolvedValue({ ok: false, status: 400, error: 'Publie le contrôle d’abord' });
		expect((await post({ classId: CLASSE, assessmentId: CONTROLE })).status).toBe(400);
		expect(mocks.notify).not.toHaveBeenCalled();
	});

	it('corps invalide ou identifiants qui ne sont pas des UUID : 400, rien n’est lu', async () => {
		expect((await post('pas du json')).status).toBe(400);
		expect((await post({ classId: 'x', assessmentId: CONTROLE })).status).toBe(400);
		expect((await post({ classId: CLASSE, assessmentId: "1'; drop table" })).status).toBe(400);
		expect((await post({ classId: CLASSE })).status).toBe(400);
		expect(mocks.give).not.toHaveBeenCalled();
	});
});
