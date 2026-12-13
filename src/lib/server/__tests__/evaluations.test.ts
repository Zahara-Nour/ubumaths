/**
 * Évaluations : tentatives (B14), séances d'un élève et résultats du professeur
 * lus par `test_sessions.evaluation_id`, jamais par l'assignation.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	computeEvaluationStatistics,
	countAttempts,
	createEvaluation,
	assignEvaluation,
	getEvaluation,
	getEvaluationResults,
	getStudentAssignments,
	planStudentAssignments
} from '../evaluations';
import { called, createFakeSupabase, type Result } from './helpers/fake-supabase';
import type { DbSeries } from '#lib/types/evaluation.ts';

const TEACHER = '1a2b3c4d-1111-4111-8111-111111111111';
const STUDENT = '7a8b9c0d-7777-4777-8777-777777777777';
const EVALUATION = '8b9c0d1e-8888-4888-8888-888888888888';
const ASSIGNMENT = '9c0d1e2f-9999-4999-8999-999999999999';
const CLASS_ID = 'a0b1c2d3-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
const SERIES_ID = '2b3c4d5e-2222-4222-8222-222222222222';

const TEMPLATE_ID = '4d5e6f70-4444-4444-8444-444444444444';
const ITEM = { templateId: TEMPLATE_ID, quantity: 4, delay: 20 };

const SERIES: DbSeries = {
	id: SERIES_ID,
	title: 'Tables de 7',
	description: null,
	grade: '6',
	items: [ITEM],
	notion_node_id: null,
	series_type: null,
	group_name: null,
	part_name: null,
	created_by: TEACHER,
	created_at: '2026-09-30T10:00:00Z',
	updated_at: '2026-09-30T10:00:00Z'
};

const { items: _items, ...SERIES_WITHOUT_ITEMS } = SERIES;
const SERIES_ROW = { ...SERIES_WITHOUT_ITEMS, items: SERIES.items };

function evaluationRow(overrides: Record<string, unknown> = {}) {
	return {
		id: EVALUATION,
		series_id: SERIES_ID,
		form: 'course',
		time_limit: 420,
		max_attempts: 2,
		deadline: null,
		shuffle_questions: true,
		academic_period_id: null,
		status: 'published',
		created_by: TEACHER,
		created_at: '2026-09-30T10:00:00Z',
		updated_at: '2026-09-30T10:00:00Z',
		legacy_assessment_id: null,
		// Ligne `series` telle que la base la rend : la composition est la colonne `items`
		series: { ...SERIES_ROW },
		...overrides
	};
}

beforeEach(() => {
	vi.spyOn(console, 'error').mockImplementation(() => {});
});

describe('countAttempts (B14)', () => {
	it('compte les séances par evaluation_id ET élève', async () => {
		const fake = createFakeSupabase(() => ({ count: 1 }));
		expect(await countAttempts(fake.client, EVALUATION, STUDENT)).toBe(1);

		const [query] = fake.on('test_sessions');
		expect(called(query, 'eq', 'evaluation_id', EVALUATION)).toBe(true);
		expect(called(query, 'eq', 'user_id', STUDENT)).toBe(true);
		expect(query.calls.some((c) => JSON.stringify(c.args).includes('assignment_id'))).toBe(false);
	});
});

describe('createEvaluation (B13)', () => {
	it('écrit forme et temps limite (secondes) de la Course aux nombres', async () => {
		const fake = createFakeSupabase((table) =>
			table === 'series'
				? { data: { items: SERIES.items } }
				: { data: evaluationRow({ series: undefined }) }
		);
		await createEvaluation(
			fake.client,
			{
				series_id: SERIES_ID,
				settings: {
					form: 'course',
					time_limit: 420,
					max_attempts: 2,
					deadline: null,
					shuffle_questions: true
				},
				status: 'published'
			},
			TEACHER
		);
		const insert = fake.on('evaluations')[0].calls.find((c) => c.method === 'insert')!;
		expect(insert.args[0]).toMatchObject({
			series_id: SERIES_ID,
			form: 'course',
			time_limit: 420,
			status: 'published',
			created_by: TEACHER
		});
	});

	it('série de plus de 500 questions : 400 avec message clair, rien d’inséré', async () => {
		const big = Array.from({ length: 6 }, () => ({
			templateId: TEMPLATE_ID,
			quantity: 99,
			delay: 20
		}));
		const fake = createFakeSupabase((table) =>
			table === 'series' ? { data: { items: big } } : { data: evaluationRow() }
		);
		await expect(
			createEvaluation(
				fake.client,
				{
					series_id: SERIES_ID,
					settings: {
						form: 'interactive',
						time_limit: null,
						max_attempts: null,
						deadline: null,
						shuffle_questions: true
					},
					status: 'draft'
				},
				TEACHER
			)
		).rejects.toMatchObject({ status: 400, message: expect.stringMatching(/500 au plus/) });
		expect(fake.on('evaluations')).toHaveLength(0);
	});

	it('contrainte forme/temps violée (23514) : 400', async () => {
		const fake = createFakeSupabase((table) =>
			table === 'series'
				? { data: { items: SERIES.items } }
				: { error: { code: '23514', message: 'check' } }
		);
		await expect(
			createEvaluation(
				fake.client,
				{
					series_id: SERIES_ID,
					settings: {
						form: 'interactive',
						time_limit: 60,
						max_attempts: null,
						deadline: null,
						shuffle_questions: true
					},
					status: 'draft'
				},
				TEACHER
			)
		).rejects.toMatchObject({ status: 400 });
	});
});

describe('getStudentAssignments', () => {
	it('tentatives de l’élève lues par evaluation_id', async () => {
		const responses: Record<string, Result> = {
			class_members: { data: [{ class_id: CLASS_ID }] },
			evaluation_assignments: {
				data: [
					{
						id: ASSIGNMENT,
						evaluation_id: EVALUATION,
						class_id: CLASS_ID,
						student_id: null,
						assigned_by: TEACHER,
						assigned_at: '2026-09-30T10:00:00Z',
						evaluation: evaluationRow()
					}
				]
			},
			test_sessions: {
				data: [
					{ evaluation_id: EVALUATION, grade: 16, completed_at: '2026-09-30T11:00:00Z' },
					{ evaluation_id: EVALUATION, grade: 12.5, completed_at: '2026-09-30T12:00:00Z' },
					// Tentative en cours : pas de note
					{ evaluation_id: EVALUATION, grade: null, completed_at: null }
				]
			}
		};
		const fake = createFakeSupabase((table) => responses[table]);

		const [assignment] = await getStudentAssignments(fake.client, STUDENT);

		expect(assignment).toMatchObject({
			id: ASSIGNMENT,
			attempts_count: 3,
			// C13 : la MEILLEURE note, pas la dernière
			best_grade: 16,
			// Une tentative terminée suffit : la 3ᵉ, ouverte puis abandonnée, n'en fait
			// pas un « en cours » perpétuel
			status: 'completed',
			last_attempt_at: '2026-09-30T12:00:00Z',
			// … mais la tentative ouverte reste joignable (« Reprendre »)
			has_open_attempt: true
		});
		expect(assignment.evaluation).toMatchObject({ form: 'course', time_limit: 420 });
		expect(assignment.evaluation.series.title).toBe('Tables de 7');
		expect(assignment.evaluation.series.items).toEqual([ITEM]);
		expect(called(fake.on('test_sessions')[0], 'in', 'evaluation_id', [EVALUATION])).toBe(true);
	});

	it('une évaluation non publiée est écartée', async () => {
		const responses: Record<string, Result> = {
			class_members: { data: [] },
			evaluation_assignments: {
				data: [
					{
						id: ASSIGNMENT,
						evaluation_id: EVALUATION,
						class_id: null,
						student_id: STUDENT,
						assigned_by: TEACHER,
						assigned_at: '2026-09-30T10:00:00Z',
						evaluation: evaluationRow({ status: 'draft' })
					}
				]
			}
		};
		const fake = createFakeSupabase((table) => responses[table]);
		expect(await getStudentAssignments(fake.client, STUDENT)).toEqual([]);
	});

	describe('contrôle archivé (D22) : l’élève le garde, ne compose plus', () => {
		function archivedWith(sessions: Result) {
			const responses: Record<string, Result> = {
				class_members: { data: [] },
				evaluation_assignments: {
					data: [
						{
							id: ASSIGNMENT,
							evaluation_id: EVALUATION,
							class_id: null,
							student_id: STUDENT,
							assigned_by: TEACHER,
							assigned_at: '2026-09-30T10:00:00Z',
							evaluation: evaluationRow({ status: 'archived' })
						}
					]
				},
				test_sessions: sessions
			};
			return createFakeSupabase((table) => responses[table]);
		}

		it('composé : terminé, avec sa meilleure note, sans « Reprendre »', async () => {
			const fake = archivedWith({
				data: [
					{ evaluation_id: EVALUATION, grade: 14, completed_at: '2026-09-30T11:00:00Z' },
					{ evaluation_id: EVALUATION, grade: null, completed_at: null }
				]
			});
			const [assignment] = await getStudentAssignments(fake.client, STUDENT);
			expect(assignment).toMatchObject({
				status: 'completed',
				best_grade: 14,
				has_open_attempt: false
			});
			expect(assignment.evaluation.status).toBe('archived');
		});

		it('jamais composé : clos (expired), plus rien à commencer', async () => {
			const fake = archivedWith({ data: [] });
			const [assignment] = await getStudentAssignments(fake.client, STUDENT);
			expect(assignment).toMatchObject({ status: 'expired', has_open_attempt: false });
		});

		it('seulement une tentative ouverte : clos, pas « en cours »', async () => {
			const fake = archivedWith({
				data: [{ evaluation_id: EVALUATION, grade: null, completed_at: null }]
			});
			const [assignment] = await getStudentAssignments(fake.client, STUDENT);
			expect(assignment).toMatchObject({ status: 'expired', has_open_attempt: false });
		});
	});
});

describe('planStudentAssignments (D23)', () => {
	const LEA = '11111111-aaaa-4aaa-8aaa-111111111111';
	const TOM = '22222222-aaaa-4aaa-8aaa-222222222222';
	const ZOE = '33333333-aaaa-4aaa-8aaa-333333333333';
	const K4B = 'b4b4b4b4-bbbb-4bbb-8bbb-b4b4b4b4b4b4';
	const K3A = 'a3a3a3a3-aaaa-4aaa-8aaa-a3a3a3a3a3a3';
	const classes = [
		{ id: K4B, students: [{ id: LEA, firstname: 'Léa', lastname: null }] },
		{
			id: K3A,
			students: [
				{ id: TOM, firstname: 'Tom', lastname: null },
				{ id: ZOE, firstname: 'Zoé', lastname: null }
			]
		}
	];

	it('nominal : les élèves cochés sont nommés', () => {
		expect(
			planStudentAssignments({
				studentIds: [LEA, TOM],
				selectedClassIds: [],
				existing: [],
				classes
			})
		).toEqual({ toAssign: [LEA, TOM], alreadyCovered: [] });
	});

	it('sa classe a déjà le contrôle : pas ajouté, signalé', () => {
		expect(
			planStudentAssignments({
				studentIds: [LEA, TOM],
				selectedClassIds: [],
				existing: [{ class_id: K3A, student_id: null }],
				classes
			})
		).toEqual({ toAssign: [LEA], alreadyCovered: [TOM] });
	});

	it('sa classe est cochée en même temps : pas ajouté, signalé', () => {
		expect(
			planStudentAssignments({
				studentIds: [LEA, ZOE],
				selectedClassIds: [K4B],
				existing: [],
				classes
			})
		).toEqual({ toAssign: [ZOE], alreadyCovered: [LEA] });
	});

	it('déjà nommé : pas une seconde fois ; un doublon dans la liste compte une fois', () => {
		expect(
			planStudentAssignments({
				studentIds: [TOM, TOM, ZOE],
				selectedClassIds: [],
				existing: [{ class_id: null, student_id: ZOE }],
				classes
			})
		).toEqual({ toAssign: [TOM], alreadyCovered: [ZOE] });
	});
});

describe('getEvaluationResults', () => {
	it('séances lues par evaluation_id ; un élève compté une fois (classe + nominatif)', async () => {
		const responses: Record<string, Result> = {
			evaluation_assignments: {
				data: [
					{ id: ASSIGNMENT, class_id: CLASS_ID, student_id: null },
					{ id: 'b1c2d3e4-bbbb-4bbb-8bbb-bbbbbbbbbbbb', class_id: null, student_id: STUDENT }
				]
			},
			class_members: { data: [{ student_id: STUDENT, class_id: CLASS_ID }] },
			profiles: { data: [{ id: STUDENT, firstname: 'Ada', lastname: 'L', is_test: false }] },
			classes: { data: [{ id: CLASS_ID, name: '6e A' }] },
			test_sessions: {
				data: [
					// Tri completed_at DESC : Postgres met les NULL EN PREMIER
					{
						user_id: STUDENT,
						grade: null,
						points_earned: null,
						created_at: '2026-10-01T09:00:00Z',
						completed_at: null,
						total_questions: 4
					},
					{
						user_id: STUDENT,
						grade: 9.5,
						points_earned: 2,
						created_at: '2026-09-30T11:50:00Z',
						completed_at: '2026-09-30T12:00:00Z',
						total_questions: 4
					},
					{
						user_id: STUDENT,
						grade: 15,
						points_earned: 3,
						created_at: '2026-09-30T10:50:00Z',
						completed_at: '2026-09-30T11:00:00Z',
						total_questions: 4
					}
				]
			}
		};
		const fake = createFakeSupabase((table) => responses[table]);

		const results = await getEvaluationResults(
			fake.client,
			{ id: EVALUATION, series: SERIES, deadline: null },
			false
		);

		expect(results).toHaveLength(1);
		expect(results[0]).toMatchObject({
			student_id: STUDENT,
			class_name: '6e A',
			// C13 : la MEILLEURE note (15), pas la dernière (9,5)
			best_grade: 15,
			attempts_count: 3,
			status: 'completed',
			last_attempt_at: '2026-09-30T12:00:00Z',
			title: 'Tables de 7'
		});
		// E21 : détail des tentatives
		expect(results[0].attempts).toEqual([
			{
				grade: null,
				points_earned: null,
				total_questions: 4,
				created_at: '2026-10-01T09:00:00Z',
				completed_at: null
			},
			{
				grade: 9.5,
				points_earned: 2,
				total_questions: 4,
				created_at: '2026-09-30T11:50:00Z',
				completed_at: '2026-09-30T12:00:00Z'
			},
			{
				grade: 15,
				points_earned: 3,
				total_questions: 4,
				created_at: '2026-09-30T10:50:00Z',
				completed_at: '2026-09-30T11:00:00Z'
			}
		]);
		expect(called(fake.on('test_sessions')[0], 'eq', 'evaluation_id', EVALUATION)).toBe(true);

		const stats = computeEvaluationStatistics(EVALUATION, results);
		expect(stats).toMatchObject({ total_assigned: 1, completed: 1, average_grade: 15 });
	});
});

describe('getEvaluation — anciens liens (legacy_assessment_id)', () => {
	const LEGACY = 'c1d2e3f4-cccc-4ccc-8ccc-cccccccccccc';

	it('id d’évaluation : trouvé directement, une seule requête', async () => {
		const fake = createFakeSupabase(() => ({ data: evaluationRow() }));
		expect((await getEvaluation(fake.client, EVALUATION))?.id).toBe(EVALUATION);
		expect(fake.on('evaluations')).toHaveLength(1);
	});

	it('ancien id d’assessment : retombe sur legacy_assessment_id', async () => {
		const fake = createFakeSupabase((_table, calls) =>
			called({ table: 'evaluations', calls }, 'eq', 'legacy_assessment_id', LEGACY)
				? { data: evaluationRow({ legacy_assessment_id: LEGACY }) }
				: { data: null }
		);
		const evaluation = await getEvaluation(fake.client, LEGACY);
		expect(evaluation?.id).toBe(EVALUATION);
	});

	it('introuvable des deux façons : null', async () => {
		const fake = createFakeSupabase(() => ({ data: null }));
		expect(await getEvaluation(fake.client, LEGACY)).toBeNull();
		expect(fake.on('evaluations')).toHaveLength(2);
	});
});

describe('assignEvaluation — propriétaire ou admin (comme la RLS)', () => {
	const ADMIN = 'd1e2f3a4-dddd-4ddd-8ddd-dddddddddddd';
	const OTHER = 'e1f2a3b4-eeee-4eee-8eee-eeeeeeeeeeee';
	const LEGACY = 'c1d2e3f4-cccc-4ccc-8ccc-cccccccccccc';

	function fake() {
		return createFakeSupabase((table, calls) => {
			if (table === 'evaluations') {
				const byLegacy = called({ table, calls }, 'eq', 'legacy_assessment_id', LEGACY);
				const byId = called({ table, calls }, 'eq', 'id', EVALUATION);
				return { data: byLegacy || byId ? evaluationRow() : null };
			}
			const insert = calls.find((c) => c.method === 'insert');
			return { data: insert ? (insert.args[0] as unknown[]) : [] };
		});
	}

	it('admin non propriétaire : assigne, assigned_by = l’admin', async () => {
		const f = fake();
		const rows = await assignEvaluation(
			f.client,
			EVALUATION,
			{ class_ids: [CLASS_ID] },
			{ id: ADMIN, isAdmin: true }
		);
		expect(rows).toHaveLength(1);
		const insert = f.on('evaluation_assignments')[0].calls.find((c) => c.method === 'insert')!;
		expect((insert.args[0] as Record<string, unknown>[])[0]).toMatchObject({
			evaluation_id: EVALUATION,
			assigned_by: ADMIN
		});
	});

	it('déjà donné (doublon refusé par l’index unique, 23505) : 409 « déjà donné »', async () => {
		const f = createFakeSupabase((table, calls) => {
			if (table === 'evaluations') {
				return { data: called({ table, calls }, 'eq', 'id', EVALUATION) ? evaluationRow() : null };
			}
			return { error: { code: '23505', message: 'duplicate key value' } };
		});
		await expect(
			assignEvaluation(
				f.client,
				EVALUATION,
				{ class_ids: [CLASS_ID] },
				{ id: TEACHER, isAdmin: false }
			)
		).rejects.toMatchObject({
			status: 409,
			message:
				'Ce contrôle est déjà donné à une de ces classes ou à un de ces élèves : rien n’a été enregistré. Recharge la page.'
		});
	});

	it('prof non propriétaire : 403', async () => {
		await expect(
			assignEvaluation(
				fake().client,
				EVALUATION,
				{ class_ids: [CLASS_ID] },
				{
					id: OTHER,
					isAdmin: false
				}
			)
		).rejects.toMatchObject({ status: 403 });
	});

	it('ancien id dans l’URL : l’assignation porte l’id de l’ÉVALUATION', async () => {
		const f = fake();
		await assignEvaluation(
			f.client,
			LEGACY,
			{ class_ids: [CLASS_ID] },
			{
				id: TEACHER,
				isAdmin: false
			}
		);
		const insert = f.on('evaluation_assignments')[0].calls.find((c) => c.method === 'insert')!;
		expect((insert.args[0] as Record<string, unknown>[])[0].evaluation_id).toBe(EVALUATION);
	});
});
