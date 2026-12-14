/**
 * Student Work Inbox — Unit Tests
 * ================================
 *
 * Tests cover the aggregation across the four assignment systems, the
 * dedup precedence (direct over class), the "done" derivation rules, and the
 * bucketing/archival rules from the spec (sections A/S/T/E).
 *
 * Mocks Supabase per-table: each `.from(tableName)` returns its own queued
 * chain. This keeps the parallel `Promise.all` fan-out in
 * `getStudentWorkInbox` reproducible regardless of resolution order.
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { getStudentWorkInbox } from '../student-inbox';

// ============================================================================
// MOCK INFRASTRUCTURE
// ============================================================================

interface QueuedResult {
	data: unknown;
	error: { message: string } | null;
}

/**
 * One chainable per `.from(table)` call. All chain methods return `this`;
 * the chain itself is thenable so it resolves when awaited at the end of a
 * query (e.g. `await supabase.from(t).select().eq(...).in(...)`).
 *
 * Pre-queue the result by calling `enqueue` on the table's chain factory.
 */
function makeTableChain(queue: QueuedResult[]) {
	const chain: Record<string, unknown> = {};
	const passthrough = [
		'select',
		'insert',
		'update',
		'delete',
		'eq',
		'neq',
		'in',
		'not',
		'or',
		'order',
		'limit',
		'range'
	];
	for (const m of passthrough) {
		chain[m] = vi.fn(() => chain);
	}
	chain.single = vi.fn(() => Promise.resolve(queue.shift() ?? { data: null, error: null }));
	chain.maybeSingle = vi.fn(() => Promise.resolve(queue.shift() ?? { data: null, error: null }));
	chain.then = (
		resolve: (value: QueuedResult) => unknown,
		reject?: (reason: unknown) => unknown
	) => {
		const result = queue.shift() ?? { data: null, error: null };
		try {
			return Promise.resolve(resolve(result));
		} catch (err) {
			return reject ? Promise.resolve(reject(err)) : Promise.reject(err);
		}
	};
	return chain;
}

interface MockSupabase {
	client: SupabaseClient<Database>;
	enqueue(table: string, data: unknown): void;
	/** Réponse d'un appel `.rpc(fn)` ; sans file, `{ data: [], error: null }`. */
	enqueueRpc(fn: string, data: unknown): void;
	/** Un appel `.rpc(fn)` en échec. */
	enqueueRpcError(fn: string, message: string): void;
	/** Une lecture de `table` en échec. */
	enqueueError(table: string, message: string): void;
	calls(table: string): number;
}

function createMockSupabase(): MockSupabase {
	const queues = new Map<string, QueuedResult[]>();
	const callCounts = new Map<string, number>();

	const from = vi.fn((table: string) => {
		callCounts.set(table, (callCounts.get(table) ?? 0) + 1);
		const queue = queues.get(table) ?? [];
		queues.set(table, queue);
		return makeTableChain(queue);
	});

	const rpcQueues = new Map<string, QueuedResult[]>();
	const rpc = vi.fn((fn: string) =>
		Promise.resolve(rpcQueues.get(fn)?.shift() ?? { data: [], error: null })
	);

	return {
		client: { from, rpc } as unknown as SupabaseClient<Database>,
		enqueueRpc(fn, data) {
			const queue = rpcQueues.get(fn) ?? [];
			queue.push({ data, error: null });
			rpcQueues.set(fn, queue);
		},
		enqueueRpcError(fn, message) {
			const queue = rpcQueues.get(fn) ?? [];
			queue.push({ data: null, error: { message } });
			rpcQueues.set(fn, queue);
		},
		enqueueError(table, message) {
			const queue = queues.get(table) ?? [];
			queue.push({ data: null, error: { message } });
			queues.set(table, queue);
		},
		enqueue(table, data) {
			const queue = queues.get(table) ?? [];
			queue.push({ data, error: null });
			queues.set(table, queue);
		},
		calls(table) {
			return callCounts.get(table) ?? 0;
		}
	};
}

// ============================================================================
// FIXTURES
// ============================================================================

const STUDENT = 'student-1';
const CLASS_A = 'class-a';

const FIXED_NOW = new Date('2026-05-11T12:00:00Z');
const ISO = {
	now: FIXED_NOW.toISOString(),
	yesterday: new Date(FIXED_NOW.getTime() - 1 * 24 * 60 * 60 * 1000).toISOString(),
	twoDaysAgo: new Date(FIXED_NOW.getTime() - 2 * 24 * 60 * 60 * 1000).toISOString(),
	threeDaysFromNow: new Date(FIXED_NOW.getTime() + 3 * 24 * 60 * 60 * 1000).toISOString(),
	twoWeeksFromNow: new Date(FIXED_NOW.getTime() + 14 * 24 * 60 * 60 * 1000).toISOString(),
	tenDaysAgo: new Date(FIXED_NOW.getTime() - 10 * 24 * 60 * 60 * 1000).toISOString(),
	fortyDaysAgo: new Date(FIXED_NOW.getTime() - 40 * 24 * 60 * 60 * 1000).toISOString(),
	twoMonthsAgo: new Date(FIXED_NOW.getTime() - 60 * 24 * 60 * 60 * 1000).toISOString()
};

beforeEach(() => {
	vi.useFakeTimers();
	vi.setSystemTime(FIXED_NOW);
});

afterEach(() => {
	vi.useRealTimers();
});

// ============================================================================
// EMPTY-INBOX BASELINE PRESET
// ============================================================================

/**
 * Queue empty responses for every table read by the aggregator's happy path.
 * Use this as the baseline, then override per-test by enqueueing different
 * data on specific tables.
 *
 * The aggregator calls these tables in this order on every run:
 *   - class_members (1x: active classes)
 *   - evaluation_assignments (1x)
 *   - test_sessions (1x, only when assessment rows exist)
 *   - exercise_assignments (1x)
 *   - exercises (1x, only when exercise rows exist)
 *   - exercise_completions (1x, only when exercise rows exist)
 *   - worksheet_assignment_students (1x : seules les fiches données à l'élève
 *     lui-même entrent dans « Mon travail », ADR 0053)
 *   - worksheet_assignments (1x, only when the student has direct links)
 *   - rpc student_assignment_views / student_worksheet_line_labels, puis
 *     worksheet_exercises (sa copie : version et déclinaison de son groupe)
 *   - worksheets (1x, only when worksheet rows exist)
 *   - student_exercise_mastery (1x, only when the worksheets have exercises)
 *   - python_exercise_assignments (1x)
 *   - python_exercises (1x, only when python rows exist)
 *   - python_exercise_submissions (1x, only when python rows exist)
 *   - classes (variable, only when class_ids referenced)
 */
function queueEmptyBaseline(mock: MockSupabase, classIds: string[] = []) {
	mock.enqueue(
		'class_members',
		classIds.map((id) => ({ class_id: id }))
	);
	mock.enqueue('evaluation_assignments', []);
	mock.enqueue('exercise_assignments', []);
	mock.enqueue('worksheet_assignment_students', []);
	mock.enqueue('python_exercise_assignments', []);
}

// ============================================================================
// TESTS
// ============================================================================

