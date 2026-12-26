/**
 * Assigner un contrôle à des élèves précis (écart D23). L'action relit les
 * élèves des classes du prof : un élève hors de ses classes est refusé (la page
 * n'est pas une garde, un POST direct la contourne) ; un élève qui a déjà le
 * contrôle par sa classe n'est pas nommé une seconde fois.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const { notifyNewAssessment } = vi.hoisted(() => ({ notifyNewAssessment: vi.fn() }));
vi.mock('#lib/server/auto-notifications.ts', () => ({ notifyNewAssessment }));
vi.mock('#lib/server/students.ts', () => ({
	getTeacherClassesWithCounts: async () => [
		{ id: K4B, name: '4e B', description: null, student_count: 2 },
		{ id: K3A, name: '3e A', description: null, student_count: 1 }
	]
}));
// Le prof est en vrais élèves ; l'admin, lui, en mode test (ses propres élèves de test)
vi.mock('#lib/server/test-mode.ts', () => ({
	getTeacherTestMode: async (userId: string) => userId !== TEACHER
}));

import { actions } from '../+page.server';

const TEACHER = '22222222-2222-4222-8222-222222222222';
const ADMIN = '66666666-6666-4666-8666-666666666666';
const EVALUATION = '55555555-5555-4555-8555-555555555555';
const K4B = 'b4b4b4b4-bbbb-4bbb-8bbb-b4b4b4b4b4b4';
const K3A = 'a3a3a3a3-aaaa-4aaa-8aaa-a3a3a3a3a3a3';
const LEA = '11111111-aaaa-4aaa-8aaa-111111111111';
const TOM = '33333333-aaaa-4aaa-8aaa-333333333333';
const ZOE = '44444444-aaaa-4aaa-8aaa-444444444444';
const STRANGER = '99999999-aaaa-4aaa-8aaa-999999999999';

const EVALUATION_ROW = {
	id: EVALUATION,
	series_id: 'serie',
	form: 'interactive',
	time_limit: null,
	max_attempts: null,
	deadline: null,
	shuffle_questions: true,
	academic_period_id: null,
	status: 'published',
	created_by: TEACHER,
	created_at: '2026-09-30T10:00:00Z',
	updated_at: '2026-09-30T10:00:00Z',
	series: {
		id: 'serie',
		title: 'Fractions',
		description: null,
		grade: '4',
		items: [],
		created_by: TEACHER,
		created_at: '2026-09-30T10:00:00Z',
		updated_at: '2026-09-30T10:00:00Z'
	}
};

const member = (classId: string, id: string, firstname: string) => ({
	class_id: classId,
	profiles: { id, firstname, lastname: null, is_test: false }
});

/** `existing` : assignations déjà en base */
function post(
	targets: { class_ids?: string[]; student_ids?: string[] },
	existing: { class_id: string | null; student_id: string | null }[] = [],
	actor: { id: string; role: 'teacher' | 'admin' } = { id: TEACHER, role: 'teacher' }
) {
	const fake = createFakeSupabase((table, calls) => {
		if (table === 'profiles') {
			return { data: { id: actor.id, role: actor.role, firstname: 'Ada', lastname: 'Prof' } };
		}
		if (table === 'evaluations') return { data: EVALUATION_ROW };
		if (table === 'class_members') {
			return {
				data: [member(K4B, LEA, 'Léa'), member(K4B, TOM, 'Tom'), member(K3A, ZOE, 'Zoé')]
			};
		}
		if (table === 'evaluation_assignments') {
			const insert = calls.find((c) => c.method === 'insert');
			return { data: insert ? (insert.args[0] as unknown[]) : existing };
		}
		return { data: [] };
	});
	const form = new FormData();
	if (targets.class_ids) form.set('class_ids', JSON.stringify(targets.class_ids));
	if (targets.student_ids) form.set('student_ids', JSON.stringify(targets.student_ids));
	const promise = actions.assign({
		request: new Request('http://localhost', { method: 'POST', body: form }),
		params: { id: EVALUATION },
		locals: {
			supabase: fake.client,
			safeGetSession: async () => ({ user: { id: actor.id }, session: {} })
		}
	} as never);
	return { promise, fake };
}

