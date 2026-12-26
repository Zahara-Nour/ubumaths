/**
 * Domain algebra operations: intersection, union, complement, etc.
 *
 * Delegates to intervals module for IntervalSet operations.
 * Handles ConditionDomain and PeriodicExclusion as domain-specific types.
 */

import type { MathNode } from '../types';
import type {
	Domain,
	ExcludedPoint,
	Interval,
	IntervalSet,
	PeriodicExclusion,
	ConditionDomain
} from './types';
import { ZERO_TOLERANCE } from '../common';
import { subtract, divide } from '#lib/mathAST/factory.ts';
import { numericNode } from '../common/numeric';
import { tidyPeriodicMember } from '../common/periodic-member';
import {
	commonPeriodicPoints,
	excludeIsolatedPoints,
	mergePeriodicFamilies
} from './periodic-families';
import type { Endpoint, IntervalDomain } from '#lib/math/intervals/types.ts';
import {
	isEmptyInterval as intervalsIsEmpty,
	isUniversalInterval as intervalsIsUniversal,
	intersect as intervalsIntersect,
	union as intervalsUnion,
	complement as intervalsComplement,
	difference as intervalsDifference
} from '#lib/math/intervals/algebra.ts';
import { realLine } from '#lib/math/intervals/factory.ts';
import {
	EMPTY_SET,
	UNIVERSAL_SET,
	greaterThanInterval,
	greaterThanOrEqualInterval,
	lessThanInterval,
	lessThanOrEqualInterval,
	intervalDomain,
	intervalSet,
	excludedPoint as createExcludedPoint,
	closedInterval,
	periodicExclusionPoints
} from './factory';
import { evaluateNodeToApproximatedNumber } from '../eval/evaluate';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import { compareNumericNodes } from '../eval/compare-numeric';

// =============================================================================
// PeriodicExclusion Helpers
// =============================================================================

/**
 * Check if a value is excluded by a periodic exclusion domain.
 * Returns true if value = basePoint + k*period for some base point and some
 * integer k, or if value is one of the isolated excluded points.
 */
function isExcludedByPeriodic(pe: PeriodicExclusion, value: number): boolean {
	return (
		pe.basePoints.some((basePoint) => isOnPeriodicFamily(basePoint, pe.period, value)) ||
		pe.isolatedPoints.some((point) => isSameValue(point, value))
	);
}

/** value = basePoint + k·period pour un entier k (approché). */
function isOnPeriodicFamily(basePoint: MathNode, periodNode: MathNode, value: number): boolean {
	// Try to evaluate basePoint and period to numbers
	try {
		const base = evaluateNodeToApproximatedNumber(basePoint);
		const period = evaluateNodeToApproximatedNumber(periodNode);

		if (!isFinite(base) || !isFinite(period) || period === 0) {
			return false;
		}

		// Check if (value - base) is an integer multiple of period
		const k = (value - base) / period;
		const tolerance = ZERO_TOLERANCE;

		return Math.abs(k - Math.round(k)) < tolerance;
	} catch {
		// Cannot evaluate symbolically - conservatively assume not excluded
		return false;
	}
}

/** Un point isolé exclu vaut-il `value` (approché) ? */
function isSameValue(point: MathNode, value: number): boolean {
	try {
		const x = evaluateNodeToApproximatedNumber(point);
		return isFinite(x) && Math.abs(x - value) < ZERO_TOLERANCE;
	} catch {
		return false;
	}
}

// =============================================================================
// ExcludedPoint Helpers
// =============================================================================

/**
 * Deduplicate excluded points by value.
 */
function deduplicateExcludedPoints(points: readonly ExcludedPoint[]): ExcludedPoint[] {
	const seen = new Set<number>();
	const result: ExcludedPoint[] = [];

	for (const p of points) {
		const val = endpointToNumber(p.value);
		if (!Number.isNaN(val) && !seen.has(val)) {
			seen.add(val);
			result.push(p);
		} else if (Number.isNaN(val)) {
			// For symbolic values that can't be converted to numbers,
			// we keep all of them (may result in duplicates for complex expressions)
			result.push(p);
		}
	}

	return result;
}

/**
 * Extract excludedPoints from an IntervalSet-compatible domain.
 * Returns empty array for non-IntervalSet domains.
 */
function getExcludedPoints(d: Domain): readonly ExcludedPoint[] {
	if (d.kind === 'interval_set') return d.excludedPoints ?? [];
	return [];
}

