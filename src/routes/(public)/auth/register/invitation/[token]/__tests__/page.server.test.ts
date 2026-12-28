/**
 * Page /auth/register/invitation/[token] — lecture du lien et action « create »
 *
 * Ce que la page fait du lien et des réponses de `redeemInvitation` ; la création elle-même
 * est prouvée contre la base par tests/integration/invitations-cours-particuliers-parent.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { childAccountEmail } from '#lib/utils/child-account.ts';

const {
	rpcMock,
	acceptTransfer,
	redeemInvitation,
	checkSignupRateLimitByIP,
	sendPrivateLessonWelcomeEmail
} = vi.hoisted(() => ({
	rpcMock: vi.fn(),
	acceptTransfer: vi.fn(),
	redeemInvitation: vi.fn(),
	checkSignupRateLimitByIP: vi.fn(),
	sendPrivateLessonWelcomeEmail: vi.fn()
}));

vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({ rpc: rpcMock })
}));
vi.mock('#lib/server/private-lessons/redeem.ts', () => ({ redeemInvitation }));
vi.mock('#lib/server/private-lessons/transfers.ts', () => ({ acceptTransfer }));
vi.mock('#lib/server/email/brevo.ts', () => ({
	sendLoginIdCreated: vi.fn(),
	sendPrivateLessonTransferDone: vi.fn(),
	sendPrivateLessonWelcomeEmail,
	sendStudentEmailConfirmation: vi.fn()
}));
vi.mock('#lib/server/rateLimiter.ts', () => ({ checkSignupRateLimitByIP }));

import { actions, load } from '../+page.server';

type CreateEvent = Parameters<typeof actions.create>[0];
type LoadEvent = Parameters<typeof load>[0];

const JETON = 'AbCdEfGhJkMnPqRsTuVwXyZ0123456789_-abcdefgh'.slice(0, 43);
const CHAMPS = {
	password: 'Kangourou-Bleu-27',
	confirmPassword: 'Kangourou-Bleu-27',
	acceptTerms: 'true',
	consent: 'true'
};

function chargement(token = JETON) {
	const setHeaders = vi.fn();
	const event = { params: { token }, setHeaders } as unknown as LoadEvent;
	return { event, setHeaders };
}

function envoi(champs: Record<string, string> = CHAMPS, token = JETON): CreateEvent {
	return {
		params: { token },
		request: new Request(`http://localhost/auth/register/invitation/${token}?/create`, {
			method: 'POST',
			headers: {
				'content-type': 'application/x-www-form-urlencoded',
				'user-agent': 'Navigateur de test'
			},
			body: new URLSearchParams(champs)
		}),
		getClientAddress: () => '198.51.100.7'
	} as unknown as CreateEvent;
}

beforeEach(() => {
	vi.clearAllMocks();
	checkSignupRateLimitByIP.mockResolvedValue({ allowed: true });
});

describe('lecture du lien', () => {
	it('lien valable : prénom, niveau lisible, école, échéance ; ni adresse ni jeton', async () => {
		rpcMock.mockResolvedValue({
			data: {
				firstname: 'Jade',
				grade: '5',
				school_name: 'Akadada',
				expires_at: '2099-01-01T00:00:00Z',
				is_transfer: false
			},
			error: null
		});
		const { event, setHeaders } = chargement();
		const data = await load(event);

		expect(rpcMock).toHaveBeenCalledWith('get_private_lesson_invitation', { p_token: JETON });
		expect(data).toEqual({
			invitation: {
				firstname: 'Jade',
				gradeLabel: '5ème',
				schoolName: 'Akadada',
				expiresAt: '2099-01-01T00:00:00Z',
				isTransfer: false
			}
		});
		expect(JSON.stringify(data)).not.toContain(JETON);
		expect(setHeaders).toHaveBeenCalledWith({
			'X-Robots-Tag': 'noindex, nofollow',
			'Cache-Control': 'private, no-store'
		});
	});

	it('lien plus valable (null) : aucune invitation', async () => {
		rpcMock.mockResolvedValue({ data: null, error: null });
		expect(await load(chargement().event)).toEqual({ invitation: null });
	});

	it('jeton mal formé : la base n’est pas interrogée', async () => {
		expect(await load(chargement('trop-court').event)).toEqual({ invitation: null });
		expect(rpcMock).not.toHaveBeenCalled();
	});
});

describe('action « create »', () => {
	it('succès : identifiant et prénom rendus, avec la preuve de la requête', async () => {
		redeemInvitation.mockResolvedValue({
			ok: true,
			loginId: 'jade123',
			childFirstname: 'Jade',
			studentId: 's',
			classId: 'c',
			emailSent: true
		});
		const res = await actions.create(envoi());

		expect(res).toEqual({
			success: true,
			loginId: 'jade123',
			childFirstname: 'Jade',
			studentEmailGiven: false,
			emailSent: true
		});
		expect(redeemInvitation).toHaveBeenCalledWith(
			expect.anything(),
			{ welcome: sendPrivateLessonWelcomeEmail, studentEmail: expect.any(Function) },
			{
				token: JETON,
				password: 'Kangourou-Bleu-27',
				studentEmail: null,
				termsVersion: 'cgu-2026-08',
				ip: '198.51.100.7',
				userAgent: 'Navigateur de test'
			}
		);
	});

	it('adresse de l’élève : normalisée et transmise ; champ vide → aucune (S4)', async () => {
		redeemInvitation.mockResolvedValue({ ok: true, loginId: 'jade123', childFirstname: 'Jade' });
		const res = await actions.create(envoi({ ...CHAMPS, studentEmail: ' Jade@Example.com ' }));
		expect(res).toMatchObject({ success: true, studentEmailGiven: true });
		expect(redeemInvitation.mock.lastCall?.[2]).toMatchObject({ studentEmail: 'jade@example.com' });

		await actions.create(envoi({ ...CHAMPS, studentEmail: '' }));
		expect(redeemInvitation.mock.lastCall?.[2]).toMatchObject({ studentEmail: null });
	});

	it.each(['pas-une-adresse', childAccountEmail('jade123')])(
		'adresse de l’élève refusée (%s) : erreur sur le champ, rien n’est créé',
		async (studentEmail) => {
			const res = await actions.create(envoi({ ...CHAMPS, studentEmail }));
			expect(res).toMatchObject({ status: 400 });
			expect(JSON.stringify(res)).toContain('studentEmail');
			expect(redeemInvitation).not.toHaveBeenCalled();
		}
	);

	it('adresse de l’élève = celle du parent : erreur sur le champ', async () => {
		redeemInvitation.mockResolvedValue({ ok: false, reason: 'parent_email' });
		const res = await actions.create(envoi({ ...CHAMPS, studentEmail: 'parent@exemple.fr' }));
		expect(res).toMatchObject({ status: 400 });
		expect(JSON.stringify(res)).toContain("C'est votre adresse");
	});

	it('consentement non coché : refus sur le champ, rien n’est créé', async () => {
		const res = await actions.create(envoi({ ...CHAMPS, consent: 'false' }));
		expect(res).toMatchObject({ status: 400, data: { errors: { consent: expect.any(Array) } } });
		expect(redeemInvitation).not.toHaveBeenCalled();
	});

	it('limite de débit atteinte : refus avant toute création', async () => {
		checkSignupRateLimitByIP.mockResolvedValue({ allowed: false, message: 'Trop d’essais.' });
		const res = await actions.create(envoi());
		expect(res).toMatchObject({ status: 429, data: { error: 'Trop d’essais.' } });
		expect(redeemInvitation).not.toHaveBeenCalled();
	});

	it('jeton mal formé : lien plus valable, sans rien tenter', async () => {
		const res = await actions.create(envoi(CHAMPS, 'x'));
		expect(res).toMatchObject({ status: 410, data: { invalid: true } });
		expect(redeemInvitation).not.toHaveBeenCalled();
	});

	it.each([
		['invalid', 410, { invalid: true }],
		['in_use', 409, { error: expect.stringContaining('en cours de création') }],
		['weak_password', 400, { errors: { password: [expect.stringContaining('trop faible')] } }],
		['server_error', 500, { error: expect.stringContaining('Réessayez') }]
	])('refus « %s » → %i', async (reason, status, data) => {
		redeemInvitation.mockResolvedValue({ ok: false, reason });
		expect(await actions.create(envoi())).toMatchObject({ status, data });
	});

	it('exception : erreur serveur, pas de 500 non géré', async () => {
		redeemInvitation.mockRejectedValue(new Error('panne'));
		expect(await actions.create(envoi())).toMatchObject({ status: 500 });
	});
});

describe('action « accept » : élève qui a déjà un compte', () => {
	const accepter = (champs: Record<string, string>, token = JETON) =>
		actions.accept(envoi(champs, token) as never);

	it('accord donné : merci, sans identifiant ni adresse', async () => {
		acceptTransfer.mockResolvedValue({
			ok: true,
			childFirstname: 'Jade',
			studentId: 'e',
			classId: 'c',
			carnetSent: true
		});
		expect(await accepter({ consent: 'true' })).toEqual({
			transferred: true,
			childFirstname: 'Jade',
			carnetSent: true
		});
		expect(acceptTransfer.mock.calls[0][2]).toEqual({
			token: JETON,
			ip: '198.51.100.7',
			userAgent: 'Navigateur de test'
		});
	});

	it('case non cochée, jeton mal formé ou trop d’essais : rien n’est fait', async () => {
		expect(await accepter({ consent: 'false' })).toMatchObject({ status: 400 });
		expect(await accepter({ consent: 'true' }, 'court')).toMatchObject({ status: 410 });
		checkSignupRateLimitByIP.mockResolvedValue({ allowed: false, message: 'Trop' });
		expect(await accepter({ consent: 'true' })).toMatchObject({ status: 429 });
		expect(acceptTransfer).not.toHaveBeenCalled();
	});

	it.each([
		['invalid', 410],
		['server_error', 500]
	])('%s → %i', async (reason, status) => {
		acceptTransfer.mockResolvedValue({ ok: false, reason });
		expect(await accepter({ consent: 'true' })).toMatchObject({ status });
	});
});
