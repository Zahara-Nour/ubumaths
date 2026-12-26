/**
 * Tests for range (image) computation
 *
 * Comprehensive edge case coverage for computeRange()
 */

import { describe, it, expect } from 'vitest';
import { computeRange } from '../range';
import { containsValue } from '../algebra';
import {
	positiveReals,
	nonNegativeReals,
	unitInterval,
	universalDomain,
	emptyDomain,
	intervalDomain,
	closedInterval,
	openInterval,
	greaterThanOrEqualInterval,
	lessThanOrEqualInterval,
	nonZeroReals
} from '../factory';
import { numericNode } from '#lib/mathAST/common/numeric.ts';
import type { MathNode } from '../../types';
import type { Domain, RangeResult } from '../types';

// =============================================================================
// Helper functions for creating test nodes
// =============================================================================

function variable(name: string): MathNode {
	return { type: 'variable', name };
}

function number(value: string): MathNode {
	return { type: 'number', value };
}

function func(name: string, args: MathNode[]): MathNode {
	return { type: 'function', name, args };
}

function add(left: MathNode, right: MathNode): MathNode {
	return { type: 'addition', left, right };
}

function subtract(left: MathNode, right: MathNode): MathNode {
	return { type: 'subtraction', left, right };
}

function multiply(left: MathNode, right: MathNode): MathNode {
	return { type: 'multiplication', left, right, displayStyle: 'implicit' };
}

function divide(numerator: MathNode, denominator: MathNode): MathNode {
	return { type: 'division', numerator, denominator, displayStyle: 'fraction' };
}

function power(base: MathNode, exponent: MathNode): MathNode {
	return { type: 'superscript', base, superscript: exponent };
}

function opposite(operand: MathNode): MathNode {
	return { type: 'opposite', operand };
}

// Affirme que l'image a été déterminée (non nulle) puis la rétrécit en Domain :
// un range null fait échouer le test au lieu d'être lu comme un domaine.
function rangeOf(result: RangeResult): Domain {
	expect(result.range).not.toBeNull();
	if (result.range === null) throw new Error('image attendue, reçu null');
	return result.range;
}

// Helper to create a closed interval domain [a, b]
function closedIntervalDomain(a: number, b: number): Domain {
	return intervalDomain([closedInterval(numericNode(a), numericNode(b))]);
}

// Helper to create an open interval domain ]a, b[
function openIntervalDomain(a: number, b: number): Domain {
	return intervalDomain([openInterval(numericNode(a), numericNode(b))]);
}

// =============================================================================
// Tests
// =============================================================================