/**
 * Wrap an IntervalDomain result from intervals algebra with excluded points,
 * producing a domain-level result.
 */
function wrapWithExcludedPoints(
	result: IntervalDomain,
	excludedPoints: readonly ExcludedPoint[]
): Domain {
	if (result.kind === 'empty') return EMPTY_SET;
	if (result.kind === 'universal') {
		if (excludedPoints.length === 0) return UNIVERSAL_SET;
		return intervalSet([realLine()], excludedPoints);
	}
	if (excludedPoints.length === 0) {
		return intervalSet(result.intervals);
	}
	return intervalSet(result.intervals, excludedPoints);
}

// =============================================================================
// ConditionDomain Conversion Helpers
// =============================================================================

/**
 * Try to convert a ConditionDomain to an IntervalSet.
 * Handles simple cases like:
 * - x > 0 → ]0 ; +∞[
 * - x >= 0 → [0 ; +∞[
 * - x < 5 → ]-∞ ; 5[
 * - x <= 5 → ]-∞ ; 5]
 * - x != 5 → ℝ \ {5}
 * - x > 0 AND x < 10 → ]0 ; 10[
 *
 * Returns null if conversion is not possible.
 */
export function tryConvertConditionToInterval(cd: ConditionDomain): Domain | null {
	const conditions = cd.conditions;

	if (conditions.length === 0) {
		return UNIVERSAL_SET;
	}

	// Single condition
	if (conditions.length === 1) {
		return convertSingleCondition(conditions[0]);
	}

	// Multiple conditions with AND combinator
	if (cd.combinator === 'and') {
		return convertAndConditions(conditions);
	}

	// Multiple conditions with OR combinator
	if (cd.combinator === 'or') {
		return convertOrConditions(conditions);
	}

	return null;
}

/**
 * Convert a single comparison condition to an IntervalSet.
 */
function convertSingleCondition(condition: ConditionDomain['conditions'][number]): Domain | null {
	if (condition.kind !== 'comparison') {
		return null;
	}

	const bound = condition.bound;

	switch (condition.op) {
		case '>':
			return intervalDomain([greaterThanInterval(bound)]);
		case '>=':
			return intervalDomain([greaterThanOrEqualInterval(bound)]);
		case '<':
			return intervalDomain([lessThanInterval(bound)]);
		case '<=':
			return intervalDomain([lessThanOrEqualInterval(bound)]);
		case '!=':
			// ℝ \ {bound} = ]-∞ ; bound[ ∪ ]bound ; +∞[
			return intervalDomain([lessThanInterval(bound), greaterThanInterval(bound)]);
		case '=':
			// Single point as closed interval [bound ; bound]
			return intervalDomain([closedInterval(bound, bound)]);
		default:
			return null;
	}
}

/**
 * Convert AND-combined conditions to an IntervalSet.
 * Handles common patterns like: x > a AND x < b → ]a ; b[
 */
function convertAndConditions(
	conditions: readonly ConditionDomain['conditions'][number][]
): Domain | null {
	// Convert each condition and intersect. The intervals-module algebra works on
	// the pure (excludedPoints-free) IntervalDomain; convertSingleCondition only
	// produces interval-shaped values, so narrowing to IntervalDomain is sound.
	let result: IntervalDomain = UNIVERSAL_SET;

	for (const cond of conditions) {
		const interval = convertSingleCondition(cond);
		if (
			!interval ||
			interval.kind === 'condition_domain' ||
			interval.kind === 'periodic_exclusion'
		) {
			return null; // Cannot convert this condition
		}
		result = intervalsIntersect(result, interval);
	}

	// Re-tag the pure interval result as a domain-level Domain (empty excludedPoints).
	return wrapWithExcludedPoints(result, []);
}

/**
 * Convert OR-combined conditions to an IntervalSet.
 * Handles patterns like: x < a OR x > b → ]-∞ ; a[ ∪ ]b ; +∞[
 */
function convertOrConditions(
	conditions: readonly ConditionDomain['conditions'][number][]
): Domain | null {
	// Convert each condition and union. The intervals-module algebra works on the
	// pure (excludedPoints-free) IntervalDomain; convertSingleCondition only
	// produces interval-shaped values, so narrowing to IntervalDomain is sound.
	let result: IntervalDomain = EMPTY_SET;

	for (const cond of conditions) {
		const interval = convertSingleCondition(cond);
		if (
			!interval ||
			interval.kind === 'condition_domain' ||
			interval.kind === 'periodic_exclusion'
		) {
			return null; // Cannot convert this condition
		}
		result = intervalsUnion(result, interval);
	}

	// Re-tag the pure interval result as a domain-level Domain (empty excludedPoints).
	return wrapWithExcludedPoints(result, []);
}

