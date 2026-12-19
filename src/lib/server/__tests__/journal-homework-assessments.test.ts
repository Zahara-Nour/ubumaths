/**
 * Les contrôles cités par les travaux à faire (mon-travail PR 6)
 * ==============================================================
 *
 * Ce que l'élève lit (donné, fait, lien), ce que le prof lit (état pour la classe, élèves qui
 * ont fait) et « Le donner à la classe » (refus, idempotence). Les RLS sont vérifiées en
 * intégration (`tests/integration/mon-travail-controles.test.ts`).
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createFakeSupabase, called } from './helpers/fake-supabase.ts';
import type { Call, Result } from './helpers/fake-supabase.ts';

const mocks = vi.hoisted(() => ({ assign: vi.fn() }));

vi.mock('#lib/server/evaluations.ts', async (importActual) => ({
	...(await importActual<typeof import('#lib/server/evaluations.ts')>()),
	assignEvaluation: mocks.assign
}));

import { EvaluationError } from '../evaluations.ts';
import {
	giveAssessmentToClass,
	readClassAssessmentStates,
	readCompletedAssessmentPairs,
	readStudentHomeworkAssessments
} from '../journal-homework-assessments.ts';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const E1 = '11111111-1111-4111-8111-111111111111';
const E2 = '22222222-2222-4222-8222-222222222222';
const E3 = '33333333-3333-4333-8333-333333333333';
const E4 = '44444444-4444-4444-8444-444444444444';
const PROF = 'prof-1';
/** Date limite propre du contrôle : sa carte de « Mon travail » porte une date. */
const ECHEANCE = '2026-12-20T00:00:00Z';
const ELEVE = 'eleve-1';

beforeEach(() => {
	mocks.assign.mockReset().mockResolvedValue([{ id: 'ea-new' }]);
});

describe('readStudentHomeworkAssessments', () => {
	const line = (content: string, classId = CLASSE) => ({
		homeworkId: 'hw-1',
		classId,
		content
	});
	const ref = (id: string) => `[[assessment:${id}|Contrôle]]`;

	function client(options: {
		assignments?: Record<string, unknown>[];
		sessions?: Record<string, unknown>[];
		failOn?: 'evaluation_assignments' | 'test_sessions';
	}) {
		return createFakeSupabase((table): Result => {
			if (table === options.failOn) return { error: { message: 'panne' } };
			if (table === 'evaluation_assignments') return { data: options.assignments ?? [] };
			return { data: options.sessions ?? [] };
		});
	}

	it('assignation à la classe de la ligne : donné ; lien vers la passation tant qu’il n’est pas fait', async () => {
		const db = client({
			assignments: [
				{
					id: 'ea-1',
					evaluation_id: E1,
					class_id: CLASSE,
					student_id: null,
					evaluation: { status: 'published', deadline: ECHEANCE }
				}
			]
		});
		const out = await readStudentHomeworkAssessments(db.client, ELEVE, [line(ref(E1))]);
		expect(out.get('hw-1')).toEqual({
			links: { [E1]: '/automaths/test?assignment=ea-1' },
			notGiven: false,
			done: 0,
			total: 1,
			doneAt: null,
			cardsShown: true
		});
	});

	it('contrôle donné SANS date limite : la carte de la ligne reste (sa date), lien gardé', async () => {
		const db = client({
			assignments: [
				{
					id: 'ea-1',
					evaluation_id: E1,
					class_id: CLASSE,
					student_id: null,
					evaluation: { status: 'published', deadline: null }
				}
			]
		});
		const out = await readStudentHomeworkAssessments(db.client, ELEVE, [line(ref(E1))]);
		expect(out.get('hw-1')).toMatchObject({
			links: { [E1]: '/automaths/test?assignment=ea-1' },
			notGiven: false,
			cardsShown: false
		});
	});

	it('assignation à une AUTRE classe, ou à un autre élève : pas donné', async () => {
		const db = client({
			assignments: [
				{
					id: 'ea-1',
					evaluation_id: E1,
					class_id: 'autre-classe',
					student_id: null,
					evaluation: { status: 'published', deadline: ECHEANCE }
				},
				{
					id: 'ea-2',
					evaluation_id: E1,
					class_id: null,
					student_id: 'autre-eleve',
					evaluation: { status: 'published', deadline: ECHEANCE }
				}
			]
		});
		const entry = (await readStudentHomeworkAssessments(db.client, ELEVE, [line(ref(E1))])).get(
			'hw-1'
		);
		expect(entry).toMatchObject({ links: { [E1]: null }, notGiven: true, cardsShown: false });
	});

	it('donné à l’élève lui-même, tentative terminée : fait, lien vers les résultats ; date = première fin', async () => {
		const db = client({
			assignments: [
				{
					id: 'ea-9',
					evaluation_id: E1,
					class_id: null,
					student_id: ELEVE,
					evaluation: { status: 'archived' }
				}
			],
			sessions: [
				{ evaluation_id: E1, completed_at: '2026-12-05T10:00:00Z' },
				{ evaluation_id: E1, completed_at: '2026-12-02T10:00:00Z' }
			]
		});
		const entry = (await readStudentHomeworkAssessments(db.client, ELEVE, [line(ref(E1))])).get(
			'hw-1'
		);
		expect(entry).toMatchObject({
			links: { [E1]: '/dashboard/student/assessments/ea-9/results' },
			done: 1,
			total: 1,
			doneAt: '2026-12-02T10:00:00Z',
			// archivé : sa propre carte n'est plus dans « Mon travail »
			cardsShown: false
		});
	});

	it('plusieurs contrôles : « fait » seulement quand tous le sont ; doublon compté une fois', async () => {
		const db = client({
			assignments: [E1, E2].map((id, i) => ({
				id: `ea-${i}`,
				evaluation_id: id,
				class_id: CLASSE,
				student_id: null,
				evaluation: { status: 'published', deadline: ECHEANCE }
			})),
			sessions: [{ evaluation_id: E1, completed_at: '2026-12-02T10:00:00Z' }]
		});
		const entry = (
			await readStudentHomeworkAssessments(db.client, ELEVE, [
				line(`${ref(E1)} ${ref(E2)} ${ref(E1)}`)
			])
		).get('hw-1');
		expect(entry).toMatchObject({ done: 1, total: 2, doneAt: null });
	});

	it('ligne sans contrôle cité : aucune lecture, aucune entrée', async () => {
		const db = client({});
		const out = await readStudentHomeworkAssessments(db.client, ELEVE, [line('Exercice 3 p. 12')]);
		expect(out.size).toBe(0);
		expect(db.queries).toHaveLength(0);
	});

	it('lecture en échec : rien (la ligne reste « à faire », sans lien)', async () => {
		for (const failOn of ['evaluation_assignments', 'test_sessions'] as const) {
			const db = client({ failOn });
			expect((await readStudentHomeworkAssessments(db.client, ELEVE, [line(ref(E1))])).size).toBe(
				0
			);
		}
	});
});

