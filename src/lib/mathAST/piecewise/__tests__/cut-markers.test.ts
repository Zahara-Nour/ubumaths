/**
 * Tests de `extractPiecewiseCuts` et `cutMarkers` : les ronds d'une fonction
 * par morceaux à chaque coupure (chantier `fonctions-par-morceaux`, PR 3,
 * phase 0 validée par David le 2026-11-28).
 *
 * Règle (celle des manuels) : à chaque coupure a, on compare f(a) à ce que la
 * courbe vaut juste à gauche et juste à droite. Un bout de courbe qui atteint
 * f(a) reçoit un rond plein, sinon un rond vide ; f(a) qu'aucun bout n'atteint
 * est un point plein isolé.
 */

import { describe, it, expect } from 'vitest';
import { avoidingCuts, cutMarkers, extractPiecewiseCuts } from '../cut-markers';
import {
	add,
	fraction,
	logicalAnd,
	logicalOr,
	number,
	piecewise,
	piecewisePiece,
	relation,
	variable
} from '../../factory';
import { compile } from '../../eval/compile';
import type { MathNode } from '../../types';

const x = variable('x');

/** f(x) en nombre, `null` hors de l'ensemble (comme les traceurs). */
function evaluatorOf(node: MathNode): (at: number) => number | null {
	const compiled = compile(node);
	return (at) => {
		const y = compiled({ x: at });
		return Number.isFinite(y) ? y : null;
	};
}

/** x + 1 pour x ≠ 1, `value` pour x = 1 : le trou de (x² − 1)/(x − 1), bouché. */
const holeFilledWith = (value: string): MathNode =>
	piecewise([
		piecewisePiece(relation('!=', x, number('1')), add(x, number('1'))),
		piecewisePiece(relation('=', x, number('1')), number(value))
	]);

describe('extractPiecewiseCuts : où la formule change', () => {
	it('x < 2, x ≥ 2 → 2', () => {
		const node = piecewise([
			piecewisePiece(relation('<', x, number('2')), x),
			piecewisePiece(relation('>=', x, number('2')), number('4'))
		]);
		expect(extractPiecewiseCuts(node)).toEqual([2]);
	});

	it('x ≠ 1, x = 1 → 1', () => {
		expect(extractPiecewiseCuts(holeFilledWith('5'))).toEqual([1]);
	});

	it('« ou » de points : x = 0 ou x = 1 → 0 et 1', () => {
		const node = piecewise(
			[
				piecewisePiece(
					logicalOr(relation('=', x, number('0')), relation('=', x, number('1'))),
					number('0')
				)
			],
			x
		);
		expect(extractPiecewiseCuts(node)).toEqual([0, 1]);
	});

	it('« et » : x ≠ 0 et x ≠ 1 → 0 et 1', () => {
		const node = piecewise([
			piecewisePiece(logicalAnd(relation('!=', x, number('0')), relation('!=', x, number('1'))), x)
		]);
		expect(extractPiecewiseCuts(node)).toEqual([0, 1]);
	});

	it('un curseur : x = k avec k = 3 → 3', () => {
		const node = piecewise([piecewisePiece(relation('=', x, variable('k')), number('5'))], x);
		expect(extractPiecewiseCuts(node, { k: 3 })).toEqual([3]);
	});

	it('pas un nœud par morceaux → rien', () => {
		expect(extractPiecewiseCuts(x)).toEqual([]);
	});
});

/** Les ronds, ordonnées arrondies (les sondes sont justes à 10⁻⁹ près). */
function rounded(cut: { markers: readonly { x: number; y: number; filled: boolean }[] }) {
	return cut.markers.map((m) => ({ ...m, y: Math.round(m.y * 1e6) / 1e6 + 0 }));
}

describe('cutMarkers : les ronds à une coupure', () => {
	it('saut : x pour x < 2, 4 pour x ≥ 2 → vide en (2 ; 2), plein en (2 ; 4)', () => {
		const node = piecewise([
			piecewisePiece(relation('<', x, number('2')), x),
			piecewisePiece(relation('>=', x, number('2')), number('4'))
		]);
		const cut = cutMarkers(2, evaluatorOf(node));
		expect(cut.jump).toBe(true);
		expect(rounded(cut)).toEqual([
			{ x: 2, y: 2, filled: false },
			{ x: 2, y: 4, filled: true }
		]);
	});

	it('trou bouché ailleurs : x + 1 pour x ≠ 1, 5 pour x = 1 → vide en (1 ; 2), plein en (1 ; 5)', () => {
		const cut = cutMarkers(1, evaluatorOf(holeFilledWith('5')));
		expect(cut.jump).toBe(false);
		expect(rounded(cut)).toEqual([
			{ x: 1, y: 2, filled: false },
			{ x: 1, y: 5, filled: true }
		]);
	});

	it('Q5 : trou bouché au même endroit → un rond plein en (1 ; 2)', () => {
		const cut = cutMarkers(1, evaluatorOf(holeFilledWith('2')));
		expect(rounded(cut)).toEqual([{ x: 1, y: 2, filled: true }]);
	});

	it('Q5 : coupure sans saut, x pour x < 2, 2 pour x ≥ 2 → un rond plein', () => {
		const node = piecewise([
			piecewisePiece(relation('<', x, number('2')), x),
			piecewisePiece(relation('>=', x, number('2')), number('2'))
		]);
		expect(rounded(cutMarkers(2, evaluatorOf(node)))).toEqual([{ x: 2, y: 2, filled: true }]);
	});

	it('trou jamais bouché : x pour x ≠ 0 → un rond vide en (0 ; 0)', () => {
		const node = piecewise([piecewisePiece(relation('!=', x, number('0')), x)]);
		expect(rounded(cutMarkers(0, evaluatorOf(node)))).toEqual([{ x: 0, y: 0, filled: false }]);
	});

	it('point sans courbe autour : 1/x pour x ≠ 0, 0 pour x = 0 → un point plein seul', () => {
		const node = piecewise(
			[piecewisePiece(relation('=', x, number('0')), number('0'))],
			fraction(number('1'), x)
		);
		expect(rounded(cutMarkers(0, evaluatorOf(node)))).toEqual([{ x: 0, y: 0, filled: true }]);
	});
});

describe('avoidingCuts : la courbe ne passe jamais par la valeur à la coupure', () => {
	it('échantillonnée pile en 1, elle prend la valeur juste à côté (2), pas le point (5)', () => {
		const at = avoidingCuts(evaluatorOf(holeFilledWith('5')), [1]);
		expect(at(1)).toBeCloseTo(2, 6);
		expect(at(3)).toBe(4);
	});
});
