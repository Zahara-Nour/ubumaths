/**
 * Carnet de liaison — rejets signalés par Brevo (écart L78)
 * =========================================================
 *
 * La base est simulée : on vérifie QUELLE écriture part pour quel événement.
 * Le passage par les vraies contraintes est prouvé par
 * `tests/integration/carnet-rejets-brevo.test.ts`.
 */
import { createHash } from 'node:crypto';
import { describe, it, expect, vi, beforeEach } from 'vitest';

// Types

interface Call {
	payload: Record<string, unknown>;
	filters: [string, string, unknown][];
}

// Simulations

vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => {
		throw new Error('le test passe sa propre base');
	}
}));
vi.mock('#lib/server/email/brevo.ts', () => ({}));

const { applyBrevoEvents, isBrevoWebhookToken } = await import('../rejets');

// Variables

let calls: Call[] = [];
let result: { data: unknown; error: { code?: string; message?: string } | null };

// Functions

function sha256(text: string): string {
	return createHash('sha256').update(text).digest('hex');
}

function fakeService() {
	return {
		from(table: string) {
			expect(table).toBe('parent_contacts');
			const call: Call = { payload: {}, filters: [] };
			const chain = {
				update(payload: Record<string, unknown>) {
					call.payload = payload;
					return chain;
				},
				eq(col: string, v: unknown) {
					call.filters.push(['eq', col, v]);
					return chain;
				},
				in(col: string, v: unknown) {
					call.filters.push(['in', col, v]);
					return chain;
				},
				is(col: string, v: unknown) {
					call.filters.push(['is', col, v]);
					return chain;
				},
				select() {
					calls.push(call);
					return Promise.resolve(result);
				}
			};
			return chain;
		}
	} as never;
}

beforeEach(() => {
	calls = [];
	result = { data: [{ id: 'c1' }, { id: 'c2' }], error: null };
});

describe('applyBrevoEvents', () => {
	it('rejet définitif : toutes les adresses actives de cette empreinte passent « invalid »', async () => {
		const report = await applyBrevoEvents(
			{ event: 'hard_bounce', email: '  Parent@Example.TEST ' },
			fakeService()
		);
		expect(report).toEqual({ invalid: 2, stopped: 0 });
		expect(calls).toEqual([
			{
				payload: { status: 'invalid' },
				filters: [
					['eq', 'email_hash', sha256('parent@example.test')],
					['in', 'status', ['pending', 'confirmed']]
				]
			}
		]);
	});

	it('adresse mal formée signalée par Brevo : « invalid » aussi', async () => {
		await applyBrevoEvents({ event: 'invalid_email', email: 'parent@example.test' }, fakeService());
		expect(calls[0].payload).toEqual({ status: 'invalid' });
	});

	it('spam : courriels arrêtés, adresses confirmées seulement', async () => {
		const report = await applyBrevoEvents(
			{ event: 'spam', email: 'parent@example.test' },
			fakeService()
		);
		expect(report).toEqual({ invalid: 0, stopped: 2 });
		expect(Object.keys(calls[0].payload)).toEqual(['emails_stopped_at']);
		expect(calls[0].filters).toEqual([
			['eq', 'email_hash', sha256('parent@example.test')],
			['eq', 'status', 'confirmed'],
			['is', 'emails_stopped_at', null]
		]);
	});

	it('boîte pleine, ouverture, livraison… : rien ne s’écrit', async () => {
		for (const event of ['soft_bounce', 'delivered', 'opened', 'request', 'blocked']) {
			await applyBrevoEvents({ event, email: 'parent@example.test' }, fakeService());
		}
		expect(calls).toEqual([]);
	});

	it('sans adresse ou adresse illisible : rien ne s’écrit', async () => {
		await applyBrevoEvents(
			[{ event: 'hard_bounce' }, { event: 'hard_bounce', email: 'pas-une-adresse' }],
			fakeService()
		);
		expect(calls).toEqual([]);
	});

	it('lot : chaque événement compte', async () => {
		result = { data: [{ id: 'c1' }], error: null };
		const report = await applyBrevoEvents(
			[
				{ event: 'hard_bounce', email: 'a@example.test' },
				{ event: 'spam', email: 'b@example.test' },
				{ event: 'delivered', email: 'c@example.test' }
			],
			fakeService()
		);
		expect(report).toEqual({ invalid: 1, stopped: 1 });
		expect(calls).toHaveLength(2);
	});

	it('lot avec une entrée illisible : les autres s’appliquent', async () => {
		const { brevoWebhookSchema } = await import('../rejets');
		const parsed = brevoWebhookSchema.safeParse([
			null,
			{ event: 'hard_bounce', email: null },
			{ event: 42 },
			{ event: 'hard_bounce', email: 'parent@example.test' }
		]);
		expect(parsed.success).toBe(true);
		if (!parsed.success) return;
		await applyBrevoEvents(parsed.data, fakeService());
		expect(calls).toHaveLength(1);
		expect(calls[0].filters[0]).toEqual(['eq', 'email_hash', sha256('parent@example.test')]);
	});

	it('panne de base en plein lot : erreur levée, le reste attend le renvoi de Brevo', async () => {
		let n = 0;
		const service = fakeService() as unknown as { from: (t: string) => unknown };
		const from = service.from.bind(service);
		service.from = (t: string) => {
			n += 1;
			if (n === 2) result = { data: null, error: { code: '57014' } };
			return from(t);
		};
		await expect(
			applyBrevoEvents(
				[
					{ event: 'hard_bounce', email: 'a@example.test' },
					{ event: 'hard_bounce', email: 'b@example.test' },
					{ event: 'hard_bounce', email: 'c@example.test' }
				],
				service as never
			)
		).rejects.toThrow();
		expect(calls).toHaveLength(2);
	});

	it('panne de base : erreur levée (la route répond 500, Brevo réessaie)', async () => {
		result = { data: null, error: { code: '57014', message: 'timeout' } };
		await expect(
			applyBrevoEvents({ event: 'hard_bounce', email: 'parent@example.test' }, fakeService())
		).rejects.toThrow();
	});
});

describe('isBrevoWebhookToken', () => {
	const SECRET = 'secret-du-webhook-brevo-0123456789abcdef';
	it('bon secret seulement', () => {
		expect(isBrevoWebhookToken(`Bearer ${SECRET}`, SECRET)).toBe(true);
		expect(isBrevoWebhookToken(`bearer ${SECRET}`, SECRET)).toBe(true);
		expect(isBrevoWebhookToken(SECRET, SECRET)).toBe(false);
		expect(isBrevoWebhookToken(`Bearer ${SECRET.slice(1)}`, SECRET)).toBe(false);
		expect(isBrevoWebhookToken(null, SECRET)).toBe(false);
	});
});
