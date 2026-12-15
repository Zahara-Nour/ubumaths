/**
 * Les extremums d'une réponse de `.variations` (PR C10b-2 du chantier
 * `registre-reference`) : rangés en POINTS (abscisse, ordonnée, nature) que la
 * vue Graphe lit, et la réponse APPROCHÉE écrite quand l'étude exacte en a
 * manqué ou n'a pas conclu (Q-C10b2-1 à 3 (a) de David, 2026-12-04).
 *
 * @module mathAST/cli/commands/variations-points
 */

import type { AnswerCoordinate, AnswerPoint } from '../web/types';
import type { ApproachReason, IntervalExtremum } from '../../variations/extrema-on-interval';
import type { ExtremumType } from '../../variations/types';
import { formatEndpointValue } from '../../domain/format';
import { variationValueLatex } from '../../variations/latex';
import { approximateCoordinate, exactCoordinate } from './solve-points';

// =============================================================================
// Constantes
// =============================================================================

/** Le nom d'un extremum dans une phrase. */
const EXTREMUM_NAME: Readonly<Record<ExtremumType, string>> = {
	local_minimum: 'minimum local',
	local_maximum: 'maximum local',
	global_minimum: 'minimum global',
	global_maximum: 'maximum global'
};

/** Ce qui précède la liste approchée, selon ce qui a empêché l'étude exacte. */
const LEAD: Readonly<Record<ApproachReason, string>> = {
	missed: 'Extremums approchés : ',
	derivative: 'Je ne sais pas étudier le signe de la dérivée ; extremums approchés : ',
	unresolved: "Je ne sais pas résoudre f'(x) = 0 ; extremums approchés : ",
	crowded: 'Trop d’extremums pour une étude exacte ; extremums approchés : '
};

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Une coordonnée approchée sans ses zéros de fin : `f(-2,1708) ≈ -1`, pas
 * `≈ -1,0000` (l'exemple de David, Q-C10b2-1).
 */
export function approximateTrimmed(value: number): AnswerCoordinate | null {
	const coordinate = approximateCoordinate(value);
	if (coordinate === null) return null;
	const trim = (written: string) =>
		written.replace(/^(-?\d+)\.(\d*?)0+$/, '$1.$2').replace(/\.$/, '');
	return { ...coordinate, text: trim(coordinate.text), latex: trim(coordinate.latex) };
}

/** Les deux coordonnées d'un extremum, ou `null` si l'une n'a pas de valeur. */
function coordinates(
	extremum: IntervalExtremum
): { x: AnswerCoordinate; y: AnswerCoordinate } | null {
	const x =
		extremum.exact && extremum.x !== undefined
			? exactCoordinate(extremum.x, false, extremum.xValue)
			: approximateTrimmed(extremum.xValue);
	const y =
		extremum.exact && extremum.y !== undefined
			? exactCoordinate(extremum.y, false, extremum.yValue)
			: approximateTrimmed(extremum.yValue);
	return x === null || y === null ? null : { x, y };
}

/**
 * Les points des extremums, triés par abscisse (`point1`, `point2`…) ; `null`
 * sans extremum, ou si l'un n'a pas de valeur réelle.
 */
export function extremaPoints(extrema: readonly IntervalExtremum[]): AnswerPoint[] | null {
	if (extrema.length === 0) return null;
	const points: AnswerPoint[] = [];
	for (const extremum of [...extrema].sort((a, b) => a.xValue - b.xValue)) {
		const pair = coordinates(extremum);
		if (pair === null) return null;
		points.push({ id: `point${points.length + 1}`, ...pair, extremum: extremum.type });
	}
	return points;
}

/** Un extremum écrit : `minimum local : f(2) ≈ 0`, `maximum local : f(-√(2π)/2) = 1`. */
function extremumText(extremum: IntervalExtremum, point: AnswerPoint): string {
	const x =
		point.x.exact && extremum.x !== undefined ? formatEndpointValue(extremum.x) : point.x.text;
	const y =
		point.y.exact && extremum.y !== undefined ? formatEndpointValue(extremum.y) : point.y.text;
	const relation = point.y.exact ? '=' : '≈';
	return `${EXTREMUM_NAME[extremum.type]} : f(${x}) ${relation} ${y}`;
}

/** Le même, en LaTeX. */
function extremumLatex(extremum: IntervalExtremum, point: AnswerPoint): string {
	const x =
		point.x.exact && extremum.x !== undefined ? variationValueLatex(extremum.x) : point.x.latex;
	const y =
		point.y.exact && extremum.y !== undefined ? variationValueLatex(extremum.y) : point.y.latex;
	const relation = point.y.exact ? '=' : '\\approx';
	return `\\text{${EXTREMUM_NAME[extremum.type]} : } f\\left(${x}\\right) ${relation} ${y}`;
}

/**
 * La réponse approchée : texte, LaTeX et points. `null` sans extremum (ou un
 * point sans valeur) : à l'appelant de dire qu'il n'en a trouvé aucun.
 */
export function approachedAnswer(
	reason: ApproachReason,
	extrema: readonly IntervalExtremum[]
): { text: string; latex: string; points: AnswerPoint[] } | null {
	const sorted = [...extrema].sort((a, b) => a.xValue - b.xValue);
	const points = extremaPoints(sorted);
	if (points === null) return null;
	const text = LEAD[reason] + sorted.map((e, i) => extremumText(e, points[i])).join(' ; ');
	const latex =
		`\\text{${LEAD[reason].trimEnd()} }` +
		sorted.map((e, i) => extremumLatex(e, points[i])).join(' \\text{ ; } ');
	return { text, latex, points };
}
