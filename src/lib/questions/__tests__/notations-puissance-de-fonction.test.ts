/**
 * `(\sin x)^3`, `\sin(x)^3` et `\sin^3(x)` : trois écritures d'une même réponse (écart V437)
 *
 * Phase 0 validée par David le 2026-12-31 : toutes justes, sans remarque, dans les
 * deux sens. Avant : 0 point ou « Il y a des parenthèses inutiles ».
 */
import { describe, it, expect } from 'vitest';
import { validateAnswerDetailed } from '#lib/utils/answer-validator.ts';
import type { QuestionInstance } from '../types';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

function judge(answer: string, expected: string) {
	const instance: QuestionInstance = {
		templateId: 'puissance-de-fonction',
		statement: '$\\placeholder[0]{}$' as ResolvedMarkdown,
		blanks: [{ expectedAnswer: expected, expectedAnswerLatex: expected, type: 'math' }],
		grades: ['T_SPE'],
		level: 1,
		generatedAt: '2026-12-31T00:00:00.000Z'
	};
	const { status, remarks } = validateAnswerDetailed(instance, {
		values: [answer],
		latex: [answer]
	}).blanks[0];
	return { status, remarks };
}

const JUST = { status: 'correct', remarks: [] };
const UNNEEDED = 'Il y a des parenthèses inutiles.';

describe.each(['sin', 'cos', 'tan', 'ln', 'log', 'exp'])('%s au cube', (name) => {
	const writings = [`(\\${name} x)^3`, `(\\${name}(x))^3`, `\\${name}(x)^3`, `\\${name}^3(x)`];
	const pairs = writings.flatMap((answer) => writings.map((expected) => [answer, expected]));

	it.each(pairs)('%s pour %s', (answer, expected) => {
		expect(judge(answer, expected)).toEqual(JUST);
		expect(judge(`\\frac{${answer}}{3}`, `\\frac{${expected}}{3}`)).toEqual(JUST);
	});
});

describe('dans une expression', () => {
	it.each([
		['2(\\cos x)^2-1', '2\\cos^2(x)-1'],
		['(\\cos x)^2-(\\sin x)^2', '\\cos^2(x)-\\sin^2(x)'],
		['\\cos(x)(\\sin x)^2', '\\cos(x)\\sin^2(x)'],
		['(\\sin(2x+1))^n', '\\sin^n(2x+1)'],
		['\\left(\\sin x\\right)^{2}', '\\sin^{2}x']
	])('%s pour %s', (answer, expected) => {
		expect(judge(answer, expected)).toEqual(JUST);
		expect(judge(expected, answer)).toEqual(JUST);
		expect(judge(answer, answer)).toEqual(JUST);
	});
});

describe('ce qui reste jugé comme avant', () => {
	it('parenthèses en double : signalées', () => {
		const verdict = judge('((\\sin x))^3', '\\sin^3(x)');
		expect(verdict.status).toBe('unoptimal_form');
		expect(verdict.remarks).toContain(UNNEEDED);
	});

	it('parenthèses sans puissance : signalées', () => {
		expect(judge('(\\sin(x))', '\\sin(x)').remarks).toContain(UNNEEDED);
	});

	it('sinus de x³ : faux', () => {
		expect(judge('\\sin(x^3)', '\\sin^3(x)').status).toBe('incorrect');
		expect(judge('\\sin(x)', '\\sin^3(x)').status).toBe('incorrect');
	});

	it('exposant −1 : l’inverse du sinus et arcsin ne se confondent pas', () => {
		expect(judge('(\\sin x)^{-1}', '\\sin^{-1}(x)').status).not.toBe('correct');
	});

	it('calcul non fait : mauvaise forme', () => {
		expect(judge('\\sin(x)(\\sin x)^2', '\\sin^3(x)').status).toBe('bad_form');
	});
});