describe('getStudentWorkInbox — complétion des fiches (auto-évaluation)', () => {
	/**
	 * Une fiche donnée à l'élève LUI-MÊME, deux exercices dans la version ; sa
	 * copie (déclinaison de son groupe) en garde `lignes`.
	 */
	function queueDirectWorksheet(
		mock: MockSupabase,
		masteryRows: unknown[],
		lignes: string[] = ['l-1', 'l-2']
	) {
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignment_students', [{ assignment_id: 'wa-1' }]);
		mock.enqueue('worksheet_assignments', [
			{
				id: 'wa-1',
				worksheet_id: 'w-1',
				worksheet_version_id: 'v-1',
				title: 'Fiche fractions',
				status: 'active',
				closes_at: null,
				assigned_at: '2026-01-01T00:00:00Z'
			}
		]);
		mock.enqueueRpc('student_assignment_views', [
			{
				assignment_id: 'wa-1',
				worksheet_version_id: 'v-1',
				worksheet_track_id: 't-1',
				guidance_level: 'guided'
			}
		]);
		mock.enqueueRpc(
			'student_worksheet_line_labels',
			lignes.map((id, n) => ({ worksheet_exercise_id: id, label: String(n + 1) }))
		);
		mock.enqueue('worksheet_exercises', [
			{ id: 'l-1', exercise_id: 'ex-1', worksheet_version_id: 'v-1' },
			{ id: 'l-2', exercise_id: 'ex-2', worksheet_version_id: 'v-1' }
		]);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('worksheets', [{ id: 'w-1', title: 'Fiche fractions' }]);
		mock.enqueue('student_exercise_mastery', masteryRows);
	}

	it('marque la fiche « faite » quand tous ses exercices sont auto-évalués', async () => {
		// Dates relatives : « fait » n'est conservé que 7 jours (bucketize).
		const older = new Date(Date.now() - 3 * 24 * 3600 * 1000).toISOString();
		const latest = new Date(Date.now() - 1 * 24 * 3600 * 1000).toISOString();
		const mock = createMockSupabase();
		queueDirectWorksheet(mock, [
			{ exercise_id: 'ex-1', updated_at: older },
			{ exercise_id: 'ex-2', updated_at: latest }
		]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const item = inbox.doneRecently.find((i) => i.source === 'worksheet');

		expect(item?.status).toBe('done');
		// La date retenue est la plus récente des auto-évaluations.
		expect(item?.doneAt).toBe(latest);
	});

	it('laisse la fiche « à faire » quand un seul exercice reste non positionné', async () => {
		const mock = createMockSupabase();
		queueDirectWorksheet(mock, [{ exercise_id: 'ex-1', updated_at: new Date().toISOString() }]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const all = [...inbox.doneRecently, ...inbox.noDeadline, ...inbox.late];
		const item = all.find((i) => i.source === 'worksheet');

		expect(item?.status).toBe('todo');
		expect(item?.doneAt).toBeNull();
	});

	it('compte sur la déclinaison de l’élève : un exercice hors de sa copie n’empêche pas « fait »', async () => {
		// Défaut corrigé (PR 2) : la version entière était comptée, et un élève
		// dont la déclinaison a moins d'exercices n'atteignait jamais « fait ».
		const at = new Date(Date.now() - 1 * 24 * 3600 * 1000).toISOString();
		const mock = createMockSupabase();
		queueDirectWorksheet(mock, [{ exercise_id: 'ex-1', updated_at: at }], ['l-1']);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const item = inbox.doneRecently.find((i) => i.source === 'worksheet');
		expect(item?.status).toBe('done');
	});

	it('laisse la fiche « à faire » quand sa copie ne contient aucun exercice', async () => {
		const mock = createMockSupabase();
		queueDirectWorksheet(mock, [], []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const all = [...inbox.doneRecently, ...inbox.noDeadline, ...inbox.late];
		expect(all.find((i) => i.source === 'worksheet')?.status).toBe('todo');
	});

	it('une fiche distribuée à la CLASSE n’entre pas dans « Mon travail » (Q13)', async () => {
		// Elle l'ouvre ; seul le cahier de texte la met dans « Mon travail ».
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const all = [...inbox.thisWeek, ...inbox.noDeadline, ...inbox.late, ...inbox.later];
		expect(all.filter((i) => i.source === 'worksheet')).toEqual([]);
		expect(mock.calls('worksheet_assignment_classes')).toBe(0);
		// Aucune fiche nommée : la table des affectations n'est même pas lue
		expect(mock.calls('worksheet_assignments')).toBe(0);
	});
});

describe('getStudentWorkInbox — E1 (empty)', () => {
	it('returns empty inbox when no assignments at all', async () => {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect(inbox.late).toEqual([]);
		expect(inbox.thisWeek).toEqual([]);
		expect(inbox.later).toEqual([]);
		expect(inbox.noDeadline).toEqual([]);
		expect(inbox.doneRecently).toEqual([]);
	});
});

describe('getStudentWorkInbox — A1 (direct + class fan-out)', () => {
	it('fetches both direct and class assignments per source', async () => {
		const mock = createMockSupabase();
		// Student is in CLASS_A
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);

		// Assessment via class (1 item)
		mock.enqueue('evaluation_assignments', [
			{
				id: 'aa-1',
				evaluation_id: 'a-1',
				class_id: CLASS_A,
				student_id: null,
				assigned_at: ISO.twoDaysAgo,
				assigned_by: 'teacher-1',
				evaluation: {
					id: 'a-1',
					form: 'interactive',
					status: 'published',
					deadline: ISO.threeDaysFromNow,
					series: { title: 'Eval Algebre' }
				}
			}
		]);
		mock.enqueue('test_sessions', []);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);

		// Exercise direct (1 item)
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-1',
				exercise_id: 'ex-1',
				student_id: STUDENT,
				class_id: null,
				is_active: true,
				assigned_to_type: 'student',
				assigned_by: 'teacher-1',
				assigned_at: ISO.twoDaysAgo,
				optional_deadline: ISO.threeDaysFromNow,
				notes: null
			}
		]);
		mock.enqueue('exercises', [{ id: 'ex-1', title: 'Exo direct' }]);
		mock.enqueue('exercise_completions', []);

		// Worksheet direct seulement : une fiche distribuée à la classe n'entre
		// pas dans « Mon travail » (ADR 0053, Q13)
		mock.enqueue('worksheet_assignment_students', [{ assignment_id: 'wa-direct' }]);
		mock.enqueue('worksheet_assignments', [
			{
				id: 'wa-direct',
				worksheet_id: 'w-2',
				class_id: null,
				assigned_at: ISO.twoDaysAgo,
				closes_at: null,
				status: 'active',
				title: 'Fiche directe',
				created_by: 'teacher-1',
				created_at: ISO.twoDaysAgo
			}
		]);
		mock.enqueue('worksheets', [{ id: 'w-2', title: 'Fiche directe' }]);

		// Python direct (1 item)
		mock.enqueue('python_exercise_assignments', [
			{
				id: 'pa-1',
				exercise_id: 'py-1',
				student_id: STUDENT,
				class_id: null,
				due_date: ISO.threeDaysFromNow,
				assigned_by: 'teacher-1',
				created_at: ISO.twoDaysAgo,
				max_attempts: null
			}
		]);
		mock.enqueue('python_exercises', [{ id: 'py-1', title: 'Hello world' }]);
		mock.enqueue('python_exercise_submissions', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		const allItems = [
			...inbox.late,
			...inbox.thisWeek,
			...inbox.later,
			...inbox.noDeadline,
			...inbox.doneRecently
		];
		const ids = allItems.map((i) => `${i.source}:${i.itemId}`).sort();
		expect(ids).toEqual(['assessment:a-1', 'exercise:ex-1', 'python:py-1', 'worksheet:w-2']);

		// Each source was queried
		expect(mock.calls('evaluation_assignments')).toBe(1);
		expect(mock.calls('exercise_assignments')).toBe(1);
		// Fiches : seulement celles données à l'élève lui-même
		expect(mock.calls('worksheet_assignments')).toBe(1);
		expect(mock.calls('python_exercise_assignments')).toBe(1);

		// Aucune auto-évaluation : la fiche reste « à faire »
		const worksheets = allItems.filter((i) => i.source === 'worksheet');
		expect(worksheets).toHaveLength(1);
		for (const w of worksheets) {
			expect(w.status).toBe('todo');
			expect(w.viewed).toBe(false);
			expect(w.doneAt).toBeNull();
		}
	});
});

