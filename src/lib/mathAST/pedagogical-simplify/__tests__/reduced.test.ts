/**
 * `reduced` : la valeur montrée par un calcul interne (refus, appel remplacé,
 * exposant, coefficient de Taylor), réduite par le moteur pédagogique sans
 * changer le domaine (chantier fusion-moteurs, § 3.4).
 */

import { describe, expect, it } from 'vitest';
import { parse } from '../../cli/core/pipeline';
import { toCustom } from '../../custom-generator';
import type { MathNode } from '../../types';
import { reduced, reducedUnderCondition } from '../reduced';

function ast(input: string): MathNode {
	const parsed = parse(input);
	if (parsed.ast === undefined || parsed.ast === null) throw new Error(`illisible : ${input}`);
	return parsed.ast;
}

describe('reduced', () => {
	it.each([
		['a-1+1', 'a'],
		['2^2+1', '5'],
		['1/3+1/6', '1/2'],
		['2(x+3)', '2(x+3)'],
		['ln(a*(-1))', 'ln(-a)'],
		// Les morceaux sans lettre sont calculés (revue de la PR 2)
		['exp(0)', '1'],
		['ln(1+0)', '0'],
		['exp(2-2)', '1'],
		['exp(0)+a', 'a+1'],
		['a^{2+1}', 'a^3'],
		['cos(0)^2+sin(0)a', '1']
	])('%s → %s', (input, expected) => {
		expect(toCustom(reduced(ast(input)))).toBe(expected);
	});

	it('garde le domaine : ln(−2a) ne devient pas ln a + ln(−2)', () => {
		expect(toCustom(reduced(ast('ln(-2a)')))).toBe('ln(-2a)');
	});

	it('garde le domaine : a/a reste', () => {
		expect(toCustom(reduced(ast('a/a')))).toBe('a/a');
	});
});

describe('reducedUnderCondition', () => {
	it.each([
		['a/a', '1'],
		['a^2/(2a^2)', '1/2'],
		['ln(a*(-1))', 'ln(-a)']
	])('%s → %s', (input, expected) => {
		expect(toCustom(reducedUnderCondition(ast(input)))).toBe(expected);
	});
});
