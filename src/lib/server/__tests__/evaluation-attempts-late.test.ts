/**
 * Course aux nombres envoyée hors délai (ADR 0060) : la note reste 0, les
 * réponses réellement données partent aux révisions et aux acquis.
 */
import { describe, it, expect } from 'vitest';
import { lateReviewsOf } from '../evaluation-attempts';
import type { QuestionInstance } from '#lib/questions/types.ts';

const blank = (extra: object = {}) =>
	({ blanks: [{ type: 'math', expectedAnswer: '4', ...extra }] }) as unknown as QuestionInstance;
const choice = blank({
	type: 'choice',
	expectedAnswer: '0',
	choice: { choices: ['$4$', '$5$'], order: [1, 0], multiple: false }
});
const question = (position: number, instance = blank()) => ({
	stored: { position, template_id: `t${position}`, delay_seconds: null },
	instance
});
const known = { status: 'correct', points: 1, isCorrect: true, partial: false } as const;

describe('lateReviewsOf', () => {
	it('une révision par réponse donnée ; ni question absente, ni question vide', () => {
		const reviews = lateReviewsOf(
			[question(0), question(1), question(2), question(3)],
			[
				{ position: 0, values: ['4'], timeSpent: 12, endReason: 'validated' },
				{ position: 1, timeSpent: 60, endReason: 'timeout' },
				{ position: 2, values: [''], timeSpent: 60, endReason: 'timeout' }
			],
			60
		);
		expect(reviews).toEqual([
			{
				templateId: 't0',
				success: true,
				selfAssessed: false,
				trace: {
					place: 'evaluation',
					response_ms: 12_000,
					allotted_ms: 60_000,
					end_reason: 'validated'
				}
			}
		]);
	});

	it('case choix illisible : ignorée, les autres réponses restent (la copie se clôt quand même)', () => {
		const reviews = lateReviewsOf(
			[question(0, choice), question(1)],
			[
				{ position: 0, values: ['99'] },
				{ position: 1, values: ['5'] }
			],
			60
		);
		expect(reviews.map((r) => [r.templateId, r.success])).toEqual([['t1', false]]);
	});

	it('réponse non corrigée faute de budget : ni juste ni fausse, aucune révision', () => {
		let time = 0;
		const reviews = lateReviewsOf(
			[question(0), question(1)],
			[
				{ position: 0, values: ['4'] },
				{ position: 1, values: ['4'] }
			],
			60,
			{
				budgetMs: 10,
				clock: () => time,
				grade: () => {
					time += 20;
					return known;
				}
			}
		);
		expect(reviews.map((r) => r.templateId)).toEqual(['t0']);
	});
});