describe('getStudentWorkInbox — affectation « public » d’un exercice', () => {
	it("n'est pas listée : elle n'ouvre l'exercice à personne (décision du 2026-11-26)", async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-public',
				exercise_id: 'ex-public',
				student_id: null,
				class_id: null,
				is_active: true,
				assigned_to_type: 'public',
				assigned_by: 'teacher-1',
				assigned_at: ISO.twoDaysAgo,
				optional_deadline: null,
				notes: null
			}
		]);
		mock.enqueue('worksheet_assignment_classes', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect([
			...inbox.late,
			...inbox.thisWeek,
			...inbox.later,
			...inbox.noDeadline,
			...inbox.doneRecently
		]).toEqual([]);
	});
});

describe('getStudentWorkInbox — exercice donné à la CLASSE (mon-travail PR 8, Q36)', () => {
	it("n'est pas listé : il est ouvert à la classe, c'est le cahier qui le met dans « Mon travail »", async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-classe',
				exercise_id: 'ex-classe',
				student_id: null,
				class_id: CLASS_A,
				is_active: true,
				assigned_to_type: 'class',
				assigned_by: 'teacher-1',
				assigned_at: ISO.twoDaysAgo,
				optional_deadline: ISO.threeDaysFromNow,
				notes: null
			}
		]);
		mock.enqueue('worksheet_assignment_classes', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect(
			[
				...inbox.late,
				...inbox.thisWeek,
				...inbox.later,
				...inbox.noDeadline,
				...inbox.doneRecently
			].filter((item) => item.source === 'exercise')
		).toEqual([]);
	});
});

describe('getStudentWorkInbox — A2 (dedup precedence)', () => {
	it('dedups item assigned both directly and via class, preferring the direct one', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);

		// Same exercise assigned via class AND directly to the student.
		mock.enqueue('exercise_assignments', [
			{
				id: 'class-link',
				exercise_id: 'ex-shared',
				student_id: null,
				class_id: CLASS_A,
				is_active: true,
				assigned_to_type: 'class',
				assigned_by: 'teacher-1',
				assigned_at: ISO.twoDaysAgo,
				optional_deadline: ISO.threeDaysFromNow,
				notes: null
			},
			{
				id: 'direct-link',
				exercise_id: 'ex-shared',
				student_id: STUDENT,
				class_id: null,
				is_active: true,
				assigned_to_type: 'student',
				assigned_by: 'teacher-1',
				assigned_at: ISO.tenDaysAgo,
				optional_deadline: ISO.threeDaysFromNow,
				notes: null
			}
		]);
		mock.enqueue('exercises', [{ id: 'ex-shared', title: 'Exo partage' }]);
		mock.enqueue('exercise_completions', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const items = [...inbox.thisWeek];
		expect(items).toHaveLength(1);
		expect(items[0].assignmentId).toBe('direct-link');
		expect(items[0].classId).toBeNull();
	});
});

describe('getStudentWorkInbox — A3 (exclude inactive)', () => {
	it('excludes assessments whose embedded status is not published', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		// La RLS ne montre que les évaluations publiées ; le filtre de l'agrégateur
		// rejette aussi une ligne dont l'évaluation jointe est nulle (jointure refusée).
		mock.enqueue('evaluation_assignments', [
			{
				id: 'aa-1',
				evaluation_id: 'a-1',
				class_id: null,
				student_id: STUDENT,
				assigned_at: ISO.twoDaysAgo,
				assigned_by: 'teacher-1',
				evaluation: null
			}
		]);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const total =
			inbox.late.length +
			inbox.thisWeek.length +
			inbox.later.length +
			inbox.noDeadline.length +
			inbox.doneRecently.length;
		expect(total).toBe(0);
	});
});

describe('getStudentWorkInbox — S1 (assessment done)', () => {
	it('marks assessment as done when at least one test_sessions row has completed_at', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', [
			{
				id: 'aa-1',
				evaluation_id: 'a-1',
				class_id: null,
				student_id: STUDENT,
				assigned_at: ISO.twoDaysAgo,
				assigned_by: 'teacher-1',
				evaluation: {
					id: 'a-1',
					form: 'interactive',
					status: 'published',
					deadline: null,
					series: { title: 'Eval' }
				}
			}
		]);
		mock.enqueue('test_sessions', [
			{ evaluation_id: 'a-1', completed_at: ISO.twoDaysAgo, grade: 16 },
			{ evaluation_id: 'a-1', completed_at: ISO.yesterday, grade: 11.5 }
		]);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0].status).toBe('done');
		expect(inbox.doneRecently[0].doneAt).toBe(ISO.yesterday);
		// C13 : la MEILLEURE note, pas la dernière
		expect(inbox.doneRecently[0].bestGrade).toBe(16);
	});

	it('terminée PLUS une tentative ouverte : reste faite (meilleure note), lien de reprise', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', [
			{
				id: 'aa-1',
				evaluation_id: 'a-1',
				class_id: null,
				student_id: STUDENT,
				assigned_at: ISO.twoDaysAgo,
				assigned_by: 'teacher-1',
				evaluation: {
					id: 'a-1',
					form: 'interactive',
					status: 'published',
					deadline: null,
					series: { title: 'Eval' }
				}
			}
		]);
		mock.enqueue('test_sessions', [
			{ evaluation_id: 'a-1', completed_at: ISO.yesterday, grade: 16 },
			{ evaluation_id: 'a-1', completed_at: null, grade: null }
		]);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const item = inbox.doneRecently[0];
		expect(item).toMatchObject({ status: 'done', bestGrade: 16, resumable: true });
		expect(item.href).toBe('/automaths/test?assignment=aa-1');
	});
});

describe('getStudentWorkInbox — évaluations (chantier 4)', () => {
	function evaluationAssignment(form: 'interactive' | 'course') {
		return {
			id: 'ea-1',
			evaluation_id: 'e-1',
			class_id: null,
			student_id: STUDENT,
			assigned_at: ISO.twoDaysAgo,
			assigned_by: 'teacher-1',
			evaluation: {
				id: 'e-1',
				form,
				status: 'published',
				deadline: ISO.threeDaysFromNow,
				series: { title: 'Tables de 7' }
			}
		};
	}

	function enqueueOthers(mock: ReturnType<typeof createMockSupabase>) {
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
	}

	it('C21 : affiche la forme « Course aux nombres » et le titre de la série', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', [evaluationAssignment('course')]);
		mock.enqueue('test_sessions', []);
		enqueueOthers(mock);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.thisWeek).toHaveLength(1);
		expect(inbox.thisWeek[0]).toMatchObject({
			title: 'Tables de 7',
			formLabel: 'Course aux nombres',
			itemId: 'e-1',
			assignmentId: 'ea-1',
			dueAt: ISO.threeDaysFromNow
		});
	});

	it('C21 : affiche « Contrôle blanc » ; le lien ne porte pas de mode (la forme vient de l’évaluation)', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', [evaluationAssignment('interactive')]);
		mock.enqueue('test_sessions', []);
		enqueueOthers(mock);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.thisWeek[0].formLabel).toBe('Contrôle blanc');
		expect(inbox.thisWeek[0].href).toBe('/automaths/test?assignment=ea-1');
	});

	it('une évaluation non publiée n’apparaît pas', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		const draft = evaluationAssignment('interactive');
		draft.evaluation.status = 'draft';
		mock.enqueue('evaluation_assignments', [draft]);
		enqueueOthers(mock);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.thisWeek).toHaveLength(0);
	});
});

