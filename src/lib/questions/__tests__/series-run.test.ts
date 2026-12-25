import { afterEach, describe, expect, it, vi } from 'vitest';
import type { TestAnswerResult, TestResult } from '#lib/types/test.ts';
import { buildSeriesRun, sendSeriesRun } from '../series-run';

function answer(templateId: string, isCorrect: boolean, courseCard = false): TestAnswerResult {
	return {
		index: 0,
		instance: { templateId, statement: '', options: courseCard ? { courseCard } : undefined },
		isCorrect
	} as unknown as TestAnswerResult;
}

const result = (answers: TestAnswerResult[]) => ({ mode: 'typing', answers }) as TestResult;
const RUN = { runId: 'r', total: 1, correct: 1, missedTemplateIds: [] };

describe('buildSeriesRun', () => {
	it('compte les justes, cite chaque modèle raté une fois', () => {
		const run = buildSeriesRun(
			result([answer('a', true), answer('b', false), answer('b', false)]),
			'r'
		);
		expect(run).toEqual({ runId: 'r', total: 3, correct: 1, missedTemplateIds: ['b'] });
	});

	it('une carte de cours ne compte ni dans le total ni dans les ratés', () => {
		const run = buildSeriesRun(result([answer('a', true), answer('carte', false, true)]), 'r');
		expect(run).toEqual({ runId: 'r', total: 1, correct: 1, missedTemplateIds: [] });
	});
});

describe('sendSeriesRun', () => {
	afterEach(() => vi.unstubAllGlobals());

	it.each([
		['enregistré', async () => new Response('{}', { status: 201 }), 'saved'],
		['panne', async () => new Response('{}', { status: 500 }), 'retry'],
		['série retirée', async () => new Response('{}', { status: 404 }), 'gone'],
		[
			'réseau coupé',
			async () => {
				throw new TypeError('Failed to fetch');
			},
			'retry'
		]
	])('%s → %s', async (_nom, reponse, attendu) => {
		vi.stubGlobal('fetch', reponse);
		expect(await sendSeriesRun('don', RUN)).toBe(attendu);
	});
});
