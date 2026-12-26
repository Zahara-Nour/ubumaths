/**
 * Aperçu d'une distribution différenciée par groupes (ADR 0054, PR 4 du chantier groupes-eleves)
 * ==============================================================================================
 *
 * La copie d'un élève est celle de SON groupe (déclinaison et guidage), comme l'API élève ; la vue
 * prof montre le reste de la classe, ou le groupe demandé (`group`). Un groupe qui n'est pas de la
 * distribution : 400.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	tableMock,
	twoLevelExercise,
	versionedLines,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';
import { ALL_LINES } from '#lib/server/worksheets/__tests__/track-labels-mock.ts';

// ============================================================================
// MOCKS
// ============================================================================

/** Les déclinaisons dont l'aperçu a lu les lignes */
const tracksRead = vi.hoisted(() => [] as string[]);

vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/track-labels.ts')>()),
	fetchTrackLabels: async (_s: unknown, track: { worksheet_track_id: string }) => {
		tracksRead.push(track.worksheet_track_id);
		return ALL_LINES;
	}
}));
vi.mock('#lib/server/worksheets/assignment-groups.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/assignment-groups.ts')>()),
	readAssignmentGroups: async () => [
		{
			id: GROUP_ID,
			name: 'Soutien',
			worksheet_track_id: 'track-soutien',
			guidance_level: 'autonomous',
			student_ids: [LEA]
		}
	]
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: async (locals: { safeGetSession: () => Promise<{ user: unknown }> }) => ({
		user: (await locals.safeGetSession()).user,
		profile: { role: 'teacher' }
	})
}));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchAssignmentClasses: async () => [],
	formatClassNames: () => null
}));
vi.mock('#lib/server/worksheets/assignment-recipients.ts', () => ({
	isStudentOfAssignment: async () => true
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
const TEACHER = '550e8400-e29b-41d4-a716-446655440001';
const LEA = '550e8400-e29b-41d4-a716-446655440021';
const ZOE = '550e8400-e29b-41d4-a716-446655440022';
const GROUP_ID = '550e8400-e29b-41d4-a716-446655440031';
const LINE = '550e8400-e29b-41d4-a716-446655440110';

function supabase(): TableMock {
	return tableMock({
		worksheet_assignments: {
			data: {
				id: ASSIGNMENT_ID,
				created_by: TEACHER,
				worksheet_id: WORKSHEET_ID,
				worksheet_version_id: 'version-1',
				worksheet_track_id: 'track-principale',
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
		profiles: { data: { role: 'teacher', firstname: 'Léa', lastname: 'M.' }, error: null },
		worksheet_exercises: {
			data: versionedLines(
				[
					{
						id: LINE,
						line_id: LINE,
						position: 1,
						section_id: null,
						points: null,
						custom_instructions: null,
						translations: null,
						correction_visible: true,
						variation_index: null,
						is_essential: false,
						exercise: twoLevelExercise()
					}
				],
				{ variations: [], shared: null }
			),
			error: null
		},
		worksheet_sections: { data: [], error: null }
	});
}

async function preview(query = ''): Promise<Response> {
	const { GET } = await import('../+server');
	return GET({
		params: { assignmentId: ASSIGNMENT_ID },
		url: new URL(`http://localhost/api/worksheets/assignments/${ASSIGNMENT_ID}/preview${query}`),
		locals: {
			supabase: supabase().client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		} as unknown as App.Locals
	} as never);
}

async function statement(query: string): Promise<string> {
	const response = await preview(query);
	expect(response.status).toBe(200);
	const view = (await response.json()) as { exercises: Array<{ statement: string }> };
	return view.exercises[0].statement;
}

// ============================================================================
// TESTS
// ============================================================================

describe('aperçu d’une distribution par groupes', () => {
	beforeEach(() => {
		tracksRead.length = 0;
	});

	it('l’élève d’un groupe : la déclinaison et le guidage de son groupe', async () => {
		expect(await statement(`?studentId=${LEA}`)).toMatch(/^Autonome/);
		expect(tracksRead).toEqual(['track-soutien']);
	});

	it('l’élève sans groupe : le reste de la classe', async () => {
		expect(await statement(`?studentId=${ZOE}`)).toMatch(/^Guidé/);
		expect(tracksRead).toEqual(['track-principale']);
	});

	it('vue prof : le reste de la classe, ou le groupe demandé', async () => {
		expect(await statement('')).toMatch(/^Guidé/);
		expect(await statement(`?group=${GROUP_ID}`)).toMatch(/^Autonome/);
		expect(tracksRead).toEqual(['track-principale', 'track-soutien']);
	});

	it('un groupe qui n’est pas de la distribution : 400', async () => {
		await expect(preview('?group=550e8400-e29b-41d4-a716-446655440099')).rejects.toMatchObject({
			status: 400
		});
		await expect(preview('?group=pas-un-uuid')).rejects.toMatchObject({ status: 400 });
	});
});
