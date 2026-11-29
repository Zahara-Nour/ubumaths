/**
 * Réunion de familles périodiques de solutions
 *
 * `sin x · cos x = 0` a DEUX familles (kπ et π/2 + kπ) ; le produit nul n'en
 * gardait que la première, et le module de signe, qui énumère les zéros d'un
 * intervalle borné à partir de la famille, en perdait la moitié. Même chose
 * pour un changement de variable : `sin²x = 1/4` réunit les familles de
 * `sin x = 1/2` et de `sin x = −1/2`.
 *
 * @module mathAST/solve/periodic
 */

import type { MathNode } from '../types';
import type { PeriodicSolutionFamily, Solution } from './types';
import { add, divide, multiply, number, subtract } from '../factory';
import { canonicalForm } from '../normal';
import { computeNumericValue } from '../eval/numeric-value';
import {
	type PeriodicOptions,
	type PeriodicPoints,
	type PointKit,
	differencePeriodicPoints,
	unionPeriodicPoints
} from '../periodic-points';

// =============================================================================
// Constantes
// =============================================================================

/** Nombre maximal de divisions de la période (2π → π → π/2 → …). */
const MAX_DIVISIONS = 4;

/**
 * Diviseurs essayés par défaut : 2 (2π → π). La division par 3 (2π → 2π/3)
 * est demandée par `tryTrigEquality` seul (`cos 2x = cos x` → 2kπ/3) : ailleurs
 * elle réécrivait l'écriture du manuel (`2cos²x − cos x − 1 = 0` : cos x = 1
 * ou cos x = −1/2 devenait 2kπ/3, revue 2026-10-09).
 */
const DEFAULT_DIVISORS: readonly number[] = [2];

export interface MergeOptions {
	/** Diviseurs de la période essayés, dans l'ordre (par défaut : 2) */
	readonly divisors?: readonly number[];
}

/** Plus grand multiple essayé de la plus longue période pour la période commune. */
const MAX_COMMON_MULTIPLE = 12;

// =============================================================================
// Les solutions, points de la brique `periodic-points`
// =============================================================================

/** `x₀ + k·T` (k ≠ 0), écrit comme le solveur écrit ses solutions. */
function shiftedValue(value: MathNode, k: number, period: MathNode): MathNode {
	const turns = multiply(number(String(Math.abs(k))), period, 'implicit');
	return canonicalForm(k < 0 ? subtract(value, turns) : add(value, turns));
}

/**
 * Une recopie `x₀ + k·T` garde les autres champs de la solution (exactitude,
 * condition) ; sa valeur approchée est celle calculée par la brique.
 */
const SOLUTION_KIT: PointKit<Solution> = {
	node: (solution) => solution.value,
	numeric: (solution) => solution.approximate ?? computeNumericValue(solution.value),
	translate: (solution, k, period, numeric) => ({
		...solution,
		value: k === 0 ? solution.value : shiftedValue(solution.value, k, period.node),
		approximate: numeric
	}),
	multiplyPeriod: (period: MathNode, m: number) =>
		canonicalForm(multiply(number(String(m)), period, 'implicit')),
	dividePeriod: (period: MathNode, d: number) =>
		canonicalForm(divide(period, number(String(d)), 'fraction'))
};

// =============================================================================
// API
// =============================================================================

/**
 * La réunion de familles périodiques, ou `null` si leurs périodes n'ont pas
 * de multiple commun simple (au plus 12 fois la plus longue).
 *
 * Calcul de la brique `periodic-points` (ADR 0047), exact quand les solutions
 * se lisent `c + q·π`, approché sinon (`arcsin(1/3) + 2kπ`) : les bases de
 * chaque famille sont recopiées sur la période commune (`x₀ + k·T` pour
 * k = 0 … L/T − 1), dédoublonnées modulo cette période, puis la période est
 * réduite si l'ensemble le permet (diviseurs `options.divisors`, au plus
 * quatre divisions) ; de chaque orbite réunie, la base la plus proche de 0,
 * ou la valeur sans π de la famille quand il y en a une (`−2 + kπ`).
 */
export function mergePeriodicFamilies(
	families: readonly PeriodicSolutionFamily[],
	options: MergeOptions = {}
): PeriodicSolutionFamily | null {
	if (families.length === 0) return null;

	const merged = unionPeriodicPoints(families.map(pointsOf), SOLUTION_KIT, brickOptions(options));
	return merged === null ? null : familyOf(merged);
}

/**
 * La famille privée d'autres solutions : une famille (`removed`) et des
 * points (`points`) — `sin 2x / sin x = 0` : kπ/2 privé des kπ → π/2 + kπ
 * (V144). `null` si le reste ne s'écrit pas en famille : vide, ou famille
 * privée d'un de ses points (`sin x / x` : kπ privé de 0), ou indécidable.
 */
export function differencePeriodicFamily(
	family: PeriodicSolutionFamily,
	removed: PeriodicSolutionFamily | undefined,
	points: readonly Solution[]
): PeriodicSolutionFamily | null {
	const removedPoints: PeriodicPoints<Solution> =
		removed === undefined
			? { bases: [], period: null, isolated: points }
			: { ...pointsOf(removed), isolated: [...(removed.isolatedSolutions ?? []), ...points] };
	const rest = differencePeriodicPoints(
		pointsOf(family),
		removedPoints,
		SOLUTION_KIT,
		brickOptions({})
	);
	return rest === null ? null : familyOf(rest);
}

/** Une famille du solveur, ensemble de points de la brique. */
function pointsOf(family: PeriodicSolutionFamily): PeriodicPoints<Solution> {
	return {
		bases: family.baseSolutions,
		period: { node: family.period, numeric: family.periodNumeric },
		isolated: family.isolatedSolutions ?? []
	};
}

/** Un ensemble de la brique, famille du solveur — `null` sans famille. */
function familyOf(points: PeriodicPoints<Solution>): PeriodicSolutionFamily | null {
	if (points.period === null || points.bases.length === 0) return null;
	return {
		baseSolutions: points.bases,
		period: points.period.node,
		periodNumeric: points.period.numeric,
		...(points.isolated.length > 0 ? { isolatedSolutions: points.isolated } : {})
	};
}

/** Les réglages de la brique pour le solveur : approché permis, sans borne de points. */
function brickOptions(options: MergeOptions): PeriodicOptions {
	return {
		approximate: true,
		divisors: options.divisors ?? DEFAULT_DIVISORS,
		maxDivisions: MAX_DIVISIONS,
		maxCommonMultiple: MAX_COMMON_MULTIPLE,
		maxPoints: Number.POSITIVE_INFINITY
	};
}
