/**
 * Cahier de texte — enregistrement d'une séance dont une échéance n'est plus un
 * jour de cours (E105, David, 2026-12-13)
 * ===========================================================================
 *
 * L'action `update` passe la séance à `prepareHomeworkForEntry` (échéances en
 * base non rejugées) et rend l'avertissement des échéances gardées, joint à
 * celui de la couverture : un seul toast.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

const CLASS_ID = '11111111-1111-4111-8111-111111111111';
const ENTRY_ID = '22222222-2222-4222-8222-222222222222';
const DATE = '2026-09-10';

const mocks = vi.hoisted(() => ({
	prepare: vi.fn(),
	reconcile: vi.fn()
}));

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: async () => ({ user: { id: '99999999-9999-4999-8999-999999999999' } })
}));
vi.mock('#lib/server/journal-homework.ts', () => ({
	getHomeworkForEntry: async () => [],
	getHomeworkCompletionCounts: async () => ({}),
	prepareHomeworkForEntry: mocks.prepare,
	setHomeworkForEntry: async () => ({ error: null })
}));
vi.mock('#lib/server/journal-homework-worksheets.ts', () => ({
	buildHomeworkWorksheets: async (_s: unknown, _c: unknown, items: unknown[]) =>
		items.map(() => []),
	readClassDistributions: async () => new Map(),
	readStoredHomeworkWorksheets: async () => ({})
}));
vi.mock('#lib/server/curriculum-coverage.ts', () => ({
	reconcileCoverage: mocks.reconcile,
	computeEntryCoverage: async () => ({
		origins: new Map(),
		pointsByReference: new Map(),
		numerosIntrouvables: []
	}),
	chapterCurriculumPoints: async () => ({})
}));
vi.mock('#lib/server/journal.ts', () => ({
	createJournalEntry: async () => ({ data: { id: ENTRY_ID } }),
	updateJournalEntry: async () => ({ data: null, error: null }),
	deleteJournalEntry: async () => ({ error: null })
}));

import { actions } from '../+page.server';

type UpdateEvent = Parameters<(typeof actions)['update']>[0];

async function update(homework: unknown[]) {
	const fake = createFakeSupabase((table) => {
		if (table === 'class_journal_entries') {
			return { data: { class_id: CLASS_ID, entry_date: DATE } };
		}
		throw new Error(`Table inattendue : ${table}`);
	});
	const formData = new FormData();
	formData.set('entryId', ENTRY_ID);
	formData.set('lessonContent', 'Cours sur les suites');
	formData.set('homeworkItems', JSON.stringify(homework));
	const event = {
		locals: { supabase: fake.client },
		params: { classId: CLASS_ID, date: DATE },
		request: { formData: async () => formData }
	} as unknown as UpdateEvent;
	return (await actions.update(event)) as {
		success?: boolean;
		warning?: string;
		status?: number;
	};
}

const LIGNE = { id: '0f8b0b3e-0000-4000-8000-0000000000a1', content: 'DM', dueDate: '2026-09-23' };

beforeEach(() => {
	mocks.prepare.mockReset().mockResolvedValue({
		items: [LIGNE],
		rejected: [],
		keptOffSchedule: ['2026-09-23']
	});
	mocks.reconcile.mockReset().mockResolvedValue({ numerosIntrouvables: [] });
});

describe('update — échéance enregistrée hors jour de cours (E105)', () => {
	it('passe la séance à prepareHomeworkForEntry : ses échéances en base ne sont pas rejugées', async () => {
		await update([LIGNE]);
		expect(mocks.prepare).toHaveBeenCalledWith(
			expect.anything(),
			CLASS_ID,
			DATE,
			expect.any(Array),
			ENTRY_ID
		);
	});

	it('enregistre et avertit, date écrite en clair', async () => {
		const result = await update([LIGNE]);
		expect(result.success).toBe(true);
		expect(result.warning).toBe(
			'L’échéance du mercredi 23 septembre ne tombe plus un jour où la classe a cours : elle a été gardée.'
		);
	});

	it('plusieurs échéances : un seul message, chaque date une fois', async () => {
		mocks.prepare.mockResolvedValue({
			items: [LIGNE],
			rejected: [],
			keptOffSchedule: ['2026-09-23', '2026-09-30', '2026-09-23']
		});
		const result = await update([LIGNE]);
		expect(result.warning).toBe(
			'Ces échéances ne tombent plus un jour où la classe a cours : mercredi 23 septembre, mercredi 30 septembre. Elles ont été gardées.'
		);
	});

	it('couverture en échec en plus : les deux avertissements dans le même toast', async () => {
		mocks.reconcile.mockRejectedValue(new Error('panne'));
		const result = await update([LIGNE]);
		expect(result.warning).toMatch(
			/^L’échéance du mercredi 23 septembre .* gardée\. Séance enregistrée, mais/
		);
	});

	it('aucune échéance gardée : pas d’avertissement', async () => {
		mocks.prepare.mockResolvedValue({ items: [LIGNE], rejected: [], keptOffSchedule: [] });
		expect((await update([LIGNE])).warning).toBeUndefined();
	});
});
