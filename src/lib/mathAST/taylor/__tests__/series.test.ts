/** Les coefficients calculés sur les séries redonnent les dérivées chiffrées au point (V325). */

import { describe, it, expect } from 'vitest';
import type { MathNode } from '../../types';
import { parse } from '../../cli/core/pipeline';
import { differentiate } from '../../differentiation';
import { evaluateNodeToApproximatedNumber } from '../../eval/evaluate';
import { substitute } from '../../eval/substitute';
import { opposite, number } from '../../factory';
import { seriesCoefficients } from '../series';

const ORDER = 4;

function read(input: string): MathNode {
	const { ast } = parse(input);
	if (!ast) throw new Error(`illisible : ${input}`);
	return ast;
}

function seriesAt(input: string, center: number) {
	const node = number(String(Math.abs(center)));
	return seriesCoefficients(read(input), 'x', center < 0 ? opposite(node) : node, ORDER);
}

describe('seriesCoefficients', () => {
	it.each([
		['x^3-2x+1', 2],
		['(x^2-1)^3', 1],
		['x^(-2)', 3],
		['-1/(x+2)', 1],
		['sqrt(x^2+3)', 1],
		['x^(2/3)', 8],
		['x^(2/3)', -8],
		['x^(-1/3)', -1],
		['x^(sqrt(2))', 2],
		['2^x', 1],
		['x^x', 2],
		['(1+x)^(1/x)', 1],
		['exp(-x^2)', 1],
		['ln(1+x^2)', 1],
		['x ln(x)', 2],
		['sin(x)^2', 1],
		['sin^3(x)', 1],
		['cos(3x+1)', -2],
		['tan(2x)', 1],
		['sinh(x)', 1],
		['cosh(x^2)', 1],
		['tanh(x)', 1],
		['arctan(x^2)', 1],
		['arcsin(x/2)', 1],
		['arccos(x/3)', 1],
		['e^(sin(x))/x', 1]
	])('%s en %d', (input, center) => {
		const series = seriesAt(input, center);
		expect(series).not.toBeNull();
		let derivative = read(input);
		let factorial = 1;
		for (let n = 0; n <= ORDER; n++) {
			if (n > 0) {
				derivative = differentiate(derivative, { variable: 'x', simplify: true });
				factorial *= n;
			}
			const expected = evaluateNodeToApproximatedNumber(substitute(derivative, { x: center }));
			const actual = evaluateNodeToApproximatedNumber(series![n]) * factorial;
			expect(Math.abs(actual - expected), `degré ${n}`).toBeLessThan(
				1e-8 * Math.max(1, Math.abs(expected))
			);
		}
	});

	it.each([
		['sqrt(x)', 0],
		['ln(x)', 0],
		['1/x', 0],
		['sqrt(x)', -1],
		['|x|', 0]
	])('%s en %d : pas de série', (input, center) => {
		expect(seriesAt(input, center)).toBeNull();
	});
});
