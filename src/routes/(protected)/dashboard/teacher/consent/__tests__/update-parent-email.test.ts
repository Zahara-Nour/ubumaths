/**
 * Action « Modifier l'adresse du parent » (page prof du consentement)
 * ===================================================================
 *
 * Audit de la PR 3, M1 : l'adresse d'une demande déjà `granted` est celle que le parent a
 * confirmée ; c'est là que part le lien « Mot de passe oublié » de l'enfant. La réécrire
 * enverrait ce lien à une adresse que personne n'a confirmée → refus (David, 2026-10-21).
 * Demande EN ATTENTE (contre-revue) : son lien est peut-être déjà parti à l'ancienne adresse ;
 * il accorderait la demande à la nouvelle. La demande est fermée, une nouvelle est créée.
 * T53 : la nouvelle demande est créée par le client service, jamais par celui du prof (qui
 * crée la demande choisit l'empreinte, donc connaîtrait le lien qui l'accorde).
 * T54, T55 : toute modification passe aussi par le client service.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';

vi.mock('#lib/server/email/brevo.ts', () => ({ isBrevoConfigured: () => true }));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: TEACHER_ID } })),
	requireRoles: vi.fn()
}));
vi.mock('#lib/server/middleware/student-access.ts', () => ({
	verifyTeacherStudent: vi.fn(async () => true)
}));
const { closePendingConsentRequest } = vi.hoisted(() => ({
	closePendingConsentRequest: vi.fn()
}));
const LINK_HASH = 'b'.repeat(64);
vi.mock('#lib/server/parental-consent-requests.ts', () => ({
	closePendingConsentRequest,
	newConsentLink: () => ({ token: 'jeton-du-lien', hash: LINK_HASH })
}));

const { serviceInsert, serviceUpdate, serviceFilters, updatedRows } = vi.hoisted(() => ({
	serviceInsert: vi.fn(),
	serviceUpdate: vi.fn(),
	serviceFilters: vi.fn(),
	updatedRows: { value: [{ id: 'c1' }] as { id: string }[] }
}));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({
		marque: 'service',
		from: () => ({
			update: (payload: unknown) => {
				serviceUpdate(payload);
				const chain = {
					eq: (...args: unknown[]) => (serviceFilters('eq', ...args), chain),
					neq: (...args: unknown[]) => (serviceFilters('neq', ...args), chain),
					select: () => Promise.resolve({ data: updatedRows.value, error: null })
				};
				return chain;
			},
			insert: (payload: unknown) => {
				serviceInsert(payload);
				return Promise.resolve({ error: null });
			}
		})
	})
}));

const { actions } = await import('../+page.server');
const { verifyTeacherStudent } = await import('#lib/server/middleware/student-access.ts');

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440000';
const STUDENT_ID = '550e8400-e29b-41d4-a716-446655440001';

type Existing = { id: string; status: string; parent_email: string } | null;

/** Client factice : lecture de la dernière demande, puis mise à jour ou création. */
function makeSupabase(existing: Existing, older: NonNullable<Existing>[] = []) {
	const calls = { update: vi.fn(), insert: vi.fn() };
	const from = vi.fn(() => {
		let mode: 'read' | 'update' = 'read';
		const chain: Record<string, unknown> = {};
		chain.select = vi.fn(() =>
			mode === 'update' ? Promise.resolve({ data: [{ id: 'c1' }], error: null }) : chain
		);
		chain.eq = vi.fn(() => chain);
		chain.neq = vi.fn(() => chain);
		// Lecture : la dernière demande d'abord.
		chain.order = vi.fn(() =>
			Promise.resolve({ data: existing ? [existing, ...older] : older, error: null })
		);
		chain.update = vi.fn((payload: unknown) => {
			mode = 'update';
			calls.update(payload);
			return chain;
		});
		chain.insert = vi.fn((payload: unknown) => {
			calls.insert(payload);
			return Promise.resolve({ error: null });
		});
		return chain;
	});
	return { supabase: { from }, calls };
}

async function modifier(existing: Existing, older: NonNullable<Existing>[] = []) {
	const { supabase, calls } = makeSupabase(existing, older);
	const form = new FormData();
	form.set('studentId', STUDENT_ID);
	form.set('parentEmail', 'autre@exemple.fr');
	const res = (await actions.updateParentEmail({
		request: new Request('http://localhost/dashboard/teacher/consent', {
			method: 'POST',
			body: form
		}),
		locals: { supabase }
	} as never)) as { status?: number; data?: { error?: string }; success?: boolean };
	return { res, calls };
}

beforeEach(() => {
	vi.clearAllMocks();
	closePendingConsentRequest.mockResolvedValue(true);
	updatedRows.value = [{ id: 'c1' }];
});

