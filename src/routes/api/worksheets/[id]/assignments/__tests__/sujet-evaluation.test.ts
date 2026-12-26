/**
 * POST /api/worksheets/[id]/assignments — sujet d'évaluation pas encore passé (L190)
 * ==================================================================================
 *
 * Une fiche citée dans un encadré Évaluation dont le cours n'est pas fini ne se
 * distribue pas : ses élèves la liraient avant l'évaluation. Phase 0 validée par
 * David le 2026-12-18 : refus pour toute classe et pour des élèves choisis, même
 * programmé ; un brouillon reste permis (il n'atteint personne).
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

const mocks = vi.hoisted(() => ({ unreleased: vi.fn() }));

vi.mock('#lib/server/journal-assessments.ts', () => ({
	isUnreleasedAssessmentWorksheet: mocks.unreleased,
	UNRELEASED_ASSESSMENT_REFUSAL: 'sujet pas encore passé'
}));

const FICHE = '550e8400-e29b-41d4-a716-446655440000';
const PROF = '550e8400-e29b-41d4-a716-446655440001';
const CLASSE = '550e8400-e29b-41d4-a716-446655440002';
const ELEVE = '550e8400-e29b-41d4-a716-446655440004';
const VERSION_PRETE = '550e8400-e29b-41d4-a716-446655440009';
const PRINCIPALE = '550e8400-e29b-41d4-a716-446655440010';

/** Mock par table ; `insertSpy` repère qu'on a franchi la garde. */
function mockSupabase() {
	const insertSpy = vi.fn();
	const from = vi.fn((table: string) => {
		if (table === 'worksheets') {
			return {
				select: () => ({
					eq: () => ({
						single: () =>
							Promise.resolve({
								data: { id: FICHE, created_by: PROF, status: 'published' },
								error: null
							})
					})
				})
			};
		}
		if (table === 'worksheet_versions') {
			const query = {
				eq: () => query,
				order: () => query,
				limit: () => query,
				maybeSingle: () => Promise.resolve({ data: { id: VERSION_PRETE }, error: null })
			};
			return { select: () => query };
		}
		if (table === 'worksheet_tracks') {
			const query = {
				eq: () => query,
				maybeSingle: () => Promise.resolve({ data: { id: PRINCIPALE }, error: null })
			};
			return { select: () => query };
		}
		if (table === 'profiles') {
			const query = {
				eq: () => query,
				in: () => query,
				single: () => Promise.resolve({ data: { role: 'teacher' }, error: null }),
				then: (resolve: (v: unknown) => unknown) =>
					Promise.resolve({ data: [{ id: ELEVE }], error: null }).then(resolve)
			};
			return { select: () => query };
		}
		if (table === 'classes') {
			return {
				select: () => ({
					in: () =>
						Promise.resolve({
							data: [{ id: CLASSE, name: '4e B', is_active: true }],
							error: null
						})
				})
			};
		}
		if (table === 'worksheet_assignments') {
			return {
				insert: () => ({
					select: () => ({
						single: () => {
							insertSpy();
							return Promise.resolve({
								data: null,
								error: { code: 'ZZTEST', message: 'repère : garde franchie' }
							});
						}
					})
				})
			};
		}
		throw new Error(`table inattendue : ${table}`);
	});
	return { client: { from } as unknown as SupabaseClient<Database>, insertSpy };
}

async function distribuer(supabase: SupabaseClient<Database>, body: Record<string, unknown>) {
	const { POST } = await import('../+server');
	return POST({
		params: { id: FICHE },
		locals: {
			safeGetSession: async () => ({ user: { id: PROF }, session: {} }),
			supabase
		} as unknown as App.Locals,
		request: { json: async () => body }
	} as never);
}

beforeEach(() => {
	mocks.unreleased.mockReset().mockResolvedValue(false);
	vi.spyOn(console, 'error').mockImplementation(() => {});
});

describe('POST distribuer — sujet d’évaluation pas encore passé (L190)', () => {
	it('refuse une classe, avec le message, sans rien créer', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const { client, insertSpy } = mockSupabase();

		await expect(
			distribuer(client, { class_ids: [CLASSE], status: 'active' })
		).rejects.toMatchObject({ status: 400, body: { message: 'sujet pas encore passé' } });
		expect(mocks.unreleased).toHaveBeenCalledWith(client, FICHE);
		expect(insertSpy).not.toHaveBeenCalled();
	});

	it('refuse des élèves choisis', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const { client, insertSpy } = mockSupabase();

		await expect(
			distribuer(client, { student_ids: [ELEVE], status: 'active' })
		).rejects.toMatchObject({ status: 400 });
		expect(insertSpy).not.toHaveBeenCalled();
	});

	it('refuse une distribution programmée (évaluation en ligne)', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const { client, insertSpy } = mockSupabase();

		await expect(
			distribuer(client, {
				class_ids: [CLASSE],
				status: 'active',
				available_from: '2099-01-01T10:00:00.000Z'
			})
		).rejects.toMatchObject({ status: 400 });
		expect(insertSpy).not.toHaveBeenCalled();
	});

	it('laisse passer un brouillon : il n’atteint personne', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const { client, insertSpy } = mockSupabase();

		// 500 : le repère de l'insertion, donc la garde est franchie
		await expect(
			distribuer(client, { class_ids: [CLASSE], status: 'draft' })
		).rejects.toMatchObject({ status: 500 });
		expect(insertSpy).toHaveBeenCalled();
	});

	it('témoin : une fiche qui n’est pas un sujet à venir se distribue', async () => {
		const { client, insertSpy } = mockSupabase();

		await expect(
			distribuer(client, { class_ids: [CLASSE], status: 'active' })
		).rejects.toMatchObject({ status: 500 });
		expect(insertSpy).toHaveBeenCalled();
	});

	it('lecture du sujet en échec : refus (500), rien de créé', async () => {
		mocks.unreleased.mockRejectedValue(new Error('panne'));
		const { client, insertSpy } = mockSupabase();

		await expect(
			distribuer(client, { class_ids: [CLASSE], status: 'active' })
		).rejects.toMatchObject({ status: 500 });
		expect(insertSpy).not.toHaveBeenCalled();
	});
});
