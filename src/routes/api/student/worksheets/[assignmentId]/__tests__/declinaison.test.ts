/**
 * GET /api/student/worksheets/[assignmentId] — la copie d'une déclinaison (ADR 0050, Q27)
 * ======================================================================================
 *
 * La copie ne garde que les lignes de la déclinaison de l'affectation et porte leur numéro
 * (« 1+ ») ; une fiche mélangée se numérote en continu, sans numéro posé (Q18).
 */

import { describe, it, expect, vi, beforeAll } from 'vitest';
import {
	tableMock,
	twoLevelExercise,
	versionedLine
} from '#lib/server/worksheets/__tests__/table-mock.ts';

// ============================================================================
// MOCKS
// ============================================================================

/** Numéros rendus par la base pour la copie de l'élève : la ligne 2 est hors de sa déclinaison */
const labels = vi.hoisted(
	() =>
		new Map([
			['550e8400-e29b-41d4-a716-446655440031', '1'],
			['550e8400-e29b-41d4-a716-446655440033', '1+']
		])
);
vi.mock('#lib/server/serviceRoleClient.ts', async () =>
	(await import('#lib/server/worksheets/__tests__/table-mock.ts')).serviceClientMock()
);
vi.mock('#lib/server/worksheets/student-assignment-view.ts', async () =>
	(
		await import('#lib/server/worksheets/__tests__/student-assignment-view-mock.ts')
	).reachesEveryAssignment()
);
vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/track-labels.ts')>()),
	fetchStudentTrackLabels: async () => labels
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: '550e8400-e29b-41d4-a716-446655440021' } })
}));
vi.mock('#lib/server/worksheets/assignment-access.ts', () => ({
	resolveAssignmentAccess: async () => ({ canRead: true, readOnly: false })
}));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchAssignmentClasses: async () => []
}));
vi.mock('#lib/server/worksheets/correction-visibility.ts', () => ({
	getCorrectionVisibilityMap: async (_s: unknown, _a: unknown, ids: string[]) =>
		new Map(ids.map((id) => [id, true]))
}));

// ============================================================================
// FIXTURES
// ============================================================================

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const LINES = [
	'550e8400-e29b-41d4-a716-446655440031',
	'550e8400-e29b-41d4-a716-446655440032',
	'550e8400-e29b-41d4-a716-446655440033'
];

function supabase(config: Record<string, unknown>) {
	return tableMock({
		worksheet_assignments: {
			data: {
				id: ASSIGNMENT_ID,
				worksheet_id: WORKSHEET_ID,
				guidance_level: 'guided',
				individualized: false,
				instructions: null,
				available_from: '2026-10-01T08:00:00Z',
				closes_at: null,
				show_corrections: true,
				worksheets: {
					id: WORKSHEET_ID,
					title: 'Fiche',
					description: null,
					type: 'worksheet',
					config,
					translations: null
				}
			},
			error: null
		},
		worksheet_exercises: {
			data: LINES.map((id, i) =>
				versionedLine(
					{
						id,
						line_id: id,
						position: i,
						points: null,
						custom_instructions: null,
						translations: null,
						correction_visible: true,
						variation_index: null,
						section_id: null,
						is_essential: false,
						answer_frame_lines: null
					},
					twoLevelExercise(`550e8400-e29b-41d4-a716-4466554400e${i + 1}`)
				)
			),
			error: null
		},
		worksheet_sections: { data: [], error: null },
		worksheet_instances: { data: null, error: null }
	});
}

interface StudentView {
	exercises: Array<{ id: string; display_label?: string | null }>;
}

async function fetchCopy(config: Record<string, unknown>): Promise<StudentView> {
	const { GET } = await import('../+server');
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		locals: { supabase: supabase(config).client } as unknown as App.Locals
	} as never);
	return (await response.json()) as StudentView;
}

// ============================================================================
// TESTS
// ============================================================================

// Charge l'API avant les tests : sinon le premier paie tout son chargement et peut dépasser 5 s en CI
beforeAll(async () => {
	await import('../+server');
}, 60_000);

describe('API élève : copie d’une déclinaison', () => {
	it('garde les seules lignes de la déclinaison, avec leur numéro', async () => {
		const view = await fetchCopy({});
		expect(view.exercises.map((e) => [e.id, e.display_label])).toEqual([
			[LINES[0], '1'],
			[LINES[2], '1+']
		]);
	});

	it('fiche mélangée : mêmes lignes, sans numéro posé (numérotation continue, Q18)', async () => {
		const view = await fetchCopy({ shuffle_exercises: true });
		expect(view.exercises.map((e) => e.id).sort()).toEqual([LINES[0], LINES[2]].sort());
		expect(view.exercises.every((e) => e.display_label == null)).toBe(true);
	});
});
