/**
 * prepareHomeworkForEntry — échéances lues en base pour la seule séance donnée (E105)
 * ==================================================================================
 *
 * La garde contre une ligne forgée (id d'une autre séance) tient au filtre
 * `entry_id` : une ligne absente de cette séance n'a pas d'échéance en base, sa
 * date est jugée comme neuve.
 */
import { describe, it, expect, vi } from 'vitest';
import { createFakeSupabase, called } from './helpers/fake-supabase';

vi.mock('../class-sessions', async (importOriginal) => ({
	...(await importOriginal<typeof import('../class-sessions')>()),
	getClassSessionCalendar: async () => ({
		weekdays: [4],
		holidays: [],
		until: '2027-07-15',
		hasSchedule: true,
		betweenSchoolYears: false
	})
}));

import { prepareHomeworkForEntry } from '../journal-homework';

const CLASSE = '11111111-1111-4111-8111-111111111111';
const SEANCE = '22222222-2222-4222-8222-222222222222';
const LIGNE = '0f8b0b3e-0000-4000-8000-0000000000a1';
// Mercredi : plus un jour de cours (le jeudi seul l'est).
const MERCREDI = '2026-09-23';

function base(rows: { id: string; due_date: string | null }[] | null) {
	return createFakeSupabase((table) => {
		if (table !== 'journal_entry_homework') throw new Error(`Table inattendue : ${table}`);
		return rows === null ? { data: null, error: { message: 'panne' } } : { data: rows };
	});
}

describe('prepareHomeworkForEntry (E105)', () => {
	it('lit les échéances de CETTE séance et garde celle qui n’a pas changé', async () => {
		const fake = base([{ id: LIGNE, due_date: MERCREDI }]);
		const result = await prepareHomeworkForEntry(
			fake.client,
			CLASSE,
			'2026-09-10',
			[{ id: LIGNE, content: 'DM', dueDate: MERCREDI }],
			SEANCE
		);

		expect(called(fake.on('journal_entry_homework')[0], 'eq', 'entry_id', SEANCE)).toBe(true);
		expect(result.rejected).toEqual([]);
		expect(result.keptOffSchedule).toEqual([MERCREDI]);
	});

	it('lecture en échec : la règle stricte, l’échéance est refusée', async () => {
		const result = await prepareHomeworkForEntry(
			base(null).client,
			CLASSE,
			'2026-09-10',
			[{ id: LIGNE, content: 'DM', dueDate: MERCREDI }],
			SEANCE
		);
		expect(result.rejected).toEqual([MERCREDI]);
	});

	it('à la création (pas de séance) : rien n’est lu, tout est jugé', async () => {
		const fake = base([]);
		const result = await prepareHomeworkForEntry(fake.client, CLASSE, '2026-09-10', [
			{ id: LIGNE, content: 'DM', dueDate: MERCREDI }
		]);
		expect(fake.on('journal_entry_homework')).toHaveLength(0);
		expect(result.rejected).toEqual([MERCREDI]);
	});
});
