/**
 * V271 (David, 2026-12-26) : la dernière étape d'une intégrale à paramètre
 * rend la valeur réduite, et rien ne s'écrit deux fois.
 */

import { describe, expect, it } from 'vitest';
import { parseLatex, toCustom, toLatex } from '../../index';
import { integrateDefinite } from '../../integration/integrate';
import { areEquivalent } from '../../equivalence';
import { generatePedagogicalIntegrationSteps } from '../pipeline';
import type { IntegrationSchoolLevel } from '../types';

function definite(f: string, a: string, b: string, level: IntegrationSchoolLevel = 'lycee') {
	return generatePedagogicalIntegrationSteps(parseLatex(f), {
		level,
		variable: 'x',
		definite: { lower: parseLatex(a), upper: parseLatex(b) }
	});
}

describe('V271 : la valeur d’une intégrale à paramètre', () => {
	it.each([
		['ax', '0', '2', '2a'],
		['e^x', '0', 'a', 'e^a-1'],
		['x', '0', 'a', '{a^2}/2'],
		['\\frac{1}{x}', '1', 'a', 'ln(|a|)'],
		['\\cos(x)', '0', 'a', 'sin(a)'],
		['ax+b', '0', '1', 'a/2+b'],
		['x+1', 'a', 'a+1', 'a+3/2'],
		['0.5ax', '0', '1', '0.25a'],
		['x^2', '-a', 'a', '{2a^3}/3']
	])('∫ %s de %s à %s = %s, comme la ligne du résultat', (f, a, b, expected) => {
		const { value, steps } = definite(f, a, b);
		expect(toCustom(value!)).toBe(expected);
		expect(steps.at(-1)?.rule).toBe('simplify-bounds-result');
		expect(toLatex(steps.at(-1)!.after)).toBe(toLatex(value!));
		const engine = integrateDefinite(parseLatex(f), parseLatex(a), parseLatex(b), {
			variable: 'x'
		});
		expect(areEquivalent(value!, engine.value!)).toBe(true);
	});

	it.each([
		['2x', 'a', 'b', 'b^2-a^2'],
		['x^2', 'a', 'b', '{b^3}/3-{a^3}/3']
	])('∫ %s de %s à %s : %s, écrit une seule fois', (f, a, b, expected) => {
		const { value, steps } = definite(f, a, b);
		expect(toCustom(value!)).toBe(expected);
		expect(steps.at(-1)?.rule).toBe('substitute-bounds');
	});

	it('aucune étape « Valeur » ne recopie sa ligne de départ', () => {
		for (const [f, a, b] of [
			['ax', '0', '2'],
			['2x', 'a', 'b'],
			['\\frac{1}{x}', '2', '3'],
			['x^2', '0', '1']
		]) {
			for (const step of definite(f, a, b).steps.filter((s) => s.rule === 'simplify-bounds-result'))
				expect(toLatex(step.after)).not.toBe(toLatex(step.before));
		}
	});
});

describe('V271 : f non définie sur une partie de l’intervalle', () => {
	const integral = (f: string, a: string, b: string) =>
		integrateDefinite(parseLatex(f), parseLatex(a), parseLatex(b), { variable: 'x' });

	it.each([
		['\\frac{1}{x^{0.4}}', '-1', '1'],
		['\\frac{1}{x^{0.4}}', '-2', '-1'],
		['\\frac{1}{x^{0.4}}', '1', '-1'],
		['\\ln(x)-\\ln(x)', '-1', '1']
	])('∫ %s de %s à %s : refus', (f, a, b) => {
		const result = integral(f, a, b);
		expect(result.value).toBeNull();
		expect(result.error).toContain("L'intégrale diverge ou n'est pas définie sur");
	});

	it.each([
		['\\frac{1}{x^{0.4}}', '0', '1', '5/3'],
		['\\frac{1}{\\sqrt{x}}', '0', '1', '2'],
		['\\ln(x)', '0', '1', '-1'],
		['x^{\\frac{1}{3}}', '-1', '1', '0'],
		['x^{-\\frac{2}{3}}', '-1', '1', '6'],
		['\\frac{1}{x^{\\frac{1}{3}}}', '-8', '-1', '-9/2']
	])('∫ %s de %s à %s = %s : inchangé', (f, a, b, expected) => {
		expect(toCustom(integral(f, a, b).value!)).toBe(expected);
	});
});
