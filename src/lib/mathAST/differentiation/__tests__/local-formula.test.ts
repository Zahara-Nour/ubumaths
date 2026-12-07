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
import { formulaUnderSigns, localFormulaAt, NotDifferentiableAt } from '../local-formula';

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

describe('localFormulaAt — la formule près d’un point', () => {
	it.each([
		['3abs(x-2)', '3', '3(x-2)'],
		['3abs(x-2)', '-1', '3*(-(x-2))'],
		['2floor(x)', '0.5', '2*0'],
		['x^2', '1', 'x^2']
	])('%s en %s → %s', (expression, at, expected) => {
		expect(toCustom(localFormulaAt(read(expression), 'x', read(at)))).toBe(
			expected.includes('*(') ? expected : toCustom(read(expected))
		);
	});

	it('au point anguleux : NotDifferentiableAt, la raison en français', () => {
		expect(() => localFormulaAt(read('3abs(x-2)'), 'x', read('2'))).toThrow(NotDifferentiableAt);
		let refusal: unknown;
		try {
			localFormulaAt(read('2floor(x)'), 'x', read('1'));
		} catch (error) {
			refusal = error;
		}
		expect(refusal).toBeInstanceOf(NotDifferentiableAt);
		expect((refusal as NotDifferentiableAt).studentMessage).toBe(
			"la partie entière n'est pas dérivable en 1 : elle y saute."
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
