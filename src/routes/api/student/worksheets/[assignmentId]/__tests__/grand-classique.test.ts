/**
 * GET /api/student/worksheets/[assignmentId] — la mention « Grand classique »
 * ===========================================================================
 *
 * L'élève reçoit la mention d'après le tag de l'exercice, jamais la liste des tags.
 */

import { describe, it, expect, vi, beforeAll } from 'vitest';
import {
	tableMock,
	twoLevelExercise,
	versionedLine,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';

// ============================================================================
// MOCKS
// ============================================================================

const visibility = vi.hoisted(() => ({ visible: true }));

// Fiche sans déclinaison ni exclusion : toutes les lignes, numérotées par leur rang (ADR 0050)
vi.mock('#lib/server/serviceRoleClient.ts', async () =>
	(await import('#lib/server/worksheets/__tests__/table-mock.ts')).serviceClientMock()
);
vi.mock('#lib/server/worksheets/student-assignment-view.ts', async () =>
	(
		await import('#lib/server/worksheets/__tests__/student-assignment-view-mock.ts')
	).reachesEveryAssignment()
);
vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) =>
	(await import('#lib/server/worksheets/__tests__/track-labels-mock.ts')).allLinesInTrack(
		await importOriginal()
	)
);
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
		new Map(ids.map((id) => [id, visibility.visible]))
}));

// ============================================================================
// FIXTURES
// ============================================================================

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const WE_ID = '550e8400-e29b-41d4-a716-446655440012';

/** L'exercice à deux niveaux, avec des réponses dans chaque version */
function exerciseWithAnswers() {
	const exercise = twoLevelExercise();
	return {
		...exercise,
		variations: exercise.variations.map((v) => ({ ...v, answers_md: 'Réponse : {{t}}' }))
	};
}

function supabase(tags: string[]): TableMock {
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
					config: {},
					translations: null
				}
			},
			error: null
		},
		worksheet_exercises: {
			data: [
				// Réponses lues sur la version de la ligne ; l'exercice garde d'anciennes réponses
				versionedLine(
					{
						id: WE_ID,
						position: 1,
						points: null,
						custom_instructions: null,
						translations: null,
						correction_visible: visibility.visible,
						variation_index: null,
						section_id: null,
						is_essential: false
					},
					exerciseWithAnswers(),
					{
						variations: exerciseWithAnswers().variations.map((v) => ({
							...v,
							answers_md: 'PERIME'
						}))
					}
				)
			],
			error: null
		},
		resource_tags: {
			data: tags.map((name) => ({ resource_id: twoLevelExercise().id, tags: { name } })),
			error: null
		},
		worksheet_sections: { data: [], error: null },
		worksheet_instances: { data: null, error: null }
	});
}

async function firstExercise(tags: string[]): Promise<Record<string, unknown>> {
	const { GET } = await import('../+server');
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		locals: { supabase: supabase(tags).client } as unknown as App.Locals
	} as never);
	const view = (await response.json()) as { exercises: Record<string, unknown>[] };
	return view.exercises[0];
}

// ============================================================================
// TESTS
// ============================================================================

// Charge l'API avant les tests : sinon le premier paie tout son chargement et peut dépasser 5 s en CI
beforeAll(async () => {
	await import('../+server');
}, 60_000);

describe('mention « Grand classique »', () => {
	it('exercice qui porte le tag : la mention, sans les autres tags', async () => {
		const exercise = await firstExercise(['grand classique', 'python']);
		expect(exercise.great_classic).toBe(true);
		expect(exercise).not.toHaveProperty('tags');
	});

	it('exercice sans le tag : rien', async () => {
		expect(await firstExercise(['python'])).not.toHaveProperty('great_classic');
	});
});
