/**
 * /api/admin/users/[id]/private-lessons — passer un élève en cours particulier (S3)
 *
 * Admin seulement. Le passage lui-même est prouvé contre la base par
 * tests/integration/passage-cours-particulier.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const mocks = vi.hoisted(() => ({
	requireAdmin: vi.fn(),
	limit: vi.fn(),
	send: vi.fn(),
	getPrivateLessonsSchool: vi.fn(),
	listPrivateLessonClasses: vi.fn(),
	resendInvitation: vi.fn(),
	cancelInvitation: vi.fn(),
	getOpenTransfer: vi.fn(),
	isInPrivateLessons: vi.fn(),
	requestTransfer: vi.fn()
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireAdmin: mocks.requireAdmin }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: () => ({}) }));
vi.mock('#lib/server/rateLimiter.ts', () => ({
	checkPrivateLessonInvitationRateLimit: mocks.limit
}));
vi.mock('#lib/server/email/brevo.ts', () => ({ sendPrivateLessonInvitationEmail: mocks.send }));
vi.mock('#lib/server/private-lessons/invitations.ts', () => ({
	INVITATION_MAX_SENDS: 5,
	getPrivateLessonsSchool: mocks.getPrivateLessonsSchool,
	listPrivateLessonClasses: mocks.listPrivateLessonClasses,
	resendInvitation: mocks.resendInvitation,
	cancelInvitation: mocks.cancelInvitation
}));
vi.mock('#lib/server/private-lessons/transfers.ts', () => ({
	getOpenTransfer: mocks.getOpenTransfer,
	isInPrivateLessons: mocks.isInPrivateLessons,
	requestTransfer: mocks.requestTransfer
}));

import { DELETE, GET, PATCH, POST } from '../+server';

const ELEVE = '22222222-2222-4222-8222-222222222222';
const DEMANDE = '33333333-3333-4333-8333-333333333333';
const CORPS = {
	parentEmail: ' Parent@Example.com ',
	grade: '4',
	targetClassId: 'new',
	className: ' Jade 4e  mardi '
};
const OUVERTE = {
	id: DEMANDE,
	parent_email: 'parent@example.com',
	student_email: null,
	grade: '4',
	target_class_id: null,
	class_name: 'Jade 4e',
	expires_at: '2099-01-01T00:00:00Z',
	email_sent_at: '2026-12-27T10:00:00Z',
	sent_count: 5
};

function evenement(body: unknown = {}, id = ELEVE) {
	return {
		params: { id },
		locals: {},
		request: new Request('http://localhost/', { method: 'POST', body: JSON.stringify(body) })
	} as never;
}

beforeEach(() => {
	vi.resetAllMocks();
	mocks.requireAdmin.mockResolvedValue({ adminUserId: 'admin' });
	mocks.limit.mockResolvedValue({ allowed: true });
	mocks.getPrivateLessonsSchool.mockResolvedValue({
		id: 'ecole',
		name: 'Akadada',
		hasSchoolYear: true
	});
	mocks.listPrivateLessonClasses.mockResolvedValue([{ id: 'c', name: 'Groupe', grade: '4' }]);
	mocks.isInPrivateLessons.mockResolvedValue(false);
	mocks.getOpenTransfer.mockResolvedValue(OUVERTE);
	mocks.requestTransfer.mockResolvedValue({ ok: true, emailSent: true });
	mocks.resendInvitation.mockResolvedValue({ ok: true, emailSent: false });
	mocks.cancelInvitation.mockResolvedValue({ ok: true });
});

describe('/api/admin/users/[id]/private-lessons', () => {
	it('sans le pouvoir admin : aucune méthode ne va plus loin', async () => {
		mocks.requireAdmin.mockRejectedValue({ status: 403 });
		for (const methode of [GET, POST, PATCH, DELETE]) {
			await expect(methode(evenement(CORPS))).rejects.toMatchObject({ status: 403 });
		}
		expect(mocks.getPrivateLessonsSchool).not.toHaveBeenCalled();
	});

	it('GET : demande en attente, sans cache ; plafond de courriels atteint', async () => {
		const res = await GET(evenement());
		expect(res.headers.get('Cache-Control')).toBe('no-store');
		expect(await res.json()).toEqual({
			school: { name: 'Akadada', hasSchoolYear: true },
			alreadyIn: false,
			classes: [{ id: 'c', name: 'Groupe' }],
			pending: {
				parentEmail: 'parent@example.com',
				studentEmail: null,
				grade: '4',
				targetClassId: null,
				className: 'Jade 4e',
				expiresAt: OUVERTE.expires_at,
				emailSentAt: OUVERTE.email_sent_at,
				canResend: false
			}
		});
	});

	it('POST : adresse normalisée, école du réglage', async () => {
		expect(await (await POST(evenement(CORPS))).json()).toMatchObject({ emailSent: true });
		expect(mocks.requestTransfer.mock.calls[0][2]).toEqual({
			school: { id: 'ecole', name: 'Akadada', hasSchoolYear: true },
			studentId: ELEVE,
			parentEmail: 'parent@example.com',
			grade: '4',
			targetClassId: null,
			className: 'Jade 4e mardi',
			studentEmail: null,
			createdBy: 'admin'
		});
	});

	it('POST refusé : entrée invalide, plafond, année absente, refus du module', async () => {
		for (const corps of [
			{ ...CORPS, parentEmail: 'non' },
			{ ...CORPS, grade: '5e' },
			{ ...CORPS, targetClassId: 'x' },
			{ ...CORPS, studentEmail: 'non' }
		]) {
			await expect(POST(evenement(corps))).rejects.toMatchObject({ status: 400 });
		}
		await expect(POST(evenement(CORPS, 'x'))).rejects.toMatchObject({ status: 400 });
		mocks.limit.mockResolvedValueOnce({ allowed: false, message: 'Trop' });
		await expect(POST(evenement(CORPS))).rejects.toMatchObject({ status: 429 });
		mocks.getPrivateLessonsSchool.mockResolvedValueOnce({
			id: 'e',
			name: 'A',
			hasSchoolYear: false
		});
		await expect(POST(evenement(CORPS))).rejects.toMatchObject({ status: 409 });
		expect(mocks.requestTransfer).not.toHaveBeenCalled();
		mocks.requestTransfer.mockResolvedValueOnce({ ok: false, reason: 'parent_is_student' });
		await expect(POST(evenement(CORPS))).rejects.toMatchObject({
			status: 409,
			body: { message: expect.stringContaining('adresse de l’élève') }
		});
	});

	it('PATCH et DELETE visent la demande ouverte de CET élève ; aucune → 409', async () => {
		expect(await (await PATCH(evenement())).json()).toMatchObject({ emailSent: false });
		expect(mocks.resendInvitation.mock.calls[0][2]).toMatchObject({ id: DEMANDE });
		await DELETE(evenement());
		expect(mocks.cancelInvitation.mock.calls[0][1]).toEqual({ id: DEMANDE, schoolId: 'ecole' });
		mocks.getOpenTransfer.mockResolvedValue(null);
		await expect(PATCH(evenement())).rejects.toMatchObject({ status: 409 });
		await expect(DELETE(evenement())).rejects.toMatchObject({ status: 409 });
	});

	it('panne : 500 lisible, sans détail', async () => {
		mocks.requestTransfer.mockRejectedValue(new Error('parent@example.com'));
		await expect(POST(evenement(CORPS))).rejects.toMatchObject({
			status: 500,
			body: { message: 'La demande n’a pas abouti. Réessayer.' }
		});
	});
});
