/**
 * Une puissance paire d'une racine carrée (V79, décision de David, 2026-12-25) : la
 * ligne garde `(√x)⁴`, qui n'existe que pour x ⩾ 0, et le bouton donne `x²` avec sa
 * condition, comme `(√x)²` donne `x`.
 */

import { describe, expect, it } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { expandAnswer } from '../expand-answer';
import { conditionsWritten, simplifyWithCondition } from '../under-condition';

const simplified = (latex: string) => {
	const { shown, under } = simplifyWithCondition(parseLatex(latex));
	return {
		line: toLatex(shown),
		button: under && `${under.answer} pour ${conditionsWritten(under.conditions).text}`
	};
};

describe('.simplifier', () => {
	it.each([
		['\\sqrt{x}^2', '\\sqrt{x}^2', 'x pour x ≥ 0'],
		['\\sqrt{x}^4', '\\sqrt{x}^4', 'x^2 pour x ≥ 0'],
		['\\sqrt{x}^6', '\\sqrt{x}^6', 'x^3 pour x ≥ 0'],
		['\\sqrt{x}^3\\sqrt{x}', '\\sqrt{x}^4', 'x^2 pour x ≥ 0'],
		['x\\sqrt{x}\\sqrt{x}', 'x \\sqrt{x}^2', 'x^2 pour x ≥ 0']
	])('%s : la ligne %s, le bouton %s', (input, line, button) => {
		expect(simplified(input)).toEqual({ line, button });
	});

	it('met la somme sous la racine entre parenthèses', () => {
		expect(simplified('\\sqrt{x+1}^4').button).toBe('\\left( x + 1 \\right)^2 pour x ≥ −1');
	});

	it.each(['\\sqrt{x}^3', '\\sqrt[3]{x}^4', '\\sqrt[3]{x}\\sqrt[3]{x}'])(
		'%s : pas de bouton',
		(input) => {
			expect(simplified(input).button).toBeUndefined();
		}
	);

	it('calcule une racine de nombre sans condition', () => {
		expect(simplified('\\sqrt{2}^4')).toEqual({ line: '4', button: undefined });
	});
});

describe('.développer', () => {
	it('√x³·√x : la ligne (√x)⁴, le bouton x² pour x ⩾ 0', () => {
		const answer = expandAnswer(parseLatex('\\sqrt{x}^3\\sqrt{x}'), '', false);
		if (answer.kind !== 'developpee') throw new Error(answer.kind);

		expect(answer.answer).toBe('\\sqrt{x}^4');
		expect(answer.under?.answer).toBe('x^2');
	});
});
