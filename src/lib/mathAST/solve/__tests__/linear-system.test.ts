/**
 * Le solveur des systèmes de deux équations du premier degré à deux inconnues
 * (K9b du chantier `calculatrice`). Entrées PARSÉES, coefficients ≠ 1.
 */
import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { isRelation } from '../../guards';
import { computeNumericValue } from '../../eval/numeric-value';
import { toLatex } from '../../latex-generator';
import type { RelationNode } from '../../types';
import { linearCoefficientsOf, solveLinearSystem } from '../linear-system';

function relation(latex: string): RelationNode {
	const read = parseLatex(latex);
	if (!isRelation(read)) throw new Error(`pas une relation : ${latex}`);
	return read;
}

function system(first: string, second: string) {
	return solveLinearSystem([relation(first), relation(second)], ['x', 'y']);
}

describe('linearCoefficientsOf : a·x + b·y + c = 0', () => {
	it('lit les coefficients, inconnues des deux côtés', () => {
		const coefficients = linearCoefficientsOf(relation('3x - 2 = 5y + 1'), ['x', 'y']);
		expect(coefficients).not.toBeNull();
		const values = coefficients && [coefficients.a, coefficients.b, coefficients.c];
		expect(values?.map((node) => computeNumericValue(node))).toEqual([3, -5, -3]);
	});

	it('développe les parenthèses', () => {
		const coefficients = linearCoefficientsOf(relation('2(x + 3y) = 4'), ['x', 'y']);
		const values = coefficients && [coefficients.a, coefficients.b, coefficients.c];
		expect(values?.map((node) => computeNumericValue(node))).toEqual([2, 6, -4]);
	});

	it.each([['xy = 6'], ['x^2 + y = 1'], ['\\frac{1}{x} + y = 2'], ['\\sqrt{x} + y = 1']])(
		'refuse ce qui n’est pas du premier degré : %s',
		(latex) => {
			expect(linearCoefficientsOf(relation(latex), ['x', 'y'])).toBeNull();
		}
	);
});

describe('solveLinearSystem', () => {
	it('un couple', () => {
		const result = system('2x + y = 5', 'x - y = 1');
		expect(result.kind).toBe('unique');
		if (result.kind !== 'unique') return;
		expect(result.couple.map((node) => toLatex(node))).toEqual(['2', '1']);
	});

	it('un couple fractionnaire, exact', () => {
		const result = system('x + y = 2', 'x - 2y = 3');
		if (result.kind !== 'unique') throw new Error(result.kind);
		expect(result.couple.map((node) => computeNumericValue(node))).toEqual([7 / 3, -1 / 3]);
	});

	it('aucune solution', () => {
		expect(system('x + y = 1', 'x + y = 2').kind).toBe('none');
	});

	it('une infinité : y en fonction de x', () => {
		const result = system('3x + y = 1', '6x + 2y = 2');
		if (result.kind !== 'line') throw new Error(result.kind);
		expect(result.free).toBe('x');
		expect(toLatex(result.couple[0])).toBe('x');
		expect(toLatex(result.couple[1])).toBe('1 - 3 x');
	});

	it('une infinité où y est libre', () => {
		const result = system('2x + 0y = 2', '3x = 3');
		if (result.kind !== 'line') throw new Error(result.kind);
		expect(result.free).toBe('y');
		expect(result.couple.map((node) => toLatex(node))).toEqual(['1', 'y']);
	});

	it('pas du premier degré', () => {
		expect(system('x + y = 5', 'xy = 6').kind).toBe('not-linear');
	});
});
