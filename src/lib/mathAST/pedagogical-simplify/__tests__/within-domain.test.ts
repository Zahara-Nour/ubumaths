/** Ne pas ouvrir `ln(x²)` en `2 ln(x)` quand le domaine y perd (écart V399). */

import { describe, it, expect } from 'vitest';
import type { MathNode } from '../../types';
import { parse } from '../../cli/core/pipeline';
import { toCustom } from '../../custom-generator';
import { differentiate } from '../../differentiation';
import { finalDerivative } from '../../pedagogical-differentiation/final-form';
import { reducedDerivative } from '../../variations/display';
import { rewriteWithinDomain } from '../within-domain';

function read(input: string): MathNode {
	const { ast } = parse(input);
	if (!ast) throw new Error(`illisible : ${input}`);
	return ast;
}

function rewritten(input: string, domain: readonly string[] = []): string {
	const options = { toward: 'cleanest', schoolLevel: 'lycee' } as const;
	return toCustom(rewriteWithinDomain(read(input), options, domain.map(read)).result);
}

describe('rewriteWithinDomain', () => {
	it('ln(x²) reste, ln(x³) s’ouvre', () => {
		expect(rewritten('ln(x^2)+2')).toBe('ln(x^2)+2');
		expect(rewritten('ln(x^3)+2')).toBe('3ln(x)+2');
	});

	it('ln(x²) s’ouvre quand x > 0 est déjà acquis', () => {
		expect(rewritten('ln(x^2)+2', ['ln(x)'])).toBe('2ln(x)+2');
	});
});

describe('dérivée d’une fonction avec ln(x²)', () => {
	it.each([
		['x ln(x^2)', 'ln(x^2)+2'],
		['(x^2)^x', '(x^2)^x(ln(x^2)+2)'],
		['x ln(x)', 'ln(x)+1'],
		['ln(e^(2x))ln(x^2)', '2ln(x^2)+4']
	])('%s', (input, expected) => {
		const f = read(input);
		const derivative = differentiate(f, { variable: 'x', simplify: true });
		expect(toCustom(finalDerivative(derivative, f))).toBe(expected);
		expect(toCustom(reducedDerivative(derivative, f))).toBe(expected);
	});
});
