/**
 * Avancement d'une distribution différenciée par groupes (ADR 0054, Q5)
 * =====================================================================
 *
 * Chaque élève est compté sur les exercices de SA fiche (déclinaison de son groupe, sinon celle du
 * reste de la classe) ; son groupe est rendu au prof (filtre par groupe).
 */

import { describe, it, expect, vi } from 'vitest';
import { tableMock } from '#lib/server/worksheets/__tests__/table-mock.ts';
import type { WorksheetProgressData } from '../+page.server';

const LEA = '550e8400-e29b-41d4-a716-446655440021';
const ZOE = '550e8400-e29b-41d4-a716-446655440022';
const WORKSHEET_ID = '550e8400-e29b-41d4-a716-446655440011';
const ASSIGNMENT_ID = '550e8400-e29b-41d4-a716-446655440010';

/** Numéros de chaque déclinaison (un test vide celle du soutien) */
const labels = vi.hoisted(() => ({
	principale: new Map([
		['l1', '1'],
		['l2', '2']
	]),
	soutien: new Map([
		['l1', '1'],
		['l3', '1+'],
		['l4', '1++']
	])
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles: async () => ({}) }));
vi.mock('#lib/server/worksheets/assignment-classes.ts', () => ({
	fetchAssignmentClasses: async () => [{ id: 'classe', name: '4eA' }],
	formatClassNames: () => '4eA'
}));
// Ligne l1 → exercice e1, etc. Principale : l1, l2 ; soutien : l1, l3, l4
vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/track-labels.ts')>()),
	fetchDistributionTrackLabels: async () =>
		new Map([
			['principale', labels.principale],
			['soutien', labels.soutien]
		])
}));
vi.mock('#lib/server/worksheets/assignment-groups.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/worksheets/assignment-groups.ts')>()),
	readAssignmentGroups: async () => [
		{
			id: 'g1',
			name: 'Soutien',
			worksheet_track_id: 'soutien',
			guidance_level: 'guided',
			student_ids: [LEA]
		}
	]
}));

function supabase() {
	return tableMock({
		worksheets: { data: { id: WORKSHEET_ID, title: 'Fiche' }, error: null },
		worksheet_assignments: {
			data: {
				id: ASSIGNMENT_ID,
				title: null,
				worksheet_id: WORKSHEET_ID,
				worksheet_version_id: 'v1',
				worksheet_track_id: 'principale'
			},
			error: null
		},
		class_members: { data: [{ student_id: LEA }, { student_id: ZOE }], error: null },
		worksheet_assignment_students: { data: [], error: null },
		worksheet_exercises: {
			data: ['1', '2', '3', '4'].map((n) => ({ id: `l${n}`, exercise_id: `e${n}` })),
			error: null
		},
		profiles: {
			data: [
				{ id: LEA, firstname: 'Léa', lastname: 'M.', full_name: null },
				{ id: ZOE, firstname: 'Zoé', lastname: 'R.', full_name: null }
			],
			error: null
		},
		// Léa : e1 et e3 (sa fiche) ; Zoé : e1, e2 (sa fiche complète) et e3 (hors de sa fiche)
		student_exercise_mastery: {
			data: [
				{ student_id: LEA, exercise_id: 'e1', status: 'mastered', updated_at: '2026-12-10' },
				{ student_id: LEA, exercise_id: 'e3', status: 'needs_review', updated_at: '2026-12-10' },
				{ student_id: ZOE, exercise_id: 'e1', status: 'mastered', updated_at: '2026-12-10' },
				{ student_id: ZOE, exercise_id: 'e2', status: 'mastered', updated_at: '2026-12-10' },
				{ student_id: ZOE, exercise_id: 'e3', status: 'mastered', updated_at: '2026-12-10' }
			],
			error: null
		}
	});
}

describe('avancement d’une distribution par groupes', () => {
	it('chaque élève compté sur sa fiche, son groupe rendu', async () => {
		const { load } = await import('../+page.server');
		const data = (await load({
			params: { id: WORKSHEET_ID, assignmentId: ASSIGNMENT_ID },
			locals: { supabase: supabase().client }
		} as never)) as WorksheetProgressData;

		const lea = data.students.find((s) => s.studentId === LEA)!;
		const zoe = data.students.find((s) => s.studentId === ZOE)!;
		expect(lea).toMatchObject({
			exerciseCount: 3,
			mastered: 1,
			needsReview: 1,
			untouched: 1,
			groupId: 'g1'
		});
		// e3 n'est pas dans la fiche de Zoé : il ne compte pas
		expect(zoe).toMatchObject({ exerciseCount: 2, mastered: 2, untouched: 0, groupId: null });
		expect(data.groups).toEqual([{ id: 'g1', name: 'Soutien' }]);
		expect(data.stats).toEqual({ total: 2, started: 2, completed: 1, struggling: 1 });
	});

	it('un groupe dont la fiche est vide : jamais compté « terminé »', async () => {
		labels.soutien = new Map();
		const { load } = await import('../+page.server');
		const data = (await load({
			params: { id: WORKSHEET_ID, assignmentId: ASSIGNMENT_ID },
			locals: { supabase: supabase().client }
		} as never)) as WorksheetProgressData;
		expect(data.students.find((s) => s.studentId === LEA)).toMatchObject({ exerciseCount: 0 });
		// Zoé seule a fini sa fiche
		expect(data.stats.completed).toBe(1);
	});
});
