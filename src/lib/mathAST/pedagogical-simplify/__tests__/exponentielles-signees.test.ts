/**
 * `eˣ` et `e` se regroupent aussi quand l'un porte un signe moins (V83, David,
 * 2026-12-25) : la mise au propre sort le signe, le regroupement vient ensuite.
 */

import { describe, expect, it } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { simplifyWithCondition } from '../under-condition';

const simplified = (latex: string) => {
	const { shown, under } = simplifyWithCondition(parseLatex(latex));
	expect(under).toBeUndefined();
	return toLatex(shown);
};

describe('exponentielles de base e et signe moins', () => {
	it.each([
		['x(-e^x)e', '-x \\exponentialE^{x + 1}'],
		['(-e^x)e', '-\\exponentialE^{x + 1}'],
		['(-e)e^x', '-\\exponentialE^{x + 1}'],
		['-exe^x', '-x \\exponentialE^{x + 1}'],
		['x(-e^x)e^2', '-x \\exponentialE^{x + 2}'],
		['\\frac{x(-e^x)e}{2}', '-\\dfrac{x \\exponentialE^{x + 1}}{2}'],
		// Sans signe moins : comme avant
		['xe^xe', 'x \\exponentialE^{x + 1}']
	])('%s → %s', (input, expected) => {
		expect(simplified(input)).toBe(expected);
	});

	it.each([
		['2^x+2^x', '2 \\times 2^x'],
		['x\\cdot(-2^x)\\cdot 2', '-2 x \\times 2^x']
	])('ne regroupe pas une base numérique après la mise au propre : %s → %s', (input, expected) => {
		expect(simplified(input)).toBe(expected);
	});
});