describe('getStudentWorkInbox — S2 (python done)', () => {
	// « Fait » = un essai RÉUSSI (mon-travail PR 9, Q39) : le filtre `is_correct` est en base
	// (vérifié par tests/integration/mon-travail-python.test.ts) ; ici, la date = le premier
	it('marks python as done at the first successful submission', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', [
			{
				id: 'pa-1',
				exercise_id: 'py-1',
				student_id: STUDENT,
				class_id: null,
				due_date: null,
				assigned_by: 'teacher-1',
				created_at: ISO.twoDaysAgo,
				max_attempts: null
			}
		]);
		mock.enqueue('python_exercises', [{ id: 'py-1', title: 'Exo Python' }]);
		mock.enqueue('python_exercise_submissions', [
			{ exercise_id: 'py-1', created_at: ISO.yesterday },
			{ exercise_id: 'py-1', created_at: ISO.twoDaysAgo }
		]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0].doneAt).toBe(ISO.twoDaysAgo);
		expect(inbox.doneRecently[0].status).toBe('done');
		expect(inbox.doneRecently[0].source).toBe('python');
	});
});

describe('getStudentWorkInbox — S3 (exercise done)', () => {
	it('marks exercise as done when completed_at is non null', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-1',
				exercise_id: 'ex-1',
				student_id: STUDENT,
				class_id: null,
				is_active: true,
				assigned_to_type: 'student',
				assigned_by: 'teacher-1',
				assigned_at: ISO.twoDaysAgo,
				optional_deadline: null,
				notes: null
			}
		]);
		mock.enqueue('exercises', [{ id: 'ex-1', title: 'Exo' }]);
		mock.enqueue('exercise_completions', [
			{
				exercise_id: 'ex-1',
				completed_at: ISO.yesterday,
				last_viewed_at: ISO.yesterday
			}
		]);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0].status).toBe('done');
		expect(inbox.doneRecently[0].viewed).toBe(true);
	});
});

// S4 removed: worksheets are view-only by project design (migration
// `20251212125938_simplify_worksheet_assignments.sql`). They never reach
// `status: 'done'` — they stay as `todo` until the class deadline passes
// or the teacher revokes the assignment. The aggregator returns the same
// shape regardless of student activity on the worksheet.

describe('getStudentWorkInbox — T1 (5-bucket bucketing)', () => {
	it('places one item in each of the 5 sections given the right inputs', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		// Build 5 exercises, one per section, all direct.
		mock.enqueue('exercise_assignments', [
			row('ex-late', ISO.twoDaysAgo, ISO.yesterday),
			row('ex-week', ISO.twoDaysAgo, ISO.threeDaysFromNow),
			row('ex-later', ISO.twoDaysAgo, ISO.twoWeeksFromNow),
			row('ex-noddl', ISO.twoDaysAgo, null),
			row('ex-done', ISO.twoDaysAgo, ISO.yesterday)
		]);
		mock.enqueue('exercises', [
			{ id: 'ex-late', title: 'Late' },
			{ id: 'ex-week', title: 'Week' },
			{ id: 'ex-later', title: 'Later' },
			{ id: 'ex-noddl', title: 'No deadline' },
			{ id: 'ex-done', title: 'Done' }
		]);
		mock.enqueue('exercise_completions', [
			{ exercise_id: 'ex-done', completed_at: ISO.yesterday, last_viewed_at: ISO.yesterday }
		]);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.late.map((i) => i.itemId)).toEqual(['ex-late']);
		expect(inbox.thisWeek.map((i) => i.itemId)).toEqual(['ex-week']);
		expect(inbox.later.map((i) => i.itemId)).toEqual(['ex-later']);
		expect(inbox.noDeadline.map((i) => i.itemId)).toEqual(['ex-noddl']);
		expect(inbox.doneRecently.map((i) => i.itemId)).toEqual(['ex-done']);
	});

	function row(exerciseId: string, assignedAt: string, deadline: string | null) {
		return {
			id: `ea-${exerciseId}`,
			exercise_id: exerciseId,
			student_id: STUDENT,
			class_id: null,
			is_active: true,
			assigned_to_type: 'student',
			assigned_by: 'teacher-1',
			assigned_at: assignedAt,
			optional_deadline: deadline,
			notes: null
		};
	}
});

describe('getStudentWorkInbox — T2 (done archived after 7 days)', () => {
	it('drops a "done" item whose doneAt is older than 7 days', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-old',
				exercise_id: 'ex-old',
				student_id: STUDENT,
				class_id: null,
				is_active: true,
				assigned_to_type: 'student',
				assigned_by: 'teacher-1',
				assigned_at: ISO.tenDaysAgo,
				optional_deadline: null,
				notes: null
			}
		]);
		mock.enqueue('exercises', [{ id: 'ex-old', title: 'Old done' }]);
		mock.enqueue('exercise_completions', [
			{
				exercise_id: 'ex-old',
				completed_at: ISO.tenDaysAgo,
				last_viewed_at: ISO.tenDaysAgo
			}
		]);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.doneRecently).toHaveLength(0);
		expect(inbox.late).toHaveLength(0);
		expect(inbox.thisWeek).toHaveLength(0);
		expect(inbox.later).toHaveLength(0);
		expect(inbox.noDeadline).toHaveLength(0);
	});
});

describe('getStudentWorkInbox — T3 (late archived after 30 days)', () => {
	it('drops a "todo" item whose deadline passed more than 30 days ago', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-ancient',
				exercise_id: 'ex-ancient',
				student_id: STUDENT,
				class_id: null,
				is_active: true,
				assigned_to_type: 'student',
				assigned_by: 'teacher-1',
				assigned_at: ISO.twoMonthsAgo,
				optional_deadline: ISO.fortyDaysAgo,
				notes: null
			}
		]);
		mock.enqueue('exercises', [{ id: 'ex-ancient', title: 'Ancient' }]);
		mock.enqueue('exercise_completions', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.late).toHaveLength(0);
		expect(inbox.thisWeek).toHaveLength(0);
		expect(inbox.later).toHaveLength(0);
		expect(inbox.noDeadline).toHaveLength(0);
		expect(inbox.doneRecently).toHaveLength(0);
	});
});

describe('getStudentWorkInbox — T4 (assessment closes_at)', () => {
	it.skip('keeps a closed assessment visible with a "closed" flag (deferred — closes_at not modeled in WorkItem v1)', () => {
		// `closes_at` lives in `assessment_assignments` settings (or a future column).
		// The v1 WorkItem shape does not expose a "closed" flag — deferred per the spec
		// until UI surfaces require it. See progress doc.
	});
});

