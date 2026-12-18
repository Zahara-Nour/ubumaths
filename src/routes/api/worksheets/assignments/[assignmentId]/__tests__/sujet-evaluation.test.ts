/**
 * PATCH /api/worksheets/assignments/[assignmentId] — activer un brouillon (L190)
 * ==============================================================================
 *
 * Un brouillon d'un sujet d'évaluation pas encore passé ne s'active pas : ses
 * élèves liraient le sujet avant l'évaluation. Phase 0 validée par David le
 * 2026-12-18. Une distribution déjà active se modifie comme avant (D53 attend
 * David).
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

const mocks = vi.hoisted(() => ({ unreleased: vi.fn() }));

vi.mock('#lib/server/journal-assessments.ts', () => ({
	isUnreleasedAssessmentWorksheet: mocks.unreleased,
	UNRELEASED_ASSESSMENT_REFUSAL: 'sujet pas encore passé'
}));

const AFFECTATION = '550e8400-e29b-41d4-a716-446655440020';
const FICHE = '550e8400-e29b-41d4-a716-446655440000';
const PROF = '550e8400-e29b-41d4-a716-446655440001';

/** Mock par table ; `updateSpy` repère qu'on a franchi la garde. */
function mockSupabase(currentStatus: string) {
	const updateSpy = vi.fn();
	const from = vi.fn((table: string) => {
		if (table === 'profiles') {
			return {
				select: () => ({
					eq: () => ({
						single: () => Promise.resolve({ data: { role: 'teacher' }, error: null })
					})
				})
			};
		}
		if (table === 'worksheet_assignments') {
			return {
				select: () => ({
					eq: () => ({
						single: () =>
							Promise.resolve({
								data: {
									id: AFFECTATION,
									created_by: PROF,
									worksheet_id: FICHE,
									status: currentStatus
								},
								error: null
							})
					})
				}),
				update: (values: unknown) => {
					updateSpy(values);
					return {
						eq: () => ({
							select: () => ({
								single: () =>
									Promise.resolve({
										data: null,
										error: { code: 'ZZTEST', message: 'repère : garde franchie' }
									})
							})
						})
					};
				}
			};
		}
		throw new Error(`table inattendue : ${table}`);
	});
	return { client: { from } as unknown as SupabaseClient<Database>, updateSpy };
}

async function modifier(supabase: SupabaseClient<Database>, body: Record<string, unknown>) {
	const { PATCH } = await import('../+server');
	return PATCH({
		params: { assignmentId: AFFECTATION },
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

describe('PATCH — activer le brouillon d’un sujet pas encore passé (L190)', () => {
	it('refuse l’activation, avec le message, sans rien écrire', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const { client, updateSpy } = mockSupabase('draft');

		await expect(modifier(client, { status: 'active' })).rejects.toMatchObject({
			status: 400,
			body: { message: 'sujet pas encore passé' }
		});
		expect(mocks.unreleased).toHaveBeenCalledWith(client, FICHE);
		expect(updateSpy).not.toHaveBeenCalled();
	});

	it.each(['completed', 'cancelled'])(
		'refuse aussi le retour à actif d’une distribution %s',
		async (status) => {
			mocks.unreleased.mockResolvedValue(true);
			const { client, updateSpy } = mockSupabase(status);

			await expect(modifier(client, { status: 'active' })).rejects.toMatchObject({ status: 400 });
			expect(updateSpy).not.toHaveBeenCalled();
		}
	);

	it('témoin : une fiche qui n’est pas un sujet à venir s’active', async () => {
		const { client, updateSpy } = mockSupabase('draft');

		await expect(modifier(client, { status: 'active' })).rejects.toMatchObject({ status: 500 });
		expect(updateSpy).toHaveBeenCalled();
	});

	it('une distribution déjà active se modifie comme avant', async () => {
		mocks.unreleased.mockResolvedValue(true);
		const { client, updateSpy } = mockSupabase('active');

		await expect(modifier(client, { status: 'active', title: 'Contrôle' })).rejects.toMatchObject({
			status: 500
		});
		expect(updateSpy).toHaveBeenCalled();
	});

	it('lecture du sujet en échec : refus (500), rien d’écrit', async () => {
		mocks.unreleased.mockRejectedValue(new Error('panne'));
		const { client, updateSpy } = mockSupabase('draft');

		await expect(modifier(client, { status: 'active' })).rejects.toMatchObject({ status: 500 });
		expect(updateSpy).not.toHaveBeenCalled();
	});
});
