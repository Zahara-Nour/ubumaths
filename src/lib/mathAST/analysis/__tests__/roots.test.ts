/**
 * Tests for generic root-finding: findRoots().
 * Hybrid approach: exact (solve) + numeric (bisection) fallback.
 */

import { describe, it, expect } from 'vitest';
import { findNumericRoots, findRoots, type RootResult } from '../roots';
import { parseCustom } from '../../parser/custom';
import { compile } from '../../eval/compile';

// Helper: parse, compile, and find roots
function roots(expr: string, xMin = -10, xMax = 10): RootResult[] {
	const ast = parseCustom(expr);
	const fn = compile(ast);
	return findRoots(ast, fn, 'x', xMin, xMax);
}

describe('findRoots', () => {
	it('ne prend pas une exponentielle qui tend vers 0 pour une suite de racines', () => {
		// Les intersections de e^(−x) et de e^(−2x) passent par ici : leur
		// différence frôle 0 sans s'annuler au-delà de x ≈ 28.
		expect(roots('exp(-x) - exp(-2*x)', -100, 100).map((r) => Math.round(r.x))).toEqual([0]);
	});

	// Polynomial degree 2
	it('finds exact roots of x^2 - 1', () => {
		const r = roots('x^2 - 1');
		expect(r).toHaveLength(2);
		expect(r[0].x).toBeCloseTo(-1, 8);
		expect(r[1].x).toBeCloseTo(1, 8);
		expect(r[0].exact).toBe(true);
		expect(r[1].exact).toBe(true);
	});

	// Polynomial degree 3
	it('finds exact roots of x^3 - x', () => {
		const r = roots('x^3 - x');
		expect(r).toHaveLength(3);
		expect(r[0].x).toBeCloseTo(-1, 8);
		expect(r[1].x).toBeCloseTo(0, 8);
		expect(r[2].x).toBeCloseTo(1, 8);
	});

	// Polynomial degree 4
	it('finds roots of x^4 - 1', () => {
		const r = roots('x^4 - 1');
		expect(r).toHaveLength(2);
		expect(r[0].x).toBeCloseTo(-1, 8);
		expect(r[1].x).toBeCloseTo(1, 8);
	});

	// Transcendental: sin(x) = 0
	it('finds numeric roots of sin(x) in [-10,10]', () => {
		const r = roots('sin(x)');
		// 0, +-pi, +-2pi, +-3pi = 7 roots
		expect(r.length).toBeGreaterThanOrEqual(7);
		// Check 0 is present
		expect(r.some((root) => Math.abs(root.x) < 0.01)).toBe(true);
		// Check pi is present
		expect(r.some((root) => Math.abs(root.x - Math.PI) < 0.01)).toBe(true);
		// Check -pi is present
		expect(r.some((root) => Math.abs(root.x + Math.PI) < 0.01)).toBe(true);
	});

	// No roots
	it('returns empty for x^2 + 1', () => {
		const r = roots('x^2 + 1');
		expect(r).toHaveLength(0);
	});

	// Tangent root (double)
	it('finds tangent root x^2 = 0', () => {
		const r = roots('x^2');
		expect(r).toHaveLength(1);
		expect(r[0].x).toBeCloseTo(0, 8);
	});

	// Roots outside window filtered
	it('filters roots outside window', () => {
		// (x - 20) = 0 has root at x=20, outside [-10,10]
		const r = roots('x - 20');
		expect(r).toHaveLength(0);
	});

	// Results sorted by x
	it('returns results sorted by x ascending', () => {
		const r = roots('x^3 - x');
		for (let i = 1; i < r.length; i++) {
			expect(r[i].x).toBeGreaterThan(r[i - 1].x);
		}
	});

	// Exponential
	it('finds root of e^x - 1 at x=0', () => {
		const r = roots('exp(x) - 1');
		expect(r.length).toBeGreaterThanOrEqual(1);
		expect(r.some((root) => Math.abs(root.x) < 0.01)).toBe(true);
	});

	// Narrow window
	it('finds root in narrow window [0.5, 1.5] for x-1', () => {
		const r = roots('x - 1', 0.5, 1.5);
		expect(r).toHaveLength(1);
		expect(r[0].x).toBeCloseTo(1, 8);
	});

	// Handles NaN gracefully (sqrt of negative)
	it('handles NaN evaluations gracefully', () => {
		// sqrt(x) - 1 has root at x=1; for x<0 sqrt returns NaN
		const r = roots('sqrt(x) - 1', 0, 10);
		expect(r.length).toBeGreaterThanOrEqual(1);
		expect(r.some((root) => Math.abs(root.x - 1) < 0.01)).toBe(true);
	});

	// 1/x has no real root but numeric phase may detect sign changes
	it('does not produce false roots for 1/x (asymptote at 0)', () => {
		const r = roots('1/x');
		// 1/x never equals 0; sign change at 0 is an asymptote
		expect(r).toHaveLength(0);
	});

	// Polynomial degree 1
	it('finds exact root of linear expression 2*x - 6', () => {
		const r = roots('2*x - 6');
		expect(r).toHaveLength(1);
		expect(r[0].x).toBeCloseTo(3, 8);
		expect(r[0].exact).toBe(true);
	});

	// cos(x) - periodic roots
	it('finds roots of cos(x) in [-10,10]', () => {
		const r = roots('cos(x)');
		// cos(x)=0 at +-pi/2, +-3pi/2, +-5pi/2, +-7pi/2 => ~6-7 roots
		expect(r.length).toBeGreaterThanOrEqual(6);
		// pi/2 should be present
		expect(r.some((root) => Math.abs(root.x - Math.PI / 2) < 0.01)).toBe(true);
	});
});

