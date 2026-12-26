import { describe, expect, it } from 'vitest';
import { summarizeRuns } from '../series-assignments';

const run = (correct: number, total: number, jour: number, rates: string[] = []) => ({
	assignment_id: 'a',
	correct_answers: correct,
	total_questions: total,
	missed_template_ids: rates,
	created_at: `2026-12-0${jour}T10:00:00Z`
});

describe('summarizeRuns', () => {
	it('aucun passage : pas faite', () => {
		expect(summarizeRuns([])).toMatchObject({ runs: 0, first: null, best: null, doneAt: null });
	});

	it('premier, meilleur, ratés du dernier ; faite depuis le premier passage', () => {
		expect(summarizeRuns([run(6, 10, 1, ['x']), run(9, 10, 2), run(7, 10, 3, ['y'])])).toEqual({
			runs: 3,
			first: { correct: 6, total: 10 },
			best: { correct: 9, total: 10 },
			doneAt: '2026-12-01T10:00:00Z',
			missedTemplateIds: ['y']
		});
	});

	it('série raccourcie entre deux passages : le meilleur est la meilleure PART de justes', () => {
		expect(summarizeRuns([run(6, 10, 1), run(5, 5, 2)]).best).toEqual({ correct: 5, total: 5 });
	});

	it('cartes de cours seules : faite, sans résultat à comparer', () => {
		expect(summarizeRuns([run(0, 0, 1)])).toMatchObject({
			doneAt: '2026-12-01T10:00:00Z',
			best: { correct: 0, total: 0 }
		});
	});
});