describe('getStudentWorkInbox — E3 (done yesterday, originally late)', () => {
	it('moves a recently-done item out of late and into doneRecently', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', [
			{
				id: 'ea-1',
				exercise_id: 'ex-1',
				student_id: STUDENT,
				class_id: null,
				is_active: true,
				assigned_to_type: 'student',
				assigned_by: 'teacher-1',
				assigned_at: ISO.tenDaysAgo,
				// Deadline passed (2 days ago) — would have been "late" if not done.
				optional_deadline: ISO.twoDaysAgo,
				notes: null
			}
		]);
		mock.enqueue('exercises', [{ id: 'ex-1', title: 'Was late, now done' }]);
		mock.enqueue('exercise_completions', [
			{ exercise_id: 'ex-1', completed_at: ISO.yesterday, last_viewed_at: ISO.yesterday }
		]);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.late).toHaveLength(0);
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0].itemId).toBe('ex-1');
	});
});

describe('getStudentWorkInbox — dedup precedence (direct over class)', () => {
	it('keeps the direct assignment when the same python exercise is also reachable via class', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', [
			{
				id: 'pa-class',
				exercise_id: 'py-shared',
				student_id: null,
				class_id: CLASS_A,
				due_date: ISO.threeDaysFromNow,
				assigned_by: 'teacher-1',
				created_at: ISO.twoDaysAgo,
				max_attempts: null
			},
			{
				id: 'pa-direct',
				exercise_id: 'py-shared',
				student_id: STUDENT,
				class_id: null,
				due_date: ISO.threeDaysFromNow,
				assigned_by: 'teacher-1',
				created_at: ISO.tenDaysAgo,
				max_attempts: null
			}
		]);
		mock.enqueue('python_exercises', [{ id: 'py-shared', title: 'Partage' }]);
		mock.enqueue('python_exercise_submissions', []);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.thisWeek).toHaveLength(1);
		expect(inbox.thisWeek[0].assignmentId).toBe('pa-direct');
		expect(inbox.thisWeek[0].classId).toBeNull();
	});

	it('keeps the direct assignment when the same assessment is also reachable via class', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', [
			{
				id: 'aa-class',
				evaluation_id: 'a-shared',
				class_id: CLASS_A,
				student_id: null,
				assigned_at: ISO.twoDaysAgo,
				assigned_by: 'teacher-1',
				evaluation: {
					id: 'a-shared',
					form: 'interactive',
					status: 'published',
					deadline: ISO.threeDaysFromNow,
					series: { title: 'Eval partagee' }
				}
			},
			{
				id: 'aa-direct',
				evaluation_id: 'a-shared',
				class_id: null,
				student_id: STUDENT,
				assigned_at: ISO.tenDaysAgo,
				assigned_by: 'teacher-1',
				evaluation: {
					id: 'a-shared',
					form: 'interactive',
					status: 'published',
					deadline: ISO.threeDaysFromNow,
					series: { title: 'Eval partagee' }
				}
			}
		]);
		mock.enqueue('test_sessions', []);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		expect(inbox.thisWeek).toHaveLength(1);
		expect(inbox.thisWeek[0].source).toBe('assessment');
		expect(inbox.thisWeek[0].assignmentId).toBe('aa-direct');
		expect(inbox.thisWeek[0].classId).toBeNull();
	});
	// Fiches : une distribution vise une classe OU des élèves choisis, jamais les
	// deux (ADR 0054), et seule la seconde entre dans « Mon travail » (ADR 0053,
	// Q13) : plus de doublon classe / nommé à départager.
});

describe('getStudentWorkInbox — python notebooks', () => {
	it('surfaces a class-assigned notebook in the noDeadline bucket', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('python_notebook_assignments', [
			{
				id: 'pna-1',
				notebook_id: 'nb-1',
				class_id: CLASS_A,
				shared_by: 'teacher-1',
				readonly: false,
				created_at: ISO.twoDaysAgo
			}
		]);
		mock.enqueue('python_notebooks', [{ id: 'nb-1', title: 'Découverte des listes' }]);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		// No due_date on notebook assignments → always lands in "Sans échéance".
		expect(inbox.noDeadline).toHaveLength(1);
		const item = inbox.noDeadline[0];
		expect(item.source).toBe('python_notebook');
		expect(item.itemId).toBe('nb-1');
		expect(item.title).toBe('Découverte des listes');
		expect(item.href).toBe('/python-notebook/nb-1');
		expect(item.classId).toBe(CLASS_A);
		expect(item.className).toBe('3eme A');
		expect(item.status).toBe('todo');
		expect(item.dueAt).toBeNull();
		expect(item.doneAt).toBeNull();
	});

	it('does not query python_notebook_assignments when the student has no classes', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []); // no classes
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		// Notebook system is class-only → without any class, the table is never read.
		expect(mock.calls('python_notebook_assignments')).toBe(0);
		expect(inbox.noDeadline).toEqual([]);
	});

	it('returns empty when the class has no notebook assignments', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('python_notebook_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		// The query fires but returns no rows → no follow-up notebooks/classes reads.
		expect(mock.calls('python_notebook_assignments')).toBe(1);
		expect(mock.calls('python_notebooks')).toBe(0);
		expect(inbox.noDeadline).toEqual([]);
	});
});

describe('getStudentWorkInbox — python files', () => {
	it('surfaces a class-assigned file with its due_date in the thisWeek bucket', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('python_file_assignments', [
			{
				id: 'pfa-1',
				file_id: 'pf-1',
				class_id: CLASS_A,
				assigned_by: 'teacher-1',
				instructions: 'Complète la fonction moyenne().',
				due_date: ISO.threeDaysFromNow,
				assigned_at: ISO.twoDaysAgo
			}
		]);
		mock.enqueue('python_files', [{ id: 'pf-1', title: 'Squelette moyenne' }]);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		// Files carry a real due_date (unlike notebooks) → bucketed by deadline.
		expect(inbox.thisWeek).toHaveLength(1);
		const item = inbox.thisWeek[0];
		expect(item.source).toBe('python_file');
		expect(item.itemId).toBe('pf-1');
		expect(item.title).toBe('Squelette moyenne');
		expect(item.href).toBe('/python?file=pf-1');
		expect(item.classId).toBe(CLASS_A);
		expect(item.className).toBe('3eme A');
		expect(item.status).toBe('todo');
		expect(item.dueAt).toBe(ISO.threeDaysFromNow);
		expect(item.doneAt).toBeNull();
	});

	it('lands a file with no due_date in the noDeadline bucket', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('python_file_assignments', [
			{
				id: 'pfa-2',
				file_id: 'pf-2',
				class_id: CLASS_A,
				assigned_by: 'teacher-1',
				instructions: null,
				due_date: null,
				assigned_at: ISO.twoDaysAgo
			}
		]);
		mock.enqueue('python_files', [{ id: 'pf-2', title: 'Bac à sable' }]);
		mock.enqueue('classes', [{ id: CLASS_A, name: '3eme A' }]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect(inbox.noDeadline).toHaveLength(1);
		expect(inbox.noDeadline[0].source).toBe('python_file');
		expect(inbox.noDeadline[0].dueAt).toBeNull();
	});

	it('does not query python_file_assignments when the student has no classes', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', []); // no classes
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		// Files are class-only → without any class, the table is never read.
		expect(mock.calls('python_file_assignments')).toBe(0);
		expect(inbox.noDeadline).toEqual([]);
	});

	it('returns empty when the class has no file assignments', async () => {
		const mock = createMockSupabase();
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('python_file_assignments', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect(mock.calls('python_file_assignments')).toBe(1);
		expect(mock.calls('python_files')).toBe(0);
		expect(inbox.noDeadline).toEqual([]);
	});
});

