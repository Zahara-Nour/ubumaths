/**
 * POST /api/python-notebooks/from-template/[templateId] — on ne clone que ce
 * que la galerie montre : ses propres modèles et les modèles partagés d'un prof
 * ou d'un admin (L210, même règle que `filterGalleryTemplates`).
 */

/* eslint-disable @typescript-eslint/no-explicit-any */

import { describe, it, expect, vi } from 'vitest';
import { createMockSupabase, createMockLocals, mockSuccess } from '#tests/helpers/index.ts';

vi.mock('#lib/server/middleware/auth.ts', async (importActual) =>
	(await import('#tests/helpers/garde-auth-locals.ts')).gardeAuthDepuisLocals(importActual)
);

const TEACHER_ID = '550e8400-e29b-41d4-a716-446655440011';
const OTHER_TEACHER_ID = '550e8400-e29b-41d4-a716-446655440012';
const STUDENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const TEMPLATE_ID = '550e8400-e29b-41d4-a716-446655440099';

function template(author_id: string, role: string | null, is_public: boolean) {
	return {
		id: TEMPLATE_ID,
		title: 'Modèle',
		description: null,
		is_template: true,
		is_public,
		author_id,
		profiles: role === null ? null : { role },
		content: {
			version: '1.0',
			metadata: { title: 'Modèle', created_at: '', updated_at: '' },
			cells: [{ id: 'c1', cell_type: 'code', source: 'print(1)', outputs: [], metadata: {} }]
		}
	};
}

function appel(supabase: ReturnType<typeof createMockSupabase>) {
	const locals = { ...createMockLocals(TEACHER_ID, supabase), profile: { role: 'teacher' } };
	const request = new Request('http://localhost/x', { method: 'POST' });
	return { locals, params: { templateId: TEMPLATE_ID }, request } as any;
}

describe('POST /api/python-notebooks/from-template/[templateId]', () => {
	it("refuse le modèle partagé d'un élève (404, comme un modèle introuvable)", async () => {
		const { POST } = await import('../+server');
		const supabase = createMockSupabase();
		mockSuccess(supabase, template(STUDENT_ID, 'student', true), 'maybeSingle');

		await expect(POST(appel(supabase))).rejects.toMatchObject({ status: 404 });
		expect(supabase._mockChain.insert).not.toHaveBeenCalled();
	});

	it("refuse un modèle dont l'auteur est illisible", async () => {
		const { POST } = await import('../+server');
		const supabase = createMockSupabase();
		mockSuccess(supabase, template(OTHER_TEACHER_ID, null, true), 'maybeSingle');

		await expect(POST(appel(supabase))).rejects.toMatchObject({ status: 404 });
		expect(supabase._mockChain.insert).not.toHaveBeenCalled();
	});

	it("clone le modèle partagé d'un autre prof", async () => {
		const { POST } = await import('../+server');
		const supabase = createMockSupabase();
		mockSuccess(supabase, template(OTHER_TEACHER_ID, 'teacher', true), 'maybeSingle');
		mockSuccess(supabase, null, 'then'); // quota : count nul
		mockSuccess(supabase, { id: 'neuf' }, 'single');

		const response = await POST(appel(supabase));

		expect(response.status).toBe(201);
		expect(supabase._mockChain.insert).toHaveBeenCalledTimes(1);
	});
});
