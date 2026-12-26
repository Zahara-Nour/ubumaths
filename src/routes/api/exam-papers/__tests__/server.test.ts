/**
 * POST /api/exam-papers (ADR 0058, PR 3) : prof ou admin, entrée validée, sujet
 * créé (201) ou déjà là (200, `existed`). Les droits de la base sont prouvés par
 * tests/integration/sujets-examen.test.ts.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { error } from '@sveltejs/kit';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const auth = vi.hoisted(() => ({ requireRoles: vi.fn() }));
vi.mock('#lib/server/middleware/auth.ts', () => auth);

import { POST } from '../+server';

const BAC = '11111111-1111-4111-8111-111111111111';
const BODY = {
	source_type_id: BAC,
	year: 2025,
	month: 6,
	centre: 'Métropole',
	day: 1,
	variant: null
};
const ROW = {
	id: 'p1',
	year: 2025,
	month: 6,
	centre: 'Métropole',
	exam_paper_label: 'Bac 2025 Métropole juin J1'
};

function post(fake: ReturnType<typeof createFakeSupabase>, body: unknown) {
	const request = new Request('http://localhost/api/exam-papers', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: fake.client } } as unknown as Parameters<
		typeof POST
	>[0]) as Promise<Response>;
}

describe('POST /api/exam-papers', () => {
	beforeEach(() => {
		auth.requireRoles.mockReset();
		auth.requireRoles.mockResolvedValue({ user: { id: 'u' }, profile: { role: 'teacher' } });
	});

	it('prof ou admin seulement', async () => {
		auth.requireRoles.mockImplementation(async () => {
			error(403, 'Interdit');
		});
		await expect(
			post(
				createFakeSupabase(() => ({ data: ROW })),
				BODY
			)
		).rejects.toMatchObject({
			status: 403
		});
		expect(auth.requireRoles.mock.calls[0][1]).toEqual(['teacher', 'admin']);
	});

	it('corps illisible ou invalide : 400, rien d’écrit', async () => {
		const fake = createFakeSupabase(() => ({ data: ROW }));
		expect((await post(fake, '{')).status).toBe(400);
		expect((await post(fake, { ...BODY, month: 0 })).status).toBe(400);
		expect(fake.queries).toHaveLength(0);
	});

	it('crée le sujet : 201 et son nom', async () => {
		const response = await post(
			createFakeSupabase(() => ({ data: ROW })),
			BODY
		);
		expect(response.status).toBe(201);
		expect(await response.json()).toEqual({
			paper: {
				id: 'p1',
				year: 2025,
				month: 6,
				centre: 'Métropole',
				label: 'Bac 2025 Métropole juin J1'
			},
			existed: false
		});
	});

	it('sujet déjà là : 200 et `existed`', async () => {
		const fake = createFakeSupabase((_t, calls) =>
			calls.some((c) => c.method === 'insert')
				? { data: null, error: { code: '23505', message: 'duplicate key' } }
				: { data: [ROW] }
		);
		const response = await post(fake, BODY);
		expect(response.status).toBe(200);
		expect(await response.json()).toMatchObject({ existed: true, paper: { id: 'p1' } });
	});
});
