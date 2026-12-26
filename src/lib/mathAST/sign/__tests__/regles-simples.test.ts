/**
 * Signe : les règles simples, et le signe lu facteur par facteur (V164, lot
 * `ecarts-mathast-solveur`, phase 0 validée par David le 2026-12-06).
 *
 * Mesuré avant le correctif :
 * - `(x − 50)·e^{−x} > 0` répondait S = ∅. Le facteur x − 50 (une différence)
 *   rendait « inconnu », donc tout le produit ; le produit entier était alors
 *   échantillonné sur ]50 ; +∞[, où il vaut ≈ 10⁻²³, sous la tolérance 10⁻¹⁰ :
 *   « nul ». `.variations (x-60)*e^(-x)` disait f « constante » sur ]61 ; +∞[.
 * - aucune somme n'avait de signe par règle (`signOfSum` écrit, jamais appelé) :
 *   `x⁴ + eˣ > 0` était refusée, f(x) = 0 n'étant pas résolue.
 * - x − 50, x² − 5x + 6 n'avaient de signe que par l'échantillonnage.
 */

import { describe, it, expect } from 'vitest';
import { analyzeSign } from '../analyze';
import { determineSignOnInterval } from '../helpers/interval-sign';
import { solveInequality } from '../../solve/inequality';
import { formatInterval } from '../../domain/format';
import { parseCustom } from '../../parser/custom';
import type { Interval } from '../../domain/types';
import type { MathNode, RelationNode } from '../../types';

function solved(custom: string): string {
	const node = parseCustom(custom);
	if (node.type !== 'relation') throw new Error(`Relation attendue, reçu ${node.type}`);
	const result = solveInequality(node as RelationNode, { variable: 'x' });
	return `${result.status} ${formatInterval(result.solution)}`;
}

const INF: MathNode = { type: 'infinity', sign: 'positive' };
const NEG_INF: MathNode = { type: 'infinity', sign: 'negative' };

/** ]lower ; upper[, bornes écrites comme dans `parseCustom` (`7/3`, `sqrt(2)`). */
function open(lower: string | null, upper: string | null): Interval {
	return {
		kind: 'interval',
		lower: { value: lower === null ? NEG_INF : parseCustom(lower), type: 'open' },
		upper: { value: upper === null ? INF : parseCustom(upper), type: 'open' }
	};
}

function ruleSign(custom: string, interval: Interval): string {
	return determineSignOnInterval(parseCustom(custom), 'x', interval);
}

describe('V164 : un facteur minuscule ne fait plus lire « nul » tout le produit', () => {
	it.each([
		['(x-50)*e^(-x) > 0', 'complete ]50 ; +∞['],
		['(x-30)*e^(-x) > 0', 'complete ]30 ; +∞['],
		['(x-50)/e^x > 0', 'complete ]50 ; +∞['],
		['(x-50)*e^(-x) < 0', 'complete ]-∞ ; 50['],
		['(x^2-2500)*e^(-x) > 0', 'complete ]-∞ ; -50[ ∪ ]50 ; +∞[']
	])('%s → %s', (input, expected) => {
		expect(solved(input)).toBe(expected);
	});

	it('la dérivée de (x − 60)·e^{−x} est négative après 61 (plus « nulle »)', () => {
		const result = analyzeSign(parseCustom('(61-x)*e^(-x)'), { variable: 'x' });
		expect(result.signedIntervals.map((si) => si.sign)).toEqual(['positive', 'zero', 'negative']);
	});

	it('un facteur qui n’est pas un polynôme se lit seul : (eˣ − e⁴⁰)·e^{−2x}', () => {
		// Sur ]40 ; +∞[, le produit vaut ≈ e^{−x} : sous 10⁻¹⁰ dès x ≈ 23 + 40
		const result = analyzeSign(parseCustom('(e^x-e^40)*e^(-2x)'), { variable: 'x' });
		expect(result.signedIntervals.map((si) => si.sign)).toEqual(['negative', 'zero', 'positive']);
	});
});

describe('affine : du signe de a à droite de la racine, par règle', () => {
	it.each([
		['x-50', open('50', null), 'positive'],
		['x-50', open(null, '50'), 'negative'],
		['-3x+7', open('7/3', null), 'negative'],
		['-3x+7', open(null, '7/3'), 'positive'],
		['x-50', open('0', '100'), 'unknown']
	])('%s', (expr, interval, expected) => {
		expect(ruleSign(expr, interval)).toBe(expected);
	});
});

describe('trinôme : du signe de a hors des racines, du signe opposé entre elles', () => {
	it.each([
		['x^2-5x+6', open('2', '3'), 'negative'],
		['x^2-5x+6', open('3', null), 'positive'],
		['x^2-5x+6', open(null, '2'), 'positive'],
		['-x^2+2x+3', open('-1', '3'), 'positive'],
		['x^2-2', open('sqrt(2)', null), 'positive'],
		['x^2+3', open(null, null), 'positive'],
		['-x^2-1', open(null, null), 'negative'],
		['x^2-5x+6', open('0', '10'), 'unknown']
	])('%s', (expr, interval, expected) => {
		expect(ruleSign(expr, interval)).toBe(expected);
	});
});

describe('somme : des termes de même signe', () => {
	it.each([
		['x^4+e^x', 'positive'],
		['e^x+1', 'positive'],
		['abs(x)+e^x', 'positive'],
		['-e^x-x^2', 'negative'],
		['x^2+x^4', 'unknown'],
		['e^x-1', 'unknown']
	])('%s sur ℝ', (expr, expected) => {
		expect(ruleSign(expr, open(null, null))).toBe(expected);
	});

	it('√x + 1 sur ]0 ; +∞[', () => {
		expect(ruleSign('sqrt(x)+1', open('0', null))).toBe('positive');
	});
});

describe('x⁴ + eˣ : le signe se démontre sans les zéros', () => {
	it.each([
		['x^4+e^x > 0', 'all-real ℝ'],
		['x^4+e^x < 0', 'no-solution ∅']
	])('%s → %s', (input, expected) => {
		expect(solved(input)).toBe(expected);
	});
});

describe('un facteur échantillonné « nul » ne fait pas conclure (revue de V164)', () => {
	// e^{−x} − e^{−2x} vaut ≈ 10⁻³¹ vers 70 : seul, il se lit « nul ». Le
	// produit répondait alors « complete ]−∞ ; 0[ », faux (vrai :
	// ]−∞ ; 0[ ∪ ]70 ; +∞[) ; `main` disait « partial », honnête. Ce « nul »
	// d'échantillonnage vaut « inconnu ».
	it('(e^{−x} − e^{−2x})·(x − 70) > 0 est « partial », pas « complete » sur une réponse fausse', () => {
		expect(solved('(e^(-x)-e^(-2x))*(x-70) > 0')).toMatch(/^partial /);
	});

	it('le signe de (e^{−x} − e^{−2x})·e^{2x}·(x − 70)·(x − 80) n’est pas « nul » après 70', () => {
		const result = analyzeSign(parseCustom('(e^(-x)-e^(-2x))*e^(2*x)*(x-70)*(x-80)'), {
			variable: 'x'
		});
		const after70 = result.signedIntervals.filter(
			(piece) => piece.interval.kind === 'interval' && piece.interval.lower.type === 'open'
		);
		expect(after70.map((piece) => piece.sign)).not.toContain('zero');
	});
});
