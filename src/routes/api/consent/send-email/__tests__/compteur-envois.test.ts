/**
 * Renvoi du courriel de consentement : le compteur ne compte que les envois partis.
 * ================================================================================
 *
 * Le quota (5 courriels par élève) se lit dans `email_count`. Le compteur était
 * augmenté avant l'envoi Brevo, sans retour arrière : chaque panne de Brevo (clé
 * refusée, IP bloquée) mangeait une unité du quota sans qu'aucun courriel parte,
 * jusqu'à bloquer l'élève (incident du 2026-11-11). Désormais l'envoi est réservé
 * sous condition (une seule requête simultanée passe), puis rendu si Brevo refuse.
 *
 * Le lien : chaque envoi fabrique un code neuf, dont la base ne garde que l'empreinte
 * (T52). Si rien ne part, l'ancienne empreinte est remise : l'ancien lien reste valable.
 *
 * @module routes/api/consent/send-email/compteur-envois.test
 */

import { createHash } from 'node:crypto';
import { describe, it, expect, vi, beforeEach } from 'vitest';

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440001';
const STUDENT_ID = '550e8400-e29b-41d4-a716-446655440002';
const CONSENT_ID = '550e8400-e29b-41d4-a716-446655440003';
const OLD_HASH = 'a'.repeat(64);
const PARENT_EMAIL = 'parent' + '@example.com';

const sendConsentEmail = vi.fn();

vi.mock('#lib/server/email/brevo.ts', () => ({
	isBrevoConfigured: () => true,
	sendConsentEmail: (...args: unknown[]) => sendConsentEmail(...args)
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({
		user: { id: TEACHER_ID },
		profile: { id: TEACHER_ID, email: 'prof' + '@example.com', firstname: 'A', lastname: 'B' }
	})
}));
vi.mock('#lib/server/middleware/student-access.ts', () => ({
	verifyTeacherStudent: async () => true
}));
/**
 * Le client service (création, réservation, empreinte) sert les mêmes données que celui du
 * prof, mais ses écritures sont marquées `service` : la création d'une demande par le client
 * du prof serait refusée en prod par la garde Q76 (T53).
 */
let serviceClient: unknown = null;
const serviceOf = new WeakMap<object, unknown>();
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => serviceClient
}));

interface Existing {
	email_count: number;
	/** Statut de la demande ; `pending` par défaut. */
	status?: 'pending' | 'granted' | 'expired';
	/** Adresse de la demande ; celle du renvoi par défaut. */
	parent_email?: string;
}

/**
 * Faux client : `parental_consents` sert le décompte du quota (chaîne attendue),
 * la dernière demande (`single` avant insert) et la demande créée (`single` après insert).
 * Chaque `update`/`insert` est relevé avec ses filtres.
 */
