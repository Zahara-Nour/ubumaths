/**
 * Une somme avec `i` et des lettres : les termes sans `i` d'abord (V34, décision de
 * David, 2026-12-25). Sans lettre, c'est la règle a + ib (`tidy-sum-lead.test.ts`).
 */

import { describe, expect, it } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { rewrite } from '../../pedagogical-simplify/pipeline';
import { tidy } from '../index';

const written = (latex: string) => toLatex(tidy(parseLatex(latex)));

describe('termes sans i d’abord', () => {
	it.each([
		['x+iy', 'x + \\imaginaryI y'],
		['iy+x', 'x + \\imaginaryI y'],
		['a+ib', 'a + \\imaginaryI b'],
		['3+x+iy', 'x + 3 + \\imaginaryI y'],
		['ix+x^2', 'x^2 + \\imaginaryI x'],
		['i+z', 'z + \\imaginaryI'],
		['ix-2', '-2 + \\imaginaryI x'],
		['iy-x', '-x + \\imaginaryI y'],
		['x-iy', 'x - \\imaginaryI y'],
		['2ixy-y^2+x^2', 'x^2 - y^2 + 2 \\imaginaryI x y']
	])('%s → %s', (input, expected) => {
		const once = written(input);

		expect(once).toBe(expected);
		expect(written(once)).toBe(expected);
	});

	it('ne change pas une somme dont i n’est pas un simple facteur', () => {
		expect(written('e^{ix}+x')).toBe('\\exponentialE^{\\imaginaryI x} + x');
	});
});

describe('étape du rangement', () => {
	const rules = (latex: string) =>
		rewrite(parseLatex(latex), { toward: 'cleanest', schoolLevel: 'lycee' }).steps.map(
			(step) => step.rule
		);

	it('aucune étape quand l’écriture est déjà rangée', () => {
		expect(rules('x+iy')).toEqual([]);
	});

	it('dit que les termes sans i passent d’abord', () => {
		expect(rules('iy+x')).toEqual(['tidy-without-i-first']);
	});
});
