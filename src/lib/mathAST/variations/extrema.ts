/**
 * Extrema - Finding and classifying local/global extrema
 *
 * This module identifies extrema (minima and maxima) by analyzing sign changes
 * of the derivative. At each critical point, the derivative's sign change pattern
 * determines if the point is a local minimum, maximum, or inflection point.
 *
 * Algorithm:
 * - For each critical point, examine adjacent monotonic intervals
 * - Sign change from - to +: local minimum (f decreases then increases)
 * - Sign change from + to -: local maximum (f increases then decreases)
 * - No sign change or same sign: not an extremum (inflection or saddle)
 *
 * Global extrema are determined by comparing all local extrema and boundary values.
 *
 * @module mathAST/variations/extrema
 */

import type { MathNode } from '../types';
import type { Domain, IntervalSet } from '../domain/types';
import type {
	ExtremumInfo,
	ExtremumType,
	CriticalPointInfo,
	MonotonicInterval,
	BoundaryLimit
} from './types';
import { evaluate } from '../eval';
import { subtract } from '../factory';
import { isAddition, isSubtraction } from '../guards';
import { mapNode } from '../transforms';
import { substitute } from '../eval/substitute';
import { exactImageToShow } from './critical-points';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import { containsNode } from '../domain/algebra';

// =============================================================================
// Types
// =============================================================================

/**
 * Result of classifying a critical point.
 */
export type ExtremumClassification = 'local_minimum' | 'local_maximum' | 'inflection' | null;

/**
 * Boundary value information for global extrema comparison.
 */
export interface BoundaryValue {
	/** The x-coordinate at the boundary */
	readonly x: MathNode;
	/** The y-value at the boundary */
	readonly y: number;
	/**
	 * `false` pour une LIMITE en une borne ouverte ou infinie : la valeur n'est
	 * pas atteinte, elle ne peut pas être un extremum. Absent = atteinte.
	 */
	readonly attained?: boolean;
	/** Son écriture exacte, si elle est calculée. */
	readonly exact?: MathNode;
}

// =============================================================================
// Main Functions
// =============================================================================

/**
 * Find all extrema based on sign changes of f'(x).
 *
 * Examines each critical point and its adjacent monotonic intervals to
 * determine if the point is an extremum (local min or max).
 *
 * @param expr - The original expression f(x)
 * @param variable - The variable name (e.g., 'x')
 * @param criticalPoints - Critical points found by findCriticalPoints
 * @param monotonicIntervals - Monotonic intervals from buildMonotonicIntervals
 * @param domain - The domain of the function
 * @returns Array of ExtremumInfo for all identified extrema
 *
 * @example
 * // For f(x) = x^2 with critical point at x=0:
 * // - Decreasing on ]-inf ; 0[
 * // - Increasing on ]0 ; +inf[
 * // => Local minimum at x=0 (sign change - to +)
 */
export function findExtrema(
	expr: MathNode,
	variable: string,
	criticalPoints: readonly CriticalPointInfo[],
	monotonicIntervals: readonly MonotonicInterval[],
	domain: Domain
): ExtremumInfo[] {
	const extrema: ExtremumInfo[] = [];

	for (const criticalPoint of criticalPoints) {
		// Skip if the critical point is outside the domain
		if (!isPointInDomain(criticalPoint, domain)) {
			continue;
		}

		// Find adjacent intervals
		const { before, after } = findAdjacentIntervals(criticalPoint.x, monotonicIntervals);

		// Classify the extremum
		const classification = classifyExtremum(criticalPoint, before, after);

		// Only add if it's an actual extremum (not inflection or null)
		if (classification === 'local_minimum' || classification === 'local_maximum') {
			// Compute y-value if not already present
			const yValue = criticalPoint.y ?? computeYValue(expr, variable, criticalPoint.x);
			const yApprox = criticalPoint.yApproximate ?? computeYApproximate(yValue);

			extrema.push({
				x: criticalPoint.x,
				xApproximate: criticalPoint.xApproximate,
				y: yValue,
				yApproximate: yApprox,
				type: classification,
				exact: criticalPoint.exact
			});
		}
	}

	return extrema;
}