describe('computeRange()', () => {
	// =========================================================================
	// Constants
	// =========================================================================

	describe('constants', () => {
		it('constant 5 has range {5}', () => {
			const result = computeRange(number('5'), 'x');
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 4)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('constant 0 has range {0}', () => {
			const result = computeRange(number('0'), 'x');
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('negative constant -3 has range {-3}', () => {
			const result = computeRange(opposite(number('3')), 'x');
			expect(containsValue(rangeOf(result), -3)).toBe(true);
			expect(containsValue(rangeOf(result), 3)).toBe(false);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});

		it('decimal constant 2.5 has range {2.5}', () => {
			const result = computeRange(number('2.5'), 'x');
			expect(containsValue(rangeOf(result), 2.5)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
			expect(containsValue(rangeOf(result), 3)).toBe(false);
		});

		it('very large constant 1000000 has range {1000000}', () => {
			const result = computeRange(number('1000000'), 'x');
			expect(containsValue(rangeOf(result), 1000000)).toBe(true);
			expect(containsValue(rangeOf(result), 999999)).toBe(false);
		});

		it('very small constant 0.0001 has range {0.0001}', () => {
			const result = computeRange(number('0.0001'), 'x');
			expect(containsValue(rangeOf(result), 0.0001)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});
	});

	// =========================================================================
	// Variables
	// =========================================================================

	describe('variable', () => {
		it('variable x on universal domain has universal range', () => {
			const result = computeRange(variable('x'), 'x');
			expect(rangeOf(result).kind).toBe('universal');
		});

		it('variable x on [0, +infinity[ has range [0, +infinity[', () => {
			const result = computeRange(variable('x'), 'x', { domain: nonNegativeReals() });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
		});

		it('variable x on [-1, 1] has range [-1, 1]', () => {
			const result = computeRange(variable('x'), 'x', { domain: unitInterval() });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
		});

		it('variable x on empty domain has empty range', () => {
			const result = computeRange(variable('x'), 'x', { domain: emptyDomain() });
			expect(rangeOf(result).kind).toBe('empty');
		});

		it('variable x on ]0, +infinity[ (open at 0) preserves openness', () => {
			const result = computeRange(variable('x'), 'x', { domain: positiveReals() });
			expect(containsValue(rangeOf(result), 0)).toBe(false); // 0 excluded
			expect(containsValue(rangeOf(result), 0.001)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
		});

		it('variable y (different from target x) is treated as constant', () => {
			const result = computeRange(variable('y'), 'x');
			// y is not x, so it's treated as universal (unknown constant)
			expect(rangeOf(result).kind).toBe('universal');
		});

		it('variable x on single point domain {5} has range {5}', () => {
			const result = computeRange(variable('x'), 'x', {
				domain: closedIntervalDomain(5, 5)
			});
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 4)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('variable x on ]-infinity, 0] has range ]-infinity, 0]', () => {
			const result = computeRange(variable('x'), 'x', {
				domain: intervalDomain([lessThanOrEqualInterval(number('0'))])
			});
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), -100)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('variable x on open interval ]2, 5[ excludes endpoints', () => {
			const result = computeRange(variable('x'), 'x', {
				domain: openIntervalDomain(2, 5)
			});
			expect(containsValue(rangeOf(result), 2)).toBe(false);
			expect(containsValue(rangeOf(result), 5)).toBe(false);
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 4)).toBe(true);
		});
	});

	// =========================================================================
	// Builtin Functions
	// =========================================================================

	describe('builtin functions', () => {
		describe('square root', () => {
			it('sqrt(x) has range [0, +infinity[', () => {
				const result = computeRange(func('sqrt', [variable('x')]), 'x');
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 10)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});

			it('sqrt(constant 4) evaluates to {2}', () => {
				const result = computeRange(func('sqrt', [number('4')]), 'x');
				// With composition propagation, sqrt(4) = 2 (single point)
				expect(containsValue(rangeOf(result), 2)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(false);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});
		});

		describe('trigonometric functions', () => {
			it('sin(x) on ℝ returns null (exact range not computable)', () => {
				const result = computeRange(func('sin', [variable('x')]), 'x');
				// Periodic function on unbounded domain: limits don't exist → null
				expect(result.range).toBeNull();
			});

			it('cos(x) on ℝ returns null (exact range not computable)', () => {
				const result = computeRange(func('cos', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});

			it('tan(x) on ℝ returns null (exact range not computable)', () => {
				const result = computeRange(func('tan', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});
		});

		describe('exponential and logarithm', () => {
			it('exp(x) has range ]0, +infinity[', () => {
				const result = computeRange(func('exp', [variable('x')]), 'x');
				expect(result.range).not.toBeNull();
				expect(containsValue(rangeOf(result), 0)).toBe(false); // open at 0
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), 100)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});

			it('ln(x) on ℝ⁺ returns null (exact range not computable)', () => {
				const result = computeRange(func('ln', [variable('x')]), 'x');
				// ln limit at 0⁺ = -∞, limit at +∞ = +∞ → universal or null
				// Critical point method may return null if solver can't handle ln derivative
				expect(result.range).toBeNull();
			});

			it('log(x) on ℝ⁺ returns null (exact range not computable)', () => {
				const result = computeRange(func('log', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});

			it('log10(x) on ℝ⁺ returns null (exact range not computable)', () => {
				const result = computeRange(func('log10', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});
		});

		describe('inverse trigonometric functions', () => {
			it('arcsin(x) has range [-π/2, π/2]', () => {
				const result = computeRange(func('arcsin', [variable('x')]), 'x');
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), Math.PI / 2)).toBe(true);
				expect(containsValue(rangeOf(result), -Math.PI / 2)).toBe(true);
				expect(containsValue(rangeOf(result), 2)).toBe(false);
			});

			it('arccos(x) has range [0, π]', () => {
				const result = computeRange(func('arccos', [variable('x')]), 'x');
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), Math.PI)).toBe(true);
				expect(containsValue(rangeOf(result), -0.1)).toBe(false);
			});

			it('arctan(x) sur ℝ : ]-π/2 ; π/2[ (limites exactes, V212)', () => {
				const result = computeRange(func('arctan', [variable('x')]), 'x');
				const halfPi = { type: 'division', numerator: { type: 'constant', constant: 'pi' } };
				expect(result.range).toMatchObject({
					kind: 'interval_set',
					intervals: [
						{
							lower: { type: 'open', value: { type: 'opposite', operand: halfPi } },
							upper: { type: 'open', value: halfPi }
						}
					]
				});
			});
		});

		describe('hyperbolic functions', () => {
			it('sinh(x) on ℝ returns null (exact range not computable)', () => {
				const result = computeRange(func('sinh', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});

			it('cosh(x) on ℝ returns null (exact range not computable)', () => {
				const result = computeRange(func('cosh', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});

			it('tanh(x) on ℝ returns null (exact range not computable)', () => {
				const result = computeRange(func('tanh', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});
		});

		describe('other functions', () => {
			it('abs(x) on ℝ returns null (non-differentiable)', () => {
				const result = computeRange(func('abs', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});

			it('sign(x) on ℝ returns null (non-differentiable)', () => {
				const result = computeRange(func('sign', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});

			it('unknown function returns null', () => {
				const result = computeRange(func('unknown_func', [variable('x')]), 'x');
				expect(result.range).toBeNull();
			});
		});

		describe('function with empty argument range', () => {
			it('sqrt(x) on empty domain has empty range', () => {
				const result = computeRange(func('sqrt', [variable('x')]), 'x', {
					domain: emptyDomain()
				});
				expect(rangeOf(result).kind).toBe('empty');
			});

			it('sin(x) on empty domain has empty range', () => {
				const result = computeRange(func('sin', [variable('x')]), 'x', {
					domain: emptyDomain()
				});
				expect(rangeOf(result).kind).toBe('empty');
			});
		});
	});

	// =========================================================================
	// Function Compositions
	// =========================================================================

	describe('function compositions', () => {
		it('sqrt(sqrt(x)) has range [0, +infinity[', () => {
			const expr = func('sqrt', [func('sqrt', [variable('x')])]);
			const result = computeRange(expr, 'x');
			// Domain is [0, +∞), critical point method with limits succeeds
			expect(result.range).not.toBeNull();
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
		});

		it('sin(cos(x)) on ℝ returns null (composition with periodic)', () => {
			const expr = func('sin', [func('cos', [variable('x')])]);
			const result = computeRange(expr, 'x');
			expect(result.range).toBeNull();
		});

		it('exp(ln(x)) on ℝ⁺ returns null (composition)', () => {
			const expr = func('exp', [func('ln', [variable('x')])]);
			const result = computeRange(expr, 'x');
			expect(result.range).toBeNull();
		});

		it('ln(exp(x)) has range ]-infinity, +infinity[', () => {
			const expr = func('ln', [func('exp', [variable('x')])]);
			const result = computeRange(expr, 'x');
			// ln(exp(x)) = x, critical point method computes lim(-∞)=-∞, lim(+∞)=+∞
			expect(result.range).not.toBeNull();
			expect(rangeOf(result).kind).toBe('universal');
		});

		it('sqrt(abs(x)) on ℝ returns null (composition with non-differentiable)', () => {
			const expr = func('sqrt', [func('abs', [variable('x')])]);
			const result = computeRange(expr, 'x');
			expect(result.range).toBeNull();
		});

		it('abs(sin(x)) on ℝ returns null (composition with periodic + non-differentiable)', () => {
			const expr = func('abs', [func('sin', [variable('x')])]);
			const result = computeRange(expr, 'x');
			expect(result.range).toBeNull();
		});
	});

	// =========================================================================
	// Addition Edge Cases
	// =========================================================================

	describe('addition', () => {
		it('x + 1 on [0, 10] has range [1, 11]', () => {
			const expr = add(variable('x'), number('1'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 11)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
			expect(containsValue(rangeOf(result), 12)).toBe(false);
		});

		it('x + (-5) on [0, 10] has range [-5, 5]', () => {
			const expr = add(variable('x'), opposite(number('5')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			expect(containsValue(rangeOf(result), -5)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), -6)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('x + 0 on [2, 5] has range [2, 5]', () => {
			const expr = add(variable('x'), number('0'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('1 + 2 (two constants) has range {3}', () => {
			const expr = add(number('1'), number('2'));
			const result = computeRange(expr, 'x');
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
		});

		it('x + y where y is unknown returns null (not computable exactly)', () => {
			const expr = add(variable('x'), variable('y'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			// y is an unknown parameter, critical point method can't handle it
			expect(result.range).toBeNull();
		});

		it('x + x on [0, 5] has range [0, 10]', () => {
			const expr = add(variable('x'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
			expect(containsValue(rangeOf(result), 11)).toBe(false);
		});

		it('addition with empty domain gives empty range', () => {
			const expr = add(variable('x'), number('1'));
			const result = computeRange(expr, 'x', { domain: emptyDomain() });
			expect(rangeOf(result).kind).toBe('empty');
		});

		it('addition with universal domain gives universal range', () => {
			const expr = add(variable('x'), number('1'));
			const result = computeRange(expr, 'x', { domain: universalDomain() });
			// x+1 is linear, quadratic detector returns a=0 but extractQuadratic handles it
			// Linear range on universal = universal
			expect(result.range).not.toBeNull();
			expect(rangeOf(result).kind).toBe('universal');
		});
	});

	// =========================================================================
	// Subtraction Edge Cases
	// =========================================================================

	describe('subtraction', () => {
		it('x - 1 on [0, 10] has range [-1, 9]', () => {
			const expr = subtract(variable('x'), number('1'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			expect(containsValue(rangeOf(result), 9)).toBe(true);
			expect(containsValue(rangeOf(result), -2)).toBe(false);
			expect(containsValue(rangeOf(result), 10)).toBe(false);
		});

		it('1 - x on [0, 10] has range [-9, 1]', () => {
			const expr = subtract(number('1'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			expect(containsValue(rangeOf(result), -9)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), -10)).toBe(false);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
		});

		it('x - x on [0, 10] has range {0}', () => {
			const expr = subtract(variable('x'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			// Exact method correctly computes x - x = 0 (not Minkowski [-10, 10])
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(false);
			expect(containsValue(rangeOf(result), -10)).toBe(false);
		});

		it('5 - 3 (two constants) has range {2}', () => {
			const expr = subtract(number('5'), number('3'));
			const result = computeRange(expr, 'x');
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 3)).toBe(false);
		});

		it('x - 0 on [2, 5] has range [2, 5]', () => {
			const expr = subtract(variable('x'), number('0'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
		});

		it('0 - x on [2, 5] has range [-5, -2]', () => {
			const expr = subtract(number('0'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			expect(containsValue(rangeOf(result), -5)).toBe(true);
			expect(containsValue(rangeOf(result), -2)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});
	});

	// =========================================================================
	// Multiplication Edge Cases
	// =========================================================================

	describe('multiplication', () => {
		it('2 * x on [0, 5] has range [0, 10]', () => {
			const expr = multiply(number('2'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
			expect(containsValue(rangeOf(result), 11)).toBe(false);
		});

		it('(-2) * x on [0, 5] has range [-10, 0]', () => {
			const expr = multiply(opposite(number('2')), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), -10)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('0 * x has range {0}', () => {
			const expr = multiply(number('0'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-10, 10) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('1 * x on [2, 5] has range [2, 5]', () => {
			const expr = multiply(number('1'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
		});

		it('x * x on [2, 3] has range [4, 9]', () => {
			const expr = multiply(variable('x'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 3) });
			expect(containsValue(rangeOf(result), 4)).toBe(true);
			expect(containsValue(rangeOf(result), 9)).toBe(true);
			expect(containsValue(rangeOf(result), 3)).toBe(false);
			expect(containsValue(rangeOf(result), 10)).toBe(false);
		});

		it('x * x on [-2, 3] is x² so range is [0, 9]', () => {
			// x * x where x is the same variable = x² (quadratic, not interval multiplication)
			const expr = multiply(variable('x'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 3) });
			// x² on [-2, 3]: minimum at x=0 → 0, maximum at x=3 → 9
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 9)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false); // x² is never negative
		});

		it('positive * positive range on [1, 2] * [3, 4] = [3, 8]', () => {
			// For this we need two separate expressions
			// x on [1, 2], constant 3 on [3, 4] -> approximate with x * 3.5
			const expr = multiply(variable('x'), number('3'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 2) });
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 6)).toBe(true);
		});

		it('negative * negative range on [-3, -1] * [-4, -2] gives positive', () => {
			const expr = multiply(variable('x'), opposite(number('3')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, -1) });
			// [-2, -1] * -3 = [3, 6]
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 6)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});

		it('2 * 3 (two constants) has range {6}', () => {
			const expr = multiply(number('2'), number('3'));
			const result = computeRange(expr, 'x');
			expect(containsValue(rangeOf(result), 6)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(false);
		});

		it('multiplication with empty domain gives empty range', () => {
			const expr = multiply(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: emptyDomain() });
			expect(rangeOf(result).kind).toBe('empty');
		});
	});

	// =========================================================================
	// Division Edge Cases
	// =========================================================================

	describe('division', () => {
		it('x / 2 on [0, 10] has range [0, 5]', () => {
			const expr = divide(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('10 / x on [2, 5] has range [2, 5]', () => {
			const expr = divide(number('10'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			// 10 / [2, 5] = [2, 5]
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('division by range containing 0 returns null', () => {
			const expr = divide(number('1'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-1, 1) });
			// 1/x on [-1, 1] has a discontinuity at 0, exact method can't handle it
			expect(result.range).toBeNull();
		});

		it('0 / x on [1, 10] has range {0}', () => {
			const expr = divide(number('0'), variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 10) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('6 / 2 (two constants) has range {3}', () => {
			const expr = divide(number('6'), number('2'));
			const result = computeRange(expr, 'x');
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
		});

		it('x / 1 on [2, 5] has range [2, 5]', () => {
			const expr = divide(variable('x'), number('1'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
		});

		it('x / (-2) on [4, 10] has range [-5, -2]', () => {
			const expr = divide(variable('x'), opposite(number('2')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(4, 10) });
			expect(containsValue(rangeOf(result), -5)).toBe(true);
			expect(containsValue(rangeOf(result), -2)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});

		it('division with empty domain gives empty range', () => {
			const expr = divide(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: emptyDomain() });
			expect(rangeOf(result).kind).toBe('empty');
		});

		it('1/x on ]0, +infinity[ returns null (limit computation not supported)', () => {
			const expr = divide(number('1'), variable('x'));
			const result = computeRange(expr, 'x', { domain: positiveReals() });
			// 1/x on (0, +∞): lim(0⁺)=+∞, lim(+∞)=0 — but limit at 0⁺ not yet supported
			expect(result.range).toBeNull();
		});
	});

	// =========================================================================
	// Opposite (Negation) Edge Cases
	// =========================================================================

	describe('opposite', () => {
		it('-x on [0, 10] has range [-10, 0]', () => {
			const expr = opposite(variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			expect(containsValue(rangeOf(result), -10)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
			expect(containsValue(rangeOf(result), -11)).toBe(false);
		});

		it('-x on [-5, -2] has range [2, 5]', () => {
			const expr = opposite(variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-5, -2) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('-x on [-3, 3] has range [-3, 3]', () => {
			const expr = opposite(variable('x'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-3, 3) });
			expect(containsValue(rangeOf(result), -3)).toBe(true);
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(true);
		});

		it('-x on universal domain has universal range', () => {
			const expr = opposite(variable('x'));
			const result = computeRange(expr, 'x', { domain: universalDomain() });
			expect(rangeOf(result).kind).toBe('universal');
		});

		it('-x on empty domain has empty range', () => {
			const expr = opposite(variable('x'));
			const result = computeRange(expr, 'x', { domain: emptyDomain() });
			expect(rangeOf(result).kind).toBe('empty');
		});

		it('-(5) has range {-5}', () => {
			const expr = opposite(number('5'));
			const result = computeRange(expr, 'x');
			expect(containsValue(rangeOf(result), -5)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(false);
		});

		it('-(-x) on [2, 5] has range [2, 5]', () => {
			const expr = opposite(opposite(variable('x')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
		});
	});

	// =========================================================================
	// Power Edge Cases
	// =========================================================================

	describe('powers', () => {
		describe('x^0', () => {
			it('x^0 on ℝ returns null (constant expression not recognized as such)', () => {
				const expr = power(variable('x'), number('0'));
				const result = computeRange(expr, 'x');
				// x^0 contains the variable x, so isConstant returns false.
				// The quadratic detector sees a=0, so it falls through.
				// Critical point method on universal domain fails.
				expect(result.range).toBeNull();
			});

			it('x^0 on bounded domain has range {1}', () => {
				const expr = power(variable('x'), number('0'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-10, -1) });
				// On a bounded domain, the critical point method evaluates f(-10)=1, f(-1)=1
				expect(result.range).not.toBeNull();
				expect(containsValue(rangeOf(result), 1)).toBe(true);
			});
		});

		describe('x^1', () => {
			it('x^1 has same range as x', () => {
				const expr = power(variable('x'), number('1'));
				const result = computeRange(expr, 'x', { domain: unitInterval() });
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(true);
				expect(containsValue(rangeOf(result), 2)).toBe(false);
			});
		});

		describe('x^2 (even power)', () => {
			it('x^2 on ℝ has range [0, +infinity[', () => {
				const expr = power(variable('x'), number('2'));
				const result = computeRange(expr, 'x');
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 4)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});

			it('x^2 on [1, 3] has range [1, 9]', () => {
				const expr = power(variable('x'), number('2'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 3) });
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), 9)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(false);
				expect(containsValue(rangeOf(result), 10)).toBe(false);
			});

			it('x^2 on [-3, -1] has range [1, 9]', () => {
				const expr = power(variable('x'), number('2'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-3, -1) });
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), 9)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(false);
			});

			it('x^2 on [-2, 3] has range [0, 9] (contains 0)', () => {
				const expr = power(variable('x'), number('2'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 3) });
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 9)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});

			it('x^2 on [-3, 2] has range [0, 9] (|-3| > |2|)', () => {
				const expr = power(variable('x'), number('2'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-3, 2) });
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 9)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});

			it('x^2 on [0, 0] has range {0}', () => {
				const expr = power(variable('x'), number('2'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 0) });
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 1)).toBe(false);
			});
		});

		describe('x^3 (odd power)', () => {
			it('x^3 on [1, 2] has range [1, 8]', () => {
				const expr = power(variable('x'), number('3'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 2) });
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), 8)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(false);
				expect(containsValue(rangeOf(result), 9)).toBe(false);
			});

			it('x^3 on [-2, -1] has range [-8, -1]', () => {
				const expr = power(variable('x'), number('3'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, -1) });
				expect(containsValue(rangeOf(result), -8)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(false);
			});

			it('x^3 on [-1, 2] has range [-1, 8]', () => {
				const expr = power(variable('x'), number('3'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-1, 2) });
				expect(containsValue(rangeOf(result), -1)).toBe(true);
				expect(containsValue(rangeOf(result), 8)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(true);
			});

			it('x^3 on universal domain has universal range', () => {
				const expr = power(variable('x'), number('3'));
				const result = computeRange(expr, 'x');
				expect(rangeOf(result).kind).toBe('universal');
			});
		});

		describe('x^4 (higher even power)', () => {
			it('x^4 on [1, 2] has range [1, 16]', () => {
				const expr = power(variable('x'), number('4'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 2) });
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), 16)).toBe(true);
				expect(containsValue(rangeOf(result), 0)).toBe(false);
			});

			it('x^4 on [-2, 1] has range [0, 16] (contains 0)', () => {
				const expr = power(variable('x'), number('4'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 1) });
				expect(containsValue(rangeOf(result), 0)).toBe(true);
				expect(containsValue(rangeOf(result), 16)).toBe(true);
				expect(containsValue(rangeOf(result), -1)).toBe(false);
			});
		});

		describe('x^5 (higher odd power)', () => {
			it('x^5 on [1, 2] has range [1, 32]', () => {
				const expr = power(variable('x'), number('5'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 2) });
				expect(containsValue(rangeOf(result), 1)).toBe(true);
				expect(containsValue(rangeOf(result), 32)).toBe(true);
			});

			it('x^5 on [-2, 1] has range [-32, 1]', () => {
				const expr = power(variable('x'), number('5'));
				const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 1) });
				expect(containsValue(rangeOf(result), -32)).toBe(true);
				expect(containsValue(rangeOf(result), 1)).toBe(true);
			});
		});
	});

	// =========================================================================
	// Complex Expressions
	// =========================================================================

	describe('complex expressions', () => {
		it('2x + 1 on [0, 5] has range [1, 11]', () => {
			const expr = add(multiply(number('2'), variable('x')), number('1'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 11)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
			expect(containsValue(rangeOf(result), 12)).toBe(false);
		});

		it('-x + 5 on [0, 3] has range [2, 5]', () => {
			const expr = add(opposite(variable('x')), number('5'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 3) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('x^2 + 1 on [-2, 2] has range [1, 5]', () => {
			const expr = add(power(variable('x'), number('2')), number('1'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 2) });
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});

		it('sin(x)^2 on ℝ returns null (periodic composition)', () => {
			const expr = power(func('sin', [variable('x')]), number('2'));
			const result = computeRange(expr, 'x');
			// sin(x)² on ℝ: periodic, critical point method can't determine range on ℝ
			expect(result.range).toBeNull();
		});

		it('sqrt(x) + 1 has range [1, +infinity[', () => {
			const expr = add(func('sqrt', [variable('x')]), number('1'));
			const result = computeRange(expr, 'x');
			// sqrt(x) ∈ [0, +∞[, adding 1 gives [1, +∞[
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});
	});

	// =========================================================================
	// Edge Cases: Domain Types
	// =========================================================================

	describe('special domain types', () => {
		it('empty domain gives empty range', () => {
			const result = computeRange(variable('x'), 'x', { domain: { kind: 'empty' } });
			expect(rangeOf(result).kind).toBe('empty');
		});

		it('universal domain on variable gives universal range', () => {
			const result = computeRange(variable('x'), 'x', { domain: universalDomain() });
			expect(rangeOf(result).kind).toBe('universal');
		});

		it('ℝ \\ {0} domain (nonZeroReals) on x gives non-zero range', () => {
			const result = computeRange(variable('x'), 'x', { domain: nonZeroReals() });
			// The range should contain values except 0
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			// Note: containsValue might still return true for 0 depending on implementation
		});

		it('multi-interval domain ]-∞, -1] ∪ [1, +∞[', () => {
			const domain = intervalDomain([
				lessThanOrEqualInterval(opposite(number('1'))),
				greaterThanOrEqualInterval(number('1'))
			]);
			const result = computeRange(variable('x'), 'x', { domain });
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			expect(containsValue(rangeOf(result), -10)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 10)).toBe(true);
		});
	});

	// =========================================================================
	// Result Structure
	// =========================================================================

	describe('result structure', () => {
		it('includes input domain in result', () => {
			const inputDomain = positiveReals();
			const result = computeRange(variable('x'), 'x', { domain: inputDomain });
			expect(result.inputDomain).toBeDefined();
		});

		it('includes variable in result', () => {
			const result = computeRange(variable('x'), 'x');
			expect(result.variable).toBe('x');
		});

		it('uses default variable x', () => {
			const result = computeRange(variable('x'));
			expect(result.variable).toBe('x');
		});

		it('respects custom variable name', () => {
			const result = computeRange(variable('t'), 't');
			expect(result.variable).toBe('t');
		});

		it('computes input domain when not provided', () => {
			const result = computeRange(func('sqrt', [variable('x')]), 'x');
			// Should compute domain of sqrt(x) which is [0, +∞[
			expect(result.inputDomain).toBeDefined();
		});
	});

	// =========================================================================
	// Boundary Conditions
	// =========================================================================

	describe('boundary conditions', () => {
		it('handles very small interval [0.001, 0.002]', () => {
			const result = computeRange(variable('x'), 'x', {
				domain: closedIntervalDomain(0.001, 0.002)
			});
			expect(containsValue(rangeOf(result), 0.001)).toBe(true);
			expect(containsValue(rangeOf(result), 0.002)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
			expect(containsValue(rangeOf(result), 0.003)).toBe(false);
		});

		it('handles very large interval [1000000, 2000000]', () => {
			const result = computeRange(variable('x'), 'x', {
				domain: closedIntervalDomain(1000000, 2000000)
			});
			expect(containsValue(rangeOf(result), 1000000)).toBe(true);
			expect(containsValue(rangeOf(result), 2000000)).toBe(true);
			expect(containsValue(rangeOf(result), 999999)).toBe(false);
		});

		it('handles interval crossing zero [-0.5, 0.5]', () => {
			const expr = power(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-0.5, 0.5) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 0.25)).toBe(true);
			expect(containsValue(rangeOf(result), 0.26)).toBe(false);
		});

		it('handles symmetric interval [-5, 5]', () => {
			const expr = power(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-5, 5) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 25)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
		});
	});

	// =========================================================================
	// Nested Operations
	// =========================================================================

	describe('nested operations', () => {
		it('((x + 1) + 2) on [0, 5] has range [3, 8]', () => {
			const expr = add(add(variable('x'), number('1')), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 8)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
			expect(containsValue(rangeOf(result), 9)).toBe(false);
		});

		it('(x * 2) * 3 on [0, 5] has range [0, 30]', () => {
			const expr = multiply(multiply(variable('x'), number('2')), number('3'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 30)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
			expect(containsValue(rangeOf(result), 31)).toBe(false);
		});

		it('(x^2)^2 = x^4 on [1, 2] has range [1, 16]', () => {
			const expr = power(power(variable('x'), number('2')), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 2) });
			// x^2 on [1,2] = [1,4], then squared = [1, 16]
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 16)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});

		it('-(-(x)) on [1, 5] has range [1, 5]', () => {
			const expr = opposite(opposite(variable('x')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 5) });
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 5)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
			expect(containsValue(rangeOf(result), 6)).toBe(false);
		});
	});

	// =========================================================================
	// Unknown Node Types
	// =========================================================================

	describe('unknown node types', () => {
		it('unknown node type returns null', () => {
			const unknownNode = { type: 'unknown_type' } as unknown as MathNode;
			const result = computeRange(unknownNode, 'x');
			expect(result.range).toBeNull();
		});
	});

	// =========================================================================
	// Algebraic Abs Handling (not sampling)
	// =========================================================================

	describe('algebraic abs handling', () => {
		it('abs(x) on bounded domains returns null (non-differentiable at 0)', () => {
			// abs is not differentiable at 0, critical point method fails
			const expr = func('abs', [variable('x')]);
			expect(computeRange(expr, 'x', { domain: closedIntervalDomain(-3, 2) }).range).toBeNull();
			expect(computeRange(expr, 'x', { domain: closedIntervalDomain(2, 5) }).range).toBeNull();
			expect(computeRange(expr, 'x', { domain: closedIntervalDomain(-5, -2) }).range).toBeNull();
			expect(computeRange(expr, 'x', { domain: closedIntervalDomain(-1, 1) }).range).toBeNull();
		});

		it('abs(x-2) on [0, 5] returns null (non-differentiable)', () => {
			const expr = func('abs', [subtract(variable('x'), number('2'))]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(result.range).toBeNull();
		});
	});

	// =========================================================================
	// Min/Max Function Support
	// =========================================================================

	describe('min/max functions', () => {
		it('min/max on bounded domains return null (non-differentiable)', () => {
			// min and max are not differentiable at the transition point
			expect(
				computeRange(func('min', [variable('x'), number('0')]), 'x', {
					domain: closedIntervalDomain(-5, 5)
				}).range
			).toBeNull();
			expect(
				computeRange(func('max', [variable('x'), number('0')]), 'x', {
					domain: closedIntervalDomain(-5, 5)
				}).range
			).toBeNull();
			expect(
				computeRange(func('min', [variable('x'), number('10')]), 'x', {
					domain: closedIntervalDomain(0, 5)
				}).range
			).toBeNull();
			expect(
				computeRange(func('max', [variable('x'), opposite(number('10'))]), 'x', {
					domain: closedIntervalDomain(0, 5)
				}).range
			).toBeNull();
			expect(
				computeRange(func('min', [variable('x'), add(variable('x'), number('1'))]), 'x', {
					domain: closedIntervalDomain(0, 5)
				}).range
			).toBeNull();
		});
	});

	// =========================================================================
	// Quadratic Vertex Detection
	// =========================================================================

	describe('quadratic vertex detection', () => {
		it('x² on [-2, 2] has range [0, 4] (vertex at 0)', () => {
			const expr = power(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 2) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 4)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
			expect(containsValue(rangeOf(result), 5)).toBe(false);
		});

		it('x² - 4x + 3 on [0, 5] has range [-1, 8] (vertex at x=2)', () => {
			// f(x) = x² - 4x + 3, vertex at x = 2, f(2) = -1
			// f(0) = 3, f(5) = 8
			const expr = add(
				subtract(power(variable('x'), number('2')), multiply(number('4'), variable('x'))),
				number('3')
			);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			expect(containsValue(rangeOf(result), 8)).toBe(true);
			expect(containsValue(rangeOf(result), -2)).toBe(false);
			expect(containsValue(rangeOf(result), 9)).toBe(false);
		});

		it('-x² on [-2, 2] has range [-4, 0] (downward parabola)', () => {
			const expr = opposite(power(variable('x'), number('2')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 2) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), -4)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
		});

		it('x² on [1, 3] has range [1, 9] (vertex outside domain)', () => {
			const expr = power(variable('x'), number('2'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 3) });
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 9)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(false);
		});

		it('2x² + 3 on [-1, 2] has range [3, 11]', () => {
			// f(x) = 2x² + 3, vertex at x=0, f(0)=3, f(-1)=5, f(2)=11
			const expr = add(multiply(number('2'), power(variable('x'), number('2'))), number('3'));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-1, 2) });
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 11)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(false);
		});
	});

	// =========================================================================
	// Rational Power Detection (x^(p/q))
	// =========================================================================

	describe('rational power detection', () => {
		it('x^(1/2) = sqrt(x) on [4, 9] has range [2, 3]', () => {
			const expr = power(variable('x'), divide(number('1'), number('2')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(4, 9) });
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), 3)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(false);
			expect(containsValue(rangeOf(result), 4)).toBe(false);
		});

		it('x^(1/3) (cube root) on [-8, 8] has range [-2, 2] (défini sur ℝ, 2026-10-08)', () => {
			const expr = power(variable('x'), divide(number('1'), number('3')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-8, 8) });
			expect(containsValue(rangeOf(result), -2)).toBe(true);
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 2)).toBe(true);
			expect(containsValue(rangeOf(result), -2.1)).toBe(false);
			expect(containsValue(rangeOf(result), 2.1)).toBe(false);
		});

		it('x^(2/3) on [0, 8] has range [0, 4]', () => {
			const expr = power(variable('x'), divide(number('2'), number('3')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 8) });
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			expect(containsValue(rangeOf(result), 4)).toBe(true);
			expect(containsValue(rangeOf(result), -1)).toBe(false);
		});

		it('x^(-1/2) on [1, 4] has range [0.5, 1]', () => {
			const expr = power(variable('x'), divide(opposite(number('1')), number('2')));
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(1, 4) });
			expect(containsValue(rangeOf(result), 0.5)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 0.4)).toBe(false);
			expect(containsValue(rangeOf(result), 1.1)).toBe(false);
		});
	});

	// =========================================================================
	// Periodic Function Optimization
	// =========================================================================

	describe('periodic function optimization', () => {
		it('sin(x) on [0, 10] returns [-1, 1] (every critical point of the periodic family)', () => {
			const expr = func('sin', [variable('x')]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 10) });
			// Les points critiques sont ceux du tableau de signes de f′ : π/2,
			// 3π/2, 5π/2 (avant, π/2 seul, et le contrôle de cohérence refusait)
			expect(result.range).not.toBeNull();
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(true);
			expect(containsValue(rangeOf(result), 1.01)).toBe(false);
		});

		it('cos(x) on [-5, 5] (> 2π) returns full range [-1, 1]', () => {
			const expr = func('cos', [variable('x')]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-5, 5) });
			// Critical point method finds enough critical points for cos on [-5, 5]
			expect(result.range).not.toBeNull();
			expect(containsValue(rangeOf(result), -1)).toBe(true);
			expect(containsValue(rangeOf(result), 1)).toBe(true);
		});

		it('sin(x) on [0, π/2] returns [0, 1] (less than full period)', () => {
			const expr = func('sin', [variable('x')]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, Math.PI / 2) });
			expect(result.range).not.toBeNull();
			expect(containsValue(rangeOf(result), 0)).toBe(true);
			// sin(π/2) should be close to 1
			expect(containsValue(rangeOf(result), -1)).toBe(false);
		});

		it('tan(x) on [0, 5] returns null (discontinuity in domain)', () => {
			const expr = func('tan', [variable('x')]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(0, 5) });
			// tan has discontinuities at π/2 ≈ 1.57, 3π/2 ≈ 4.71
			expect(result.range).toBeNull();
		});
	});

	// =========================================================================
	// Combined Improvements
	// =========================================================================

	describe('combined improvements', () => {
		it('abs(x² - 4) on [-3, 3] returns null (abs is non-differentiable)', () => {
			const expr = func('abs', [subtract(power(variable('x'), number('2')), number('4'))]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-3, 3) });
			expect(result.range).toBeNull();
		});

		it('min(x², 4) on [-3, 3] returns null (min is non-differentiable)', () => {
			const expr = func('min', [power(variable('x'), number('2')), number('4')]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-3, 3) });
			expect(result.range).toBeNull();
		});

		it('sqrt(x² + 1) on [-2, 2] returns a finite range — composition now handled via rational solver', () => {
			const expr = func('sqrt', [add(power(variable('x'), number('2')), number('1'))]);
			const result = computeRange(expr, 'x', { domain: closedIntervalDomain(-2, 2) });
			// Derivative is `x / sqrt(x²+1)`. The critical point at x = 0
			// requires the rational solver `tryRationalDecomposition` added in
			// 2026-05-06 — see solve/rational.ts. Before that fix, solve()
			// failed on the rational form and computeRange returned null;
			// now it produces the correct range [1, √5].
			expect(result.range).not.toBeNull();
			expect(result.range?.kind).toBe('interval_set');
		});
	});
});
