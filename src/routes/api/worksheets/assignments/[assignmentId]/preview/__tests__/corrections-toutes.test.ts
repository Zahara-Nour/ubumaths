/**
 * GET …/preview?studentId=…&corrections=toutes — le corrigé de la copie d'un élève (V343)
 * ======================================================================================
 *
 * La page « Copies par élève » imprime, au choix du prof, le corrigé de CHAQUE copie
 * (son ordre, ses valeurs) : elle demande la copie de l'élève avec toutes ses
 * corrections, même celles que l'élève ne voit pas encore. Rien de neuf n'est lu :
 * l'auteur de l'affectation voit déjà toutes les corrections dans l'aperçu sans élève.
 * Sans le paramètre, la copie reste EXACTEMENT celle de l'élève (corrections masquées).
 */

import { describe, it, expect, vi } from 'vitest';
import { MOCK_GUIDANCE } from '#lib/server/worksheets/__tests__/student-assignment-view-mock.ts';
import {
	tableMock,
	twoLevelExercise,
	versionedLines,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';

// ============================================================================
// MOCKS
// ============================================================================

const currentUser = vi.hoisted(() => ({ id: '' }));

// Fiche sans déclinaison ni exclusion : toutes les lignes, numérotées par leur rang (ADR 0050)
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
	requireRole: async () => ({ user: { id: currentUser.id } }),
	// Garde commune simulée : la session vient de `locals.safeGetSession` (le prof)
	requireAuth: async (locals: { safeGetSession: () => Promise<{ user: unknown }> }) => ({
		user: (await locals.safeGetSession()).user,
		profile: { role: 'teacher' }
	})
}));
vi.mock('#lib/server/worksheets/assignment-access.ts', () => ({
	resolveAssignmentAccess: async () => ({ canRead: true, readOnly: false })
}));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchAssignmentClasses: async () => [],
	formatClassNames: () => null
}));
// Corrections pas encore montrées à l'élève
vi.mock('#lib/server/worksheets/correction-visibility.ts', () => ({
	getCorrectionVisibilityMap: async (_s: unknown, _a: unknown, ids: string[]) =>
		new Map(ids.map((id) => [id, false]))
}));

// ============================================================================
// FIXTURES
// ============================================================================

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const WE_ID = '550e8400-e29b-41d4-a716-446655440012';
const TEACHER = '550e8400-e29b-41d4-a716-446655440001';
const OTHER_TEACHER = '550e8400-e29b-41d4-a716-446655440002';
const STUDENTS = [
	'550e8400-e29b-41d4-a716-446655440021',
	'550e8400-e29b-41d4-a716-446655440022',
	'550e8400-e29b-41d4-a716-446655440023',
	'550e8400-e29b-41d4-a716-446655440024'
];

/** Ancien contenu de la ligne d'`exercises` : périmé, il ne doit jamais sortir (ADR 0044) */
const STALE = {
	variations: [{ label: 'guided', statement_md: 'PERIME', solution_md: 'PERIME' }],
	shared: null
};

function supabase(
	guidanceLevel: string,
	individualized: boolean,
	exercise: object = twoLevelExercise(),
	config: Record<string, unknown> = {}
): TableMock {
	// L'API élève lit le guidage par sa vue (groupe de l'élève, sinon la distribution)
	MOCK_GUIDANCE.level = guidanceLevel;
	return tableMock({
		worksheet_assignments: {
			data: {
				id: ASSIGNMENT_ID,
				created_by: TEACHER,
				worksheet_id: WORKSHEET_ID,
				guidance_level: guidanceLevel,
				individualized,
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
		profiles: { data: { role: 'teacher', firstname: 'Ada', lastname: 'L.' }, error: null },
		worksheet_assignment_students: { data: { id: 'was-1' }, error: null },
		worksheet_exercises: {
			// Contenu sur la version de la ligne (ADR 0044) ; l'exercice garde un ancien contenu
			data: versionedLines(
				[
					{
						id: WE_ID,
						line_id: WE_ID,
						position: 1,
						points: null,
						custom_instructions: null,
						translations: null,
						correction_visible: true,
						variation_index: null,
						section_id: null,
						is_essential: false,
						exercise
					}
				],
				STALE
			),
			error: null
		},
		worksheet_sections: { data: [], error: null }
	});
}

interface View {
	exercises: Array<{
		statement: string;
		correction: string | null;
		answers: string | null;
		correction_visible: boolean;
	}>;
}

async function preview(mock: TableMock, query: string): Promise<Response> {
	const { GET } = await import('../+server');
	const url = new URL(
		`http://localhost/api/worksheets/assignments/${ASSIGNMENT_ID}/preview?${query}`
	);
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		url,
		locals: {
			supabase: mock.client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		} as unknown as App.Locals
	} as never);
	return response;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Aperçu d’un élève avec toutes ses corrections (V343)', () => {
	it('corrections=toutes : la copie de l’élève, corrections masquées comprises', async () => {
		const response = await preview(
			supabase('guided', true),
			`studentId=${STUDENTS[0]}&corrections=toutes`
		);
		const view = (await response.json()) as View;
		expect(view.exercises[0].correction_visible).toBe(true);
		expect(view.exercises[0].correction).not.toBeNull();
	});

	it('sans le paramètre : la copie exacte de l’élève, correction masquée', async () => {
		const response = await preview(supabase('guided', true), `studentId=${STUDENTS[0]}`);
		const view = (await response.json()) as View;
		expect(view.exercises[0].correction_visible).toBe(false);
		expect(view.exercises[0].correction).toBeNull();
		expect(view.exercises[0].answers).toBeNull();
	});

	it('un autre prof que l’auteur : 403, même avec corrections=toutes', async () => {
		const mock = supabase('guided', true);
		const { GET } = await import('../+server');
		const url = new URL(
			`http://localhost/api/worksheets/assignments/${ASSIGNMENT_ID}/preview?studentId=${STUDENTS[0]}&corrections=toutes`
		);
		await expect(
			GET({
				params: { assignmentId: ASSIGNMENT_ID },
				url,
				locals: {
					supabase: mock.client,
					safeGetSession: async () => ({ user: { id: OTHER_TEACHER }, session: {} })
				} as unknown as App.Locals
			} as never)
		).rejects.toMatchObject({ status: 403 });
	});

	it('valeur inconnue du paramètre : 400', async () => {
		await expect(
			preview(supabase('guided', true), `studentId=${STUDENTS[0]}&corrections=oui`)
		).rejects.toMatchObject({ status: 400 });
	});
});