/**
 * Classify a critical point as local min, local max, or inflection.
 *
 * Based on the first derivative test:
 * - f' changes from - to +: local minimum
 * - f' changes from + to -: local maximum
 * - No sign change: inflection point (not an extremum)
 *
 * @param criticalPoint - The critical point to classify
 * @param beforeInterval - The monotonic interval immediately before the point
 * @param afterInterval - The monotonic interval immediately after the point
 * @returns The extremum type, or null if not an extremum
 */
export function classifyExtremum(
	criticalPoint: CriticalPointInfo,
	beforeInterval: MonotonicInterval | null,
	afterInterval: MonotonicInterval | null
): ExtremumClassification {
	// Need both intervals to determine extremum type
	if (!beforeInterval || !afterInterval) {
		return null;
	}

	const beforeMono = beforeInterval.monotonicity;
	const afterMono = afterInterval.monotonicity;

	// Handle unknown monotonicity
	if (beforeMono === 'unknown' || afterMono === 'unknown') {
		return null;
	}

	// Local minimum: decreasing before, increasing after (sign - to +)
	if (beforeMono === 'decreasing' && afterMono === 'increasing') {
		return 'local_minimum';
	}

	// Local maximum: increasing before, decreasing after (sign + to -)
	if (beforeMono === 'increasing' && afterMono === 'decreasing') {
		return 'local_maximum';
	}

	// Inflection point or constant transition: not an extremum
	// Examples:
	// - increasing -> increasing (no change)
	// - constant -> increasing (saddle-like)
	return 'inflection';
}

/**
 * Find adjacent intervals around a critical point.
 *
 * Searches through the monotonic intervals to find:
 * - The interval immediately to the left of the point
 * - The interval immediately to the right of the point
 *
 * @param x - The x-coordinate of the critical point
 * @param intervals - Array of monotonic intervals
 * @returns Object with before and after intervals (may be null)
 */
export function findAdjacentIntervals(
	x: MathNode,
	intervals: readonly MonotonicInterval[]
): { before: MonotonicInterval | null; after: MonotonicInterval | null } {
	const xNumeric = evaluateToNumber(x);

	if (xNumeric === null) {
		return { before: null, after: null };
	}

	let before: MonotonicInterval | null = null;
	let after: MonotonicInterval | null = null;

	for (const interval of intervals) {
		const lower = endpointToNumber(interval.interval.lower.value);
		const upper = endpointToNumber(interval.interval.upper.value);

		if (!Number.isFinite(lower) && !Number.isFinite(upper)) {
			continue;
		}

		// Un intervalle réduit à un point (`constant [a ; a]`, émis pour le zéro
		// de la dérivée) n'est pas un voisin : il SÉPARE les deux vrais voisins.
		// Le retenir revient à comparer « constant » à « croissant » au lieu de
		// « décroissant » à « croissant », et aucun extremum n'est jamais trouvé.
		// On ne le supprime pas de `monotonicIntervals` : le tableau de
		// variations (`format.ts`) s'en sert pour afficher la colonne du point.
		if (Number.isFinite(lower) && Number.isFinite(upper) && Math.abs(upper - lower) < 1e-10) {
			continue;
		}

		// Check if this interval is immediately before x
		// Upper bound should be at or near x
		if (Number.isFinite(upper) && Math.abs(upper - xNumeric) < 1e-10) {
			before = interval;
		}

		// Check if this interval is immediately after x
		// Lower bound should be at or near x
		if (Number.isFinite(lower) && Math.abs(lower - xNumeric) < 1e-10) {
			after = interval;
		}
	}

	return { before, after };
}