// =============================================================================
// isEmpty
// =============================================================================

/**
 * Check if a domain is empty (contains no values).
 */
export function isEmpty(d: Domain): boolean {
	if (d.kind === 'condition_domain') {
		// Try to convert to intervals first
		const converted = tryConvertConditionToInterval(d);
		if (converted) {
			return isEmpty(converted);
		}
		// Cannot easily determine for condition domains
		return false;
	}
	if (d.kind === 'periodic_exclusion') {
		// ℝ minus countably infinite points is never empty
		return false;
	}
	return intervalsIsEmpty(d);
}

// =============================================================================
// isUniversal
// =============================================================================

/**
 * Check if a domain is the universal set (all real numbers).
 */
export function isUniversal(d: Domain): boolean {
	if (d.kind === 'condition_domain') {
		// Try to convert to intervals first
		const converted = tryConvertConditionToInterval(d);
		if (converted) {
			return isUniversal(converted);
		}
		return false;
	}
	if (d.kind === 'periodic_exclusion') {
		// Has exclusions, so not universal
		return false;
	}
	// Check for excluded points at domain level
	if (d.kind === 'interval_set' && (d.excludedPoints?.length ?? 0) > 0) {
		return false;
	}
	return intervalsIsUniversal(d);
}

// =============================================================================
// containsValue
// =============================================================================

/**
 * Check if a domain contains a specific numeric value.
 *
 * Uses direct numeric comparison against interval endpoints rather than
 * MathNode-based symbolic comparison, which avoids issues with very small
 * numbers in scientific notation (e.g., 1e-10).
 */
export function containsValue(d: Domain, value: number): boolean {
	if (d.kind === 'condition_domain') {
		// Try to convert to intervals first
		const converted = tryConvertConditionToInterval(d);
		if (converted) {
			return containsValue(converted, value);
		}
		// Would need to evaluate conditions - conservative false
		return false;
	}
	if (d.kind === 'periodic_exclusion') {
		// Value is in domain if it's NOT excluded
		return !isExcludedByPeriodic(d, value);
	}
	return numericContainsValue(d, value);
}

/**
 * Check if an IntervalSet-compatible domain contains a numeric value
 * using direct numeric evaluation of endpoints.
 */
function numericContainsValue(d: Domain, value: number): boolean {
	if (d.kind === 'empty') return false;
	if (d.kind === 'universal') return true;
	if (d.kind !== 'interval_set') return false;

	// Check excluded points (may be absent for intervals-level IntervalSets)
	for (const ep of d.excludedPoints ?? []) {
		const epVal = endpointToNumber(ep.value);
		if (!isNaN(epVal) && Math.abs(epVal - value) < ZERO_TOLERANCE) {
			return false;
		}
	}

	// Check if value is in any interval
	for (const interval of d.intervals) {
		if (numericInInterval(value, interval)) return true;
	}
	return false;
}

/**
 * Check if a numeric value is within an interval by evaluating endpoints numerically.
 * Uses strict comparison (no tolerance) - the caller is responsible for probing
 * with appropriate offsets from the boundary.
 */
function numericInInterval(value: number, interval: import('./types').Interval): boolean {
	const lower = endpointToNumber(interval.lower.value);
	const upper = endpointToNumber(interval.upper.value);

	// Check lower bound (isFinite excludes Infinity/-Infinity/NaN)
	if (isFinite(lower)) {
		if (interval.lower.type === 'closed') {
			if (value < lower) return false;
		} else {
			if (value <= lower) return false;
		}
	}

	// Check upper bound
	if (isFinite(upper)) {
		if (interval.upper.type === 'closed') {
			if (value > upper) return false;
		} else {
			if (value >= upper) return false;
		}
	}

	return true;
}

// =============================================================================
// containsNode (symbolic)
// =============================================================================

/**
 * Check if a MathNode value is contained in an interval.
 * Uses symbolic comparison via compareNumericNodes for exact results.
 *
 * Local copy of the private function from intervals/algebra.ts.
 */
