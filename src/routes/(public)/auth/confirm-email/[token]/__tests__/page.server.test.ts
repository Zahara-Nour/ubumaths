/**
 * /auth/confirm-email/[token] — l'affichage ne confirme rien (antivirus de messagerie) ; seul le
 * bouton le fait. La confirmation est prouvée par tests/integration/adresse-personnelle-eleve.test.ts.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const { confirmStudentEmail, rateLimit } = vi.hoisted(() => ({
	confirmStudentEmail: vi.fn(),
	rateLimit: vi.fn()
}));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: () => ({}) }));
vi.mock('#lib/server/student-email.ts', () => ({ confirmStudentEmail }));
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({ rateLimit }));

const { actions, load } = await import('../+page.server');
const JETON = 'AbCdEfGhJkMnPqRsTuVwXyZ0123456789_-abcdefgh'.slice(0, 43);

function confirmer(token = JETON) {
	return actions.confirm({ params: { token }, getClientAddress: () => '198.51.100.7' } as never);
}

beforeEach(() => {
	vi.clearAllMocks();
	rateLimit.mockResolvedValue(undefined);
});

describe('/auth/confirm-email/[token]', () => {
	it('affichage : rien n’est confirmé, ni indexé ni mis en cache', async () => {
		const setHeaders = vi.fn();
		expect(await load({ params: { token: JETON }, setHeaders } as never)).toEqual({
			wellFormed: true
		});
		expect(confirmStudentEmail).not.toHaveBeenCalled();
		expect(setHeaders).toHaveBeenCalledWith({
			'X-Robots-Tag': 'noindex, nofollow',
			'Cache-Control': 'private, no-store'
		});
	});

	it('bouton : confirme ; dit si l’identifiant reste, sans le révéler', async () => {
		confirmStudentEmail.mockResolvedValue({ ok: true, loginId: 'noelie042' });
		expect(await confirmer()).toEqual({ outcome: 'confirmed', hasLoginId: true });
		confirmStudentEmail.mockResolvedValue({ ok: true, loginId: null });
		expect(await confirmer()).toEqual({ outcome: 'confirmed', hasLoginId: false });
	});

	it('lien plus valable → 410 ; panne → 500, à réessayer', async () => {
		confirmStudentEmail.mockResolvedValue({ ok: false, reason: 'invalid' });
		expect(await confirmer()).toMatchObject({ status: 410, data: { outcome: 'invalid' } });
		confirmStudentEmail.mockResolvedValue({ ok: false, reason: 'server_error' });
		expect(await confirmer()).toMatchObject({ status: 500, data: { outcome: 'error' } });
	});

	it('jeton mal formé ou débit dépassé : la base n’est pas interrogée', async () => {
		expect(await confirmer('court')).toMatchObject({ status: 410 });
		rateLimit.mockRejectedValue({ status: 429 });
		await expect(confirmer()).rejects.toMatchObject({ status: 429 });
		expect(confirmStudentEmail).not.toHaveBeenCalled();
	});
});
