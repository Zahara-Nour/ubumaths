/**
 * GET /api/python-notebook-templates — la galerie ne montre que les
 * templates à soi et les templates partagés d'un prof ou d'un admin (M72,
 * même règle que la page de galerie, `filterGalleryTemplates`).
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

function template(id: string, author_id: string, role: string, is_public: boolean) {
	return {
		id,
		title: `Modèle ${id}`,
		description: null,
		author_id,
		is_public,
		template_category: null,
		created_at: '2026-12-01T10:00:00Z',
		updated_at: '2026-12-01T10:00:00Z',
		profiles: { firstname: 'Prénom', lastname: 'Nom', role }
	};
}

describe('GET /api/python-notebook-templates', () => {
	it("écarte le template partagé d'un élève, garde les siens et ceux d'un autre prof", async () => {
		const { GET } = await import('../+server');

		const supabase = createMockSupabase();
		mockSuccess(
			supabase,
			[
				template('mien', TEACHER_ID, 'teacher', false),
				template('collegue', OTHER_TEACHER_ID, 'teacher', true),
				template('eleve', STUDENT_ID, 'student', true)
			],
			'then'
		);
		const locals = { ...createMockLocals(TEACHER_ID, supabase), profile: { role: 'teacher' } };

		const response = await GET({ locals } as any);

		expect(response.status).toBe(200);
		const data = (await response.json()) as { templates: { id: string }[] };
		expect(data.templates.map((t) => t.id)).toEqual(['mien', 'collegue']);
	});

	it('refuse un élève (403)', async () => {
		const { GET } = await import('../+server');

		const supabase = createMockSupabase();
		const locals = { ...createMockLocals(STUDENT_ID, supabase), profile: { role: 'student' } };

		await expect(GET({ locals } as any)).rejects.toMatchObject({ status: 403 });
	});
});