/**
 * Determine global extrema from local extrema and boundary values.
 *
 * For bounded domains, the global extrema are among:
 * - All local extrema
 * - Values at finite boundary points
 *
 * This function upgrades local extrema to global when applicable and
 * adds global extrema at boundary points if they exceed local extrema.
 *
 * @param localExtrema - Array of local extrema found by findExtrema
 * @param expr - The original expression f(x)
 * @param variable - The variable name
 * @param domain - The domain of the function
 * @param boundaryLimits - Optional boundary limits for determining edge behavior
 * @param formulaAt - La formule où calculer l'image d'une borne : celle du morceau
 *   voisin pour une fonction avec |u| (V194), `expr` sinon
 * @returns Array of ExtremumInfo with global classifications added
 */
export function classifyGlobalExtrema(
	localExtrema: readonly ExtremumInfo[],
	expr: MathNode,
	variable: string,
	domain: Domain,
	boundaryLimits?: readonly BoundaryLimit[],
	formulaAt: (x: MathNode) => MathNode = () => expr
): ExtremumInfo[] {
	// Collect all y-values for comparison
	const boundaryValues = getBoundaryValues(expr, variable, domain, boundaryLimits).map((bv) => {
		if (bv.attained === false) return bv;
		// L'écriture exacte d'abord : son flottant n'a pas les arrondis de f(x)
		const exact = computeYValue(formulaAt(bv.x), variable, bv.x);
		return { ...bv, exact, y: evaluateToNumber(exact) ?? bv.y };
	});

	// Get y-values from local extrema
	const localMinima = localExtrema.filter(
		(e) => e.type === 'local_minimum' || e.type === 'global_minimum'
	);
	const localMaxima = localExtrema.filter(
		(e) => e.type === 'local_maximum' || e.type === 'global_maximum'
	);

	// Find global minimum
	let globalMinValue = Infinity;
	for (const min of localMinima) {
		if (min.yApproximate !== undefined && min.yApproximate < globalMinValue) {
			globalMinValue = min.yApproximate;
		}
	}
	for (const bv of boundaryValues) {
		if (bv.y < globalMinValue) {
			globalMinValue = bv.y;
		}
	}

	// Find global maximum
	let globalMaxValue = -Infinity;
	for (const max of localMaxima) {
		if (max.yApproximate !== undefined && max.yApproximate > globalMaxValue) {
			globalMaxValue = max.yApproximate;
		}
	}
	for (const bv of boundaryValues) {
		if (bv.y > globalMaxValue) {
			globalMaxValue = bv.y;
		}
	}

	// ⚠️ Une limite aux bornes peut DÉPASSER tout extremum : +∞ interdit un
	// maximum global, −∞ un minimum global, et une limite indéterminée ou
	// inconnue interdit les deux — on ne conclut pas sans savoir. Ces limites
	// étaient écartées de la comparaison (`Number.isFinite`) : x³ − 3x annonçait
	// « Maximum global : f(−1) = 2 » (revue de #857, 2026-10-05).
	const unbounded = unboundedSides(domain, boundaryLimits);
	if (unbounded.above) globalMaxValue = Infinity;
	if (unbounded.below) globalMinValue = -Infinity;

	const best = { minimum: reached(globalMinValue), maximum: reached(globalMaxValue) };

	/** La valeur atteinte (ou la limite) qui vaut l'extremum global, avec son écriture exacte. */
	function reached(value: number): ComparedValue {
		const local = localExtrema.find((e) => e.yApproximate === value);
		if (local !== undefined) return { approximate: value, exact: local.y };
		const end = boundaryValues.find((bv) => bv.y === value && bv.attained !== false);
		return { approximate: value, exact: end?.exact };
	}

	// Build the result array with upgraded types
	const result: ExtremumInfo[] = [];

	for (const extremum of localExtrema) {
		const value: ComparedValue | null =
			extremum.yApproximate === undefined
				? null
				: { approximate: extremum.yApproximate, exact: extremum.y };
		let newType = extremum.type;
		if (
			(extremum.type === 'local_minimum' || extremum.type === 'global_minimum') &&
			value !== null &&
			sameImage(value, best.minimum)
		) {
			newType = 'global_minimum';
		} else if (
			(extremum.type === 'local_maximum' || extremum.type === 'global_maximum') &&
			value !== null &&
			sameImage(value, best.maximum)
		) {
			newType = 'global_maximum';
		}
		result.push({ ...extremum, type: newType });
	}

	// Une borne fermée où la valeur globale est atteinte est un extremum global,
	// même si un extremum intérieur l'atteint aussi : x³ − 3x sur [−2 ; 3] vaut −2
	// en −2 et en 1 (V200, David, 2026-12-25). Déjà citée : une seule fois.
	const citedAt = (x: number, type: ExtremumType) =>
		result.some(
			(e) => e.type === type && e.xApproximate !== undefined && Math.abs(e.xApproximate - x) < 1e-10
		);

	// ⚠️ Seules les bornes FERMÉES sont des valeurs atteintes. Une limite finie
	// en une borne ouverte ou infinie compte pour la comparaison (un maximum
	// local dépassé par une limite n'est pas global), mais n'est PAS un
	// extremum : mesuré avant, `x ln(x)` annonçait « Maximum global :
	// f(0) = 0 », 0 hors du domaine, et `ln(x)/x` « Minimum global : f(+∞) ».
	for (const bv of boundaryValues.filter((value) => value.attained !== false)) {
		const at = endpointToNumber(bv.x);
		const y = bv.exact ?? computeYValue(formulaAt(bv.x), variable, bv.x);
		const value: ComparedValue = { approximate: bv.y, exact: y };
		for (const [type, target] of [
			['global_minimum', best.minimum],
			['global_maximum', best.maximum]
		] as const) {
			if (citedAt(at, type) || !sameImage(value, target)) continue;
			result.push({
				x: bv.x,
				xApproximate: evaluateToNumber(bv.x) ?? undefined,
				y,
				yApproximate: bv.y,
				type,
				exact: true
			});
		}
	}

	// De gauche à droite, comme le tableau (tri stable : minimum avant maximum)
	const abscissa = (e: ExtremumInfo) => e.xApproximate ?? Number.POSITIVE_INFINITY;
	return result.sort((a, b) => (abscissa(a) === abscissa(b) ? 0 : abscissa(a) - abscissa(b)));
}