function nodeInInterval(value: MathNode, int: Interval): boolean {
	// Check lower bound
	const cmpLo = compareNumericNodes(value, int.lower.value);
	if (cmpLo === undefined) return false;
	if (int.lower.type === 'closed' ? cmpLo < 0 : cmpLo <= 0) return false;

	// Check upper bound
	const cmpHi = compareNumericNodes(value, int.upper.value);
	if (cmpHi === undefined) return false;
	if (int.upper.type === 'closed' ? cmpHi > 0 : cmpHi >= 0) return false;

	return true;
}

/**
 * Check if an IntervalSet domain symbolically contains a MathNode value.
 * Uses compareNumericNodes for exact symbolic comparison.
 */
function symbolicContainsNode(d: IntervalSet, value: MathNode): boolean {
	// Check excluded points via compareNumericNodes
	for (const ep of d.excludedPoints ?? []) {
		const cmp = compareNumericNodes(value, ep.value);
		if (cmp === 0) return false;
	}
	// Check if value is in any interval
	for (const interval of d.intervals) {
		if (nodeInInterval(value, interval)) return true;
	}
	return false;
}

/**
 * Check if a value is excluded by a periodic exclusion domain (symbolic version).
 * Returns true if value = basePoint + k*period for some base point and some
 * integer k, or if value is one of the isolated excluded points.
 *
 * Uses two approaches for robustness:
 * 1. Pure numeric: evaluate all three to numbers and compute ratio directly
 *    (avoids precision loss from symbolic string representation)
 * 2. Symbolic: compute (value - basePoint) / period as MathNode then evaluate
 */
function isExcludedByPeriodicNode(pe: PeriodicExclusion, value: MathNode): boolean {
	if (pe.basePoints.some((basePoint) => isOnPeriodicFamilyNode(basePoint, pe.period, value))) {
		return true;
	}
	const valNum = evaluateNodeToApproximatedNumber(value);
	return isFinite(valNum) && pe.isolatedPoints.some((point) => isSameValue(point, valNum));
}

/** value = basePoint + k·period pour un entier k (numérique, puis symbolique). */
function isOnPeriodicFamilyNode(basePoint: MathNode, period: MathNode, value: MathNode): boolean {
	// Try pure numeric approach first (more precise for literal number nodes)
	const valNum = evaluateNodeToApproximatedNumber(value);
	const baseNum = evaluateNodeToApproximatedNumber(basePoint);
	const periodNum = evaluateNodeToApproximatedNumber(period);

	if (isFinite(valNum) && isFinite(baseNum) && isFinite(periodNum) && periodNum !== 0) {
		const k = (valNum - baseNum) / periodNum;
		if (Math.abs(k - Math.round(k)) < ZERO_TOLERANCE) return true;
	}

	// Fallback: symbolic approach (handles cases where nodes share structure)
	const diff = subtract(value, basePoint);
	// displayStyle is irrelevant here: `ratio` is only evaluated numerically
	// (never rendered), so 'inline' is a no-op for the computed value.
	const ratio = divide(diff, period, 'inline');
	const ratioVal = evaluateNodeToApproximatedNumber(ratio);
	if (!isFinite(ratioVal)) return false;
	return Math.abs(ratioVal - Math.round(ratioVal)) < ZERO_TOLERANCE;
}

/**
 * Check if a domain contains a specific MathNode value using symbolic comparison.
 *
 * Uses compareNumericNodes for exact symbolic comparison against interval
 * endpoints and excluded points. This avoids precision loss from converting
 * MathNode to number before testing membership.
 *
 * Note: Returns false if symbolic comparison is inconclusive (compareNumericNodes
 * returns undefined). Callers needing fewer false negatives should fall back to
 * numeric containsValue when containsNode returns false.
 *
 * @param d - The domain to check
 * @param value - A MathNode representing the value to check
 * @returns true if value is in the domain, false if not or comparison inconclusive
 */
export function containsNode(d: Domain, value: MathNode): boolean {
	if (d.kind === 'empty') return false;
	if (d.kind === 'universal') return true;
	if (d.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(d);
		if (converted) return containsNode(converted, value);
		return false; // conservative
	}
	if (d.kind === 'periodic_exclusion') {
		return !isExcludedByPeriodicNode(d, value);
	}
	// IntervalSet
	return symbolicContainsNode(d, value);
}

// =============================================================================
// intersect
// =============================================================================

