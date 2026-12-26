/**
 * Le Graphe : une fonction par morceaux, ronds aux coupures et point isolé.
 *
 * Chantier `fonctions-par-morceaux`, PR 3 (phase 0 validée par David le
 * 2026-11-28) : même règle que la Géométrie (`mathAST/piecewise/cut-markers.ts`).
 * Le tracé se coupe à chaque coupure sans jamais l'échantillonner pile (un
 * point isolé y ferait une pointe) ; chaque coupure visible reçoit ses ronds.
 */

import { describe, expect, it } from 'vitest';
import {
	curveMarkers,
	cutViewports,
	piecewiseCutsOf,
	piecewiseMarkers,
	type Restriction
} from '../restriction';
import { cachedEvaluator } from '../analysis';
import { parseFunction } from '../evaluator';
import type { MathNode } from '#lib/mathAST/types.ts';
import type { Viewport } from '../types';

const viewport: Viewport = { xMin: -10, xMax: 10, yMin: -10, yMax: 10 };

function astOf(latex: string): MathNode {
	const parsed = parseFunction(latex);
	if (!parsed.success || parsed.ast === null) throw new Error(`illisible : ${latex}`);
	return parsed.ast;
}

/** Les ronds de `latex`, ordonnées arrondies. */
function markersOf(latex: string, view: Viewport = viewport) {
	const ast = astOf(latex);
	return piecewiseMarkers(piecewiseCutsOf(ast), cachedEvaluator(ast), view).map((m) => ({
		...m,
		y: Math.round(m.y * 1e3) / 1e3 + 0
	}));
}

const HOLE_ELSEWHERE =
	'\\begin{cases} \\frac{x^2-1}{x-1} & \\text{si } x \\ne 1 \\\\ 5 & \\text{si } x = 1 \\end{cases}';

describe('cutViewports : le tracé se coupe aux coupures, sans les toucher', () => {
	it('une coupure en 1 : deux fenêtres, aucune ne finit pile en 1', () => {
		const parts = cutViewports([viewport], [1]);
		expect(parts).toHaveLength(2);
		expect(parts[0].xMin).toBe(-10);
		expect(parts[0].xMax).toBeLessThan(1);
		expect(parts[1].xMin).toBeGreaterThan(1);
		expect(parts[1].xMax).toBe(10);
		expect(1 - parts[0].xMax).toBeLessThanOrEqual(2e-6);
	});

	it('une coupure hors de la fenêtre ne coupe rien', () => {
		expect(cutViewports([viewport], [20])).toEqual([viewport]);
	});

	it('sans coupure, les fenêtres telles quelles', () => {
		expect(cutViewports([viewport], [])).toEqual([viewport]);
	});
});

describe('piecewiseMarkers : les ronds du Graphe', () => {
	it('saut : vide en (2 ; 2), plein en (2 ; 4)', () => {
		expect(
			markersOf('\\begin{cases} x & \\text{si } x < 2 \\\\ x^2 & \\text{si } x \\ge 2 \\end{cases}')
		).toEqual([
			{ x: 2, y: 2, filled: false },
			{ x: 2, y: 4, filled: true }
		]);
	});

	it('trou bouché ailleurs : vide en (1 ; 2), plein en (1 ; 5)', () => {
		expect(markersOf(HOLE_ELSEWHERE)).toEqual([
			{ x: 1, y: 2, filled: false },
			{ x: 1, y: 5, filled: true }
		]);
	});

	it('Q5 : trou bouché au même endroit, un rond plein en (0 ; 1)', () => {
		expect(
			markersOf(
				'\\begin{cases} \\frac{\\sin(x)}{x} & \\text{si } x \\ne 0 \\\\ 1 & \\text{si } x = 0 \\end{cases}'
			)
		).toEqual([{ x: 0, y: 1, filled: true }]);
	});

	it('point sans courbe autour : 1/x pour x ≠ 0, 0 pour x = 0', () => {
		expect(
			markersOf(
				'\\begin{cases} \\frac{1}{x} & \\text{si } x \\ne 0 \\\\ 0 & \\text{si } x = 0 \\end{cases}'
			)
		).toEqual([{ x: 0, y: 0, filled: true }]);
	});

	it('hors de la fenêtre, aucun rond', () => {
		expect(markersOf(HOLE_ELSEWHERE, { xMin: 2, xMax: 10, yMin: -10, yMax: 10 })).toEqual([]);
	});

	it('pas une fonction par morceaux : aucun rond', () => {
		expect(markersOf('x^2')).toEqual([]);
	});
});

describe('curveMarkers : ensemble choisi et coupures, jamais deux ronds au même endroit', () => {
	it('x pour x < 0, 5 pour x = 1 : l’ensemble ]−∞ ; 0[ ∪ {1} ne double pas les ronds', () => {
		const ast = astOf(
			'\\begin{cases} x & \\text{si } x < 0 \\\\ 5 & \\text{si } x = 1 \\end{cases}'
		);
		const restriction: Restriction = [
			{ from: -Infinity, to: 0, fromClosed: false, toClosed: false },
			{ from: 1, to: 1, fromClosed: true, toClosed: true }
		];
		const markers = curveMarkers(
			restriction,
			piecewiseCutsOf(ast),
			cachedEvaluator(ast),
			viewport
		).map((m) => ({
			...m,
			y: Math.round(m.y * 1e3) / 1e3 + 0
		}));
		expect(markers).toEqual([
			{ x: 0, y: 0, filled: false },
			{ x: 1, y: 5, filled: true }
		]);
	});

	it('une courbe ordinaire garde les ronds de son ensemble', () => {
		const ast = astOf('x^2');
		const restriction: Restriction = [{ from: 0, to: 2, fromClosed: true, toClosed: false }];
		expect(curveMarkers(restriction, piecewiseCutsOf(ast), cachedEvaluator(ast), viewport)).toEqual(
			[
				{ x: 0, y: 0, filled: true },
				{ x: 2, y: 4, filled: false }
			]
		);
	});
});
