/**
 * Familles périodiques de valeurs interdites, en calcul exact (c + q·π + k·p·π, k ∈ ℤ).
 *
 * Partagé par `algebra.ts` (intersection et réunion de deux domaines) et
 * `compute.ts` (domaine d'un produit, d'une somme). Les calculs passent par la
 * brique `periodic-points` (ADR 0047), en EXACT seulement : le domaine refuse
 * ce qui ne se lit pas `c + q·π`.
 *
 * Étape 1 de l'ADR 0047 : la forme de `PeriodicExclusion` admet plusieurs bases
 * et des points isolés, mais ces fonctions ne rendent encore qu'UNE famille
 * sans point isolé (kπ et π/2 + kπ → kπ/2), sinon `null`, comme avant.
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import type { PeriodicExclusion } from './types';
import { subRational, mulRational, divRational, floorRational } from '../normal/rational';
import { periodicExclusion } from './factory';
import {
	type PeriodicPoints,
	commonPeriodicPoints as commonPoints,
	nodeKit,
	nodeNumber,
	piAffineNode,
	piAffineParts,
	piMultipleNode,
	piPeriodParts,
	unionPeriodicPoints
} from '../periodic-points';

/** Une seule famille `basePoint + k·period`, sans point isolé. */
export interface SinglePeriodicFamily {
	readonly basePoint: MathNode;
	readonly period: MathNode;
}

/**
 * La famille unique d'une exclusion périodique, `null` quand elle a plusieurs
 * bases ou des points isolés. Un lecteur qui ne sait lire qu'une famille
 * REFUSE le cas `null` (même chemin de refus que pour ce qu'il ne sait pas) ;
 * il ne lit jamais la première base seule.
 */
export function singlePeriodicFamily(pe: PeriodicExclusion): SinglePeriodicFamily | null {
	if (pe.basePoints.length !== 1 || pe.isolatedPoints.length > 0) return null;
	return { basePoint: pe.basePoints[0], period: pe.period };
}

function sameNodeNumber(x: MathNode, y: MathNode): boolean {
	const [vx, vy] = [nodeNumber(x), nodeNumber(y)];
	return vx !== null && vy !== null && Math.abs(vx - vy) < 1e-12;
}

/**
 * Deux exclusions d'UNE famille chacune qui décrivent le même ensemble (même
 * période, bases décalées d'une période). Comparaison approchée à 10⁻¹²,
 * gardée telle quelle à l'étape 1 de l'ADR 0047 (aucune réponse ne change).
 */
export function samePeriodicFamily(a: PeriodicExclusion, b: PeriodicExclusion): boolean {
	const fa = singlePeriodicFamily(a);
	const fb = singlePeriodicFamily(b);
	if (fa === null || fb === null) return false;
	const pa = nodeNumber(fa.period);
	const pb = nodeNumber(fb.period);
	const ba = nodeNumber(fa.basePoint);
	const bb = nodeNumber(fb.basePoint);
	if (pa === null || pb === null || ba === null || bb === null) return false;
	if (Math.abs(pa - pb) > 1e-12) return false;
	const k = Math.round((ba - bb) / pa);
	return Math.abs(ba - bb - k * pa) < 1e-12;
}

/** L'exclusion lue comme un ensemble de points de la brique ; `null` si la période n'a pas de valeur. */
function toPoints(pe: PeriodicExclusion): PeriodicPoints<MathNode> | null {
	const numeric = nodeNumber(pe.period);
	if (numeric === null || numeric <= 0) return null;
	return {
		bases: pe.basePoints,
		period: { node: pe.period, numeric },
		isolated: pe.isolatedPoints
	};
}

/** `r mod p` dans [0 ; p[ (p > 0). */
function modRational(r: Rational, p: Rational): Rational {
	const k = floorRational(divRational(r, p));
	return subRational(r, mulRational(p, { n: k, d: 1n }));
}

/**
 * Un résultat de la brique écrit comme l'écrivait le domaine : UNE famille,
 * base c + qπ avec q ramené dans [0 ; p[, période p·π ; ou l'une des deux
 * familles d'origine, inchangée, quand elle décrit le même ensemble. `null`
 * pour plusieurs bases ou des points isolés (pas encore rendus, étape 2).
 */
function asSingleExclusion(
	points: PeriodicPoints<MathNode>,
	a: PeriodicExclusion,
	b: PeriodicExclusion
): PeriodicExclusion | null {
	if (points.bases.length !== 1 || points.period === null || points.isolated.length > 0) {
		return null;
	}
	const base = piAffineParts(points.bases[0]);
	const p = piPeriodParts(points.period.node);
	if (base === null || p === null) return null;
	const family = periodicExclusion(piAffineNode(base.c, modRational(base.q, p)), piMultipleNode(p));
	// Le même ensemble qu'une des deux : son écriture d'origine, inchangée
	if (samePeriodicFamily(family, a) && sameNodeNumber(family.period, a.period)) return a;
	if (samePeriodicFamily(family, b) && sameNodeNumber(family.period, b.period)) return b;
	return family;
}

/**
 * La réunion des deux familles (les x interdits par l'une OU l'autre), quand
 * elle forme encore une seule famille : kπ et π/2 + kπ → kπ/2 ; π/4 + kπ/2 et
 * kπ ne se rangent pas en une famille (`null`). Calcul exact par la brique.
 * Rend l'une des deux familles d'origine, inchangée, quand elle suffit.
 */
export function mergePeriodicFamilies(
	a: PeriodicExclusion,
	b: PeriodicExclusion
): PeriodicExclusion | null {
	if (samePeriodicFamily(a, b)) return a;
	const [pa, pb] = [toPoints(a), toPoints(b)];
	if (pa === null || pb === null) return null;
	const merged = unionPeriodicPoints([pa, pb], nodeKit);
	return merged === null ? null : asSingleExclusion(merged, a, b);
}

/**
 * Aucun point commun, sans rien recopier sur une période commune : tout se lit
 * `c + q·π` et aucune partie rationnelle `c` de `a` n'est celle d'un point de
 * `b` (c + qπ = c' + q'π impose c = c', π irrationnel). Décidé AVANT le plafond
 * des points : `1/2 + kπ/300` et `π/3 + 2kπ` sont disjoints, pas indécidables.
 */
function shiftsAllDiffer(a: PeriodicExclusion, b: PeriodicExclusion): boolean {
	if (piPeriodParts(a.period) === null || piPeriodParts(b.period) === null) return false;
	const partsA = [...a.basePoints, ...a.isolatedPoints].map(piAffineParts);
	const partsB = [...b.basePoints, ...b.isolatedPoints].map(piAffineParts);
	return partsA.every(
		(x) => x !== null && partsB.every((y) => y !== null && subRational(x.c, y.c).n !== 0n)
	);
}

/**
 * Les points communs aux deux familles : `'none'` quand il n'y en a aucun
 * (kπ et π/2 + kπ), la famille commune sinon (kπ et kπ/2 → kπ), `null` hors du
 * calcul exact ou quand le résultat n'est pas une seule famille.
 */
export function commonPeriodicPoints(
	a: PeriodicExclusion,
	b: PeriodicExclusion
): PeriodicExclusion | 'none' | null {
	if (samePeriodicFamily(a, b)) return a;
	if (shiftsAllDiffer(a, b)) return 'none';
	const [pa, pb] = [toPoints(a), toPoints(b)];
	if (pa === null || pb === null) return null;
	const common = commonPoints(pa, pb, nodeKit);
	if (common === null) return null;
	if (common.bases.length === 0 && common.isolated.length === 0) return 'none';
	return asSingleExclusion(common, a, b);
}