/**
 * Check if a local extremum is also a global extremum.
 *
 * Compares the extremum's y-value against all other extrema and boundary values.
 *
 * @param extremum - The extremum to check
 * @param allExtrema - All identified extrema
 * @param boundaryValues - Values at domain boundaries
 * @returns True if the extremum is global
 */
export function isGlobalExtremum(
	extremum: ExtremumInfo,
	allExtrema: readonly ExtremumInfo[],
	boundaryValues: readonly BoundaryValue[]
): boolean {
	if (extremum.yApproximate === undefined) {
		return false;
	}

	const isMinimum = extremum.type === 'local_minimum' || extremum.type === 'global_minimum';
	const isMaximum = extremum.type === 'local_maximum' || extremum.type === 'global_maximum';

	if (isMinimum) {
		// Check if any other value is smaller
		for (const other of allExtrema) {
			if (other === extremum) continue;
			if (other.yApproximate !== undefined && other.yApproximate < extremum.yApproximate - 1e-10) {
				return false;
			}
		}
		for (const bv of boundaryValues) {
			if (bv.y < extremum.yApproximate - 1e-10) {
				return false;
			}
		}
		return true;
	}

	if (isMaximum) {
		// Check if any other value is larger
		for (const other of allExtrema) {
			if (other === extremum) continue;
			if (other.yApproximate !== undefined && other.yApproximate > extremum.yApproximate + 1e-10) {
				return false;
			}
		}
		for (const bv of boundaryValues) {
			if (bv.y > extremum.yApproximate + 1e-10) {
				return false;
			}
		}
		return true;
	}

	return false;
}

