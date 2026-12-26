/**
 * Cas de la revue du lot `mathast-divers` (2026-12-26) : ce que V34, V79, V83 et
 * L67 ne doivent pas changer ailleurs.
 */

import { describe, expect, it } from 'vitest';
import { differentiate } from '../../differentiation';
import { toLatex } from '../../latex-generator';
import { parseLatex } from '../../parser';
import { finalDerivative } from '../../pedagogical-differentiation/final-form';
import { tidy } from '../../tidy';
import { rewrite } from '../pipeline';
import { simplifyWithCondition } from '../under-condition';

const tidied = (latex: string) => toLatex(tidy(parseLatex(latex)));
/** L'écriture de `toLatex` pour une formule tapée. */
const written = (latex: string) => toLatex(parseLatex(latex));
const line = (latex: string) => toLatex(simplifyWithCondition(parseLatex(latex)).shown);
const cleanest = (latex: string) =>
	rewrite(parseLatex(latex), { toward: 'cleanest', schoolLevel: 'lycee' });

describe('V34 — une somme avec i et des lettres, sous un signe ou en facteur', () => {
	it.each([
		['-(iy-x)', '-(iy-x)'],
		['3-(iy-x)', '3-(iy-x)'],
		['-(iz-1)', '-(iz-1)'],
		['x(iy-x)', 'x(-x+iy)'],
		['3(iy-x)-2', '3(-x+iy)-2'],
		['\\frac{1}{iy-x}', '\\dfrac{1}{-x+iy}']
	])('%s → %s, sans double signe ni moins sorti', (source, expected) => {
		const result = tidied(source);

		expect(result).toBe(written(expected));
		expect(tidied(result)).toBe(result);
	});

	it('(iy − x)/2 : aucune étape ne sort un moins pour le rentrer', () => {
		const { steps } = cleanest('\\frac{iy-x}{2}');

		expect(steps.length).toBeLessThanOrEqual(1);
	});

	it('sans rationnel à mettre en tête, l’étape parle de i, pas de l’entier', () => {
		const { steps } = cleanest('i\\sqrt{2}+\\sqrt{5}');

		expect(steps.map((step) => step.rule)).toEqual(['tidy-without-i-first']);
	});
});

describe('V79 — la puissance de racine se réduit en dernier', () => {
	it.each([
		['\\sqrt{x}^4+2(x+1)-2x', '\\sqrt{x}^4+2'],
		['\\sqrt{x}^4+(x-1)(x+1)', '\\sqrt{x}^4+x^2-1']
	])('%s : la ligne garde le reste du calcul', (source, expected) => {
		expect(line(source)).toBe(written(expected));
	});

	it('la suite du calcul sous condition va au bout : x³/(√x)⁴ → x', () => {
		const { under } = simplifyWithCondition(parseLatex('\\frac{x^3}{\\sqrt{x}^4}'));

		expect(under?.answer).toBe('x');
	});

	it.each([
		['x\\sqrt{x}^4', '3\\sqrt{x}^4'],
		['x^2\\sqrt{x}^4', '4x\\sqrt{x}^4']
	])('la dérivée de %s regroupe ses termes', (source, expected) => {
		const f = parseLatex(source);

		expect(toLatex(finalDerivative(differentiate(f), f))).toBe(written(expected));
	});
});

describe('V83 — une puissance de nombre ailleurs dans le produit ne gêne pas', () => {
	it('2ˣ(−eˣ)e → −2ˣ e^{x+1}', () => {
		expect(toLatex(cleanest('2^x\\cdot(-e^x)e').result)).toBe(written('-2^xe^{x+1}'));
	});

	it('2ˣ + 2ˣ reste 2 × 2ˣ', () => {
		expect(toLatex(cleanest('2^x+2^x').result)).toBe(written('2\\times 2^x'));
	});
});

describe('L67 — un facteur devant deux fractions à double barre', () => {
	it('x(1/(1/x) + 1/(1/x)) : pas d’étape qui défait la précédente', () => {
		const twice = '\\frac{1}{\\frac{1}{x}}+\\frac{1}{\\frac{1}{x}}';
		const { shown, steps } = lineSteps(`x(${twice})`);

		expect(steps).not.toContain('expand-reduce-inside');
		expect(shown).not.toBe('');
	});
});

function lineSteps(latex: string): { shown: string; steps: string[] } {
	const { result, steps } = cleanest(latex);
	return { shown: toLatex(result), steps: steps.map((step) => step.rule) };
}