function fakeSupabase(existing: Existing | null, updateRows: unknown[] = [{ id: CONSENT_ID }]) {
	const writes: {
		op: 'insert' | 'update';
		via: 'prof' | 'service';
		payload: Record<string, unknown>;
		filters: [string, unknown][];
	}[] = [];
	const future = new Date(Date.now() + 86_400_000).toISOString();

	function consentsChain(via: 'prof' | 'service') {
		let lastOp: 'select' | 'insert' | 'update' = 'select';
		const chain: Record<string, unknown> = {};
		for (const m of ['select', 'order', 'limit']) chain[m] = vi.fn(() => chain);
		chain.eq = vi.fn((col: string, value: unknown) => {
			writes.at(-1)?.filters.push([col, value]);
			return chain;
		});
		chain.insert = vi.fn((payload: Record<string, unknown>) => {
			lastOp = 'insert';
			writes.push({ op: 'insert', via, payload, filters: [] });
			return chain;
		});
		chain.update = vi.fn((payload: Record<string, unknown>) => {
			lastOp = 'update';
			writes.push({ op: 'update', via, payload, filters: [] });
			return chain;
		});
		chain.single = vi.fn(async () => {
			if (lastOp === 'insert') {
				return { data: { id: CONSENT_ID, expires_at: future }, error: null };
			}
			return existing
				? {
						data: {
							id: CONSENT_ID,
							email_count: existing.email_count,
							status: existing.status ?? 'pending',
							consent_token_hash: OLD_HASH,
							expires_at: future,
							parent_email: existing.parent_email ?? PARENT_EMAIL
						},
						error: null
					}
				: { data: null, error: { code: 'PGRST116' } };
		});
		chain.then = (resolve: (v: unknown) => unknown) =>
			Promise.resolve(
				lastOp === 'update'
					? { data: updateRows, error: null }
					: {
							data: existing
								? [{ email_count: existing.email_count, status: existing.status ?? 'pending' }]
								: [],
							error: null
						}
			).then(resolve);
		return chain;
	}

	const makeClient = (via: 'prof' | 'service') => ({
		from: vi.fn((table: string) => {
			if (table === 'parental_consents') return consentsChain(via);
			if (table === 'profiles') {
				const c: Record<string, unknown> = {};
				for (const m of ['select', 'eq']) c[m] = vi.fn(() => c);
				c.single = vi.fn(async () => ({
					data: { id: STUDENT_ID, firstname: 'Camille', lastname: 'Test', grade: '6e' },
					error: null
				}));
				return c;
			}
			if (table === 'class_members') {
				const c: Record<string, unknown> = {};
				for (const m of ['select', 'eq', 'limit']) c[m] = vi.fn(() => c);
				c.single = vi.fn(async () => ({ data: null, error: { code: 'PGRST116' } }));
				return c;
			}
			throw new Error(`Table inattendue : ${table}`);
		})
	});
	const client = makeClient('prof');
	serviceOf.set(client, makeClient('service'));
	return { client, writes };
}

function post(client: unknown) {
	return {
		request: new Request('http://localhost/api/consent/send-email', {
			method: 'POST',
			body: JSON.stringify({ student_id: STUDENT_ID, parent_email: PARENT_EMAIL })
		}),
		locals: { supabase: client }
	} as never;
}

async function call(client: unknown): Promise<{ status: number }> {
	serviceClient = serviceOf.get(client as object);
	const { POST } = await import('../+server');
	try {
		const res = await POST(post(client));
		return { status: res.status };
	} catch (err) {
		return { status: (err as { status: number }).status };
	}
}

function hashOf(token: string): string {
	return createHash('sha256').update(token).digest('hex');
}

/** Code du lien passé à Brevo. */
function sentToken(): string {
	const [call] = sendConsentEmail.mock.calls;
	if (!call) throw new Error('aucun courriel envoyé');
	return (call[1] as { consentToken: string }).consentToken;
}

/** Valeur finale de `email_count` écrite par l'endpoint (null si jamais écrite). */
function countWritten(writes: { payload: Record<string, unknown> }[]): unknown {
	const withCount = writes.filter((w) => 'email_count' in w.payload);
	return withCount.length ? withCount.at(-1)?.payload.email_count : null;
}