/**
 * Get French description of an extremum type.
 *
 * Used for pedagogical display in variation tables.
 *
 * @param type - The extremum type
 * @returns French description string
 */
export function getExtremumDescription(type: ExtremumType): string {
	switch (type) {
		case 'local_minimum':
			return 'minimum local';
		case 'local_maximum':
			return 'maximum local';
		case 'global_minimum':
			return 'minimum global';
		case 'global_maximum':
			return 'maximum global';
	}
}

/**
 * Get the short French label for an extremum type.
 *
 * @param type - The extremum type
 * @returns Short label for display in tables
 */
export function getExtremumLabel(type: ExtremumType): string {
	switch (type) {
		case 'local_minimum':
			return 'min.';
		case 'local_maximum':
			return 'max.';
		case 'global_minimum':
			return 'Min.';
		case 'global_maximum':
			return 'Max.';
	}
}

// =============================================================================
// Helper Functions
// =============================================================================

/**
 * Check if a critical point is within the domain.
 */
function isPointInDomain(point: CriticalPointInfo, domain: Domain): boolean {
	return containsNode(domain, point.x);
}

/**
 * Try to evaluate a MathNode to a number.
 */
function evaluateToNumber(node: MathNode): number | null {
	try {
		const result = evaluate(node, { mode: 'decimal' });
		if (
			result.status === 'value' &&
			typeof result.value === 'number' &&
			Number.isFinite(result.value)
		) {
			return result.value;
		}
		return null;
	} catch {
		return null;
	}
}

/**
 * Compute f(x) at a given x value.
 */
function computeYValue(expr: MathNode, variable: string, x: MathNode): MathNode {
	const substituted = substitute(expr, { [variable]: x });
	let evaluated: MathNode | null = null;
	try {
		const result = evaluate(substituted, { mode: 'exact' });
		if (result.status === 'value') evaluated = result.node;
	} catch {
		// L'évaluation a échoué : la substitution, mise au propre, reste
	}
	return exactImageToShow(substituted, evaluated);
}

/**
 * Compute numeric approximation of a y-value.
 */
function computeYApproximate(y: MathNode): number | undefined {
	const result = evaluateToNumber(y);
	return result ?? undefined;
}

/**
 * f peut-elle dépasser, vers le haut ou vers le bas, toute valeur atteinte ?
 *
 * Vrai d'un côté dès qu'une limite aux bornes vaut l'infini de ce côté, et des
 * deux côtés si une limite est indéterminée, non numérique, ou si le domaine a
 * une borne ouverte ou infinie sans limite calculée.
 */
function unboundedSides(
	domain: Domain,
	boundaryLimits?: readonly BoundaryLimit[]
): { above: boolean; below: boolean } {
	if (boundaryLimits === undefined || boundaryLimits.length === 0) {
		const open = hasOpenOrInfiniteEnd(domain);
		return { above: open, below: open };
	}
	let above = false;
	let below = false;
	for (const bl of boundaryLimits) {
		if (bl.limit === 'infinity') above = true;
		else if (bl.limit === 'negative_infinity') below = true;
		else if (
			bl.limit === 'indeterminate' ||
			bl.approximate === undefined ||
			!Number.isFinite(bl.approximate)
		) {
			above = true;
			below = true;
		}
	}
	return { above, below };
}

/** Le domaine a-t-il une borne ouverte ou infinie (où f n'est pas évaluée) ? */
function hasOpenOrInfiniteEnd(domain: Domain): boolean {
	if (domain.kind !== 'interval_set') return true;
	return (domain as IntervalSet).intervals.some(
		(interval) =>
			interval.lower.type !== 'closed' ||
			interval.upper.type !== 'closed' ||
			!Number.isFinite(endpointToNumber(interval.lower.value)) ||
			!Number.isFinite(endpointToNumber(interval.upper.value))
	);
}

/**
 * Get finite boundary values from the domain for global extrema comparison.
 */
