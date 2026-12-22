/**
 * POST .../exercises/[exerciseId]/report — la version signalée est celle que
 * l'élève a vue (ADR 0023)
 * ========================================================================
 *
 * La copie est recalculée, `worksheet_instances` n'est plus lue (elle est
 * vide : le signalement enregistrait toujours « version inconnue », et la page
 * du prof montrait la première version). Le signalement enregistre la version
 * et la graine de la copie de l'élève, celles de l'API élève.
 */

import { MOCK_GUIDANCE } from '#lib/server/worksheets/__tests__/student-assignment-view-mock.ts';
import { describe, it, expect, vi } from 'vitest';
import {
	tableMock,
	twoLevelExercise,
	versionedLine,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';
import { copySeed } from '#lib/worksheets/student-copy.ts';

const STUDENT = '550e8400-e29b-41d4-a716-446655440021';

vi.mock('#lib/server/serviceRoleClient.ts', async () =>
	(await import('#lib/server/worksheets/__tests__/table-mock.ts')).serviceClientMock()
);
vi.mock('#lib/server/worksheets/student-assignment-view.ts', async () =>
	(
		await import('#lib/server/worksheets/__tests__/student-assignment-view-mock.ts')
	).reachesEveryAssignment()
);
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: '550e8400-e29b-41d4-a716-446655440021' } })
}));

// ============================================================================
// FIXTURES
// ============================================================================

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const VERSION_ID = '550e8400-e29b-41d4-a716-446655440013';
const WE_ID = '550e8400-e29b-41d4-a716-446655440012';
const EXERCISE = twoLevelExercise();

function supabase(guidanceLevel: string, individualized: boolean): TableMock {
	// Le guidage vient de la vue de l'élève (celui de son groupe, ADR 0054)
	MOCK_GUIDANCE.level = guidanceLevel;
	return tableMock(
		{
			worksheet_assignments: {
				// Liste : le numéro de la copie (`fetchCopyNumbering`) ; une ligne : la route
				data: [
					{
						id: ASSIGNMENT_ID,
						worksheet_id: WORKSHEET_ID,
						worksheet_version_id: VERSION_ID,
						guidance_level: guidanceLevel,
						individualized
					}
				],
				error: null,
				single: {
					data: {
						id: ASSIGNMENT_ID,
						worksheet_id: WORKSHEET_ID,
						worksheet_version_id: VERSION_ID,
						guidance_level: guidanceLevel,
						individualized,
						worksheets: { id: WORKSHEET_ID, title: 'Fiche', created_by: 'prof' }
					},
					error: null
				}
			},
			worksheet_exercises: {
				// Liste : la numérotation, et le contenu lu par le serveur
				data: [
					versionedLine(
						{
							id: WE_ID,
							line_id: WE_ID,
							worksheet_version_id: VERSION_ID,
							section_id: null,
							position: 1
						},
						EXERCISE
					)
				],
				error: null,
				single: {
					// Contenu sur la version de la ligne ; l'exercice garde un ancien contenu dont les
					// niveaux sont dans l'ordre inverse : s'il était lu, les index seraient faux
					data: versionedLine(
						{ id: WE_ID, line_id: WE_ID, position: 1, variation_index: null },
						EXERCISE,
						{
							variations: [...EXERCISE.variations].reverse()
						}
					),
					error: null
				}
			},
			worksheets: { data: { config: {} }, error: null },
			worksheet_sections: { data: [], error: null },
			worksheet_instances: { data: null, error: { code: 'PGRST116', message: 'aucune' } },
			worksheet_error_reports: {
				data: {
					id: '550e8400-e29b-41d4-a716-446655440030',
					worksheet_exercise_id: WE_ID,
					description: 'Le résultat est faux.',
					status: 'pending',
					response: null,
					created_at: '2026-10-11T08:00:00.000Z',
					updated_at: '2026-10-11T08:00:00.000Z'
				},
				error: null,
				count: 0
			}
		},
		{ can_access_assignment: { data: true, error: null } }
	);
}

async function report(mock: TableMock) {
	const { POST } = await import('../+server');
	return POST({
		params: { assignmentId: ASSIGNMENT_ID, exerciseId: EXERCISE.id },
		locals: { supabase: mock.client } as unknown as App.Locals,
		request: { json: async () => ({ description: 'Le résultat est faux.' }) }
	} as never);
}

function inserted(mock: TableMock) {
	return mock.writes.find((w) => w.table === 'worksheet_error_reports' && w.kind === 'insert')
		?.values as { variation_index: number | null; seed: number | null } | undefined;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Signalement d’erreur : la version que l’élève a vue', () => {
	it('affectation « autonome » : la version autonome est enregistrée', async () => {
		const mock = supabase('autonomous', true);
		const response = await report(mock);
		expect(response.status).toBe(201);
		expect(inserted(mock)?.variation_index).toBe(1);
	});

	it('affectation « guidée » : la version guidée', async () => {
		const mock = supabase('guided', true);
		await report(mock);
		expect(inserted(mock)?.variation_index).toBe(0);
	});

	it('la graine est celle de la copie de l’élève, et tient dans la colonne (int4)', async () => {
		const mock = supabase('autonomous', true);
		await report(mock);
		const seed = inserted(mock)?.seed;
		expect(seed).not.toBeNull();
		expect(seed).toBeGreaterThanOrEqual(0);
		expect(seed).toBeLessThan(2 ** 31);
		expect(seed).toBe(
			copySeed({
				assignmentId: ASSIGNMENT_ID,
				worksheetId: WORKSHEET_ID,
				worksheetExerciseId: WE_ID,
				studentId: STUDENT,
				individualized: true
			})
		);
	});

	it('`worksheet_instances` n’est plus lue ; le niveau est celui de la vue, pas de l’affectation', async () => {
		const mock = supabase('autonomous', false);
		await report(mock);
		expect(mock.tablesRead).not.toContain('worksheet_instances');
		// La route lit l'affectation par `.single()` ; `fetchCopyNumbering` lit sa liste avec le
		// niveau (vue du prof), puis le remplace par celui de la vue de l'élève
		const columns =
			mock.selects
				.filter((s) => s.table === 'worksheet_assignments')
				.map((s) => s.columns)
				.find((c) => /worksheets/.test(c)) ?? '';
		expect(columns).toMatch(/\bindividualized\b/);
		expect(columns).not.toMatch(/\bguidance_level\b/);
		expect(columns).toMatch(/\bindividualized\b/);
	});
});