describe('getStudentWorkInbox — exercices Blocs', () => {
	/** Tables lues avant les Blocs, vides ; l'élève est dans la classe A. */
	function queueAvantBlocs(mock: MockSupabase) {
		mock.enqueue('class_members', [{ class_id: CLASS_A }]);
		mock.enqueue('evaluation_assignments', []);
		mock.enqueue('exercise_assignments', []);
		mock.enqueue('worksheet_assignment_classes', []);
		mock.enqueue('worksheet_assignments', []);
		mock.enqueue('worksheet_assignment_students', []);
		mock.enqueue('python_exercise_assignments', []);
		mock.enqueue('python_notebook_assignments', []);
		mock.enqueue('python_file_assignments', []);
	}

	// Seules les affectations à SON NOM entrent dans « Mon travail » (mon-travail PR 4, Q20) :
	// celle d'une classe ouvre l'exercice, le cahier de texte le met dans « Mon travail ».
	// Le filtre lui-même est vérifié en intégration (`mon-travail-blocs.test.ts`).
	const affectation = (surcharge: Record<string, unknown>) => ({
		id: 'ba-1',
		exercise_id: 'bx-1',
		class_id: null,
		student_id: STUDENT,
		due_date: ISO.threeDaysFromNow,
		max_attempts: 5,
		created_at: ISO.twoDaysAgo,
		...surcharge
	});

	it('un exercice Blocs donné à l’élève, sans essai réussi : à faire, lien vers sa page', async () => {
		const mock = createMockSupabase();
		queueAvantBlocs(mock);
		mock.enqueue('blockly_exercise_assignments', [affectation({})]);
		mock.enqueue('blockly_exercises', [{ id: 'bx-1', title: 'Table de 7' }]);
		mock.enqueue('blockly_exercise_attempts', []);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect(inbox.thisWeek).toHaveLength(1);
		expect(inbox.thisWeek[0]).toMatchObject({
			source: 'blockly',
			itemId: 'bx-1',
			assignmentId: 'ba-1',
			title: 'Table de 7',
			via: 'direct',
			status: 'todo',
			href: '/blocs/exercices/bx-1'
		});
	});

	it('fait = un essai réussi ; la date du PREMIER réussi', async () => {
		const mock = createMockSupabase();
		queueAvantBlocs(mock);
		mock.enqueue('blockly_exercise_assignments', [affectation({})]);
		mock.enqueue('blockly_exercises', [{ id: 'bx-1', title: 'Table de 7' }]);
		mock.enqueue('blockly_exercise_attempts', [
			{ exercise_id: 'bx-1', created_at: ISO.yesterday },
			{ exercise_id: 'bx-1', created_at: ISO.twoDaysAgo }
		]);

		const inbox = await getStudentWorkInbox(mock.client, STUDENT);

		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0]).toMatchObject({
			source: 'blockly',
			status: 'done',
			doneAt: ISO.twoDaysAgo
		});
	});

	it('aucune affectation : ni exercice ni essai lus', async () => {
		const mock = createMockSupabase();
		queueAvantBlocs(mock);
		mock.enqueue('blockly_exercise_assignments', []);

		await getStudentWorkInbox(mock.client, STUDENT);

		expect(mock.calls('blockly_exercise_assignments')).toBe(1);
		expect(mock.calls('blockly_exercises')).toBe(0);
		expect(mock.calls('blockly_exercise_attempts')).toBe(0);
	});
});

// ============================================================================
// CAHIER DE TEXTE — travaux à faire (ADR 0053, mon-travail PR 1)
// ============================================================================

