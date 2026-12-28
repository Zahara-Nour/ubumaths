/**
 * /api/admin/users/[id]/login-id — « Créer un identifiant » sur la fiche. Admin seulement ; la
 * création elle-même est prouvée par tests/integration/identifiant-cours-particulier.test.ts.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const mocks = vi.hoisted(() => ({
	requireAdmin: vi.fn(),
	rateLimit: vi.fn(),
	eleve: vi.fn(),
	getPrivateLessonsSchool: vi.fn(),
	isInPrivateLessons: vi.fn(),
	giveLoginId: vi.fn(),
	announceLoginId: vi.fn()
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireAdmin: mocks.requireAdmin }));
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({ rateLimit: mocks.rateLimit }));
vi.mock('#lib/server/email/brevo.ts', () => ({ sendLoginIdCreated: vi.fn() }));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({
		from: () => ({ select: () => ({ eq: () => ({ maybeSingle: mocks.eleve }) }) })
	})
}));
vi.mock('#lib/server/private-lessons/invitations.ts', () => ({
	getPrivateLessonsSchool: mocks.getPrivateLessonsSchool
}));
vi.mock('#lib/server/private-lessons/transfers.ts', () => ({
	isInPrivateLessons: mocks.isInPrivateLessons
}));
vi.mock('#lib/server/private-lessons/login-id.ts', () => ({
	giveLoginId: mocks.giveLoginId,
	announceLoginId: mocks.announceLoginId
}));

import { POST } from '../+server';

const ELEVE = '22222222-2222-4222-8222-222222222222';
const appel = (id = ELEVE) => POST({ params: { id }, locals: {} } as never);

beforeEach(() => {
	vi.resetAllMocks();
	mocks.eleve.mockResolvedValue({
		data: { firstname: 'Zélie', role: 'student', status: 'approved' },
		error: null
	});
	mocks.getPrivateLessonsSchool.mockResolvedValue({ id: 'ecole' });
	mocks.isInPrivateLessons.mockResolvedValue(true);
	mocks.giveLoginId.mockResolvedValue({
		ok: true,
		loginId: 'zelie042',
		personalEmail: 'zelie@example.test',
		created: true
	});
	mocks.announceLoginId.mockResolvedValue({ parent: true, student: true });
});

describe('POST /api/admin/users/[id]/login-id', () => {
	it('identifiant rendu, parent et élève prévenus, adresse jamais rendue', async () => {
		const res = await appel();
		expect(res.headers.get('Cache-Control')).toBe('no-store');
		expect(await res.json()).toEqual({
			loginId: 'zelie042',
			parentInformed: true,
			studentInformed: true
		});
	});

	it('sans le pouvoir admin : rien n’est lu', async () => {
		mocks.requireAdmin.mockRejectedValue({ status: 403 });
		await expect(appel()).rejects.toMatchObject({ status: 403 });
		expect(mocks.eleve).not.toHaveBeenCalled();
	});

	it('id invalide, trop d’essais, pas un élève validé, pas en cours particulier', async () => {
		await expect(appel('x')).rejects.toMatchObject({ status: 400 });
		mocks.rateLimit.mockRejectedValueOnce({ status: 429 });
		await expect(appel()).rejects.toMatchObject({ status: 429 });
		mocks.eleve.mockResolvedValueOnce({ data: { role: 'teacher', status: 'approved' } });
		await expect(appel()).rejects.toMatchObject({ status: 409 });
		mocks.eleve.mockResolvedValueOnce({ data: { role: 'student', status: 'pending' } });
		await expect(appel()).rejects.toMatchObject({ status: 409 });
		mocks.isInPrivateLessons.mockResolvedValueOnce(false);
		await expect(appel()).rejects.toMatchObject({ status: 409 });
		mocks.getPrivateLessonsSchool.mockResolvedValueOnce(null);
		await expect(appel()).rejects.toMatchObject({ status: 409 });
		// Le prénom, que l'élève peut changer, part dans un courriel.
		mocks.eleve.mockResolvedValueOnce({
			data: { firstname: 'www.zz.test', role: 'student', status: 'approved' }
		});
		await expect(appel()).rejects.toMatchObject({ status: 409 });
		expect(mocks.giveLoginId).not.toHaveBeenCalled();
	});

	it.each([
		['unconfirmed', 409],
		['invalid_firstname', 409],
		['email_unusable', 409],
		['server_error', 500]
	])('refus %s → %i, personne n’est prévenu', async (reason, status) => {
		mocks.giveLoginId.mockResolvedValue({ ok: false, reason });
		await expect(appel()).rejects.toMatchObject({ status });
		expect(mocks.announceLoginId).not.toHaveBeenCalled();
	});

	it('déjà un identifiant et pas d’adresse d’élève : le parent ne le reçoit pas', async () => {
		mocks.giveLoginId.mockResolvedValue({
			ok: true,
			loginId: 'zelie042',
			personalEmail: null,
			created: false
		});
		expect(await (await appel()).json()).toMatchObject({
			parentInformed: null,
			studentInformed: null
		});
		expect(mocks.announceLoginId).not.toHaveBeenCalled();
	});
});