/**
 * Compute the intersection of two domains.
 *
 * Quand le résultat ne s'écrit pas (deux familles périodiques hors du calcul
 * exact ou sans commune mesure, une famille et un point qui ne s'écrit pas
 * c + qπ, une famille sur un ensemble non borné), rend une APPROXIMATION :
 * l'un des deux domaines. `intersectExact` dit `null` dans ces cas-là.
 */
export function intersect(a: Domain, b: Domain): Domain {
	// Condition non convertible : repli sûr
	if (a.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(a);
		return converted ? intersect(converted, b) : EMPTY_SET;
	}
	if (b.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(b);
		return converted ? intersect(a, converted) : EMPTY_SET;
	}
	const exact = intersectExact(a, b);
	if (exact !== null) return exact;

	// Approximations connues (L119) : la première famille quand leur réunion
	// n'est pas exacte, ou l'ensemble d'intervalles tel quel à côté d'une
	// famille (tan x sur [0 ; +∞[)
	if (a.kind === 'periodic_exclusion') {
		if (b.kind === 'periodic_exclusion') return a;
		return intervalsIsUniversal(b) ? a : b;
	}
	if (b.kind === 'periodic_exclusion') return intervalsIsUniversal(a) ? b : a;
	return EMPTY_SET;
}

/**
 * L'intersection de deux domaines quand elle s'écrit EXACTEMENT, `null` sinon.
 *
 * - deux familles périodiques : leurs points réunis sur une période commune
 *   (ℝ ∖ {kπ} ∩ ℝ ∖ {π/2 + kπ} = ℝ ∖ {kπ/2} ; kπ et π/4 + kπ/2 →
 *   {−π/4 ; 0 ; π/4} + kπ), `null` hors du calcul exact (ADR 0047) ;
 * - une famille et ℝ privé de points : les points hors de la famille
 *   deviennent des points isolés (ℝ ∖ {3 ; π/2 + kπ}), `null` pour un point
 *   qui ne s'écrit pas c + qπ ;
 * - une famille et un ensemble borné : ses membres deviennent des points exclus ;
 *   sur un ensemble non borné autre que ℝ privé de points : `null`.
 */
export function intersectExact(a: Domain, b: Domain): Domain | null {
	if (a.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(a);
		return converted ? intersectExact(converted, b) : null;
	}
	if (b.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(b);
		return converted ? intersectExact(a, converted) : null;
	}

	if (a.kind === 'periodic_exclusion') {
		if (b.kind === 'periodic_exclusion') return mergePeriodicFamilies(a, b);
		return intersectPeriodicExact(a, b);
	}
	if (b.kind === 'periodic_exclusion') return intersectPeriodicExact(b, a);

	// Extract excludedPoints before delegating to intervals
	const aExcluded = getExcludedPoints(a);
	const bExcluded = getExcludedPoints(b);
	const allExcluded = deduplicateExcludedPoints([...aExcluded, ...bExcluded]);

	const result = intervalsIntersect(a, b);
	return wrapWithExcludedPoints(result, allExcluded);
}

/** Une famille périodique ∩ un domaine sans famille, `null` quand le résultat ne s'écrit pas. */
function intersectPeriodicExact(
	pe: PeriodicExclusion,
	other: Exclude<Domain, PeriodicExclusion | ConditionDomain>
): Domain | null {
	if (other.kind === 'empty') return EMPTY_SET;
	if (other.kind === 'universal') return pe;
	const holes = realLineHoles(other);
	if (holes !== null) {
		// ℝ privé de points : ceux qui ne sont pas déjà des membres de la
		// famille deviennent des points isolés (tan x + 1/(x − 3)), en calcul
		// exact ; un point qui ne s'écrit pas c + qπ fait refuser (x − √2)
		const outside = holes.filter((hole) => !isExcludedByPeriodic(pe, hole.value));
		if (outside.length === 0) return pe;
		return excludeIsolatedPoints(
			pe,
			outside.map((hole) => hole.node)
		);
	}
	return restrictPeriodicExclusion(pe, other);
}

/**
 * Les points qui manquent à ℝ quand `d` est ℝ privé d'un nombre fini de points
 * (`ℝ ∖ {3}`, `]−∞ ; π[ ∪ ]π ; +∞[`), `null` pour tout autre ensemble.
 */
