/**
 * GET /api/worksheets/assignments/[assignmentId]/students — membres d'une classe illisibles (L158)
 * ==============================================================================================
 *
 * La liste sert au lot de PDF par élève. Quand la lecture des membres d'une
 * classe échouait, la classe était sautée sans rien dire : le lot sortait
 * incomplet. La route répond désormais 500, comme pour les classes elles-mêmes.
 */

import { describe, it, expect } from 'vitest';
import { tableMock, type TableResponse } from '#lib/server/worksheets/__tests__/table-mock.ts';

const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';
const CLASS_ID = '550e8400-e29b-41d4-a716-446655440020';
const TEACHER = '550e8400-e29b-41d4-a716-446655440001';
const STUDENT = '550e8400-e29b-41d4-a716-446655440501';

function decor(classMembers: TableResponse) {
	return tableMock({
		worksheet_assignments: { data: { id: ASSIGNMENT_ID, created_by: TEACHER }, error: null },
		profiles: { data: { id: TEACHER, role: 'teacher' }, error: null },
		worksheet_assignment_classes: {
			data: [{ class_id: CLASS_ID, classes: { id: CLASS_ID, name: '4e B' } }],
			error: null
		},
		class_members: classMembers,
		worksheet_assignment_students: { data: [], error: null }
	});
}

async function students(mock: ReturnType<typeof decor>) {
	const { GET } = await import('../+server');
	return GET({
		params: { assignmentId: ASSIGNMENT_ID },
		url: new URL('http://localhost/x'),
		locals: {
			supabase: mock.client,
			safeGetSession: async () => ({ user: { id: TEACHER }, session: {} })
		} as unknown as App.Locals
	} as never);
}

describe('Élèves d’une affectation : membres d’une classe illisibles (L158)', () => {
	it('lecture des membres en échec : 500, pas une liste amputée', async () => {
		const mock = decor({ data: null, error: { message: 'panne' } });
		await expect(students(mock)).rejects.toMatchObject({ status: 500 });
	});

	it('témoin : membres lus, l’élève de la classe est listé', async () => {
		const mock = decor({
			data: [
				{ student_id: STUDENT, profiles: { id: STUDENT, firstname: 'Ana', lastname: 'Test' } }
			],
			error: null
		});
		const response = await students(mock);
		const body = (await response.json()) as { students: Array<{ id: string }> };
		expect(body.students.map((s) => s.id)).toEqual([STUDENT]);
	});
});
