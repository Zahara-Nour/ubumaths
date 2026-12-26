/**
 * Des fractions gardées pour leur domaine (`1/(1/x)`) se regroupent quand elles
 * ont le même dénominateur, comme `1/x + 1/x → 2/x` (L67, David 2026-12-26).
 */

import { describe, expect, it } from 'vitest';
import { toLatex } from '../../latex-generator';
import { parseLatex } from '../../parser';
import { tidy } from '../index';

const kept = (numerator: string, denominator = '\\frac{1}{x}') =>
	`\\frac{${numerator}}{${denominator}}`;
const tidied = (latex: string) => toLatex(tidy(parseLatex(latex)));
/** L'écriture attendue, telle que `toLatex` l'écrit. */
const written = (latex: string) => toLatex(parseLatex(latex)).replaceAll('\\frac', '\\dfrac');

describe('fractions gardées de même dénominateur', () => {
	it.each([
		['somme de deux termes égaux', `${kept('1')}+${kept('1')}`, kept('2')],
		['différence', `${kept('3')}-${kept('1')}`, kept('2')],
		['résultat négatif', `${kept('1')}-${kept('3')}`, `-${kept('2')}`],
		['trois termes, un autre au milieu', `${kept('1')}+x+${kept('1')}`, `${kept('2')}+x`]
	])('%s', (_, source, expected) => {
		const result = tidied(source);

		expect(result).toBe(written(expected));
		expect(tidied(result)).toBe(result);
	});

	it('des dénominateurs différents ne se regroupent pas', () => {
		expect(tidied(`${kept('1')}+${kept('1', '\\frac{1}{y}')}`)).toContain('+');
	});

	it('une annulation reste écrite : elle ferait perdre x ≠ 0', () => {
		expect(tidied(`${kept('1')}-${kept('1')}`)).toBe(written(`${kept('1')}-${kept('1')}`));
	});
});
