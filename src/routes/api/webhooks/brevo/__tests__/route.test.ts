/**
 * Webhook de Brevo (écart L78) : secret exigé, corps validé, panne de base → 500.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { POST } from '../+server';
import { getEnv } from '#lib/server/env.ts';
import { applyBrevoEvents } from '#lib/server/carnet/rejets.ts';

vi.mock('#lib/server/env.ts', () => ({ getEnv: vi.fn() }));
vi.mock('#lib/server/carnet/rejets.ts', async (importOriginal) => {
	const original = await importOriginal<typeof import('#lib/server/carnet/rejets.ts')>();
	return { ...original, applyBrevoEvents: vi.fn() };
});

const SECRET = 'secret-du-webhook-brevo-0123456789abcdef';

function event(body: string, headers: Record<string, string> = {}) {
	return {
		request: new Request('https://example.test/api/webhooks/brevo', {
			method: 'POST',
			headers: { 'content-type': 'application/json', ...headers },
			body
		})
	} as never;
}

const REJET = JSON.stringify({ event: 'hard_bounce', email: 'parent@example.test' });

beforeEach(() => {
	vi.clearAllMocks();
	vi.mocked(getEnv).mockReturnValue({ BREVO_WEBHOOK_SECRET: SECRET } as ReturnType<typeof getEnv>);
	vi.mocked(applyBrevoEvents).mockResolvedValue({ invalid: 1, stopped: 0 });
});

describe('POST /api/webhooks/brevo', () => {
	it('sans secret : 401, rien ne change', async () => {
		await expect(POST(event(REJET))).rejects.toMatchObject({ status: 401 });
		expect(applyBrevoEvents).not.toHaveBeenCalled();
	});

	it('secret faux : 401, rien ne change', async () => {
		await expect(POST(event(REJET, { authorization: `Bearer ${SECRET}x` }))).rejects.toMatchObject({
			status: 401
		});
		expect(applyBrevoEvents).not.toHaveBeenCalled();
	});

	it('variable absente sur le serveur : 503', async () => {
		vi.mocked(getEnv).mockReturnValue({} as ReturnType<typeof getEnv>);
		await expect(POST(event(REJET, { authorization: `Bearer ${SECRET}` }))).rejects.toMatchObject({
			status: 503
		});
		expect(applyBrevoEvents).not.toHaveBeenCalled();
	});

	it('corps illisible ou mal formé : 400', async () => {
		const auth = { authorization: `Bearer ${SECRET}` };
		await expect(POST(event('{pas du json', auth))).rejects.toMatchObject({ status: 400 });
		await expect(
			POST(event(JSON.stringify({ email: 'a@example.test' }), auth))
		).rejects.toMatchObject({
			status: 400
		});
		const tropLong = JSON.stringify(Array.from({ length: 101 }, () => ({ event: 'spam' })));
		await expect(POST(event(tropLong, auth))).rejects.toMatchObject({ status: 400 });
		expect(applyBrevoEvents).not.toHaveBeenCalled();
	});

	it('bon secret : l’événement est appliqué, 200', async () => {
		const res = await POST(event(REJET, { authorization: `Bearer ${SECRET}` }));
		expect(res.status).toBe(200);
		expect(applyBrevoEvents).toHaveBeenCalledWith({
			event: 'hard_bounce',
			email: 'parent@example.test'
		});
	});

	it('panne de base : 500 (Brevo réessaie)', async () => {
		vi.mocked(applyBrevoEvents).mockRejectedValue(new Error('base'));
		await expect(POST(event(REJET, { authorization: `Bearer ${SECRET}` }))).rejects.toMatchObject({
			status: 500
		});
	});
});