/**
 * `solveExactRoots()` reprend les réponses de `solve()` sans les vérifier —
 * même confiance aveugle que `critical-points.ts` avant la PR #145, où
 * `solve((x-1)^2 = 0)` répondait `x = 0`. La cause racine est réparée dans les
 * lecteurs de coefficients ; cet invariant le verrouille : quelle que soit la
 * forme de l'expression, un zéro renvoyé annule la fonction.
 */
/**
 * Une racine multiple ne produit aucun changement de signe : le balayage
 * numérique ne peut pas la voir. Seule la voie symbolique la trouve, et il
 * fallait pour cela que `solve` sache réduire `u^n = 0` à `u = 0`.
 */
describe('findRoots — racines multiples', () => {
	it('trouve les deux racines doubles de (x²−2)²', () => {
		const r = roots('(x^2-2)^2');

		expect(r).toHaveLength(2);
		expect(r[0].x).toBeCloseTo(-Math.SQRT2, 12);
		expect(r[1].x).toBeCloseTo(Math.SQRT2, 12);
		expect(r.every((root) => root.exact)).toBe(true);
	});

	it('trouve la racine triple de (x−1)³', () => {
		const r = roots('(x-1)^3');

		expect(r).toHaveLength(1);
		expect(r[0].x).toBeCloseTo(1, 12);
	});

	it('trouve la racine quadruple de (2x−4)⁴', () => {
		const r = roots('(2*x-4)^4');

		expect(r).toHaveLength(1);
		expect(r[0].x).toBeCloseTo(2, 12);
	});
});

describe('findRoots — invariant : un zéro annule la fonction', () => {
	const battery = [
		'(x-1)^2',
		'(x-1)^4',
		'(x^2-2)^2',
		'(2x-1)^3',
		'x^2*(x-1)',
		'x^3-x',
		'(x-1)*(x-2)*(x-3)',
		'x^4-5*x^2+4',
		'sqrt(x)-2',
		'1/(x-1)',
		'(x^2-1)/(x-1)',
		'exp(x)-1',
		'ln(x)-1',
		'x*exp(x)',
		'sin(x)*cos(x)'
	];

	for (const expr of battery) {
		it(`aucun faux zéro pour ${expr}`, () => {
			const ast = parseCustom(expr);
			const fn = compile(ast);

			// Assertion sur la collection : certaines expressions n'ont aucun zéro,
			// et une boucle vide n'assurerait alors rien du tout.
			const faux = findRoots(ast, fn, 'x', -10, 10)
				.map((root) => ({ x: root.x, y: fn({ x: root.x }) }))
				.filter(({ y }) => !Number.isFinite(y) || Math.abs(y) > 1e-6);

			expect(faux).toEqual([]);
		});
	}
});

describe('findNumericRoots — racine près d’un bord du domaine (V223)', () => {
	function numeric(expr: string, xMin: number, xMax: number): number[] {
		return findNumericRoots(compile(parseCustom(expr)), 'x', xMin, xMax).map((r) => r.x);
	}

	it('ln(x) - x + 3 sur [-10 ; 10] : la racine entre 0 et 0,1 est vue', () => {
		const r = numeric('ln(x) - x + 3', -10, 10);
		expect(r).toHaveLength(2);
		expect(r[0]).toBeCloseTo(0.0524691, 6);
		expect(Math.log(r[0]) - r[0] + 3).toBeCloseTo(0, 9);
		expect(r[1]).toBeCloseTo(4.5052415, 6);
	});

	it('ln(x) - x + 10 sur [-10 ; 10] : la racine collée au bord est vue', () => {
		const r = numeric('ln(x) - x + 10', -10, 10);
		expect(r).toHaveLength(1);
		expect(Math.log(r[0]) - r[0] + 10).toBeCloseTo(0, 6);
		expect(r[0]).toBeCloseTo(0.0000454, 7);
	});

	it('bord à droite : sqrt(1 - x) - 0,01 sur [0 ; 1,05]', () => {
		const r = numeric('sqrt(1 - x) - 0.01', 0, 1.05);
		expect(r).toHaveLength(1);
		expect(r[0]).toBeCloseTo(0.9999, 8);
	});

	it('pas de fausse racine : ln(x) - x - 5, 1/x - 5 sur [-10 ; 0]', () => {
		expect(numeric('ln(x) - x - 5', -10, 10)).toEqual([]);
		expect(numeric('1/x - 5', -10, 0)).toEqual([]);
	});

	it('pas de fausse racine près d’un trou isolé en 0 (limites classiques)', () => {
		const around = (expr: string) => numeric(expr, -10, 10).map((x) => Number(x.toFixed(4)));
		expect(around('(exp(x)-1)/x - 0.9')).toEqual([-0.2146]);
		expect(around('(1+x)^(1/x) - 2')).toEqual([1]);
		expect(around('ln(1+x)/x - 0.9')).toEqual([0.2302]);
	});
});
