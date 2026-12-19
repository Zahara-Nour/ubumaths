/**
 * POST /api/vip-cards/exchange : consentement parental (écart L172)
 * =================================================================
 *
 * Un élève qui échange ses propres cartes doit avoir le consentement parental,
 * comme pour utiliser (`use-card`) ou vendre (`sell`) une carte.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import type { RequestEvent } from '@sveltejs/kit';
import { createMockSupabase } from '#tests/helpers/supabase/mock-client.ts';
import { createMockLocals } from '#tests/helpers/supabase/mock-locals.ts';
import { createMockRequest } from '#tests/helpers/supabase/mock-request.ts';

const STUDENT_ID = '550e8400-e29b-41d4-a716-446655440001';

const BODY = {
	studentId: STUDENT_ID,
	mode: 'replace_random',
	cardsToDiscard: ['660e8400-e29b-41d4-a716-446655440010'],
	actionCardInstanceId: '660e8400-e29b-41d4-a716-446655440020'
};

function studentLocals(consent: { consent_required: boolean; consent_granted_at: string | null }) {
	const supabase = createMockSupabase();
	supabase._mockChain.single.mockResolvedValue({
		data: {
			id: STUDENT_ID,
			role: 'student',
			consent_grace_period_ends: null,
			vip_cards: {},
			...consent
		},
		error: null
	});
	const locals = createMockLocals(STUDENT_ID, supabase, 'student');
	// requireAuth réutilise le profil posé par le hook : il porte les champs de consentement
	Object.assign(locals.profile ?? {}, { consent_grace_period_ends: null, ...consent });
	return locals;
}

async function callExchange(locals: ReturnType<typeof createMockLocals>) {
	const { POST } = await import('../+server');
	const event = { request: createMockRequest(BODY), locals } as unknown as RequestEvent;
	try {
		await POST(event as Parameters<typeof POST>[0]);
		return null;
	} catch (err: unknown) {
		return err as { status?: number; body?: { message?: string } };
	}
}

describe('POST /api/vip-cards/exchange : consentement parental', () => {
	beforeEach(() => {
		vi.resetModules();
	});

	it('refuse l’élève sans consentement parental (403)', async () => {
		const err = await callExchange(
			studentLocals({ consent_required: true, consent_granted_at: null })
		);
		expect(err?.status).toBe(403);
		expect(err?.body?.message).toMatch(/Consentement parental requis/);
	});

	it('laisse passer l’élève qui a le consentement au-delà de ce contrôle', async () => {
		const err = await callExchange(
			studentLocals({ consent_required: true, consent_granted_at: '2026-09-01T00:00:00Z' })
		);
		expect(err?.body?.message ?? '').not.toMatch(/Consentement parental requis/);
	});
});
