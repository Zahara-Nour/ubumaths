/**
 * GET /api/student/worksheets/[assignmentId] — les réponses seules
 * ================================================================
 *
 * Règle de sécurité : l'élève reçoit les réponses d'un exercice EXACTEMENT
 * quand il reçoit sa correction (`correction_visible`), jamais avant. Les
 * réponses donnent le résultat : les servir plus tôt, c'est donner la solution.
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

function supabase(): TableMock {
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
		worksheet_sections: { data: [], error: null },
		worksheet_instances: { data: null, error: null }
	});
}

interface StudentView {
	show_corrections: boolean;
	exercises: Array<{ correction: string | null; answers?: string | null }>;
}

async function fetchCopy(): Promise<StudentView> {
	const { GET } = await import('../+server');
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		locals: { supabase: supabase().client } as unknown as App.Locals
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

describe('API élève : les réponses suivent la visibilité de la correction', () => {
	it('correction visible : les réponses sont servies, variables résolues', async () => {
		visibility.visible = true;
		const view = await fetchCopy();
		expect(view.exercises[0].correction).not.toBeNull();
		expect(view.exercises[0].answers).toMatch(/^Réponse : \d+$/);
		expect(JSON.stringify(view)).not.toContain('PERIME');
	});

	it('correction masquée : aucune réponse servie', async () => {
		visibility.visible = false;
		const view = await fetchCopy();
		expect(view.exercises[0].correction).toBeNull();
		expect(view.exercises[0].answers ?? null).toBeNull();
		expect(JSON.stringify(view)).not.toContain('Réponse :');
	});
});

describe('API élève : « Corrections disponibles » suit les corrections servies (L239)', () => {
	// L'affectation du décor a toujours `show_corrections` vrai : seul le reste change
	it('au moins une correction visible : annoncées', async () => {
		visibility.visible = true;
		expect((await fetchCopy()).show_corrections).toBe(true);
	});

	it('aucune correction visible (pas publiées, ou toutes masquées) : pas annoncées', async () => {
		visibility.visible = false;
		expect((await fetchCopy()).show_corrections).toBe(false);
	});
});