function realLineHoles(d: IntervalSet): { node: MathNode; value: number }[] | null {
	const pieces = d.intervals
		.map((int) => ({
			lo: endpointToNumber(int.lower.value),
			hi: endpointToNumber(int.upper.value),
			node: int.upper.value,
			loClosed: int.lower.type === 'closed',
			hiClosed: int.upper.type === 'closed'
		}))
		.sort((x, y) => x.lo - y.lo);
	if (pieces.length === 0 || pieces.some((p) => Number.isNaN(p.lo) || Number.isNaN(p.hi))) {
		return null;
	}
	if (pieces[0].lo !== -Infinity || pieces[pieces.length - 1].hi !== Infinity) return null;
	const holes: { node: MathNode; value: number }[] = [];
	for (let i = 0; i + 1 < pieces.length; i++) {
		const left = pieces[i];
		const right = pieces[i + 1];
		if (Math.abs(left.hi - right.lo) >= ZERO_TOLERANCE) return null;
		if (!left.hiClosed && !right.loClosed) holes.push({ node: left.node, value: left.hi });
	}
	for (const point of d.excludedPoints ?? []) {
		const value = endpointToNumber(point.value);
		if (!Number.isFinite(value)) return null;
		holes.push({ node: point.value, value });
	}
	return holes;
}

/** Au-delà, les valeurs interdites d'un ensemble borné ne sont pas énumérées. */
const MAX_PERIODIC_EXCLUSIONS = 1000;

/**
 * Valeurs interdites périodiques (tan x : π/2 + kπ) ∩ un ensemble d'intervalles.
 *
 * ⚠️ Rendre l'ensemble tel quel PERDAIT les valeurs interdites : tan x sur
 * [0 ; π] était étudiée sur [0 ; π] entier, « croissante » à travers π/2.
 * Sur un ensemble BORNÉ, les a + kT qu'il contient deviennent des points
 * exclus. Un ensemble non borné en contiendrait une infinité, que la forme
 * `interval_set` ne sait pas écrire : il est rendu tel quel, comme avant
 * (approximation connue ; l'étude des variations coupe elle-même aux valeurs
 * interdites, voir `variations/compute.ts`).
 */
function restrictPeriodicExclusion(pe: PeriodicExclusion, other: IntervalSet): Domain | null {
	const period = evaluateNodeToApproximatedNumber(pe.period);
	if (!isFinite(period) || period <= 0) return null;
	// Chaque famille (une par point de base) et les points isolés (ADR 0047)
	const families: { node: MathNode; value: number }[] = [];
	for (const basePoint of pe.basePoints) {
		const value = evaluateNodeToApproximatedNumber(basePoint);
		if (!isFinite(value)) return null;
		families.push({ node: basePoint, value });
	}
	const isolated: { node: MathNode; value: number }[] = [];
	for (const point of pe.isolatedPoints) {
		const value = evaluateNodeToApproximatedNumber(point);
		if (!isFinite(value)) return null;
		isolated.push({ node: point, value });
	}

	// Un membre sur une borne l'OUVRE (tan ∩ ]−π/2 ; π/2[ reste ]−π/2 ; π/2[,
	// pas « \\ {−π/2 ; π/2} ») ; seuls les membres intérieurs sont exclus.
	const members: MathNode[] = [];
	const intervals: Interval[] = [];
	const onMember = (x: number) =>
		families.some(({ value: base }) => {
			const k = (x - base) / period;
			return Math.abs(k - Math.round(k)) < ZERO_TOLERANCE;
		}) || isolated.some(({ value }) => Math.abs(x - value) < ZERO_TOLERANCE);
	for (const int of other.intervals) {
		const lo = endpointToNumber(int.lower.value);
		const hi = endpointToNumber(int.upper.value);
		if (!isFinite(lo) || !isFinite(hi)) return null;
		for (const { node: basePoint, value: base } of families) {
			const kMin = Math.floor((lo - base) / period + ZERO_TOLERANCE) + 1;
			const kMax = Math.ceil((hi - base) / period - ZERO_TOLERANCE) - 1;
			if (kMax - kMin > MAX_PERIODIC_EXCLUSIONS) return null;
			for (let k = kMin; k <= kMax; k++) members.push(tidyPeriodicMember(basePoint, k, pe.period));
		}
		for (const { node, value } of isolated) {
			if (value > lo + ZERO_TOLERANCE && value < hi - ZERO_TOLERANCE) members.push(node);
		}
		const lower: Endpoint = onMember(lo) ? { ...int.lower, type: 'open' } : int.lower;
		const upper: Endpoint = onMember(hi) ? { ...int.upper, type: 'open' } : int.upper;
		if (lo === hi && (lower.type === 'open' || upper.type === 'open')) continue;
		intervals.push({ ...int, lower, upper });
	}
	if (intervals.length === 0) return EMPTY_SET;
	const restricted = intervalSet(intervals, other.excludedPoints ?? []);
	return members.length === 0 ? restricted : excludePoints(restricted, members);
}

