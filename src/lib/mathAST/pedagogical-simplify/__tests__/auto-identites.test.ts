/**
 * Identités de la forme montrée (moteur pédagogique, `auto`), écrites d'abord
 * pour `simplify()` et reprises quand il a été retiré (chantier fusion-moteurs).
 *
 * Ce qui ne protégeait que la mécanique de `simplify()` (coût du résultat,
 * étapes enregistrées) est parti avec lui ; les valeurs absolues sous
 * hypothèse vivent dans `pattern/__tests__/abs-sign.test.ts`, `arctan(+∞)` dans
 * `normal/__tests__/normalize-extended.test.ts`.
 */

import { describe, it, expect } from 'vitest';
import { rewrite } from '../pipeline';
import { variable, number, add, multiply, opposite, ln, euler } from '../../factory';
import { canonicalForm } from '../../normal/canonical-form';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import type { MathNode } from '../../types';

// =============================================================================
// Helpers
// =============================================================================

/** Ce que montre le moteur pédagogique en `auto` (ADR 0007), sans ses étapes. */
function shown(node: MathNode, enableTrig?: boolean): MathNode {
	return rewrite(node, { toward: 'cleanest', schoolLevel: 'lycee', enableTrig }).result;
}

function simplifyLatex(latex: string): string {
	return toLatex(shown(parseLatex(latex)));
}

// =============================================================================
// Tests
// =============================================================================

describe('forme montrée (`auto`)', () => {
	describe('basic arithmetic identities', () => {
		it('x + 0 -> x', () => {
			expect(toLatex(shown(add(variable('x'), number('0'))))).toBe('x');
		});

		it('x * 1 -> x', () => {
			expect(toLatex(shown(multiply(variable('x'), number('1'), 'cross')))).toBe('x');
		});

		it('x * 0 -> 0', () => {
			expect(toLatex(shown(multiply(variable('x'), number('0'), 'cross')))).toBe('0');
		});

		it('-(-x) -> x', () => {
			expect(toLatex(shown(opposite(opposite(variable('x')))))).toBe('x');
		});
	});

	describe('termes semblables', () => {
		it('2x + 3x -> 5x', () => {
			const result = simplifyLatex('2x + 3x');
			expect(result).toBe('5 x');
		});

		it('x^2 + x^2 -> 2x^2', () => {
			const result = simplifyLatex('x^2 + x^2');
			expect(result).toBe('2 x^2');
		});
	});

	describe('trigonometric identities', () => {
		it('sin^2(x) + cos^2(x) -> 1', () => {
			const result = simplifyLatex('\\sin^2(x) + \\cos^2(x)');
			expect(result).toBe('1');
		});

		it('cos(-x) -> cos(x)', () => {
			expect(simplifyLatex('\\cos(-x)')).toBe('\\cos\\left( x \\right)');
		});

		it('sin(-x) -> -sin(x)', () => {
			expect(simplifyLatex('\\sin(-x)')).toBe('-\\sin\\left( x \\right)');
		});

		it('tan(-x) -> -tan(x)', () => {
			expect(simplifyLatex('\\tan(-x)')).toBe('-\\tan\\left( x \\right)');
		});

		// π-shift rules
		it('sin(x + 2π) -> sin(x)', () => {
			expect(simplifyLatex('\\sin(x+2\\pi)')).toBe('\\sin\\left( x \\right)');
		});

		it('cos(x + 2π) -> cos(x)', () => {
			expect(simplifyLatex('\\cos(x+2\\pi)')).toBe('\\cos\\left( x \\right)');
		});

		it('sin(x + π) -> -sin(x)', () => {
			expect(simplifyLatex('\\sin(x+\\pi)')).toBe('-\\sin\\left( x \\right)');
		});

		it('cos(x + π) -> -cos(x)', () => {
			expect(simplifyLatex('\\cos(x+\\pi)')).toBe('-\\cos\\left( x \\right)');
		});
	});

	// `simplify()` (retiré) les rendait par `normalize` ; le moteur pédagogique ne
	// les montre pas (écart du chantier fusion-moteurs) : ce sont des identités
	// de calcul, vérifiées sur la forme canonique
	describe('translations de π/2 et symétries : identités de la forme canonique', () => {
		it.each([
			['\\sin(\\pi-x)', '\\sin\\left( x \\right)'],
			['\\cos(\\pi-x)', '-\\cos\\left( x \\right)'],
			['\\tan(\\pi-x)', '-\\tan\\left( x \\right)'],
			['\\sin(\\frac{\\pi}{2}-x)', '\\cos\\left( x \\right)'],
			['\\cos(\\frac{\\pi}{2}-x)', '\\sin\\left( x \\right)'],
			['\\sin(x+\\frac{\\pi}{2})', '\\cos\\left( x \\right)'],
			['\\cos(x+\\frac{\\pi}{2})', '-\\sin\\left( x \\right)']
		])('%s -> %s', (input, expected) => {
			expect(toLatex(canonicalForm(parseLatex(input)))).toBe(expected);
		});
	});

	describe('logarithm / exponential', () => {
		it('ln(e) -> 1', () => {
			expect(toLatex(shown(ln(euler())))).toBe('1');
		});
	});

	describe('fixpoint', () => {
		it('shown(shown(e)) == shown(e)', () => {
			const expressions = [
				add(variable('x'), number('0')),
				multiply(variable('x'), number('1'), 'cross'),
				parseLatex('2x + 3x')
			];

			for (const expr of expressions) {
				const once = shown(expr);
				const twice = shown(once);
				expect(toLatex(twice)).toBe(toLatex(once));
			}
		});
	});

	describe('options', () => {
		it('should respect enableTrig=false', () => {
			// sin^2(x) + cos^2(x) should NOT simplify to 1 with trig disabled
			const node = parseLatex('\\sin^2(x) + \\cos^2(x)');
			const latex = toLatex(shown(node, false));
			// Should still contain sin and cos in some form
			expect(latex).toContain('\\sin');
		});
	});
});