const ANCIENNE = 'ancienne@exemple.fr';

describe('updateParentEmail', () => {
	it('demande confirmée (granted) → refus, adresse intacte', async () => {
		const { res, calls } = await modifier({ id: 'c1', status: 'granted', parent_email: ANCIENNE });
		expect(res.status).toBe(409);
		expect(res.data?.error).toMatch(/confirm/);
		expect(calls.update).not.toHaveBeenCalled();
		expect(calls.insert).not.toHaveBeenCalled();
	});

	it('accord sur une demande plus ancienne que la dernière → refus, aucune écriture', async () => {
		const { res } = await modifier({ id: 'c2', status: 'pending', parent_email: ANCIENNE }, [
			{ id: 'c1', status: 'granted', parent_email: ANCIENNE }
		]);
		expect(res.status).toBe(409);
		expect(closePendingConsentRequest).not.toHaveBeenCalled();
		expect(serviceInsert).not.toHaveBeenCalled();
	});

	it('demande en attente, autre adresse → ancienne fermée, nouvelle demande (jeton neuf)', async () => {
		const { res, calls } = await modifier({ id: 'c1', status: 'pending', parent_email: ANCIENNE });
		expect(res).toEqual({ success: true });
		expect(closePendingConsentRequest).toHaveBeenCalledWith(
			expect.objectContaining({ marque: 'service' }),
			'c1'
		);
		expect(calls.update).not.toHaveBeenCalled();
		expect(calls.insert).not.toHaveBeenCalled();
		expect(serviceInsert).toHaveBeenCalledWith(
			expect.objectContaining({
				parent_email: 'autre@exemple.fr',
				status: 'pending',
				// Seule l'empreinte du lien est écrite (T52).
				consent_token_hash: LINK_HASH
			})
		);
	});

	it('demande en attente non fermée (RLS, accordée entre-temps) → 409, rien de créé', async () => {
		closePendingConsentRequest.mockResolvedValue(false);
		const { res, calls } = await modifier({ id: 'c1', status: 'pending', parent_email: ANCIENNE });
		expect(res.status).toBe(409);
		expect(calls.insert).not.toHaveBeenCalled();
		expect(serviceInsert).not.toHaveBeenCalled();
	});

	it('demande en attente, même adresse → rien ne change', async () => {
		const { res, calls } = await modifier({
			id: 'c1',
			status: 'pending',
			parent_email: 'autre@exemple.fr'
		});
		expect(res).toEqual({ success: true });
		expect(closePendingConsentRequest).not.toHaveBeenCalled();
		expect(calls.update).not.toHaveBeenCalled();
		expect(calls.insert).not.toHaveBeenCalled();
	});

	it('demande expirée (lien mort) → adresse mise à jour', async () => {
		const { res, calls } = await modifier({ id: 'c1', status: 'expired', parent_email: ANCIENNE });
		expect(res).toEqual({ success: true });
		expect(closePendingConsentRequest).not.toHaveBeenCalled();
		expect(calls.update).not.toHaveBeenCalled();
		expect(serviceUpdate).toHaveBeenCalledWith({ parent_email: 'autre@exemple.fr' });
		// Le client service ignore la RLS : la demande visée et le refus d'une demande
		// accordée entre-temps ne tiennent qu'à ces filtres.
		expect(serviceFilters).toHaveBeenCalledWith('eq', 'id', 'c1');
		expect(serviceFilters).toHaveBeenCalledWith('neq', 'status', 'granted');
	});

	it('demande expirée accordée entre-temps (zéro ligne) → 409', async () => {
		updatedRows.value = [];
		const { res } = await modifier({ id: 'c1', status: 'expired', parent_email: ANCIENNE });
		expect(res.status).toBe(409);
	});

	it('élève refusé au prof → 403, aucune écriture', async () => {
		vi.mocked(verifyTeacherStudent).mockResolvedValueOnce(false);
		const { res } = await modifier({ id: 'c1', status: 'pending', parent_email: ANCIENNE });
		expect(res.status).toBe(403);
		expect(closePendingConsentRequest).not.toHaveBeenCalled();
		expect(serviceUpdate).not.toHaveBeenCalled();
		expect(serviceInsert).not.toHaveBeenCalled();
	});

	it('aucune demande → création d’une demande en attente', async () => {
		const { res, calls } = await modifier(null);
		expect(res).toEqual({ success: true });
		expect(calls.insert).not.toHaveBeenCalled();
		expect(serviceInsert).toHaveBeenCalledWith(
			expect.objectContaining({
				parent_email: 'autre@exemple.fr',
				status: 'pending',
				// Seule l'empreinte du lien est écrite (T52).
				consent_token_hash: LINK_HASH
			})
		);
	});
});
