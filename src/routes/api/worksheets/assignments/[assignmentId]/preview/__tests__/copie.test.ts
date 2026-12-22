/**
 * GET /api/worksheets/assignments/[assignmentId]/preview — même copie que
 * l'élève (ADR 0023)
 * ======================================================================
 *
 * L'aperçu d'un élève choisi montre EXACTEMENT ce que l'API élève lui sert ;
 * l'aperçu sans élève montre la copie de la classe, au niveau de
 * l'affectation.
 */

import { describe, it, expect, vi } from 'vitest';
import { MOCK_GUIDANCE } from '#lib/server/worksheets/__tests__/student-assignment-view-mock.ts';
import {
	selectedColumns,
	tableMock,
	twoLevelExercise,
	versionedLines,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';
import {
	assignmentCopyScope,
	resolveWorksheetExerciseCopy
} from '#lib/worksheets/worksheet-copy.ts';

// ============================================================================
// MOCKS
// ============================================================================

const currentUser = vi.hoisted(() => ({ id: '' }));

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
vi.mock('#lib/server/worksheets/correction-visibility.ts', () => ({
	getCorrectionVisibilityMap: async (_s: unknown, _a: unknown, ids: string[]) =>
		new Map(ids.map((id) => [id, true]))
}));

// ============================================================================
// FIXTURES
// ============================================================================

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const WE_ID = '550e8400-e29b-41d4-a716-446655440012';
const TEACHER = '550e8400-e29b-41d4-a716-446655440001';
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
	exercises: Array<{ statement: string; correction: string | null }>;
}

async function preview(mock: TableMock, studentId?: string): Promise<View> {
	const { GET } = await import('../+server');
	const url = new URL(
		`http://localhost/api/worksheets/assignments/${ASSIGNMENT_ID}/preview${
			studentId ? `?studentId=${studentId}` : ''
		}`
	);
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		url,
		locals: {
			supabase: mock.client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		} as unknown as App.Locals
	} as never);
	return (await response.json()) as View;
}

async function studentApi(mock: TableMock, studentId: string): Promise<View> {
	currentUser.id = studentId;
	const { GET } = await import('../../../../../student/worksheets/[assignmentId]/+server');
	const response = await GET({
		params: { assignmentId: ASSIGNMENT_ID },
		locals: { supabase: mock.client } as unknown as App.Locals
	} as never);
	return (await response.json()) as View;
}

// ============================================================================
// TESTS
// ============================================================================

describe('Aperçu d’affectation : la copie de l’élève', () => {
	it('élève choisi : la même copie que l’API élève, énoncé et corrigé', async () => {
		for (const level of ['guided', 'autonomous']) {
			for (const studentId of STUDENTS) {
				const fromPreview = await preview(supabase(level, true), studentId);
				const fromStudent = await studentApi(supabase(level, true), studentId);
				expect(fromPreview.exercises[0].statement).toBe(fromStudent.exercises[0].statement);
				expect(fromPreview.exercises[0].correction).toBe(fromStudent.exercises[0].correction);
			}
		}
	});

	it('sans élève : la copie de la classe, au niveau de l’affectation', async () => {
		const view = await preview(supabase('autonomous', true));
		// Contenu de la VERSION de la ligne, jamais l'ancien contenu de l'exercice
		expect(JSON.stringify(view)).not.toContain('PERIME');
		const expected = resolveWorksheetExerciseCopy(
			{ line_id: WE_ID, variation_index: null, exercise: twoLevelExercise() },
			assignmentCopyScope(
				{
					id: ASSIGNMENT_ID,
					worksheet_id: WORKSHEET_ID,
					guidance_level: 'autonomous',
					individualized: true
				},
				{ locale: 'fr' }
			)
		);
		expect(view.exercises[0].statement).toBe(expected.statement);
		expect(view.exercises[0].statement).toMatch(/^Autonome/);
		expect(view.exercises[0].statement).not.toContain('{{');
	});

	it('l’affectation est lue AVEC son niveau et sa case « individualisés »', async () => {
		const mock = supabase('autonomous', true);
		await preview(mock, STUDENTS[0]);
		const columns = mock.selects
			.filter((select) => select.table === 'worksheet_assignments')
			.map((select) => select.columns);
		expect(columns.some((c) => /\bguidance_level\b/.test(c) && /\bindividualized\b/.test(c))).toBe(
			true
		);
	});
});

// Titre d'exercice en anglais (2026-11-25) : la colonne `exercises.translations`
describe('Aperçu d’affectation : titre de l’exercice dans la langue de la fiche', () => {
	it('fiche anglaise : le titre anglais, lu avec l’exercice', async () => {
		const exercise = { ...twoLevelExercise(), translations: { en: { title: 'Proportionality' } } };
		const mock = supabase('guided', false, exercise, { language: 'en' });
		const view = (await preview(mock)) as unknown as { exercises: Array<{ title: string | null }> };
		expect(view.exercises[0].title).toBe('Proportionality');
		expect(selectedColumns(mock, 'worksheet_exercises')).toMatch(
			/exercises\s*\([^)]*\btranslations\b/
		);
	});
});
