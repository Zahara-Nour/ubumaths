/**
 * Familles périodiques de valeurs interdites, en calcul exact (c + q·π + k·p·π, k ∈ ℤ).
 *
 * Partagé par `algebra.ts` (intersection et réunion de deux domaines) et
 * `compute.ts` (domaine d'un produit, d'une somme). Les calculs passent par la
 * brique `periodic-points` (ADR 0047), en EXACT seulement : le domaine refuse
 * ce qui ne se lit pas `c + q·π`.
 *
 * Étape 2 de l'ADR 0047 : ces fonctions rendent plusieurs bases sur une
 * période commune et des points isolés (`{−π/4 ; 0 ; π/4} + kπ`, `{1}` à côté
 * de `π/2 + kπ`), écrits selon la règle commune (celle du solveur).
 */

import type { MathNode } from '../types';
import { findNodes } from '../transforms';
import type { Rational } from '../normal/types';
import type { PeriodicExclusion } from './types';
import {
	subRational,
	mulRational,
	isZero as isRationalZero,
	rationalToNumber
} from '../normal/rational';
import { periodicExclusionPoints } from './factory';
import { isIntegerRatio, sameRational } from '../periodic-points/exact';
import {
	type PiAffine,
	type PeriodicPoints,
	commonPeriodicPoints as commonPoints,
	hasPiFreeSibling,
	turnsToCentre,
	nodeKit,
	nodeNumber,
	piAffineNode,
	piAffineParts,
	piMultipleNode,
	piPeriodParts,
	unionPeriodicPoints
} from '../periodic-points';

/**
 * Un nombre à plus de six décimales : une valeur approchée. Le même critère
 * que `hasApproximateValue` (`pedagogical-domain/dispatch.ts`).
 */
const APPROXIMATE_NUMBER = /\.\d{7,}/;

function hasApproximateNumber(node: MathNode): boolean {
	return findNodes(node, (n) => n.type === 'number' && APPROXIMATE_NUMBER.test(n.value)).length > 0;
}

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

/** Les bases d'une exclusion, lues `c + q·π`, et sa période `p·π` ; `null` hors du calcul exact. */
function exactFamily(
	bases: readonly MathNode[],
	period: MathNode
): { bases: PiAffine[]; p: Rational } | null {
	const p = piPeriodParts(period);
	if (p === null) return null;
	const parts: PiAffine[] = [];
	for (const base of bases) {
		const exact = piAffineParts(base);
		if (exact === null) return null;
		parts.push(exact);
	}
	return { bases: parts, p };
}

/** Deux familles exactes qui décrivent le même ensemble (même période, mêmes bases modulo la période). */
function sameExactFamily(
	x: { bases: PiAffine[]; p: Rational },
	y: { bases: PiAffine[]; p: Rational }
): boolean {
	if (!sameRational(x.p, y.p) || x.bases.length !== y.bases.length) return false;
	const congruent = (u: PiAffine, v: PiAffine) =>
		sameRational(u.c, v.c) && isIntegerRatio(subRational(u.q, v.q), x.p);
	return (
		x.bases.every((u) => y.bases.some((v) => congruent(u, v))) &&
		y.bases.every((v) => x.bases.some((u) => congruent(u, v)))
	);
}

/**
 * La base `c + q·π` ramenée, modulo `p·π`, au plus près de 0 (la positive à
 * égalité) : 3π/4 + kπ → −π/4 + kπ ; π/2 − 2 + kπ garde son écriture.
 * `aside` : la famille de ce décalage a une valeur sans π ; le décalage est
 * mis de côté et q seul ramené près de 0 (π/2 − 1 + kπ/2 → −1 + kπ/2 ;
 * 5π/4 − 3 + kπ → π/4 − 3 + kπ), comme le solveur (`aroundPiFreeBase`).
 */
function closestToZero(base: PiAffine, p: Rational, aside: boolean): PiAffine {
	let k: bigint;
	if (isRationalZero(base.c) || aside) {
		// Exact : q − k·p dans ]−p/2 ; p/2]
		k = turnsToCentre(base.q, p);
	} else {
		// c ≠ 0 rationnel, π irrationnel : jamais d'égalité, l'arrondi suffit
		const value = rationalToNumber(base.c) + rationalToNumber(base.q) * Math.PI;
		k = BigInt(Math.round(value / (rationalToNumber(p) * Math.PI)));
	}
	return { c: base.c, q: subRational(base.q, mulRational(p, { n: k, d: 1n })) };
}