// =============================================================================
// union
// =============================================================================

/**
 * Compute the union of two domains.
 */
export function union(a: Domain, b: Domain): Domain {
	// Handle ConditionDomain cases - try to convert to intervals first
	if (a.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(a);
		if (converted) {
			return union(converted, b);
		}
		// Cannot convert - return the condition domain as approximation
		return a;
	}
	if (b.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(b);
		if (converted) {
			return union(a, converted);
		}
		return b;
	}

	// (ℝ ∖ A) ∪ (ℝ ∖ B) = ℝ ∖ (A ∩ B) : les points communs aux deux familles (L119)
	if (a.kind === 'periodic_exclusion' && b.kind === 'periodic_exclusion') {
		const common = commonPeriodicPoints(a, b);
		if (common === 'none') return UNIVERSAL_SET;
		if (common !== null) return common;
	}

	// Handle PeriodicExclusion cases - conservative fallback
	if (a.kind === 'periodic_exclusion' || b.kind === 'periodic_exclusion') {
		// Union with periodic exclusion - return the periodic one
		// (since it's almost all of ℝ, the union is approximately the same)
		if (a.kind === 'periodic_exclusion') return a;
		return b;
	}

	// Extract excludedPoints before delegating to intervals
	const aExcluded = getExcludedPoints(a);
	const bExcluded = getExcludedPoints(b);

	const result = intervalsUnion(a, b);

	// Un point exclu d'un côté le reste si l'AUTRE ensemble ne le contient pas : exclu
	// aussi, ou hors de ses intervalles (V398 : ]−√2 ; √2[ privé de 0, uni à
	// ]−∞ ; −√2[ ∪ ]√2 ; +∞[, perdait son 0)
	const stillExcluded = deduplicateExcludedPoints([
		...bExcluded.filter((point) => !hasPoint(a, point)),
		// Ceux que `b` exclut aussi sont déjà pris
		...aExcluded.filter((point) => !hasPoint(b, point) && !isExcludedPointOf(b, point))
	]);
	return wrapWithExcludedPoints(result, stillExcluded);
}

/** `point` est-il dans la liste des points exclus de `d` ? Deux valeurs non chiffrables se valent. */
function isExcludedPointOf(d: Domain, point: ExcludedPoint): boolean {
	const value = endpointToNumber(point.value);
	return getExcludedPoints(d).some((other) => {
		const otherValue = endpointToNumber(other.value);
		return Number.isNaN(value)
			? Number.isNaN(otherValue)
			: Math.abs(otherValue - value) < ZERO_TOLERANCE;
	});
}

/**
 * `d` contient-il le point `point`, à la tolérance près ? Une borne vaut son type :
 * √2 écrit de deux façons ne tombe pas du mauvais côté d'un intervalle. Une valeur
 * qui ne se chiffre pas (paramètre) n'est dite absente que si `d` exclut la même.
 */
function hasPoint(d: Domain, point: ExcludedPoint): boolean {
	if (isExcludedPointOf(d, point)) return false;
	const value = endpointToNumber(point.value);
	if (Number.isNaN(value)) return true;
	const isNear = (other: number) => Math.abs(other - value) < ZERO_TOLERANCE;
	if (d.kind !== 'interval_set') return d.kind === 'universal';
	return d.intervals.some((interval) => {
		if (isNear(endpointToNumber(interval.lower.value))) return interval.lower.type === 'closed';
		if (isNear(endpointToNumber(interval.upper.value))) return interval.upper.type === 'closed';
		return numericInInterval(value, interval);
	});
}

// =============================================================================
// complement
// =============================================================================

/**
 * Compute the complement of a domain.
 */