describe('api/consent/send-email : compteur d’envois', () => {
	beforeEach(() => {
		vi.resetModules();
		sendConsentEmail.mockReset();
	});

	it('renvoi accepté par Brevo : compteur + 1, réservé sous condition, sur la bonne demande', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client, writes } = fakeSupabase({ email_count: 2 });

		expect((await call(client)).status).toBe(200);
		expect(countWritten(writes)).toBe(3);
		const reservation = writes.find((w) => w.payload.email_count === 3);
		// Le compteur s'écrit sur la demande dont le lien part, et seulement s'il n'a pas bougé.
		expect(reservation?.filters).toContainEqual(['id', CONSENT_ID]);
		expect(reservation?.filters).toContainEqual(['email_count', 2]);
		// Accordée ou fermée entre-temps : rien ne part.
		expect(reservation?.filters).toContainEqual(['status', 'pending']);
	});

	it('toute écriture passe par le client service, date d’envoi comprise (T54, T55)', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client, writes } = fakeSupabase({ email_count: 2 });

		expect((await call(client)).status).toBe(200);
		// Le client service ignore la RLS : sans ce filtre, toutes les demandes seraient datées.
		const dated = writes.find((w) => 'last_email_sent_at' in w.payload);
		expect(dated?.filters).toContainEqual(['id', CONSENT_ID]);
		expect(writes.filter((w) => w.via !== 'service')).toEqual([]);
	});

	it('autre adresse : l’ancienne demande est fermée par le client service', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client, writes } = fakeSupabase({
			email_count: 2,
			parent_email: 'ancienne' + '@example.com'
		});

		expect((await call(client)).status).toBe(200);
		expect(writes[0]).toMatchObject({ via: 'service', payload: { status: 'expired' } });
		expect(writes[0]?.filters).toEqual([
			['id', CONSENT_ID],
			['status', 'pending']
		]);
		expect(writes.filter((w) => w.via !== 'service')).toEqual([]);
	});

	it('renvoi : lien neuf, seule son empreinte est écrite, jamais le code', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client, writes } = fakeSupabase({ email_count: 2 });

		expect((await call(client)).status).toBe(200);
		const token = sentToken();
		expect(hashOf(token)).not.toBe(OLD_HASH);
		const reservation = writes.find((w) => w.payload.email_count === 3);
		expect(reservation?.payload.consent_token_hash).toBe(hashOf(token));
		expect(JSON.stringify(writes)).not.toContain(token);
	});

	it('renvoi refusé par Brevo : la réservation est rendue, compteur revenu à 2', async () => {
		sendConsentEmail.mockResolvedValue({ success: false, error: 'Key not found' });
		const { client, writes } = fakeSupabase({ email_count: 2 });

		expect((await call(client)).status).toBe(500);
		expect(countWritten(writes)).toBe(2);
		// L'ancien lien redevient valable, et seulement si l'empreinte est encore la nôtre.
		const release = writes.find((w) => w.payload.email_count === 2);
		expect(release?.payload.consent_token_hash).toBe(OLD_HASH);
		expect(release?.filters).toContainEqual(['consent_token_hash', hashOf(sentToken())]);
	});

	it('envoi qui lève une exception : réservation rendue, ancien lien remis', async () => {
		sendConsentEmail.mockRejectedValue(new Error('gabarit introuvable'));
		const { client, writes } = fakeSupabase({ email_count: 2 });

		expect((await call(client)).status).toBe(500);
		expect(countWritten(writes)).toBe(2);
		const release = writes.find((w) => w.payload.email_count === 2);
		expect(release?.payload.consent_token_hash).toBe(OLD_HASH);
	});

	it('accord déjà donné : 409, aucune nouvelle demande, aucun courriel', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client, writes } = fakeSupabase({ email_count: 1, status: 'granted' });

		expect((await call(client)).status).toBe(409);
		expect(writes).toHaveLength(0);
		expect(sendConsentEmail).not.toHaveBeenCalled();
	});

	it('première demande acceptée par Brevo : compteur à 1', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client, writes } = fakeSupabase(null);

		expect((await call(client)).status).toBe(200);
		const insert = writes.find((w) => w.op === 'insert');
		expect(insert?.via).toBe('service');
		expect(insert?.payload.email_count).toBe(0);
		expect(insert?.payload.consent_token_hash).toBe(hashOf(sentToken()));
		expect(insert?.payload).not.toHaveProperty('consent_token');
		expect(countWritten(writes)).toBe(1);
	});

	it('première demande refusée par Brevo : demande à 0 envoi', async () => {
		sendConsentEmail.mockResolvedValue({ success: false, error: 'unrecognised IP' });
		const { client, writes } = fakeSupabase(null);

		expect((await call(client)).status).toBe(500);
		expect(countWritten(writes)).toBe(0);
	});

	it('réservation refusée (double clic perdu, ou RLS : zéro ligne) : 409, aucun courriel', async () => {
		sendConsentEmail.mockResolvedValue({ success: true, messageId: 'm1' });
		const { client } = fakeSupabase({ email_count: 2 }, []);

		expect((await call(client)).status).toBe(409);
		expect(sendConsentEmail).not.toHaveBeenCalled();
	});
});
