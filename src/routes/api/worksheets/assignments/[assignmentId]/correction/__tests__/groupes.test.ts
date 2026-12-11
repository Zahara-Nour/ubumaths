/**
 * Corrigé de classe d'une distribution différenciée par groupes (ADR 0054, Q6 et Q9)
 * ==================================================================================
 *
 * `group` : le corrigé de la fiche de ce groupe (déclinaison et guidage) ; absent, celui du reste
 * de la classe. Le nom du groupe n'est que dans le nom du fichier, jamais sur la feuille (Q9).
 * Un groupe qui n'est pas de la distribution : 400.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	tableMock,
	twoLevelExercise,
	versionedLines,
	type TableMock
} from '#lib/server/worksheets/__tests__/table-mock.ts';
import { ALL_LINES } from '#lib/server/worksheets/__tests__/track-labels-mock.ts';

/** Les déclinaisons dont le corrigé a lu les lignes */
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
			student_ids: []
		}
	]
}));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchAssignmentClasses: async () => [],
	formatClassNames: () => null
}));

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const WE_ID = '550e8400-e29b-41d4-a716-446655440012';
const TEACHER = '550e8400-e29b-41d4-a716-446655440001';
const GROUP_ID = '550e8400-e29b-41d4-a716-446655440031';

function supabase(): TableMock {
	const exercise = twoLevelExercise();
	return tableMock(
		{
			worksheet_assignments: {
				data: {
					id: ASSIGNMENT_ID,
					title: null,
					created_by: TEACHER,
					worksheet_id: WORKSHEET_ID,
					worksheet_version_id: 'version-1',
					worksheet_track_id: 'track-principale',
					guidance_level: 'guided',
					individualized: false,
					closes_at: null,
					correction_release_mode: 'immediate',
					status: 'active',
					worksheet: {
						id: WORKSHEET_ID,
						title: 'Fiche',
						type: 'worksheet',
						config: {},
						worksheet_sections: [],
						worksheet_exercises: versionedLines(
							[
								{
									id: WE_ID,
									line_id: WE_ID,
									worksheet_id: WORKSHEET_ID,
									worksheet_version_id: 'version-1',
									exercise_id: exercise.id,
									section_id: null,
									position: 1,
									points: null,
									custom_instructions: null,
									translations: null,
									variation_index: null,
									exercise
								}
							],
							{ variations: [], shared: null }
						)
					}
				},
				error: null
			},
			profiles: { data: { role: 'teacher', class_ids: [] }, error: null },
			worksheet_assignment_classes: { data: [], error: null }
		},
		{ can_access_assignment: { data: false, error: null } }
	);
}

async function correction(query: Record<string, string>): Promise<Response> {
	const { GET } = await import('../+server');
	return GET({
		params: { assignmentId: ASSIGNMENT_ID },
		url: new URL(`http://localhost/x?${new URLSearchParams(query).toString()}`),
		locals: {
			supabase: supabase().client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		} as unknown as App.Locals
	} as never);
}

describe('corrigé de classe par groupe', () => {
	beforeEach(() => {
		tracksRead.length = 0;
	});

	it('sans groupe : le reste de la classe ; avec : la fiche du groupe', async () => {
		const rest = (await (await correction({ format: 'json' })).json()) as {
			exercises: Array<{ statement: string }>;
		};
		expect(rest.exercises[0].statement).toMatch(/^Guidé/);
		const group = (await (await correction({ format: 'json', group: GROUP_ID })).json()) as {
			exercises: Array<{ statement: string }>;
		};
		expect(group.exercises[0].statement).toMatch(/^Autonome/);
		expect(tracksRead).toEqual(['track-principale', 'track-soutien']);
	});

	it('le nom du groupe dans le nom du fichier, jamais sur la feuille (Q9)', async () => {
		const body = (await (await correction({ format: 'typst', group: GROUP_ID })).json()) as {
			typst: string;
			filename: string;
		};
		expect(body.filename).toContain('Soutien');
		expect(body.typst).not.toContain('Soutien');
		const rest = (await (await correction({ format: 'typst' })).json()) as { filename: string };
		expect(rest.filename).not.toContain('Soutien');
	});

	it('un groupe qui n’est pas de la distribution : 400', async () => {
		await expect(
			correction({ format: 'json', group: '550e8400-e29b-41d4-a716-446655440099' })
		).rejects.toMatchObject({ status: 400 });
		await expect(correction({ format: 'json', group: 'pas-un-uuid' })).rejects.toMatchObject({
			status: 400
		});
	});
});