function getBoundaryValues(
	expr: MathNode,
	variable: string,
	domain: Domain,
	boundaryLimits?: readonly BoundaryLimit[]
): BoundaryValue[] {
	const values: BoundaryValue[] = [];

	if (domain.kind === 'interval_set') {
		const intervalSet = domain as IntervalSet;

		for (const interval of intervalSet.intervals) {
			// Check lower bound if finite and closed
			const lower = endpointToNumber(interval.lower.value);
			if (Number.isFinite(lower) && interval.lower.type === 'closed') {
				const yValue = decimalValueAt(expr, variable, interval.lower.value);
				if (yValue !== null) {
					values.push({ x: interval.lower.value, y: yValue, attained: true });
				}
			}

			// Check upper bound if finite and closed
			const upper = endpointToNumber(interval.upper.value);
			if (Number.isFinite(upper) && interval.upper.type === 'closed') {
				const yValue = decimalValueAt(expr, variable, interval.upper.value);
				if (yValue !== null) {
					values.push({ x: interval.upper.value, y: yValue, attained: true });
				}
			}
		}
	}

	// Also consider boundary limits if they yield finite values
	if (boundaryLimits) {
		for (const bl of boundaryLimits) {
			if (bl.approximate !== undefined && Number.isFinite(bl.approximate)) {
				values.push({ x: bl.point, y: bl.approximate, attained: false });
			}
		}
	}

	return values;
}

/** Une image à comparer : sa valeur flottante, et son écriture exacte si elle est connue. */
interface ComparedValue {
	readonly approximate: number;
	readonly exact?: MathNode;
}

/** Écart relatif sous lequel deux flottants demandent un calcul exact. */
const CLOSE = 1e-9;
/** Écart relatif d'arrondi. */
const ROUNDING = 1e-10;

/**
 * Deux images sont-elles égales ? Loin l'une de l'autre en flottants : non.
 * Proches : la différence EXACTE tranche quand elle se réduit à 0
 * (−4·10⁹√2 calculé de deux façons) ou à un produit sans somme, dont le
 * flottant est fiable (1600/e⁴⁰ n'est pas 0) ; sinon, l'arrondi.
 */
function sameImage(a: ComparedValue, b: ComparedValue): boolean {
	if (!Number.isFinite(a.approximate) || !Number.isFinite(b.approximate)) return false;
	const gap = Math.abs(a.approximate - b.approximate);
	const scale = Math.max(1, Math.abs(a.approximate), Math.abs(b.approximate));
	if (gap > CLOSE * scale) return false;
	if (a.exact !== undefined && b.exact !== undefined) {
		const difference = exactDifference(a.exact, b.exact);
		const value = difference === null ? null : evaluateToNumber(difference);
		if (value === 0) return true;
		if (difference !== null && value !== null && !hasSum(difference)) return false;
	}
	return gap < ROUNDING * scale;
}

/** a − b, réduite ; `null` si elle ne se calcule pas. */
function exactDifference(a: MathNode, b: MathNode): MathNode | null {
	const difference = subtract(a, b);
	try {
		const result = evaluate(difference, { mode: 'exact' });
		return exactImageToShow(difference, result.status === 'value' ? result.node : null);
	} catch {
		return null;
	}
}

/** Une somme ou une différence dans l'expression : son flottant peut n'être qu'un arrondi. */
function hasSum(node: MathNode): boolean {
	let found = false;
	mapNode(node, (current) => {
		if (isAddition(current) || isSubtraction(current)) found = true;
		return current;
	});
	return found;
}

/**
 * Evaluate f(x) at a specific point and return the numeric value.
 */
function decimalValueAt(expr: MathNode, variable: string, x: MathNode): number | null {
	try {
		const substituted = substitute(expr, { [variable]: x });
		const result = evaluate(substituted, { mode: 'decimal' });
		if (
			result.status === 'value' &&
			typeof result.value === 'number' &&
			Number.isFinite(result.value)
		) {
			return result.value;
		}
		return null;
	} catch {
		return null;
	}
}