function piAffineValue(x: PiAffine): number {
	return rationalToNumber(x.c) + rationalToNumber(x.q) * Math.PI;
}

/**
 * Un résultat de la brique écrit en exclusion du domaine, `null` sans
 * famille (des points isolés seuls) ou hors du calcul exact.
 *
 * - les familles décrivent le même ensemble que celles d'une exclusion
 *   d'origine : ses bases et sa période gardent leur écriture (une seule
 *   fonction, `tan(x + 1)` : −1 + π/2 + kπ) ; rien d'ajouté : elle-même ;
 * - sinon, règle commune de l'ADR 0047 (celle du solveur) : période la plus
 *   courte, chaque base au plus près de 0, en ordre croissant,
 *   `{−π/4 ; 0 ; π/4} + kπ` ; la valeur sans π d'une famille est sa base, `−1 + kπ/2` ;
 * - les points isolés (hors des familles, distincts) en ordre croissant,
 *   écrits comme l'appelant.
 */
function asExclusion(
	points: PeriodicPoints<MathNode>,
	originals: readonly PeriodicExclusion[]
): PeriodicExclusion | null {
	if (points.bases.length === 0 || points.period === null) return null;
	const family = exactFamily(points.bases, points.period.node);
	if (family === null) return null;
	const isolated = points.isolated;

	for (const original of originals) {
		const own = exactFamily(original.basePoints, original.period);
		if (own === null || !sameExactFamily(own, family)) continue;
		if (isolated.length === 0 && original.isolatedPoints.length === 0) return original;
		return periodicExclusionPoints(original.basePoints, original.period, isolated);
	}

	const bases = family.bases
		.map((base) => closestToZero(base, family.p, hasPiFreeSibling(base, family.bases, family.p)))
		.sort((x, y) => piAffineValue(x) - piAffineValue(y))
		.map((base) => piAffineNode(base.c, base.q));
	const [head, ...tail] = bases;
	if (head === undefined) return null;
	return periodicExclusionPoints([head, ...tail], piMultipleNode(family.p), isolated);
}

/**
 * La réunion des deux exclusions (les x interdits par l'une OU l'autre) :
 * kπ et π/2 + kπ → kπ/2 ; kπ et π/4 + kπ/2 → {−π/4 ; 0 ; π/4} + kπ ; leurs
 * points isolés, sauf ceux déjà dans la famille. `null` hors du calcul exact,
 * pour des périodes sans commune mesure ou plus de 512 points.
 * Rend l'une des deux exclusions d'origine, inchangée, quand elle suffit.
 */
export function mergePeriodicFamilies(
	a: PeriodicExclusion,
	b: PeriodicExclusion
): PeriodicExclusion | null {
	if (samePeriodicFamily(a, b)) return a;
	const [pa, pb] = [toPoints(a), toPoints(b)];
	if (pa === null || pb === null) return null;
	const merged = unionPeriodicPoints([pa, pb], nodeKit);
	return merged === null ? null : asExclusion(merged, [a, b]);
}

/**
 * L'exclusion privée en plus des `points` (1/((x − 1) cos x), tan x + 1/(x − 3)) :
 * ils deviennent des points isolés, sauf ceux déjà dans la famille
 * ((x − π) sin x : π est un kπ). `null` hors du calcul exact (x − √2, valeur approchée).
 */
export function excludeIsolatedPoints(
	pe: PeriodicExclusion,
	points: readonly MathNode[]
): PeriodicExclusion | null {
	// Une valeur approchée (racine numérique, 1,2599210498948732) n'est pas un
	// rationnel exact : refus, plutôt que seize décimales dans la réponse
	if (points.some(hasApproximateNumber)) return null;
	const own = toPoints(pe);
	if (own === null) return null;
	const merged = unionPeriodicPoints([own, { bases: [], period: null, isolated: points }], nodeKit);
	return merged === null ? null : asExclusion(merged, [pe]);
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
 * (kπ et π/2 + kπ), les points communs sinon (kπ et kπ/2 → kπ), `null` hors du
 * calcul exact ou quand il ne reste que des points isolés (pas de famille :
 * l'appelant garde son repli).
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
	return asExclusion(common, [a, b]);
}
