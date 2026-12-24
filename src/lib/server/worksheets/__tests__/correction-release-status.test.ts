/**
 * « Visibles » / « Masquées » chez le prof : ce que l'élève reçoit vraiment (L241)
 * ==============================================================================
 */
import { describe, expect, it } from 'vitest';
import { correctionSwitchFor, getCorrectionReleaseStatus } from '../correction-release';
import { tableMock } from './table-mock';

const AFFECTATION = '00000000-0000-4000-8000-0000000000a1';

function statusOf(showCorrections: boolean | null, mode = 'immediate', at: string | null = null) {
	const mock = tableMock({
		worksheet_assignments: {
			data: {
				id: AFFECTATION,
				worksheet_id: 'fiche',
				correction_release_mode: mode,
				correction_release_at: at,
				show_corrections: showCorrections,
				status: 'active'
			},
			error: null
		},
		worksheet_assignment_classes: { data: [], error: null },
		worksheet_assignment_students: { data: [{ student_id: 'e1' }], error: null }
	});
	return getCorrectionReleaseStatus(mock.client, AFFECTATION);
}

describe('getCorrectionReleaseStatus', () => {
	it.each([false, null])('interrupteur %s : pas publiées, aucun élève', async (value) => {
		expect(await statusOf(value)).toMatchObject({
			isReleased: false,
			studentsWithAccess: 0,
			totalStudents: 1
		});
	});

	it('interrupteur allumé, mode immédiat : publiées', async () => {
		expect(await statusOf(true)).toMatchObject({ isReleased: true, studentsWithAccess: 1 });
	});

	it('interrupteur allumé, date à venir : pas publiées', async () => {
		const future = new Date(Date.now() + 86_400_000).toISOString();
		expect(await statusOf(true, 'scheduled', future)).toMatchObject({ isReleased: false });
	});
});

describe('correctionSwitchFor', () => {
	it.each([
		['immediate', null, true],
		['scheduled', null, true],
		['manual', null, false],
		['manual', '2026-12-01T08:00:00Z', true],
		['after_due', null, false]
	] as const)('%s, date %s → %s', (mode, at, expected) => {
		expect(correctionSwitchFor(mode, at)).toBe(expected);
	});
});
