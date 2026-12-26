/**
 * Un exposant d'une lettre suivi d'une lettre : une espace les sépare (V97)
 *
 * `2^x · e^x` s'écrivait `2^xe^x`, que `parseCustom` refuse : rien ne dit où
 * l'exposant s'arrête. Ce qui se relisait déjà ne change pas (David, 2026-12-26).
 */

import { describe, expect, it } from 'vitest';
import { CustomGenerator, toCustom } from '../custom-generator';
import { toLatex } from '../latex-generator';
import { parseLatex } from '../parser';
import { parseCustom } from '../parser/custom';

describe('exposant d’une lettre suivi d’une lettre', () => {
	it.each([
		['2^x e^x', '2^x e^x'],
		['\\left(\\frac{1}{2}\\right)^x e^x', '(1/2)^x e^x'],
		['a^b c', 'a^b c'],
		['a^b c^d f', 'a^b c^d f'],
		['-2^x e^x', '-2^x e^x'],
		['2^x a_1', '2^x a_1'],
		['2^n i', '2^n i']
	])('%s s’écrit %s et se relit', (latex, text) => {
		const node = parseLatex(latex);

		expect(toCustom(node)).toBe(text);
		// Le rendu par segments (couleurs) suit la même règle
		expect(new CustomGenerator({ renderMetadata: true }).generate(node)).toBe(text);
		expect(toLatex(parseCustom(text))).toBe(toLatex(node));
	});

	it.each([
		['x^2y', 'x^2y'],
		['x^{2n}y', 'x^{2n}y'],
		['2^x\\sin(x)', '2^xsin(x)'],
		['2^x(x+1)', '2^x(x+1)'],
		['2^x\\pi', '2^x\\pi'],
		['2^x\\times e^x', '2^x*e^x']
	])('%s reste %s', (latex, text) => {
		expect(toCustom(parseLatex(latex))).toBe(text);
	});
});
