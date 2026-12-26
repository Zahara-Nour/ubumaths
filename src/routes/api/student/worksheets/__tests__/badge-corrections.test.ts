/**
 * GET /api/student/worksheets — « Corrections disponibles » dit vrai (L239)
 * ========================================================================
 *
 * `show_corrections` de la réponse vaut vrai seulement si l'élève peut lire au moins une
 * correction de SA copie : interrupteur allumé, moment venu, un exercice au moins non masqué.
 * Une lecture en panne : pas de badge, et la liste s'affiche quand même.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import { tableMock, type TableResponse } from '#lib/server/worksheets/__tests__/table-mock.ts';
import { MOCK_VIEW } from '#lib/server/worksheets/__tests__/student-assignment-view-mock.ts';

// ============================================================================
// MOCKS
// ============================================================================

vi.mock('#lib/server/worksheets/student-assignment-view.ts', async () =>
	(
		await import('#lib/server/worksheets/__tests__/student-assignment-view-mock.ts')
	).reachesEveryAssignment()
);
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: '550e8400-e29b-41d4-a716-446655440021' } })
}));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchClassesByAssignment: async () => new Map()
}));

// ============================================================================
// FIXTURES
// ============================================================================

const A = '550e8400-e29b-41d4-a716-446655440010';
const B = '550e8400-e29b-41d4-a716-446655440013';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const PAST = '2020-01-01T08:00:00Z';
const FUTURE = '2999-01-01T08:00:00Z';

interface Release {
	show_corrections?: boolean | null;
	correction_release_mode?: string;
	correction_release_at?: string | null;
}

/** Affectation active, corrections publiées à la main ; `release` change ce qui compte au test */
function assignment(release: Release = {}, id = A) {
	return {
		id,
		worksheet_id: WORKSHEET_ID,
		status: 'active',
		available_from: PAST,
		closes_at: null,
		show_corrections: true,
		correction_release_mode: 'manual',
		correction_release_at: PAST,
		...release,
		worksheets: { id: WORKSHEET_ID, title: 'Fiche', type: 'worksheet' }
	};
}

function line(id: string, correction_visible: boolean | null = true) {
	return { id, worksheet_version_id: MOCK_VIEW.worksheet_version_id, correction_visible };
}

function setting(worksheet_exercise_id: string, show_correction: boolean, assignment_id = A) {
	return { assignment_id, worksheet_exercise_id, show_correction };
}

interface Scene {
	assignments?: ReturnType<typeof assignment>[];
	lines?: ReturnType<typeof line>[];
	settings?: TableResponse;
	/** Les lignes de la déclinaison de l'élève */
	track?: TableResponse;
}

const ok = (data: unknown[]): TableResponse => ({ data, error: null });
const down: TableResponse = { data: null, error: { message: 'panne' } };

async function list(scene: Scene) {
	const assignments = scene.assignments ?? [assignment()];
	const mock = tableMock(
		{
			worksheet_assignments: { data: assignments, error: null, count: assignments.length },
			worksheet_exercises: ok(scene.lines ?? [line('e1'), line('e2')]),
			worksheet_assignment_exercise_settings: scene.settings ?? ok([])
		},
		{ student_worksheet_line_labels: scene.track ?? down }
	);
	const { GET } = await import('../+server');
	const response = await GET({
		url: new URL('http://localhost/api/student/worksheets'),
		locals: { supabase: mock.client } as unknown as App.Locals
	} as never);
	const body = (await response.json()) as {
		worksheets: { assignment_id: string; show_corrections: boolean; exercise_count: number }[];
	};
	return { mock, worksheets: body.worksheets };
}

async function badge(scene: Scene): Promise<boolean> {
	return (await list(scene)).worksheets[0].show_corrections;
}

// ============================================================================
// TESTS
// ============================================================================

describe('liste des fiches de l’élève : badge « Corrections disponibles »', () => {
	beforeEach(() => vi.clearAllMocks());

	it.each<[string, Release, boolean]>([
		['manuel, pas encore publiées', { correction_release_at: null }, false],
		['manuel, publiées', {}, true],
		[
			'programmées, avant la date',
			{ correction_release_mode: 'scheduled', correction_release_at: FUTURE },
			false
		],
		[
			'programmées, après la date',
			{ correction_release_mode: 'scheduled', correction_release_at: PAST },
			true
		],
		[
			'programmées, sans date',
			{ correction_release_mode: 'scheduled', correction_release_at: null },
			false
		],
		['immédiat', { correction_release_mode: 'immediate', correction_release_at: null }, true],
		[
			'après échéance (déprécié) : comme manuel',
			{ correction_release_mode: 'after_due', correction_release_at: null },
			false
		],
		[
			'interrupteur coupé, même en immédiat',
			{ show_corrections: false, correction_release_mode: 'immediate' },
			false
		],
		['interrupteur absent', { show_corrections: null }, false]
	])('%s', async (_name, release, expected) => {
		expect(await badge({ assignments: [assignment(release)] })).toBe(expected);
	});

	it('publiées mais masquées une à une : pas de badge', async () => {
		expect(await badge({ settings: ok([setting('e1', false), setting('e2', false)]) })).toBe(false);
	});

	it('masquées par défaut dans la fiche : pas de badge', async () => {
		expect(await badge({ lines: [line('e1', false), line('e2', false)] })).toBe(false);
	});

	it('masquées par défaut, une rouverte pour cette distribution : badge', async () => {
		expect(
			await badge({
				lines: [line('e1', false), line('e2', false)],
				settings: ok([setting('e2', true)]),
				track: ok([
					{ worksheet_exercise_id: 'e1', label: '1' },
					{ worksheet_exercise_id: 'e2', label: '2' }
				])
			})
		).toBe(true);
	});

	it('la seule correction visible est hors de la déclinaison de l’élève : pas de badge', async () => {
		expect(
			await badge({
				settings: ok([setting('e1', false)]),
				track: ok([{ worksheet_exercise_id: 'e1', label: '1' }])
			})
		).toBe(false);
	});

	it('chaque distribution suit ses propres réglages', async () => {
		const { worksheets } = await list({
			assignments: [assignment(), assignment({}, B)],
			settings: ok([setting('e1', false), setting('e2', false)])
		});
		expect(worksheets.map((w) => [w.assignment_id, w.show_corrections])).toEqual([
			[A, false],
			[B, true]
		]);
	});

	it('réglages illisibles : pas de badge, la liste s’affiche', async () => {
		const { worksheets } = await list({ settings: down });
		expect(worksheets).toHaveLength(1);
		expect(worksheets[0]).toMatchObject({ show_corrections: false, exercise_count: 2 });
	});

	it('déclinaison illisible : pas de badge, la liste s’affiche', async () => {
		const { worksheets } = await list({ settings: ok([setting('e1', false)]), track: down });
		expect(worksheets[0]).toMatchObject({ show_corrections: false, exercise_count: 2 });
	});

	it('la déclinaison n’est lue que si la fiche a des corrections en partie masquées', async () => {
		const { mock } = await list({});
		expect(mock.rpcCalls).not.toContain('student_worksheet_line_labels');
	});
});
