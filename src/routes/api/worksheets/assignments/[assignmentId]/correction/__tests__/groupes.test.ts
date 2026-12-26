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
/** Nombre de lectures des groupes : un élève n'en déclenche aucune */
const groupReads = vi.hoisted(() => ({ count: 0 }));

vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/track-labels.ts')>()),
	fetchTrackLabels: async (_s: unknown, track: { worksheet_track_id: string }) => {
		tracksRead.push(track.worksheet_track_id);
		return ALL_LINES;
	}
}));
vi.mock('#lib/server/worksheets/assignment-groups.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/assignment-groups.ts')>()),
	readAssignmentGroups: async () => {
		groupReads.count += 1;
		return [
			{
				id: GROUP_ID,
				name: 'Soutien',
				worksheet_track_id: 'track-soutien',
				guidance_level: 'autonomous',
				student_ids: [LEA]
			}
		];
	}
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
const LEA = '550e8400-e29b-41d4-a716-446655440021';
const ZOE = '550e8400-e29b-41d4-a716-446655440022';

function supabase(
	reader: { role: string; createdBy: string; access: boolean } = {
		role: 'teacher',
		createdBy: TEACHER,
		access: false
	}
): TableMock {
	const exercise = twoLevelExercise();
	return tableMock(
		{
			worksheet_assignments: {
				data: {
					id: ASSIGNMENT_ID,
					title: null,
					created_by: reader.createdBy,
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
			profiles: { data: { role: reader.role, class_ids: [] }, error: null },
			worksheet_assignment_classes: { data: [], error: null }
		},
		{ can_access_assignment: { data: reader.access, error: null } }
	);
}

async function correction(
	query: Record<string, string>,
	mock: TableMock = supabase()
): Promise<Response> {
	const { GET } = await import('../+server');
	return GET({
		params: { assignmentId: ASSIGNMENT_ID },
		url: new URL(`http://localhost/x?${new URLSearchParams(query).toString()}`),
		locals: {
			supabase: mock.client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		} as unknown as App.Locals
	} as never);
}

describe('corrigé de classe par groupe', () => {
	beforeEach(() => {
		tracksRead.length = 0;
		groupReads.count = 0;
	});

	it('un élève avec `group` : 404, aucun groupe lu (le nom ne peut pas sortir par `filename`)', async () => {
		const eleve = supabase({
			role: 'student',
			createdBy: '550e8400-e29b-41d4-a716-446655440099',
			access: true
		});
		await expect(correction({ format: 'typst', group: GROUP_ID }, eleve)).rejects.toMatchObject({
			status: 404
		});
		expect(groupReads.count).toBe(0);
	});

	it('l’élève de référence doit être du groupe demandé ; sans `group`, son groupe', async () => {
		await expect(
			correction({ format: 'json', group: GROUP_ID, studentId: ZOE })
		).rejects.toMatchObject({ status: 400 });
		const ok = await correction({ format: 'json', group: GROUP_ID, studentId: LEA });
		expect(ok.status).toBe(200);
		await correction({ format: 'json', studentId: LEA });
		expect(tracksRead).toEqual(['track-soutien', 'track-soutien']);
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
