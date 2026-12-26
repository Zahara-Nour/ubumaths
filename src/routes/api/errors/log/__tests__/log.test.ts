/**
 * POST /api/errors/log — route ouverte aux visiteurs sans compte
 *
 * Une erreur « critical » déclenche une notification urgente aux admins. Un
 * visiteur anonyme pouvait donc en envoyer 20 par minute. Sans session, la
 * gravité est ramenée à « error » : l'erreur est gardée, l'alerte ne part pas.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const logErrorMock = vi.fn();
const getUserContextMock = vi.fn(async () => ({ user_id: 'u1', user_role: 'student' }));

vi.mock('#lib/server/errorMonitoring.ts', () => ({
	logError: (...args: unknown[]) => logErrorMock(...args),
	getUserContext: () => getUserContextMock()
}));
const rateLimitMock = vi.fn();
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({
	rateLimit: (...args: unknown[]) => rateLimitMock(...args)
}));

import { POST } from '../+server';
import { logErrorSchema } from '#lib/server/validation/errors.ts';

type PostEvent = Parameters<typeof POST>[0];

function event(
	body: unknown,
	user: { id: string } | null,
	status: 'approved' | 'pending' | null = user ? 'approved' : null
): PostEvent {
	return {
		request: new Request('http://localhost/api/errors/log', {
			method: 'POST',
			body: JSON.stringify(body)
		}),
		locals: {
			supabase: {},
			safeGetSession: async () => ({ user }),
			profile: status ? { id: user?.id, status, role: 'teacher' } : null
		},
		getClientAddress: () => '127.0.0.1'
	} as unknown as PostEvent;
}

const CRITICAL = {
	error_type: 'client_js',
	severity: 'critical',
	message: 'Gel de la page',
	url: '/automaths'
};

/** Gravité transmise à logError au dernier appel. */
const loggedSeverity = () =>
	(logErrorMock.mock.calls.at(-1)?.[1] as { severity: string } | undefined)?.severity;

describe('POST /api/errors/log', () => {
	beforeEach(() => {
		logErrorMock.mockReset();
		logErrorMock.mockResolvedValue({ success: true, id: 'e1' });
	});

	it('ramène « critical » à « error » pour un visiteur sans compte', async () => {
		const response = await POST(event(CRITICAL, null));

		expect(response.status).toBe(200);
		expect(loggedSeverity()).toBe('error');
	});

	it('ramène « critical » à « error » pour un compte en attente d’approbation', async () => {
		await POST(event(CRITICAL, { id: 'u2' }, 'pending'));

		expect(loggedSeverity()).toBe('error');
	});

	it('garde « critical » pour un compte approuvé', async () => {
		await POST(event(CRITICAL, { id: 'u1' }));

		expect(loggedSeverity()).toBe('critical');
	});

	it('répond 400 à un corps qui n’est pas du JSON (écart L177)', async () => {
		const illisible = {
			...event(CRITICAL, null),
			request: new Request('http://localhost/api/errors/log', {
				method: 'POST',
				body: '{pas du json'
			})
		} as PostEvent;

		await expect(POST(illisible)).rejects.toMatchObject({ status: 400 });
		expect(logErrorMock).not.toHaveBeenCalled();
	});
});

describe('charge sur la base (écart L213)', () => {
	beforeEach(() => {
		logErrorMock.mockReset();
		logErrorMock.mockResolvedValue({ success: true, id: 'e1' });
		getUserContextMock.mockClear();
	});

	it('reprend le rôle lu par le hook, sans relire le profil', async () => {
		await POST(event(CRITICAL, { id: 'u1' }));

		expect(getUserContextMock).not.toHaveBeenCalled();
		expect(logErrorMock.mock.calls.at(-1)?.[1]).toMatchObject({
			user_id: 'u1',
			user_role: 'teacher'
		});
	});

	it('garde le compte sans rôle quand le hook n’a pas lu de profil', async () => {
		await POST(event(CRITICAL, { id: 'u3' }, null));

		expect(getUserContextMock).not.toHaveBeenCalled();
		const logged = logErrorMock.mock.calls.at(-1)?.[1] as Record<string, unknown>;
		expect(logged.user_id).toBe('u3');
		expect(logged.user_role).toBeUndefined();
	});
});

describe('logErrorSchema — taille du contexte', () => {
	it('refuse un contexte de plus de 10 000 caractères', () => {
		const result = logErrorSchema.safeParse({ ...CRITICAL, context: { blob: 'x'.repeat(10_001) } });
		expect(result.success).toBe(false);
	});

	it('accepte un contexte ordinaire', () => {
		const result = logErrorSchema.safeParse({ ...CRITICAL, context: { drift: 1200 } });
		expect(result.success).toBe(true);
	});
});

describe('plafond par IP en IPv6 (L152)', () => {
	it('compte l’abonné par son préfixe /64, pas par son adresse exacte', async () => {
		logErrorMock.mockResolvedValue({ success: true, id: 'e1' });
		rateLimitMock.mockReset();
		const ev = event(CRITICAL, null);
		(ev as unknown as { getClientAddress: () => string }).getClientAddress = () =>
			'2001:db8:1:2:aaaa::7';
		await POST(ev);
		expect(rateLimitMock).toHaveBeenCalledWith('error-log:2001:db8:1:2', 20, 60000);
	});
});