describe('getStudentWorkInbox — travaux du cahier de texte', () => {
	const DAY = 24 * 60 * 60 * 1000;
	const dateOf = (offsetDays: number) =>
		new Date(FIXED_NOW.getTime() + offsetDays * DAY).toISOString().slice(0, 10);

	function homeworkRow(overrides: Record<string, unknown> = {}) {
		return {
			homework_id: 'hw-1',
			entry_id: 'entry-1',
			class_id: CLASS_A,
			class_name: '3e A',
			class_grade: '3',
			entry_date: dateOf(-1),
			entry_published: false,
			content: 'Exercices 12 à 15 page 42',
			due_date: dateOf(3),
			display_order: 0,
			done_at: null,
			...overrides
		};
	}

	async function inboxWith(rows: unknown[]) {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);
		mock.enqueueRpc('get_my_journal_homework', rows);
		return getStudentWorkInbox(mock.client, STUDENT);
	}

	it('une ligne à rendre dans 3 jours arrive dans « Cette semaine », texte et classe compris', async () => {
		const inbox = await inboxWith([homeworkRow()]);

		expect(inbox.thisWeek).toHaveLength(1);
		expect(inbox.thisWeek[0]).toMatchObject({
			source: 'homework',
			itemId: 'hw-1',
			content: 'Exercices 12 à 15 page 42',
			className: '3e A',
			status: 'todo',
			href: ''
		});
	});

	it('le jour de l’échéance, la ligne n’est pas encore en retard', async () => {
		const inbox = await inboxWith([homeworkRow({ due_date: dateOf(0) })]);

		expect(inbox.late).toEqual([]);
		expect(inbox.thisWeek.map((i) => i.itemId)).toEqual(['hw-1']);
	});

	it('en retard 7 jours, puis elle disparaît', async () => {
		const enRetard = await inboxWith([homeworkRow({ due_date: dateOf(-6) })]);
		expect(enRetard.late.map((i) => i.itemId)).toEqual(['hw-1']);

		const tropVieille = await inboxWith([homeworkRow({ due_date: dateOf(-9) })]);
		expect(tropVieille.late).toEqual([]);
	});

	it('cochée : « Fait cette semaine » 7 jours', async () => {
		const faite = await inboxWith([
			homeworkRow({ done_at: new Date(FIXED_NOW.getTime() - 2 * DAY).toISOString() })
		]);
		expect(faite.doneRecently.map((i) => i.itemId)).toEqual(['hw-1']);
		expect(faite.thisWeek).toEqual([]);

		const ancienne = await inboxWith([
			homeworkRow({ done_at: new Date(FIXED_NOW.getTime() - 8 * DAY).toISOString() })
		]);
		expect(ancienne.doneRecently).toEqual([]);
	});

	it('sans échéance : « Sans échéance », gardée NO_DEADLINE_KEEP_DAYS jours après la séance', async () => {
		const recente = await inboxWith([homeworkRow({ due_date: null, entry_date: dateOf(-3) })]);
		expect(recente.noDeadline.map((i) => i.itemId)).toEqual(['hw-1']);

		const vieille = await inboxWith([homeworkRow({ due_date: null, entry_date: dateOf(-20) })]);
		expect(vieille.noDeadline).toEqual([]);
	});

	it('une ligne faite seulement de pastilles de programme n’apparaît pas', async () => {
		const inbox = await inboxWith([
			homeworkRow({ content: '[[point:11111111-1111-4111-8111-111111111111|Repère]]' })
		]);

		expect(inbox.thisWeek).toEqual([]);
	});

	it('les pastilles sont retirées du texte montré', async () => {
		const inbox = await inboxWith([
			homeworkRow({
				content: 'Exercice 3 [[point:11111111-1111-4111-8111-111111111111|Repère du prof]]'
			})
		]);

		expect(inbox.thisWeek[0].content).not.toMatch(/\[\[point:/);
		expect(inbox.thisWeek[0].content).toMatch(/Exercice 3/);
	});
});

describe('getStudentWorkInbox — fiche citée par un travail à faire (ADR 0053, PR 2)', () => {
	const DAY = 24 * 60 * 60 * 1000;
	const FICHE = '11111111-1111-4111-8111-111111111111';
	const cite = `[[worksheet:${FICHE}|Dérivées 2]]`;
	const dateOf = (offsetDays: number) =>
		new Date(FIXED_NOW.getTime() + offsetDays * DAY).toISOString().slice(0, 10);

	function homeworkRow(content: string, doneAt: string | null = null) {
		return {
			homework_id: 'hw-1',
			entry_id: 'entry-1',
			class_id: CLASS_A,
			class_name: '3e A',
			class_grade: '3',
			entry_date: dateOf(-1),
			entry_published: true,
			content,
			due_date: dateOf(3),
			display_order: 0,
			done_at: doneAt
		};
	}

	/** Une ligne qui cite la fiche ; distribution `wa-1` ouverte ou non ; exercices positionnés. */
	async function inboxWith(options: {
		content: string;
		open?: boolean;
		positioned?: string[];
		checkedAt?: string | null;
		assignmentId?: string | null;
	}) {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);
		mock.enqueueRpc('get_my_journal_homework', [
			homeworkRow(options.content, options.checkedAt ?? null)
		]);
		mock.enqueueRpc('get_my_journal_homework_worksheets', [
			{
				homework_id: 'hw-1',
				worksheet_id: FICHE,
				assignment_id: options.assignmentId === undefined ? 'wa-1' : options.assignmentId,
				exercise_ids: null
			}
		]);
		if (options.open !== false) {
			mock.enqueueRpc('student_assignment_views', [
				{
					assignment_id: 'wa-1',
					worksheet_version_id: 'v-1',
					worksheet_track_id: 't-1',
					guidance_level: 'guided'
				}
			]);
			mock.enqueueRpc('student_worksheet_line_labels', [
				{ worksheet_exercise_id: 'l-1', label: '1' },
				{ worksheet_exercise_id: 'l-2', label: '2' }
			]);
			mock.enqueue('worksheet_exercises', [
				{ id: 'l-1', exercise_id: 'ex-1', worksheet_version_id: 'v-1' },
				{ id: 'l-2', exercise_id: 'ex-2', worksheet_version_id: 'v-1' }
			]);
			mock.enqueue(
				'student_exercise_mastery',
				(options.positioned ?? []).map((exercise_id) => ({
					exercise_id,
					updated_at: new Date(FIXED_NOW.getTime() - DAY).toISOString()
				}))
			);
		}
		return getStudentWorkInbox(mock.client, STUDENT);
	}

	const every = (inbox: Awaited<ReturnType<typeof inboxWith>>) => [
		...inbox.late,
		...inbox.thisWeek,
		...inbox.later,
		...inbox.noDeadline,
		...inbox.doneRecently
	];

	it('ligne qui ne fait que citer : « fait » automatique quand la fiche est faite (point 4)', async () => {
		const inbox = await inboxWith({ content: cite, positioned: ['ex-1', 'ex-2'] });
		expect(inbox.doneRecently.map((i) => i.itemId)).toEqual(['hw-1']);
		expect(inbox.doneRecently[0].citedWorksheets).toMatchObject({
			automatic: true,
			notOpen: false,
			progress: { done: 2, total: 2 },
			links: { [FICHE]: '/dashboard/student/worksheets/wa-1' }
		});
	});

	it('ligne qui ne fait que citer : la coche de l’élève ne compte pas', async () => {
		const inbox = await inboxWith({
			content: cite,
			positioned: ['ex-1'],
			checkedAt: new Date(FIXED_NOW.getTime() - DAY).toISOString()
		});
		const [item] = every(inbox);
		expect(item.status).toBe('todo');
		expect(item.citedWorksheets?.progress).toEqual({ done: 1, total: 2 });
	});

	it('ligne mixte : l’élève coche, la carte montre l’avancement (points 5, 8)', async () => {
		const inbox = await inboxWith({
			content: `Finir ${cite}`,
			positioned: ['ex-1'],
			checkedAt: new Date(FIXED_NOW.getTime() - DAY).toISOString()
		});
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0].citedWorksheets).toMatchObject({
			automatic: false,
			progress: { done: 1, total: 2 }
		});
	});

	it('fiche pas encore ouverte : sans lien, « pas encore ouverte », jamais faite (point 10)', async () => {
		const inbox = await inboxWith({ content: cite, open: false, assignmentId: null });
		const [item] = every(inbox);
		expect(item.status).toBe('todo');
		expect(item.citedWorksheets).toMatchObject({
			automatic: true,
			notOpen: true,
			links: { [FICHE]: null },
			progress: { done: 0, total: 0 }
		});
	});

	it('lecture des fiches en échec : pas de case, « à faire » malgré une ancienne coche', async () => {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);
		mock.enqueueRpc('get_my_journal_homework', [
			homeworkRow(cite, new Date(FIXED_NOW.getTime() - DAY).toISOString())
		]);
		mock.enqueueRpcError('get_my_journal_homework_worksheets', 'délai dépassé');
		const [item] = every(await getStudentWorkInbox(mock.client, STUDENT));
		expect(item).toMatchObject({ status: 'todo', homeworkAutomatic: true, doneAt: null });
	});

	it('distribution retenue qui ne lui est pas ouverte : même chose (point 12)', async () => {
		const inbox = await inboxWith({ content: cite, open: false });
		const [item] = every(inbox);
		expect(item.citedWorksheets?.notOpen).toBe(true);
		expect(item.citedWorksheets?.links[FICHE]).toBeNull();
	});
});