describe('readClassAssessmentStates', () => {
	it('donné > publié > archivé > brouillon > illisible', async () => {
		const db = createFakeSupabase((table): Result =>
			table === 'evaluations'
				? {
						data: [
							{ id: E1, status: 'published' },
							{ id: E2, status: 'published' },
							{ id: E3, status: 'archived' },
							{ id: E4, status: 'draft' }
						]
					}
				: { data: [{ evaluation_id: E1 }] }
		);
		const ghost = '55555555-5555-4555-8555-555555555555';
		expect(await readClassAssessmentStates(db.client, CLASSE, [E1, E2, E3, E4, ghost])).toEqual({
			[E1]: 'given',
			[E2]: 'not_given',
			[E3]: 'archived',
			[E4]: 'draft',
			[ghost]: 'unknown'
		});
		const assignments = db.on('evaluation_assignments')[0];
		expect(called(assignments, 'eq', 'class_id', CLASSE)).toBe(true);
	});

	it('lecture en échec : exception ; aucun id : rien lu', async () => {
		const failing = createFakeSupabase(() => ({ error: { message: 'panne' } }));
		await expect(readClassAssessmentStates(failing.client, CLASSE, [E1])).rejects.toThrow();
		expect(await readClassAssessmentStates(failing.client, CLASSE, [])).toEqual({});
	});
});

describe('readCompletedAssessmentPairs', () => {
	it('élèves × contrôles ayant une tentative terminée', async () => {
		const db = createFakeSupabase((_t, calls: Call[]): Result => {
			expect(calls.some((c) => c.method === 'not')).toBe(true);
			return { data: [{ user_id: ELEVE, evaluation_id: E1.toUpperCase() }] };
		});
		expect(await readCompletedAssessmentPairs(db.client, [ELEVE], [E1])).toEqual(
			new Set([`${ELEVE}:${E1}`])
		);
	});

	it('personne ou rien à chercher : aucune lecture', async () => {
		const db = createFakeSupabase(() => ({ data: [] }));
		expect((await readCompletedAssessmentPairs(db.client, [], [E1])).size).toBe(0);
		expect((await readCompletedAssessmentPairs(db.client, [ELEVE], [])).size).toBe(0);
		expect(db.queries).toHaveLength(0);
	});
});

