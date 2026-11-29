/**
 * Domain formatting functions.
 *
 * Delegates to intervals module for IntervalSet formatting.
 * Handles ConditionDomain locally.
 *
 * Formats domains for display using:
 * - French interval notation with semicolon: ]a ; b[
 * - Mathematical symbols: ℝ, ∪, ∞
 * - Symbolic bounds: √2, π, ln(2)
 * - Condition notation: x > 0
 */

import type { Domain, IntervalSet, ConditionDomain, PeriodicExclusion } from './types';
import {
	formatInterval as intervalsFormatInterval,
	formatCondition as intervalsFormatCondition,
	formatDomainFull as intervalsFormatFull,
	formatEndpointValue
} from '#lib/math/intervals/format.ts';

// =============================================================================
// Re-export from intervals
// =============================================================================

export { formatEndpointValue } from '#lib/math/intervals/format.ts';

// =============================================================================
// Main API
// =============================================================================

/**
 * Format a domain as an interval notation string.
 *
 * Uses French notation with semicolon: ]a ; b[ for open intervals.
 *
 * @example
 * formatInterval(positiveReals()) // → "]0 ; +∞["
 * formatInterval(unitInterval()) // → "[-1 ; 1]"
 * formatInterval(nonZeroReals()) // → "ℝ \\ {0}"
 */
export function formatInterval(domain: Domain): string {
	if (domain.kind === 'condition_domain') {
		return formatConditionDomainInterval(domain);
	}
	if (domain.kind === 'periodic_exclusion') {
		return formatPeriodicExclusionInterval(domain);
	}
	if (domain.kind === 'interval_set') {
		return formatIntervalSetWithExcluded(domain);
	}
	return intervalsFormatInterval(domain);
}

/**
 * Format a domain as a condition string.
 *
 * @example
 * formatCondition(positiveReals(), 'x') // → "x > 0"
 * formatCondition(unitInterval(), 'x') // → "-1 ≤ x ≤ 1"
 */
export function formatCondition(domain: Domain, variable: string = 'x'): string {
	if (domain.kind === 'condition_domain') {
		return formatConditionDomainAsCondition(domain, variable);
	}
	if (domain.kind === 'periodic_exclusion') {
		return formatPeriodicExclusionCondition(domain, variable);
	}
	if (domain.kind === 'interval_set') {
		return formatIntervalSetConditionWithExcluded(domain, variable);
	}
	return intervalsFormatCondition(domain, variable);
}

/**
 * Format both interval and condition representations.
 */
export function formatDomainFull(
	domain: Domain,
	variable: string = 'x'
): {
	interval: string;
	condition: string;
} {
	if (domain.kind === 'condition_domain') {
		return {
			interval: formatConditionDomainInterval(domain),
			condition: formatConditionDomainAsCondition(domain, variable)
		};
	}
	if (domain.kind === 'periodic_exclusion') {
		return {
			interval: formatPeriodicExclusionInterval(domain),
			condition: formatPeriodicExclusionCondition(domain, variable)
		};
	}
	if (domain.kind === 'interval_set') {
		return {
			interval: formatIntervalSetWithExcluded(domain),
			condition: formatIntervalSetConditionWithExcluded(domain, variable)
		};
	}
	return intervalsFormatFull(domain, variable);
}

// =============================================================================
// Deprecated Aliases (backward compatibility)
// =============================================================================

/** @deprecated Use formatInterval instead */
export const formatDomainInterval = formatInterval;

/** @deprecated Use formatCondition instead */
export const formatDomainCondition = formatCondition;

// =============================================================================
// IntervalSet with ExcludedPoints Formatting (domain-specific)
// =============================================================================

/**
 * Format an IntervalSet with excluded points.
 * Delegates to intervals format for the base interval, then appends excluded points.
 */
function formatIntervalSetWithExcluded(domain: IntervalSet): string {
	// Get base interval formatting (without excluded points)
	const base = intervalsFormatInterval(domain);

	if (domain.excludedPoints.length === 0) {
		return base;
	}

	// « ; » à la française, comme les intervalles : « {1/3, 1/2} » se lirait
	// aussi comme le décimal 1,2 (revue, 2026-10-08)
	const excludedStr = domain.excludedPoints.map((p) => formatEndpointValue(p.value)).join(' ; ');

	// If the base is ℝ, use "ℝ \ {0}" notation
	if (base === 'ℝ') {
		return `ℝ \\ {${excludedStr}}`;
	}

	return `${base} \\ {${excludedStr}}`;
}

