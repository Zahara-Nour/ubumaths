/**
 * `order` : le degré maximal du développement (convention des développements
 * limités), décision de David du 2026-10-06 — plus un nombre de termes.
 */

import { describe, it, expect } from 'vitest';
import { taylorExpand, maclaurin, TaylorError, MAX_TAYLOR_ORDER } from '../index';
import { parse } from '../../cli/core/pipeline';
import { toCustom } from '../../custom-generator';
import { evaluateNodeToApproximatedNumber } from '../../eval/evaluate';
import { substitute } from '../../eval/substitute';
import { flattenSumShallow } from '../../flatten';
import type { MathNode } from '../../types';

function ast(input: string): MathNode {
	const parsed = parse(input);
	if (parsed.ast === undefined || parsed.ast === null) throw new Error(`illisible : ${input}`);
	return parsed.ast;
}

function expand(input: string, order: number, center = 0, variable = 'x'): string {
	return toCustom(taylorExpand(ast(input), { variable, center, order }));
}

describe('taylorExpand : order = degré maximal', () => {
	it.each([
		['e^x', 4, 0, 'x', '1+x+{1/2}x^2+{1/6}x^3+{1/24}x^4'],
		['sin(x)', 5, 0, 'x', 'x-{1/6}x^3+{1/120}x^5'],
		['cos(x)', 4, 0, 'x', '1-{1/2}x^2+{1/24}x^4'],
		['e^x', 0, 0, 'x', '1'],
		['ln(x)', 2, 1, 'x', '(x-1)-{1/2}(x-1)^2'],
		['a x^2', 2, 0, 'x', 'ax^2'],
		['e^t', 2, 0, 't', '1+t+{1/2}t^2']
	])('%s, ordre %i en %d (variable %s) → %s', (input, order, center, variable, expected) => {
		expect(expand(input, order, center, variable)).toBe(expected);
	});

	it('maclaurin prend un ordre (4 par défaut)', () => {
		expect(toCustom(maclaurin(ast('sin(x)'), 5))).toBe('x-{1/6}x^3+{1/120}x^5');
		expect(toCustom(maclaurin(ast('e^x')))).toBe('1+x+{1/2}x^2+{1/6}x^3+{1/24}x^4');
	});

	it('limite : ordre 19 accepté, 20 refusé (20 termes au plus, comme avant)', () => {
		expect(MAX_TAYLOR_ORDER).toBe(19);
		expect(() => taylorExpand(ast('e^x'), { order: 19 })).not.toThrow();
		expect(() => taylorExpand(ast('e^x'), { order: 20 })).toThrow(TaylorError);
	});

	it('ordre négatif ou non entier : refusé', () => {
		expect(() => taylorExpand(ast('e^x'), { order: -1 })).toThrow(TaylorError);
		expect(() => taylorExpand(ast('e^x'), { order: 1.5 })).toThrow(TaylorError);
	});
});

/**
 * Les coefficients d'un développement sans terme nul, par degré : chaque terme
 * calculé en x = centre + 1, où (x − centre)ⁿ vaut 1.
 */
function coefficientValues(input: string, order: number, center: number): number[] {
	const terms = flattenSumShallow(taylorExpand(ast(input), { center, order }));
	return terms.map(({ sign, term }) => {
		const value = evaluateNodeToApproximatedNumber(substitute(term, { x: center + 1 }));
		return sign === '-' ? -value : value;
	});
}

function factorialNumber(n: number): number {
	let result = 1;
	for (let i = 2; i <= n; i++) result *= i;
	return result;
}

describe('taylorExpand : chaque coefficient rendu vaut f⁽ⁿ⁾(a)/n!', () => {
	// f(x) = sign·e^(k x), f⁽ⁿ⁾(a)/n! = sign·kⁿ·e^(k a)/n!
	it.each([
		['e^(3x)', 3, 1, 19, 1],
		['-e^(4x)', 4, -1, 12, 1],
		['e^(2x)', 2, 1, 19, 1],
		['e^(3x)', 3, 1, 19, 0]
	])('%s (k=%i, signe %i), ordre %i en %d', (input, k, sign, order, center) => {
		const coefficients = coefficientValues(input, order, center);
		expect(coefficients).toHaveLength(order + 1);
		for (let n = 0; n <= order; n++) {
			const expected = (sign * k ** n * Math.exp(k * center)) / factorialNumber(n);
			expect(Math.abs(coefficients[n] - expected) / Math.abs(expected), `degré ${n}`).toBeLessThan(
				1e-9
			);
		}
	});

	it('un coefficient irrationnel garde e : ni décimale, ni fraction inventée (V325)', () => {
		// e³·3¹¹/11! et e²·2¹⁸/18!, réduits
		expect(expand('e^(3x)', 11, 1)).toContain('{{2187e^3}/492800}(x-1)^11');
		expect(expand('e^(2x)', 19, 1)).toContain('{{4e^2}/97692469875}(x-1)^18');
		expect(expand('e^(2x)', 19, 1)).not.toMatch(/\d\.\d/);
	});

	it('non-régression : fractions exactes conservées', () => {
		expect(expand('sin(x)', 5)).toBe('x-{1/6}x^3+{1/120}x^5');
		expect(expand('e^x', 19)).toContain('{1/121645100408832000}x^19');
		expect(expand('e^(3x)', 19)).toContain('{177147/18540634112000}x^19');
	});
});
