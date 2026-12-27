/**
 * /api/admin/users/[id]/email — adresse personnelle d'un élève, depuis sa fiche (S4)
 *
 * Prof ou admin (D6 : jamais l'élève), sur un élève approuvé. Le parcours complet (confirmation,
 * connexion) est prouvé par tests/integration/adresse-personnelle-eleve.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { childAccountEmail } from '#lib/utils/child-account.ts';

const mocks = vi.hoisted(() => ({
	requireRoles: vi.fn(),
	verifyTeacherStudent: vi.fn(),
	rateLimit: vi.fn(),
	getStudentEmailState: vi.fn(),
	requestStudentEmail: vi.fn(),
	removeStudentEmail: vi.fn(),
	cancelPendingStudentEmail: vi.fn(),
	sendStudentEmailConfirmation: vi.fn()
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles: mocks.requireRoles }));
vi.mock('#lib/server/middleware/student-access.ts', () => ({
	verifyTeacherStudent: mocks.verifyTeacherStudent
}));
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({ rateLimit: mocks.rateLimit }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: () => ({}) }));
vi.mock('#lib/server/email/brevo.ts', () => ({
	sendStudentEmailConfirmation: mocks.sendStudentEmailConfirmation
}));
vi.mock('#lib/server/student-email.ts', () => ({
	getStudentEmailState: mocks.getStudentEmailState,
	requestStudentEmail: mocks.requestStudentEmail,
	removeStudentEmail: mocks.removeStudentEmail,
	cancelPendingStudentEmail: mocks.cancelPendingStudentEmail
}));

import { DELETE, GET, POST } from '../+server';

const ELEVE = '22222222-2222-4222-8222-222222222222';
const ETAT = {
	email: null,
	pendingEmail: 'noelie@example.com',
	pendingExpiresAt: '2027-01-03T10:00:00Z',
	pendingSentAt: '2026-12-27T10:00:00Z',
	pendingTaken: false,
	pendingBlocked: false
};
let profil: { id: string; firstname: string; status: string } | null;

function evenement(body?: unknown, id = ELEVE, query = '') {
	const chaine = { eq: () => ({ maybeSingle: async () => ({ data: profil, error: null }) }) };
	return {
		params: { id },
		url: new URL(`http://localhost/api/admin/users/${id}/email${query}`),
		locals: { supabase: { from: () => ({ select: () => chaine }) } },
		request: new Request(`http://localhost/api/admin/users/${id}/email`, {
			method: 'POST',
			body: typeof body === 'string' ? body : JSON.stringify(body ?? {})
		})
	} as never;
}

beforeEach(() => {
	vi.clearAllMocks();
	profil = { id: ELEVE, firstname: 'Noélie', status: 'approved' };
	mocks.requireRoles.mockResolvedValue({ user: { id: 'prof' } });
	mocks.verifyTeacherStudent.mockResolvedValue(true);
	mocks.rateLimit.mockResolvedValue(undefined);
	mocks.getStudentEmailState.mockResolvedValue(ETAT);
	mocks.requestStudentEmail.mockResolvedValue({ ok: true, emailSent: true });
	mocks.removeStudentEmail.mockResolvedValue(true);
});

describe('/api/admin/users/[id]/email', () => {
	it('POST : adresse normalisée, état rendu sans cache', async () => {
		const res = await POST(evenement({ email: ' Noelie@Example.com ' }));
		expect(await res.json()).toEqual({ ...ETAT, emailSent: true });
		expect(res.headers.get('Cache-Control')).toBe('no-store');
		expect(mocks.requireRoles).toHaveBeenCalledWith(expect.anything(), ['teacher', 'admin']);
		expect(mocks.requestStudentEmail).toHaveBeenCalledWith(
			expect.anything(),
			mocks.sendStudentEmailConfirmation,
			{ studentId: ELEVE, firstname: 'Noélie', email: 'noelie@example.com' }
		);
	});

	it.each([
		['taken', 'autre compte'],
		['parent', 'parent'],
		['already', 'déjà']
	])('POST refusé (%s) → 409, le prof sait pourquoi', async (reason, mot) => {
		mocks.requestStudentEmail.mockResolvedValue({ ok: false, reason });
		await expect(POST(evenement({ email: 'a@exemple.fr' }))).rejects.toMatchObject({
			status: 409,
			body: { message: expect.stringContaining(mot) }
		});
	});

	it.each([
		['pas-une-adresse'],
		[childAccountEmail('noelie42')],
		[42],
		[`${'a'.repeat(250)}@example.com`]
	])('POST, adresse invalide (%s) → 400, rien n’est écrit', async (email) => {
		await expect(POST(evenement({ email }))).rejects.toMatchObject({ status: 400 });
		expect(mocks.requestStudentEmail).not.toHaveBeenCalled();
	});

	it('POST, corps illisible → 400', async () => {
		await expect(POST(evenement('{'))).rejects.toMatchObject({ status: 400 });
	});

	it('DELETE : retire, puis rend l’état', async () => {
		const res = await DELETE(evenement());
		expect(mocks.removeStudentEmail).toHaveBeenCalledWith(expect.anything(), ELEVE);
		expect(await res.json()).toEqual(ETAT);
	});

	it('DELETE ?pending=1 : annule la demande seule, l’adresse confirmée reste', async () => {
		await DELETE(evenement(undefined, ELEVE, '?pending=1'));
		expect(mocks.cancelPendingStudentEmail).toHaveBeenCalledWith(expect.anything(), ELEVE);
		expect(mocks.removeStudentEmail).not.toHaveBeenCalled();
	});

	it('panne → 500 sans détail', async () => {
		mocks.requestStudentEmail.mockRejectedValue(new Error('Compte : secret'));
		await expect(POST(evenement({ email: 'a@exemple.fr' }))).rejects.toMatchObject({
			status: 500,
			body: { message: expect.not.stringContaining('secret') }
		});
	});

	describe.each([
		['GET', GET],
		['POST', POST],
		['DELETE', DELETE]
	])('garde de %s', (_nom, handler) => {
		const corps = { email: 'a@exemple.fr' };
		const rienEcrit = () => {
			expect(mocks.requestStudentEmail).not.toHaveBeenCalled();
			expect(mocks.removeStudentEmail).not.toHaveBeenCalled();
			expect(mocks.getStudentEmailState).not.toHaveBeenCalled();
		};

		it('ni prof ni admin → refusé', async () => {
			mocks.requireRoles.mockRejectedValue({ status: 403 });
			await expect(handler(evenement(corps))).rejects.toMatchObject({ status: 403 });
			rienEcrit();
		});

		it('cible qui n’est pas un élève → 403', async () => {
			mocks.verifyTeacherStudent.mockResolvedValue(false);
			await expect(handler(evenement(corps))).rejects.toMatchObject({ status: 403 });
			rienEcrit();
		});

		it('élève non approuvé → 409 ; masqué → 403 ; identifiant mal formé → 400', async () => {
			profil = { id: ELEVE, firstname: 'Noélie', status: 'pending' };
			await expect(handler(evenement(corps))).rejects.toMatchObject({ status: 409 });
			profil = null;
			await expect(handler(evenement(corps))).rejects.toMatchObject({ status: 403 });
			await expect(handler(evenement(corps, 'x'))).rejects.toMatchObject({ status: 400 });
			rienEcrit();
		});
	});
});
