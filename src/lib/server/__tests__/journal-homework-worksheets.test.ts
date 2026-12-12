/**
 * Fiches citées par les travaux à faire — calculs du serveur (ADR 0053, mon-travail PR 2)
 *
 * La base (garde, RLS) est vérifiée par `tests/integration/mon-travail-fiche-citee.test.ts` ;
 * ici, ce que le serveur RETIENT à l'enregistrement et ce qu'il COMPTE pour le prof.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	buildHomeworkWorksheets,
	countAutoDoneStudents,
	readClassDistributions
} from '../journal-homework-worksheets.ts';

// ============================================================================
// MOCKS
// ============================================================================

const resolveExercisesAtDisplayNumbers = vi.fn();
vi.mock('#lib/server/worksheets/display-number.ts', () => ({
	resolveExercisesAtDisplayNumbers: (...args: unknown[]) =>
		resolveExercisesAtDisplayNumbers(...args)
}));

const readAssignmentGroups = vi.fn();
vi.mock('#lib/server/worksheets/assignment-groups.ts', async (original) => ({
	...(await original<typeof import('#lib/server/worksheets/assignment-groups.ts')>()),
	readAssignmentGroups: (...args: unknown[]) => readAssignmentGroups(...args)
}));

const fetchDistributionTrackLabels = vi.fn();
vi.mock('#lib/server/worksheets/track-labels.ts', async (original) => ({
	...(await original<typeof import('#lib/server/worksheets/track-labels.ts')>()),
	fetchDistributionTrackLabels: (...args: unknown[]) => fetchDistributionTrackLabels(...args)
}));

/** Réponses par table, dans l'ordre des lectures. */
function supabaseWith(tables: Record<string, unknown[]>) {
	const queues = new Map(Object.entries(tables).map(([t, rows]) => [t, [...rows]]));
	const from = vi.fn((table: string) => {
		const result = { data: queues.get(table)?.shift() ?? [], error: null };
		const chain: Record<string, unknown> = {};
		for (const m of ['select', 'eq', 'in', 'or', 'order', 'range']) chain[m] = vi.fn(() => chain);
		chain.single = vi.fn(() => Promise.resolve(result));
		chain.then = (resolve: (v: unknown) => unknown) => Promise.resolve(resolve(result));
		return chain;
	});
	return { from } as unknown as App.Locals['supabase'];
}

// ============================================================================
// FIXTURES
// ============================================================================

const CLASSE = 'c-1';
const F1 = '11111111-1111-4111-8111-111111111111';
const F2 = '22222222-2222-4222-8222-222222222222';
const cite = (id: string, selection = '') => `[[worksheet:${id}${selection}|Fiche]]`;

function distribution(id: string, worksheetId: string, openedAt: string) {
	return {
		id,
		title: null,
		worksheet_id: worksheetId,
		available_from: openedAt,
		assigned_at: openedAt
	};
}

beforeEach(() => {
	vi.clearAllMocks();
});

// ============================================================================
// TESTS
// ============================================================================

describe('buildHomeworkWorksheets (points 1, 2, 11)', () => {
	const ANCIENNE = distribution('d-ancienne', F1, '2026-09-01T00:00:00Z');
	const RECENTE = distribution('d-recente', F1, '2026-12-01T00:00:00Z');

	it('sans choix : la distribution la plus récente de la classe', async () => {
		const supabase = supabaseWith({ worksheet_assignments: [[ANCIENNE, RECENTE]] });
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [{ content: cite(F1) }]);
		expect(line).toEqual([{ worksheet_id: F1, assignment_id: 'd-recente', exercise_ids: null }]);
	});

	it('le choix du prof, s’il est une distribution de la classe', async () => {
		const supabase = supabaseWith({ worksheet_assignments: [[ANCIENNE, RECENTE]] });
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [
			{ content: cite(F1), choices: { [F1]: 'd-ancienne' } }
		]);
		expect(line[0].assignment_id).toBe('d-ancienne');
	});

	it('sans choix envoyé, la distribution déjà retenue par la ligne reste', async () => {
		const supabase = supabaseWith({
			worksheet_assignments: [[ANCIENNE, RECENTE]],
			journal_homework_worksheets: [
				[{ homework_id: 'hw-1', worksheet_id: F1, assignment_id: 'd-ancienne' }]
			]
		});
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [
			{ id: 'hw-1', content: cite(F1) }
		]);
		expect(line[0].assignment_id).toBe('d-ancienne');
	});

	it('un choix étranger est ignoré (la plus récente)', async () => {
		const supabase = supabaseWith({ worksheet_assignments: [[ANCIENNE, RECENTE]] });
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [
			{ content: cite(F1), choices: { [F1]: 'd-autre-classe' } }
		]);
		expect(line[0].assignment_id).toBe('d-recente');
	});

	it('fiche pas encore ouverte à la classe : aucune distribution', async () => {
		const supabase = supabaseWith({ worksheet_assignments: [[]] });
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [{ content: cite(F2) }]);
		expect(line).toEqual([{ worksheet_id: F2, assignment_id: null, exercise_ids: null }]);
	});

	it('sélection `#3,5` : les exercices désignés (Q14)', async () => {
		resolveExercisesAtDisplayNumbers.mockResolvedValue({
			exerciseIds: ['ex-3', 'ex-5'],
			introuvables: []
		});
		const supabase = supabaseWith({ worksheet_assignments: [[RECENTE]] });
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [{ content: cite(F1, '#3,5') }]);
		expect(resolveExercisesAtDisplayNumbers).toHaveBeenCalledWith(supabase, F1, [3, 5]);
		expect(line[0].exercise_ids).toEqual(['ex-3', 'ex-5']);
	});

	it('sélection dont aucun numéro n’existe : toute la fiche', async () => {
		resolveExercisesAtDisplayNumbers.mockResolvedValue({ exerciseIds: [], introuvables: [9] });
		const supabase = supabaseWith({ worksheet_assignments: [[RECENTE]] });
		const [line] = await buildHomeworkWorksheets(supabase, CLASSE, [{ content: cite(F1, '#9') }]);
		expect(line[0].exercise_ids).toBeNull();
	});

	it('readClassDistributions : une liste (vide) pour chaque fiche demandée', async () => {
		const supabase = supabaseWith({ worksheet_assignments: [[RECENTE]] });
		const lues = await readClassDistributions(supabase, CLASSE, [F1, F2]);
		expect(lues.get(F1)?.map((d) => d.id)).toEqual(['d-recente']);
		expect(lues.get(F2)).toEqual([]);
	});

	it('ligne sans fiche citée : rien', async () => {
		const supabase = supabaseWith({ worksheet_assignments: [[]] });
		expect(
			await buildHomeworkWorksheets(supabase, CLASSE, [{ content: 'Exercice 12 p. 45' }])
		).toEqual([[]]);
	});
});

