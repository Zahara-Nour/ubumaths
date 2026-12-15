/**
 * Unit tests for WebReplEngine Phase 2 - Unit Integration
 *
 * Tests for unit-aware evaluation, .convert command and dimensional error
 * handling (`.unitmode` retirée, phase 0 `docs/archive/wip/grandeurs-phase0.md`).
 *
 * Note: Units must be entered using LaTeX syntax: 5~\unit{m}
 */

import { describe, it, expect, beforeEach } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { consoleSession, type ConsoleSession } from './console-session';

// =============================================================================
// Test Setup
// =============================================================================

describe('WebReplEngine - Unit Integration (Phase 2)', () => {
	// Une console : la dernière grandeur passe d'une ligne à l'autre par la mémoire (PR C9b)
	let engine: { readonly execute: ConsoleSession['run'] };

	beforeEach(() => {
		engine = { execute: consoleSession().run };
	});

	// ===========================================================================
	// Expression Evaluation: Standard vs Unit-Aware
	// ===========================================================================

	describe('expression evaluation routing', () => {
		it('evaluates expression without units using standard evaluation', () => {
			const result = engine.execute('2 + 3');

			expect(result.success).toBe(true);
			expect(result.output).toContain('5');
			// Should not contain unit-specific information
			expect(result.output).not.toContain('Mode:');
		});

		it('evaluates expression with units as a quantity (tidy, written unit first)', () => {
			const result = engine.execute('5~\\unit{km}');

			expect(result.success).toBe(true);
			expect(result.output).toBe('5 km');
		});

		it('evaluates complex expression without units using standard evaluation', () => {
			const result = engine.execute('\\sqrt{16} + 2^3');

			expect(result.success).toBe(true);
			expect(result.output).toContain('12');
			expect(result.output).not.toContain('Mode:');
		});
	});

	// ===========================================================================
	// Addition with Compatible Units
	// ===========================================================================

	describe('addition with compatible units', () => {
		it('adds quantities with compatible units: 5 km + 3000 m', () => {
			const result = engine.execute('5~\\unit{km} + 3000~\\unit{m}');

			expect(result.success).toBe(true);
			// L'unité écrite d'abord (phase 0 grandeurs) : pas 8000 m
			expect(result.output).toBe('8 km');
		});

		it('adds quantities with same unit: 3 m + 2 m', () => {
			const result = engine.execute('3~\\unit{m} + 2~\\unit{m}');

			expect(result.success).toBe(true);
			expect(result.output).toBe('5 m');
		});

		it('adds time units: 1 h + 30 min', () => {
			const result = engine.execute('1~\\unit{h} + 30~\\unit{min}');

			expect(result.success).toBe(true);
			// Deux unités de durée écrites : l'écriture composée (lot C, décision de David)
			expect(result.output).toBe('1 h 30 min');
		});
	});

	// ===========================================================================
	// Addition with Incompatible Units (Dimensional Errors)
	// ===========================================================================

	describe('addition with incompatible units', () => {
		it('refuses incompatible units in French: 5 m + 3 s', () => {
			const result = engine.execute('5~\\unit{m} + 3~\\unit{s}');

			expect(result.success).toBe(false);
			expect(result.error).toBeDefined();
			expect(result.error?.code).toBe('QUANTITY_ERROR');
		});

		it('provides pedagogical message for dimensional errors', () => {
			const result = engine.execute('5~\\unit{m} + 3~\\unit{s}');

			expect(result.success).toBe(false);
			expect(result.output).toBeTruthy();
			// En français, la grandeur nommée (phase 0 grandeurs, lot A)
			expect(result.output).toBe('On ne peut pas ajouter une longueur et une durée.');
		});

		it('returns error for mass + length: 2 kg + 5 m', () => {
			const result = engine.execute('2~\\unit{kg} + 5~\\unit{m}');

			expect(result.success).toBe(false);
			expect(result.error?.code).toBe('QUANTITY_ERROR');
		});

		it('the dimensional error is in the error message', () => {
			const result = engine.execute('5~\\unit{m} + 3~\\unit{s}');

			expect(result.success).toBe(false);
			expect(result.error?.message).toContain('On ne peut pas ajouter une longueur et une durée.');
		});
	});

	// ===========================================================================
	// .convert Command
	// ===========================================================================

	describe('.convert command', () => {
		it('converts last result to target unit', () => {
			// First evaluate an expression with units
			engine.execute('5~\\unit{km}');

			// Then convert to meters
			const result = engine.execute('.convert m');

			expect(result.success).toBe(true);
			expect(result.output).toContain('5000');
			expect(result.output).toContain('m');
		});

		it('converts complex expression result', () => {
			// Evaluate addition
			engine.execute('2~\\unit{km} + 500~\\unit{m}');

			// Convert to meters
			const result = engine.execute('.convert m');

			expect(result.success).toBe(true);
			expect(result.output).toContain('2500');
		});

		it('returns error when no previous unit result exists', () => {
			// Don't execute any unit expression first
			const result = engine.execute('.convert m');

			expect(result.success).toBe(false);
			expect(result.output).toContain("Il n'y a pas de grandeur à convertir");
		});

		it('returns error when no previous unit result after standard expression', () => {
			// Execute a non-unit expression
			engine.execute('2 + 3');

			// Try to convert
			const result = engine.execute('.convert m');

			expect(result.success).toBe(false);
			expect(result.output).toContain("Il n'y a pas de grandeur à convertir");
		});

		it('returns error for invalid unit', () => {
			engine.execute('5~\\unit{km}');
			const result = engine.execute('.convert xyz123');

			expect(result.success).toBe(false);
			expect(result.output).toBe('Unité inconnue : xyz123.');
		});

		it('returns error for incompatible target unit', () => {
			// Evaluate a length expression
			engine.execute('5~\\unit{km}');

			// Try to convert to time unit
			const result = engine.execute('.convert s');

			expect(result.success).toBe(false);
			expect(result.output).toBe(
				'On ne peut pas convertir des km en s : ce ne sont pas les mêmes grandeurs.'
			);
		});

		it('returns error when .convert has no argument', () => {
			engine.execute('5~\\unit{km}');
			const result = engine.execute('.convert');

			expect(result.success).toBe(false);
			expect(result.output).toBe('Indique l’unité voulue, par exemple : .convertir m.');
		});

		it('the conversion is written in the output', () => {
			engine.execute('5~\\unit{km}');
			const result = engine.execute('.convert m');

			expect(result.success).toBe(true);
			expect(result.output).toContain('5 km = 5000 m');
		});
	});

	// ===========================================================================
	// Edge Cases
	// ===========================================================================

	describe('edge cases', () => {
		it('handles expression with variables and units', () => {
			engine.execute('a = 5');
			const result = engine.execute('a~\\unit{km}');

			expect(result.success).toBe(true);
			expect(result.output).toContain('5');
		});

		it('handles multiplication with units: 2 * 5 m', () => {
			const result = engine.execute('2 * 5~\\unit{m}');

			expect(result.success).toBe(true);
			expect(result.output).toContain('10');
		});

		it('handles division with units: 100 m / 2', () => {
			const result = engine.execute('100~\\unit{m} / 2');

			expect(result.success).toBe(true);
			expect(result.output).toContain('50');
		});

		it('handles derived units: 10 m / 5 s', () => {
			const result = engine.execute('10~\\unit{m} / 5~\\unit{s}');

			expect(result.success).toBe(true);
			expect(result.output).toContain('2');
		});

		it('handles whitespace in .convert command', () => {
			engine.execute('5~\\unit{km}');
			const result = engine.execute('.convert   m');

			expect(result.success).toBe(true);
		});
	});

	// ===========================================================================
	// Integration with Other Commands
	// ===========================================================================

	describe('integration with other commands', () => {
		it('.convert works after unit expression, not after .tree', () => {
			engine.execute('5~\\unit{km}');
			engine.execute('.tree');

			// .tree should not clear the last unit result
			const result = engine.execute('.convert m');

			expect(result.success).toBe(true);
		});
	});
});