function insertedRows(fake: ReturnType<typeof createFakeSupabase>) {
	const insert = fake
		.on('evaluation_assignments')
		.flatMap((q) => q.calls)
		.find((c) => c.method === 'insert');
	return (insert?.args[0] ?? []) as { class_id: string | null; student_id: string | null }[];
}

beforeEach(() => {
	notifyNewAssessment.mockReset();
	vi.spyOn(console, 'error').mockImplementation(() => {});
});

describe('action « Assigner » : élèves précis (D23)', () => {
	it('admin sur le contrôle du prof : les élèves du PROF (son mode), pas ceux de l’admin', async () => {
		const { promise, fake } = post({ student_ids: [LEA] }, [], { id: ADMIN, role: 'admin' });
		expect(await promise).toMatchObject({ success: true, studentCount: 1 });
		expect(insertedRows(fake)).toEqual([
			expect.objectContaining({ class_id: null, student_id: LEA })
		]);
	});

	it('nominal : Léa et Zoé sont nommées et prévenues, elles seules', async () => {
		const { promise, fake } = post({ student_ids: [LEA, ZOE] });
		expect(await promise).toMatchObject({ success: true, studentCount: 2, classCount: 0 });
		expect(insertedRows(fake)).toEqual([
			expect.objectContaining({ class_id: null, student_id: LEA }),
			expect.objectContaining({ class_id: null, student_id: ZOE })
		]);
		expect(notifyNewAssessment).toHaveBeenCalledTimes(1);
		expect(notifyNewAssessment).toHaveBeenCalledWith(
			expect.objectContaining({ studentIds: [LEA, ZOE] })
		);
	});

	it('un élève hors des classes du prof : refusé (400), rien d’écrit', async () => {
		const { promise, fake } = post({ student_ids: [LEA, STRANGER] });
		expect(await promise).toMatchObject({ status: 400 });
		expect(insertedRows(fake)).toEqual([]);
		expect(notifyNewAssessment).not.toHaveBeenCalled();
	});

	it('classe et élève d’une autre classe : la classe et l’élève nommé prévenus séparément', async () => {
		const { promise, fake } = post({ class_ids: [K4B], student_ids: [ZOE] });
		expect(await promise).toMatchObject({ success: true, classCount: 1, studentCount: 1 });
		expect(insertedRows(fake)).toHaveLength(2);
		expect(notifyNewAssessment).toHaveBeenCalledWith(expect.objectContaining({ classIds: [K4B] }));
		expect(notifyNewAssessment).toHaveBeenCalledWith(
			expect.objectContaining({ studentIds: [ZOE] })
		);
	});

	it('élève dont la classe est cochée en même temps : pas nommé, compté « déjà »', async () => {
		const { promise, fake } = post({ class_ids: [K4B], student_ids: [LEA] });
		expect(await promise).toMatchObject({
			success: true,
			classCount: 1,
			studentCount: 0,
			alreadyCoveredCount: 1
		});
		expect(insertedRows(fake)).toEqual([expect.objectContaining({ class_id: K4B })]);
	});

	it('seulement des élèves qui l’ont déjà par leur classe : 400, rien d’écrit', async () => {
		const { promise, fake } = post({ student_ids: [LEA, TOM] }, [
			{ class_id: K4B, student_id: null }
		]);
		expect(await promise).toMatchObject({
			status: 400,
			data: { message: 'Ces élèves ont déjà ce contrôle' }
		});
		expect(insertedRows(fake)).toEqual([]);
	});

	it('ni classe ni élève : 400', async () => {
		const { promise } = post({});
		expect(await promise).toMatchObject({ status: 400 });
	});
});
