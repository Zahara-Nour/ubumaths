/**
 * V156 : factorisation juste, facteurs écrits avec l'autre signe
 * ==============================================================
 *
 * Décision de David (2026-12-05) : toute factorisation complète et juste est juste, quels que
 * soient les signes des facteurs. Attendu (x − 3)(5x + 3) : (3 − x)(−5x − 3) et
 * −(3 − x)(5x + 3) valaient « pas sous la forme demandée » (contrainte `form`, comparée à
 * l'écriture de l'attendu). Seuls les mêmes facteurs, à un signe près, sont concernés : une
 * forme développée ou un facteur non décomposé reste refusé.
 */

import { describe, expect, it } from 'vitest';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

/** Statut d'une réponse à une case `math` d'attendu `expected` */
function statusOf(expected: string, answer: string): string {
	const instance: QuestionInstance = {
		templateId: 'v156',
		statement: 'Factorise' as ResolvedMarkdown,
		blanks: [{ expectedAnswer: expected, type: 'math' }],
		grades: ['1_SPE'],
		level: 1,
		generatedAt: '2026-12-05T00:00:00.000Z'
	};
	const result = validateAnswer([answer], instance, [answer]);
	return result.status ?? (result.isCorrect ? 'correct' : 'incorrect');
}

const EXPECTED = '(x-3)(5x+3)';

describe('V156 : facteurs opposés dans une factorisation', () => {
	it.each(['(x-3)(5x+3)', '(5x+3)(x-3)'])('témoin : %s juste', (answer) => {
		expect(statusOf(EXPECTED, answer)).toBe('correct');
	});

	it.each(['(3-x)(-5x-3)', '-(3-x)(5x+3)', '(-x+3)(-5x-3)', '-(x-3)(-5x-3)', '(-5x-3)(3-x)'])(
		'%s : juste',
		(answer) => {
			expect(statusOf(EXPECTED, answer)).toBe('correct');
		}
	);

	it('facteur numérique de signe changé : −2(3 − x) pour 2(x − 3), juste', () => {
		expect(statusOf('2(x-3)', '-2(3-x)')).toBe('correct');
	});

	it('forme développée : refusée pour la forme', () => {
		expect(statusOf(EXPECTED, '5x^2-12x-9')).toBe('bad_form');
	});

	it('facteur commun non sorti : (2x − 6)(5x + 3) pour 2(x − 3)(5x + 3), refusé pour la forme', () => {
		expect(statusOf('2(x-3)(5x+3)', '(2x-6)(5x+3)')).toBe('bad_form');
	});

	it('mauvais signe d’ensemble : (3 − x)(5x + 3) est faux', () => {
		expect(statusOf(EXPECTED, '(3-x)(5x+3)')).toBe('incorrect');
	});
});

describe('V156 : ce qui ne change pas', () => {
	it('facteur non réduit : (x − 3)(5x + 4 − 1) refusé pour la forme', () => {
		expect(statusOf(EXPECTED, '(x-3)(5x+4-1)')).toBe('bad_form');
	});

	it('facteur opposé non réduit : (3 − x)(−5x − 4 + 1) refusé pour la forme', () => {
		expect(statusOf(EXPECTED, '(3-x)(-5x-4+1)')).toBe('bad_form');
	});
});
