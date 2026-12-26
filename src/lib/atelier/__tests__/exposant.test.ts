/** Quand la frappe redescend-elle d'un exposant ? (V357) Sans navigateur. */
import { describe, expect, it } from 'vitest';
import { exponentOf, leavesExponent } from '#lib/atelier/natural-input.ts';

describe('exponentOf', () => {
	it.each([
		['^2', '2'],
		['^{20}', '20'],
		['^{0{,}5}', '0{,}5'],
		['_1^{20}', '20'],
		['_{n+1}^2', '2'],
		['_{\\text{max}}^2', '2'],
		['\\sin^{2}', '2'],
		['^{n+1}', 'n+1']
	])('%s → %s', (script, exponent) => expect(exponentOf(script)).toBe(exponent));

	it.each([
		'_1',
		'\\frac{1}{x^2}',
		'\\sqrt{x^2}',
		'\\sum_{k=1}^{20}',
		'\\int_1^{20}',
		'\\iint^2',
		'\\lim^2',
		'_{n^2}',
		''
	])('%s : pas un exposant', (script) => expect(exponentOf(script)).toBeNull());
});

describe('leavesExponent', () => {
	it.each([
		['20', '+', true],
		['20', 'x', true],
		['-3', '+', true],
		['0,5', ',', true],
		['0{,}5', '+', true],
		['2', '3', false],
		['2', ',', false],
		['2', '{,}', false],
		['-', '3', false],
		['-', 'n', false],
		['', '-', false],
		['n', '+', false],
		['n2', '+', false],
		['\\placeholder{}', '2', false]
	])('%s puis %s → %s', (exponent, typed, leaves) =>
		expect(leavesExponent(exponent, typed)).toBe(leaves)
	);
});