describe('countAutoDoneStudents (point 6)', () => {
	const ENTRY = { classId: CLASSE, entryDate: '2026-12-10' };
	const membres = [
		{ student_id: 'lea', joined_at: '2026-09-01T08:00:00+00:00' },
		{ student_id: 'tom', joined_at: '2026-09-01T08:00:00+00:00' },
		// Arrivé après l'échéance : ne voit pas la ligne, n'est pas compté
		{ student_id: 'zoe', joined_at: '2026-12-20T08:00:00+00:00' }
	];

	function decor(mastery: { student_id: string; exercise_id: string }[]) {
		// Léa est dans le groupe « Soutien » (déclinaison sans ex-2)
		readAssignmentGroups.mockResolvedValue([
			{ id: 'g-1', name: 'Soutien', worksheet_track_id: 't-soutien', student_ids: ['lea'] }
		]);
		fetchDistributionTrackLabels.mockResolvedValue(
			new Map([
				[
					't-main',
					new Map([
						['l-1', '1'],
						['l-2', '2']
					])
				],
				['t-soutien', new Map([['l-1', '1']])]
			])
		);
		return supabaseWith({
			class_members: [membres],
			journal_homework_worksheets: [
				[{ homework_id: 'hw-1', worksheet_id: F1, assignment_id: 'd-1', exercise_ids: null }]
			],
			// Lien enregistré : pas de repli lu ; puis la distribution elle-même
			worksheet_assignments: [{ worksheet_version_id: 'v-1', worksheet_track_id: 't-main' }],
			worksheet_exercises: [
				[
					{ id: 'l-1', exercise_id: 'ex-1' },
					{ id: 'l-2', exercise_id: 'ex-2' }
				]
			],
			student_exercise_mastery: [mastery]
		});
	}

	it('compte les élèves dont LEUR fiche est faite, déclinaison du groupe comprise', async () => {
		const supabase = decor([
			// Léa (Soutien) : sa fiche n'a que ex-1 → faite
			{ student_id: 'lea', exercise_id: 'ex-1' },
			// Tom (reste de la classe) : ex-2 manque → pas faite
			{ student_id: 'tom', exercise_id: 'ex-1' },
			// Zoé : faite, mais arrivée après l'échéance → hors compte
			{ student_id: 'zoe', exercise_id: 'ex-1' },
			{ student_id: 'zoe', exercise_id: 'ex-2' }
		]);
		const counts = await countAutoDoneStudents(supabase, ENTRY, [
			{ id: 'hw-1', content: cite(F1), dueDate: '2026-12-15' }
		]);
		expect(counts).toEqual({ 'hw-1': 1 });
	});

	it('le reste de la classe compte sur la déclinaison de la distribution', async () => {
		const supabase = decor([
			{ student_id: 'lea', exercise_id: 'ex-1' },
			{ student_id: 'tom', exercise_id: 'ex-1' },
			{ student_id: 'tom', exercise_id: 'ex-2' }
		]);
		const counts = await countAutoDoneStudents(supabase, ENTRY, [
			{ id: 'hw-1', content: cite(F1), dueDate: '2026-12-15' }
		]);
		expect(counts).toEqual({ 'hw-1': 2 });
	});

	it('ligne sans lien enregistré (écrite avant la PR 2) : la plus récente distribution', async () => {
		readAssignmentGroups.mockResolvedValue([]);
		fetchDistributionTrackLabels.mockResolvedValue(new Map([['t-main', new Map([['l-1', '1']])]]));
		const supabase = supabaseWith({
			class_members: [membres],
			journal_homework_worksheets: [[]],
			worksheet_assignments: [
				[distribution('d-1', F1, '2026-12-01T00:00:00Z')],
				{ worksheet_version_id: 'v-1', worksheet_track_id: 't-main' }
			],
			worksheet_exercises: [[{ id: 'l-1', exercise_id: 'ex-1' }]],
			student_exercise_mastery: [[{ student_id: 'tom', exercise_id: 'ex-1' }]]
		});
		const counts = await countAutoDoneStudents(supabase, ENTRY, [
			{ id: 'hw-1', content: cite(F1), dueDate: '2026-12-15' }
		]);
		expect(counts).toEqual({ 'hw-1': 1 });
	});

	it('ligne mixte : pas de compte automatique (les coches comptent)', async () => {
		const supabase = decor([]);
		const counts = await countAutoDoneStudents(supabase, ENTRY, [
			{ id: 'hw-1', content: `Finir ${cite(F1)}`, dueDate: '2026-12-15' }
		]);
		expect(counts).toEqual({});
	});
});