export function complement(d: Domain): Domain {
	if (d.kind === 'condition_domain') {
		// Try to convert to intervals first
		const converted = tryConvertConditionToInterval(d);
		if (converted) {
			return complement(converted);
		}
		// Cannot complement condition domains easily
		return EMPTY_SET;
	}
	if (d.kind === 'periodic_exclusion') {
		// Complement of ℝ \ {periodic points} is the set of periodic points
		// This is a discrete infinite set, not representable as intervals
		// Return empty as safe fallback
		return EMPTY_SET;
	}

	// Note: excluded points in d become "included" in the complement
	// (they are no longer excluded), so we don't carry them over
	return wrapWithExcludedPoints(intervalsComplement(d), []);
}

// =============================================================================
// difference
// =============================================================================

/**
 * Compute the difference of two domains: a \ b = a ∩ complement(b)
 */
export function difference(a: Domain, b: Domain): Domain {
	// Handle ConditionDomain cases - try to convert to intervals first
	if (a.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(a);
		if (converted) {
			return difference(converted, b);
		}
		return EMPTY_SET;
	}
	if (b.kind === 'condition_domain') {
		const converted = tryConvertConditionToInterval(b);
		if (converted) {
			return difference(a, converted);
		}
		return EMPTY_SET;
	}
	if (a.kind === 'periodic_exclusion' || b.kind === 'periodic_exclusion') {
		// Conservative fallback for periodic exclusions
		if (a.kind === 'periodic_exclusion') return a;
		return EMPTY_SET;
	}

	// difference = intersect(a, complement(b))
	// Excluded points from a survive, excluded points from b don't matter
	const aExcluded = getExcludedPoints(a);
	const result = intervalsDifference(a, b);
	return wrapWithExcludedPoints(result, aExcluded);
}

// =============================================================================
// excludePoints
// =============================================================================

/**
 * Add excluded points to a domain.
 *
 * @param d - The domain to add exclusions to
 * @param values - Array of endpoint values to exclude
 * @returns New domain with points excluded
 */
export function excludePoints(d: Domain, values: MathNode[]): Domain {
	if (d.kind === 'condition_domain') {
		// Try to convert to intervals first
		const converted = tryConvertConditionToInterval(d);
		if (converted) {
			return excludePoints(converted, values);
		}
		// Cannot add excluded points to condition domain easily
		return d;
	}
	if (d.kind === 'periodic_exclusion') return excludePointsFromPeriodic(d, values);
	if (d.kind === 'empty') return EMPTY_SET;

	const newExcluded = values.map((v) => createExcludedPoint(v));

	if (d.kind === 'universal') {
		return intervalSet([realLine()], newExcluded);
	}

	if (d.kind === 'interval_set') {
		const combined = [...(d.excludedPoints ?? []), ...newExcluded];
		return intervalSet([...d.intervals], deduplicateExcludedPoints(combined));
	}

	return d;
}

/**
 * Une exclusion périodique privée en plus de `values` (V138) : chaque point
 * qui n'est pas déjà un membre de la famille devient un point isolé (calcul
 * exact par la brique). Un point qui ne s'écrit pas c + qπ (√2) est ajouté
 * tel quel, sauf s'il tombe sur la famille ou sur un point isolé à 10⁻¹⁰
 * près : l'ensemble reste juste, seule son écriture n'est pas réduite.
 */
function excludePointsFromPeriodic(d: PeriodicExclusion, values: MathNode[]): PeriodicExclusion {
	const outside = values.filter((value) => {
		const x = evaluateNodeToApproximatedNumber(value);
		return !isFinite(x) || !isExcludedByPeriodic(d, x);
	});
	if (outside.length === 0) return d;
	const exact = excludeIsolatedPoints(d, outside);
	if (exact !== null) return exact;
	const added: MathNode[] = [];
	for (const value of outside) {
		const x = evaluateNodeToApproximatedNumber(value);
		if (isFinite(x) && added.some((point) => isSameValue(point, x))) continue;
		added.push(value);
	}
	return periodicExclusionPoints(d.basePoints, d.period, [...d.isolatedPoints, ...added]);
}

/**
 * Add excluded points to a domain (numeric values).
 *
 * @param d - The domain to add exclusions to
 * @param values - Array of numeric values to exclude
 * @returns New domain with points excluded
 *
 * @deprecated Use excludePoints with MathNode[] instead
 */
export function excludeNumericPoints(d: Domain, values: number[]): Domain {
	return excludePoints(
		d,
		values.map((v) => numericNode(v))
	);
}

// =============================================================================
// Re-exports for convenience
// =============================================================================

export { EMPTY_SET, UNIVERSAL_SET } from './factory';