// =============================================================================
// Phase 4: Statistics Tests
// =============================================================================

describe('WebReplEngine - Statistics (Phase 4)', () => {
	let engine: WebReplEngine;

	beforeEach(() => {
		engine = new WebReplEngine();
	});

	// ===========================================================================
	// Statistical Functions in Expressions
	// ===========================================================================

	describe('statistical functions', () => {
		// TODO: Implement mean, median, variance, stdev, sum as built-in functions in evaluator
		// These are available via .stats command but not as expression functions yet

		it.skip('evaluates mean function (not yet implemented)', () => {
			const result = engine.execute('mean(1, 2, 3, 4, 5)');

			expect(result.success).toBe(true);
			expect(result.output).toContain('3');
		});

		it.skip('evaluates median function with odd count (not yet implemented)', () => {
			const result = engine.execute('median(1, 2, 3, 4, 5)');

			expect(result.success).toBe(true);
			expect(result.output).toContain('3');
		});

		it.skip('evaluates median function with even count (not yet implemented)', () => {
			const result = engine.execute('median(1, 2, 3, 4)');

			expect(result.success).toBe(true);
			expect(result.output).toContain('2.5');
		});

		it.skip('evaluates variance function (not yet implemented)', () => {
			const result = engine.execute('variance(2, 4, 4, 4, 5, 5, 7, 9)');

			expect(result.success).toBe(true);
			// Sample variance should be calculated
			expect(result.output).not.toBe('');
		});

		it.skip('evaluates stdev function (not yet implemented)', () => {
			const result = engine.execute('stdev(2, 4, 4, 4, 5, 5, 7, 9)');

			expect(result.success).toBe(true);
		});

		it('evaluates min function', () => {
			const result = engine.execute('min(5, 2, 8, 1, 9)');

			expect(result.success).toBe(true);
			expect(result.output).toContain('1');
		});

		it('evaluates max function', () => {
			const result = engine.execute('max(5, 2, 8, 1, 9)');

			expect(result.success).toBe(true);
			expect(result.output).toContain('9');
		});

		it.skip('evaluates sum function (not yet implemented)', () => {
			const result = engine.execute('sum(1, 2, 3, 4, 5)');

			expect(result.success).toBe(true);
			expect(result.output).toContain('15');
		});
	});

	// ===========================================================================
	// .stats Command
	// ===========================================================================

	describe('.stats command', () => {
		it('computes basic statistics for a list of numbers', () => {
			const result = engine.execute('.stats 1, 2, 3, 4, 5');

			expect(result.success).toBe(true);
			// Sortie française depuis le lot 5 des outils statistiques (Q38)
			expect(result.output).toContain('Moyenne = 3');
			expect(result.output).toContain('Médiane = 3');
			expect(result.output).toContain('Minimum = 1');
			expect(result.output).toContain('Maximum = 5');
		});

		it('computes variance and stdev for 2+ values', () => {
			const result = engine.execute('.stats 1, 2, 3, 4, 5');

			expect(result.success).toBe(true);
			expect(result.output).toContain('Écart type σ ≈ 1.41 (division par n)');
			expect(result.output).toContain('Variance = 2');
		});

		/**
		 * ⚠️ **Population variance, divided by `n`** — decided by David on
		 * 2026-09-16.
		 *
		 * This is the descriptive variance of the French curriculum, the one a
		 * calculator's σₓ key returns. The engine used to divide by `n - 1`, so
		 * the same series gave 9 here and 6 in the atelier's panel — two correct
		 * numbers answering different questions, which a student comparing them
		 * had no way to reconcile.
		 *
		 * No existing test pinned the VALUE, only the words: that is why the
		 * divergence went unnoticed.
		 */
		it('divides by n, not n-1 — the descriptive variance', () => {
			const result = engine.execute('.stats 12, 15, 9');

			// Mean 12; squared deviations 0, 9, 9 → 18/3 = 6
			expect(result.output).toMatch(/Variance = 6\b/);
			expect(result.output).toContain('Écart type σ ≈ 2.45 (division par n)');
			// s (division par n − 1) vient APRÈS σ, nommé (lois-post-bac, L2b, Q-L2-8)
			expect(result.output).toContain('Écart type d’échantillon s = 3 (division par n − 1)');
		});

		// Depuis le lot 5, toutes les lignes sont écrites : la dispersion d'une
		// seule valeur est nulle, et c'est ce que l'on dit
		it('handles single value (zero dispersion)', () => {
			const result = engine.execute('.stats 42');

			expect(result.success).toBe(true);
			expect(result.output).toContain('Effectif : 1');
			expect(result.output).toContain('Variance = 0');
		});

		it('returns error for no arguments', () => {
			const result = engine.execute('.stats');

			expect(result.success).toBe(false);
			expect(result.output).toContain('Usage');
		});

		it('returns error for invalid numbers', () => {
			const result = engine.execute('.stats 1, abc, 3');

			expect(result.success).toBe(false);
			expect(result.output).toContain('valides');
		});

		it('handles decimal numbers', () => {
			const result = engine.execute('.stats 1.5, 2.5, 3.5');

			expect(result.success).toBe(true);
			expect(result.output).toContain('Moyenne = 2.5');
		});

		it('handles negative numbers', () => {
			const result = engine.execute('.stats -5, 0, 5');

			expect(result.success).toBe(true);
			expect(result.output).toContain('Moyenne = 0');
			expect(result.output).toContain('Minimum = −5');
		});
	});

	// ===========================================================================
	// .linreg Command
	// ===========================================================================

	describe('.linreg command', () => {
		it('computes linear regression for perfect fit', () => {
			const result = engine.execute('.linreg 1,2,3 : 2,4,6');

			expect(result.success).toBe(true);
			expect(result.output).toContain('Coefficient directeur a = 2');
			expect(result.output).toContain('Coefficient de corrélation : r = 1');
		});

		it('computes linear regression with intercept', () => {
			const result = engine.execute('.linreg 0,1,2 : 1,3,5');

			expect(result.success).toBe(true);
			expect(result.output).toContain('y = 2x + 1');
		});

		it('returns error without colon separator', () => {
			const result = engine.execute('.linreg 1,2,3,4,5,6');

			expect(result.success).toBe(false);
			expect(result.output).toContain(':');
		});

		it('returns error for mismatched lengths', () => {
			const result = engine.execute('.linreg 1,2,3 : 4,5');

			expect(result.success).toBe(false);
			expect(result.output).toContain('different');
		});

		it('returns error for single point', () => {
			const result = engine.execute('.linreg 1 : 2');

			expect(result.success).toBe(false);
			expect(result.output).toContain('2 points');
		});

		it('returns error for constant X values', () => {
			const result = engine.execute('.linreg 5,5,5 : 1,2,3');

			expect(result.success).toBe(false);
			expect(result.output).toContain('identiques');
		});

		it('handles negative slope', () => {
			const result = engine.execute('.linreg 1,2,3 : 6,4,2');

			expect(result.success).toBe(true);
			expect(result.output).toContain('Coefficient directeur a = −2');
		});

		it('returns r for non-perfect fit', () => {
			const result = engine.execute('.linreg 1,2,3,4,5 : 1,3,2,4,5');

			expect(result.success).toBe(true);
			// r = 0,9 exactly (r² = 0,81)
			expect(result.output).toContain('Coefficient de corrélation : r = 0.9');
		});
	});
});

// Le produit dont le facteur de droite est un opposé : `2 -e^{…}` se lisait
// « 2 moins e^{…} » alors que la dérivée vaut 2 × (−e^{−x}). Depuis que `.diff`
// range sa dérivée (`tidyTerms`), ce produit n'est plus affiché : le signe passe
// devant. Le rendu parenthésé reste gardé par latex-generator.test.ts.
describe('WebReplEngine - .diff : facteur de droite négatif', () => {
	it('.diff 2e^(-x) écrit −2e^{−x}, le signe devant', () => {
		const result = new WebReplEngine().execute('.diff 2e^(-x)');
		expect(result.success).toBe(true);
		expect(result.output).toBe(
			// Sans ln(e) depuis #837 : (e^u)' = u'·e^u
			'd/dx(2e^{(-x)}) = -2e^{-x}\n' + 'LaTeX: -2 \\exponentialE^{-x}'
		);
	});
});
