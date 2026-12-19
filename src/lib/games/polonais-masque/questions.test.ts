import { describe, expect, it } from 'vitest';

import { answerQuestion, QUESTIONS_2_99, questionText, type Question } from './questions.ts';

describe('answerQuestion', () => {
	it('pair', () => {
		expect(answerQuestion(42, { kind: 'even' })).toBe(true);
		expect(answerQuestion(37, { kind: 'even' })).toBe(false);
	});

	it('multiple de', () => {
		expect(answerQuestion(36, { kind: 'multiple_of', divisor: 3 })).toBe(true);
		expect(answerQuestion(35, { kind: 'multiple_of', divisor: 3 })).toBe(false);
		expect(answerQuestion(90, { kind: 'multiple_of', divisor: 10 })).toBe(true);
	});

	it('plus grand que : strict', () => {
		expect(answerQuestion(51, { kind: 'greater_than', threshold: 50 })).toBe(true);
		expect(answerQuestion(50, { kind: 'greater_than', threshold: 50 })).toBe(false);
	});

	it('chiffre des unités et des dizaines', () => {
		expect(answerQuestion(47, { kind: 'units_digit', digit: 7 })).toBe(true);
		expect(answerQuestion(47, { kind: 'tens_digit', digit: 4 })).toBe(true);
		// un nombre à un chiffre a 0 dizaine
		expect(answerQuestion(7, { kind: 'tens_digit', digit: 0 })).toBe(true);
	});
});

describe('questionText', () => {
	it('écrit la question en français', () => {
		expect(questionText({ kind: 'even' })).toBe('Ton nombre est-il pair ?');
		expect(questionText({ kind: 'multiple_of', divisor: 3 })).toBe(
			'Ton nombre est-il un multiple de 3 ?'
		);
		expect(questionText({ kind: 'greater_than', threshold: 50 })).toBe(
			'Ton nombre est-il plus grand que 50 ?'
		);
		expect(questionText({ kind: 'units_digit', digit: 7 })).toBe(
			'Son chiffre des unités est-il 7 ?'
		);
		expect(questionText({ kind: 'tens_digit', digit: 4 })).toBe(
			'Son chiffre des dizaines est-il 4 ?'
		);
	});
});

describe('QUESTIONS_2_99', () => {
	it('ne contient que des questions distinctes', () => {
		const keys = QUESTIONS_2_99.map((q: Question) => JSON.stringify(q));
		expect(new Set(keys).size).toBe(keys.length);
	});

	it('chaque question coupe la plage 2-99 (au moins un oui et un non)', () => {
		const range = Array.from({ length: 98 }, (_, i) => i + 2);
		for (const q of QUESTIONS_2_99) {
			const yes = range.filter((n) => answerQuestion(n, q)).length;
			expect(yes, questionText(q)).toBeGreaterThan(0);
			expect(yes, questionText(q)).toBeLessThan(range.length);
		}
	});

	it('ne propose pas « premier » (programme de 5e, hors CM2-6e)', () => {
		expect(QUESTIONS_2_99.some((q) => (q.kind as string) === 'prime')).toBe(false);
	});
});
