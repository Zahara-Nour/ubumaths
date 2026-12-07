/**
 * La formule locale de |u| et ⌊u⌋ (V151, V204, V208 ; David, 2026-12-07),
 * sur des entrées PARSÉES (invariant 4).
 */

import { describe, it, expect } from 'vitest';
import { parse } from '../../cli/core/pipeline';
import { toCustom } from '../../custom-generator';
import { parseStudentDomain } from '../../domain/validation/parse-student-domain';
import type { Domain } from '../../domain/types';
import type { MathNode } from '../../types';
import { derivativeAt, formulaUnderSigns, NotDifferentiableAt } from '../local-formula';
import { differentiate } from '../differentiate';
import { DifferentiationError } from '../types';
import { computeNumericValue } from '../../eval/numeric-value';
import { substitute } from '../../eval/substitute';

// =============================================================================
// Functions
// =============================================================================

function read(text: string): MathNode {
	const { ast } = parse(text);
	if (ast === undefined) throw new Error(`illisible : ${text}`);
	return ast;
}

function assumed(text: string): ReadonlyMap<string, Domain> {
	const domain = parseStudentDomain(text, 'x', { intersections: true });
	if (!domain.success) throw new Error(`illisible : ${text}`);
	return new Map([['x', domain.domain]]);
}

// =============================================================================
// Tests
// =============================================================================

describe('derivativeAt — le nombre dérivé en un point', () => {
	/** g'(at), écrit et calculé. */
	function at(expression: string, point: string): number | null {
		const derivative = derivativeAt(read(expression), 'x', read(point), (formula) =>
			differentiate(formula, { variable: 'x', simplify: true })
		);
		return computeNumericValue(substitute(derivative, { x: read(point) }, { maxIterations: 1 }));
	}

	it.each([
		['3abs(x-2)', '3', 3],
		['3abs(x-2)', '-1', -3],
		['2floor(x)', '0.5', 0],
		['3x*abs(x)', '0', 0],
		['3abs(x)^3', '0', 0],
		['3abs(x^3)', '0', 0],
		['2floor(x^2)', '0', 0],
		['2floor(x)', '0.9999999999', 0],
		['2abs(x-0.0000000001)', '0', -2]
	])('%s en %s → %d', (expression, point, expected) => {
		expect(at(expression, point)).toBe(expected);
	});

	/** Le refus pour l'élève, ou `null` pour le refus neutre. */
	function refusal(expression: string, point: string): string | null | undefined {
		try {
			at(expression, point);
		} catch (error) {
			if (error instanceof NotDifferentiableAt) return error.studentMessage;
			if (error instanceof DifferentiationError) return null;
		}
		return undefined;
	}

	it('au vrai point anguleux, au saut : la raison en français', () => {
		expect(refusal('3abs(2x-1)', '1/2')).toBe(
			"la valeur absolue n'est pas dérivable en 1/2 : |u| y vaut u d'un côté, −u de l'autre."
		);
		expect(refusal('2floor(x)', '1')).toBe(
			"la partie entière n'est pas dérivable en 1 : elle y saute."
		);
		expect(refusal('2ceil(x)', '1')).toBe(
			"la partie entière supérieure n'est pas dérivable en 1 : elle y saute."
		);
	});
});

describe('formulaUnderSigns — |u| sous une hypothèse de signe', () => {
	it.each([
		['3sqrt(x^2)', 'x ≥ 0', '3x'],
		['3abs(x-2)', 'x < 2', '3*(-(x-2))']
	])('%s avec %s → %s', (expression, hypothesis, expected) => {
		const rewritten = formulaUnderSigns(read(expression), assumed(hypothesis));
		expect(rewritten === null ? null : toCustom(rewritten)).toBe(
			expected.includes('*(') ? expected : toCustom(read(expected))
		);
	});

	it('une hypothèse qui ne fixe pas le signe : rien ne change', () => {
		expect(formulaUnderSigns(read('3abs(x)'), assumed('x > -1'))).toBeNull();
	});
});