describe('giveAssessmentToClass', () => {
	const actor = { id: PROF, isAdmin: false };

	function client(options: {
		status?: 'draft' | 'published' | 'archived';
		createdBy?: string;
		noClass?: boolean;
		noEvaluation?: boolean;
		existing?: boolean;
	}) {
		return createFakeSupabase((table): Result => {
			if (table === 'classes') return { data: options.noClass ? null : { id: CLASSE } };
			if (table === 'evaluations') {
				return {
					data: options.noEvaluation
						? null
						: {
								id: E1,
								created_by: options.createdBy ?? PROF,
								status: options.status ?? 'published',
								series: { title: 'Contrôle de décembre' }
							}
				};
			}
			return { data: options.existing ? [{ id: 'ea-1' }] : [] };
		});
	}

	it('contrôle publié pas encore donné : assigné à la classe, une fois', async () => {
		const result = await giveAssessmentToClass(client({}).client, actor, CLASSE, E1);
		expect(result).toEqual({ ok: true, created: true, title: 'Contrôle de décembre' });
		expect(mocks.assign).toHaveBeenCalledWith(
			expect.anything(),
			E1,
			{ class_ids: [CLASSE] },
			actor
		);
	});

	it('déjà donné à la classe : rien n’est ajouté (idempotent), même archivé depuis', async () => {
		const result = await giveAssessmentToClass(
			client({ existing: true, status: 'archived' }).client,
			actor,
			CLASSE,
			E1
		);
		expect(result).toMatchObject({ ok: true, created: false });
		expect(mocks.assign).not.toHaveBeenCalled();
	});

	it('brouillon : 400 « Publie le contrôle d’abord », rien n’est assigné', async () => {
		const result = await giveAssessmentToClass(
			client({ status: 'draft' }).client,
			actor,
			CLASSE,
			E1
		);
		expect(result).toEqual({ ok: false, status: 400, error: 'Publie le contrôle d’abord' });
		expect(mocks.assign).not.toHaveBeenCalled();
	});

	it('archivé et pas donné : 409', async () => {
		const result = await giveAssessmentToClass(
			client({ status: 'archived' }).client,
			actor,
			CLASSE,
			E1
		);
		expect(result).toMatchObject({ ok: false, status: 409 });
		expect(mocks.assign).not.toHaveBeenCalled();
	});

	it('contrôle d’un autre professeur : 403 ; un admin peut', async () => {
		const other = client({ createdBy: 'prof-2' });
		expect(await giveAssessmentToClass(other.client, actor, CLASSE, E1)).toMatchObject({
			ok: false,
			status: 403
		});
		expect(mocks.assign).not.toHaveBeenCalled();
		const admin = await giveAssessmentToClass(
			client({ createdBy: 'prof-2' }).client,
			{ id: 'admin-1', isAdmin: true },
			CLASSE,
			E1
		);
		expect(admin).toMatchObject({ ok: true, created: true });
	});

	it('classe ou contrôle introuvable : 404', async () => {
		expect(
			await giveAssessmentToClass(client({ noClass: true }).client, actor, CLASSE, E1)
		).toMatchObject({ ok: false, status: 404, error: 'Classe introuvable' });
		expect(
			await giveAssessmentToClass(client({ noEvaluation: true }).client, actor, CLASSE, E1)
		).toMatchObject({ ok: false, status: 404, error: 'Contrôle introuvable' });
	});

	it('assignation refusée par la base : l’erreur est rendue, sans détail technique en 500', async () => {
		mocks.assign.mockRejectedValue(new EvaluationError(403, 'L’assignation a été refusée'));
		expect(await giveAssessmentToClass(client({}).client, actor, CLASSE, E1)).toEqual({
			ok: false,
			status: 403,
			error: 'L’assignation a été refusée'
		});
		mocks.assign.mockRejectedValue(new EvaluationError(500, 'détail SQL'));
		expect(await giveAssessmentToClass(client({}).client, actor, CLASSE, E1)).toEqual({
			ok: false,
			status: 500,
			error: 'Le contrôle n’a pas pu être donné à la classe'
		});
	});

	it('donné entre-temps par un autre onglet (doublon refusé, 409) : déjà donné, pas une erreur', async () => {
		mocks.assign.mockRejectedValue(
			new EvaluationError(409, 'Ce contrôle est déjà donné à cette classe ou à cet élève')
		);
		expect(await giveAssessmentToClass(client({}).client, actor, CLASSE, E1)).toEqual({
			ok: true,
			created: false,
			title: 'Contrôle de décembre'
		});
	});

	it('lecture en échec : 500, rien n’est assigné', async () => {
		const failing = createFakeSupabase(() => ({ error: { message: 'panne' } }));
		expect(await giveAssessmentToClass(failing.client, actor, CLASSE, E1)).toMatchObject({
			ok: false,
			status: 500
		});
		expect(mocks.assign).not.toHaveBeenCalled();
	});
});