/**
 * Format an IntervalSet with excluded points as conditions.
 */
function formatIntervalSetConditionWithExcluded(domain: IntervalSet, variable: string): string {
	// Get base condition formatting (without excluded points)
	const base = intervalsFormatCondition(domain, variable);

	if (domain.excludedPoints.length === 0) {
		return base;
	}

	const excludedConds = domain.excludedPoints.map(
		(ep) => `${variable} ≠ ${formatEndpointValue(ep.value)}`
	);

	// If multiple disjoint intervals, join with "ou"
	if (domain.intervals.length > 1) {
		return [base, ...excludedConds].join(' ou ');
	}

	return [base, ...excludedConds].join(' et ');
}

// =============================================================================
// ConditionDomain Formatting (domain-specific)
// =============================================================================

function formatConditionDomainInterval(domain: ConditionDomain): string {
	const conditions = domain.conditions.map((c) => {
		if (c.kind === 'comparison') {
			return `${c.variable} ${formatComparisonOp(c.op)} ${formatEndpointValue(c.bound)}`;
		}
		return '(condition)';
	});

	const separator = domain.combinator === 'and' ? ' ∩ ' : ' ∪ ';
	return `{x : ${conditions.join(separator)}}`;
}

function formatConditionDomainAsCondition(domain: ConditionDomain, _variable: string): string {
	const conditions = domain.conditions.map((c) => {
		if (c.kind === 'comparison') {
			const op = formatComparisonOp(c.op);
			return `${c.variable} ${op} ${formatEndpointValue(c.bound)}`;
		}
		return '(condition)';
	});

	const separator = domain.combinator === 'and' ? ' et ' : ' ou ';
	return conditions.join(separator);
}

function formatComparisonOp(op: string): string {
	switch (op) {
		case '<=':
			return '≤';
		case '>=':
			return '≥';
		case '!=':
			return '≠';
		default:
			return op;
	}
}

// =============================================================================
// PeriodicExclusion Formatting (domain-specific)
// =============================================================================

/**
 * Format a MathNode for display in domain context.
 */
function formatMathNode(node: import('../types').MathNode): string {
	// Même rendu que les bornes d'intervalle : π/2, pas \pi/2
	return formatEndpointValue(node);
}

/** Les membres `base + k·period` de chaque famille (`k·π` quand la base est 0). */
function periodicMembers(pe: PeriodicExclusion): string[] {
	const periodStr = formatMathNode(pe.period);
	return pe.basePoints.map((basePoint) => {
		// Check if base is 0
		const isZeroBase = basePoint.type === 'number' && basePoint.value === '0';
		return isZeroBase ? `k·${periodStr}` : `${formatMathNode(basePoint)} + k·${periodStr}`;
	});
}

/**
 * Format a periodic exclusion as interval notation.
 * Example: "ℝ \ {π/2 + kπ : k ∈ ℤ}" ; plusieurs bases et des points isolés
 * (ADR 0047) : "ℝ \ ({k·π ; π/4 + k·π : k ∈ ℤ} ∪ {1})".
 */
function formatPeriodicExclusionInterval(pe: PeriodicExclusion): string {
	// ℝ \ {base + k·period : k ∈ ℤ}
	const families = `{${periodicMembers(pe).join(' ; ')} : k ∈ ℤ}`;
	if (pe.isolatedPoints.length === 0) return `ℝ \\ ${families}`;
	const isolated = `{${pe.isolatedPoints.map(formatMathNode).join(' ; ')}}`;
	return `ℝ \\ (${families} ∪ ${isolated})`;
}

/**
 * Format a periodic exclusion as condition notation.
 * Example: "x ≠ π/2 + kπ, k ∈ ℤ" ; plusieurs bases et des points isolés :
 * "x ≠ k·π, x ≠ π/4 + k·π, x ≠ 1, k ∈ ℤ".
 */
function formatPeriodicExclusionCondition(pe: PeriodicExclusion, variable: string): string {
	// x ≠ base + kπ, k ∈ ℤ
	const members = [...periodicMembers(pe), ...pe.isolatedPoints.map(formatMathNode)];
	return `${members.map((m) => `${variable} ≠ ${m}`).join(', ')}, k ∈ ℤ`;
}