describe('getStudentWorkInbox — contrôle cité par un travail à faire (mon-travail PR 6)', () => {
	const DAY = 24 * 60 * 60 * 1000;
	const EVAL = '11111111-1111-4111-8111-111111111111';
	const cite = `[[assessment:${EVAL}|Contrôle de décembre]]`;
	const dateOf = (offsetDays: number) =>
		new Date(FIXED_NOW.getTime() + offsetDays * DAY).toISOString().slice(0, 10);

	function homeworkRow(content: string, doneAt: string | null = null) {
		return {
			homework_id: 'hw-1',
			entry_id: 'entry-1',
			class_id: CLASS_A,
			class_name: '3e A',
			class_grade: '3',
			entry_date: dateOf(-1),
			entry_published: true,
			content,
			due_date: dateOf(3),
			display_order: 0,
			done_at: doneAt
		};
	}

	const every = (inbox: Awaited<ReturnType<typeof getStudentWorkInbox>>) => [
		...inbox.late,
		...inbox.thisWeek,
		...inbox.later,
		...inbox.noDeadline,
		...inbox.doneRecently
	];

	/**
	 * Une ligne qui cite le contrôle. `assigned` : assignation lue sous la RLS de l'élève (la
	 * première lecture d'`evaluation_assignments`, celle de « Mon travail », reste vide : on
	 * isole la ligne du cahier).
	 */
	async function inboxWith(options: {
		content: string;
		assigned?: 'class' | 'student' | 'other-class' | null;
		status?: 'published' | 'archived';
		/** Date limite propre du contrôle ; `null` : aucune (PR 7 (b)) */
		deadline?: string | null;
		sessions?: { evaluation_id: string; completed_at: string | null }[];
		checkedAt?: string | null;
	}) {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);
		mock.enqueueRpc('get_my_journal_homework', [
			homeworkRow(options.content, options.checkedAt ?? null)
		]);
		const assigned = options.assigned === undefined ? 'class' : options.assigned;
		mock.enqueue(
			'evaluation_assignments',
			assigned === null
				? []
				: [
						{
							id: 'ea-1',
							evaluation_id: EVAL,
							class_id:
								assigned === 'class' ? CLASS_A : assigned === 'other-class' ? 'class-z' : null,
							student_id: assigned === 'student' ? STUDENT : null,
							evaluation: {
								status: options.status ?? 'published',
								deadline: options.deadline === undefined ? '2026-12-20T00:00:00Z' : options.deadline
							}
						}
					]
		);
		mock.enqueue('test_sessions', options.sessions ?? []);
		return getStudentWorkInbox(mock.client, STUDENT);
	}

	it('ligne qui ne fait que citer un contrôle donné et publié : pas de carte à part (Q29)', async () => {
		const inbox = await inboxWith({ content: cite });
		expect(every(inbox)).toEqual([]);
	});

	it('contrôle donné et publié SANS date limite : la ligne garde sa carte, avec son lien (PR 7 (b))', async () => {
		const inbox = await inboxWith({ content: cite, deadline: null });
		const cards = every(inbox);
		expect(cards).toHaveLength(1);
		expect(cards[0]).toMatchObject({
			source: 'homework',
			citedAssessments: { notGiven: false, links: { [EVAL]: '/automaths/test?assignment=ea-1' } }
		});
	});

	it('contrôle donné mais archivé : la ligne garde sa carte (le contrôle n’a plus la sienne)', async () => {
		const inbox = await inboxWith({ content: cite, status: 'archived' });
		const [item] = every(inbox);
		expect(item.citedAssessments).toMatchObject({
			automatic: true,
			notGiven: false,
			links: { [EVAL]: '/automaths/test?assignment=ea-1' }
		});
	});

	it('contrôle pas encore donné : carte sans lien, « pas encore donné », jamais faite', async () => {
		const inbox = await inboxWith({ content: cite, assigned: null });
		const [item] = every(inbox);
		expect(item.status).toBe('todo');
		expect(item.citedAssessments).toMatchObject({
			automatic: true,
			notGiven: true,
			links: { [EVAL]: null },
			done: 0,
			total: 1
		});
	});

	it('donné à une AUTRE classe : pas donné à cet élève pour cette ligne', async () => {
		const inbox = await inboxWith({ content: cite, assigned: 'other-class' });
		expect(every(inbox)[0].citedAssessments?.notGiven).toBe(true);
	});

	it('donné à l’élève lui-même : donné ; une tentative terminée : fait, lien vers les résultats', async () => {
		const completedAt = new Date(FIXED_NOW.getTime() - DAY).toISOString();
		const inbox = await inboxWith({
			content: cite,
			assigned: 'student',
			status: 'archived',
			sessions: [{ evaluation_id: EVAL, completed_at: completedAt }]
		});
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0]).toMatchObject({
			status: 'done',
			doneAt: completedAt,
			citedAssessments: {
				notGiven: false,
				done: 1,
				total: 1,
				links: { [EVAL]: '/dashboard/student/assessments/ea-1/results' }
			}
		});
	});

	it('tentative en cours (pas envoyée) : pas fait, le lien reprend la tentative', async () => {
		const inbox = await inboxWith({
			content: cite,
			status: 'archived',
			sessions: [
				{ evaluation_id: EVAL, completed_at: new Date(FIXED_NOW.getTime() - DAY).toISOString() },
				{ evaluation_id: EVAL, completed_at: null }
			]
		});
		const [item] = every(inbox);
		expect(item.citedAssessments?.links[EVAL]).toBe('/automaths/test?assignment=ea-1');
	});

	it('ligne mixte : sa carte reste, l’élève coche, l’avancement est montré', async () => {
		const inbox = await inboxWith({
			content: `Réviser avant ${cite}`,
			checkedAt: new Date(FIXED_NOW.getTime() - DAY).toISOString()
		});
		expect(inbox.doneRecently).toHaveLength(1);
		expect(inbox.doneRecently[0].citedAssessments).toMatchObject({
			automatic: false,
			done: 0,
			total: 1
		});
	});

	it('lecture des assignations en échec : la carte reste, à faire, sans case ni lien', async () => {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);
		mock.enqueueRpc('get_my_journal_homework', [
			homeworkRow(cite, new Date(FIXED_NOW.getTime() - DAY).toISOString())
		]);
		mock.enqueueError('evaluation_assignments', 'délai dépassé');
		mock.enqueue('test_sessions', []);
		const [item] = every(await getStudentWorkInbox(mock.client, STUDENT));
		expect(item).toMatchObject({ status: 'todo', homeworkAutomatic: true, doneAt: null });
	});
});

describe('getStudentWorkInbox — construction citée par un travail à faire (mon-travail PR 11)', () => {
	const DAY = 24 * 60 * 60 * 1000;
	const PUBLIEE = '22222222-2222-4222-8222-222222222222';
	const BROUILLON = '33333333-3333-4333-8333-333333333333';
	const dateOf = (offsetDays: number) =>
		new Date(FIXED_NOW.getTime() + offsetDays * DAY).toISOString().slice(0, 10);

	async function inboxWith(content: string) {
		const mock = createMockSupabase();
		queueEmptyBaseline(mock, [CLASS_A]);
		mock.enqueueRpc('get_my_journal_homework', [
			{
				homework_id: 'hw-1',
				entry_id: 'entry-1',
				class_id: CLASS_A,
				class_name: '3e A',
				class_grade: '3',
				entry_date: dateOf(-1),
				entry_published: true,
				content,
				due_date: dateOf(3),
				display_order: 0,
				done_at: null
			}
		]);
		// Seule la construction publiée est rendue par la fonction ouverte à l'élève
		mock.enqueueRpc('get_public_constructions', [{ id: PUBLIEE, title: 'Médiatrice' }]);
		const inbox = await getStudentWorkInbox(mock.client, STUDENT);
		const rpc = (mock.client as unknown as { rpc: { mock: { calls: unknown[][] } } }).rpc;
		const constructionReads = rpc.mock.calls.filter(
			([fn]) => fn === 'get_public_constructions'
		).length;
		return Object.assign(inbox, { constructionReads });
	}

	it('publiée : lien ; brouillon : titre inerte ; la ligne n’est pas automatique (la coche reste)', async () => {
		const inbox = await inboxWith(
			`[[construction:${PUBLIEE}|Médiatrice]] [[construction:${BROUILLON}|Brouillon]]`
		);
		expect(inbox.thisWeek[0]).toMatchObject({
			source: 'homework',
			homeworkAutomatic: false,
			status: 'todo',
			citedConstructions: {
				notOpen: true,
				links: { [PUBLIEE]: `/constructions/${PUBLIEE}`, [BROUILLON]: null }
			}
		});
	});

	it('une ligne sans construction ne lit pas les constructions', async () => {
		const inbox = await inboxWith('Exercices 12 à 15 page 42');
		expect(inbox.thisWeek[0].citedConstructions).toBeUndefined();
		expect(inbox.constructionReads).toBe(0);
	});
});
