/**
 * Numeric Sampling Helpers for Sign Determination
 *
 * **Fallback** for when algebraic sign analysis returns 'unknown' (typically
 * for sums and differences, where component signs don't determine the result).
 *
 * ## How it works
 *
 * 1. Generate sample points inside the interval (avoiding open endpoints)
 * 2. Substitute each point into the expression and evaluate numerically
 * 3. Determine sign of each sample (with tolerance 1e-10 for zero detection)
 * 4. If all non-zero samples agree → return that sign; otherwise → 'unknown'
 *
 * ## Why this is reliable (and when it isn't)
 *
 * This module is called on intervals that lie **between consecutive zeros**
 * of the expression (zeros were found in the previous step by the solve module).
 * By the **intermediate value theorem**, a continuous function that doesn't cross
 * zero on an interval has constant sign on that interval. Therefore, a single
 * correctly-evaluated sample would suffice in theory; we use 5 for robustness
 * against numeric edge cases.
 *
 * **Critical caveat:** this reasoning assumes that the solve module found **all**
 * zeros. If a zero was missed, the interval actually contains a sign change, and
 * sampling may "confirm" an incorrect sign if all sample points happen to fall on
 * the same side of the missed zero — with no warning. The reliability of sampling
 * (and of the entire sign module) is therefore entirely conditioned by the
 * completeness of solve.
 *
 * ## Continuity assumption (important limitation)
 *
 * The IVT guarantee only holds for **continuous** functions. Standard mathematical
 * expressions (polynomials, rational functions, exp, ln, sin, cos, sqrt, …) are
 * continuous on their domain of definition, and discontinuities caused by
 * non-definition (1/x at 0, ln at 0, tan at π/2+kπ) are handled by the domain
 * module which splits the real line at those points.
 *
 * However, functions with **jump discontinuities inside their domain** (floor,
 * ceiling, piecewise, …) could change sign between sample points without passing
 * through zero, leading to incorrect results. These are not currently supported.
 *
 * ## Sampling does NOT affect interval bounds
 *
 * This module only determines the `sign` field of an already-existing interval.
 * The interval bounds remain the exact symbolic MathNodes set by the zero-finding
 * step — sampling never creates, modifies, or approximates interval bounds.
 *
 * @module mathAST/sign/helpers/sampling
 */

import type { MathNode } from '../../types';
import type { Interval } from '#lib/math/intervals/types.ts';
import type { Sign } from '../types';
import { evaluate } from '../../eval/evaluate';
import { substitute } from '../../eval/substitute';
import { isOpposite } from '../../guards';
import { negateSign, signOfProduct, signOfQuotient } from '../rules';
import { analyzeExpressionStructure, determineSignOnInterval } from './interval-sign';

// =============================================================================
// Constants
// =============================================================================

/** Default number of sample points */
const DEFAULT_SAMPLE_COUNT = 5;

/** Default tolerance for considering a value as zero */
const DEFAULT_TOLERANCE = 1e-10;

/**
 * Maximum numeric value used as a stand-in for ±∞ when generating sample
 * points on unbounded intervals.
 *
 * Set to `100` (was `1e6`) — the reduction lets sampling work for two
 * common cases that the larger bound silently broke :
 *
 * - **Exponentials** : `e^1e6` overflows to `Infinity`, so `signFromNumber`
 *   skipped every sample, leaving `e^x − 1 > 0` on `]0, +∞[` reported as
 *   `'unknown'`. At `100`, `e^100 ≈ 2.7e43` (well within `Number` range)
 *   so sign determination succeeds. — see also the upstream classifier
 *   fix in `analysis/expression-classify.ts:isEulerSuperscript`.
 *
 * - **Rationals on unbounded tails** : `1/(x · (x−1))` evaluated at
 *   `x = 1e6` gives `≈ 1e-12 < tolerance (1e-10)` and gets classified as
 *   `'zero'` (incorrect: the function is `+0` but never reaches zero on
 *   `]1, +∞[`). At `x = 100`, the value is `≈ 1e-4`, comfortably above
 *   tolerance.
 *
 * Trade-off : extreme high-degree polynomials like `x^200` overflow at
 * `x = 100` (`100^200 ≈ 1e400 > Number.MAX_VALUE`). For sign analysis
 * between zeros that's still fine (the sign is determined by ANY finite
 * sample). If a future use case needs larger bounds, make this adaptive
 * to the expression (e.g. detect transcendentals → small bound, else
 * keep larger).
 */
const MAX_SAMPLE_BOUND = 100;

/** Minimum distance from bounds for sampling */
const BOUNDARY_MARGIN = 0.001;

// =============================================================================
// Main Sampling Function
// =============================================================================

/**
 * Options for numeric sampling.
 */
export interface SamplingOptions {
	/** Number of sample points (default: 5) */
	readonly sampleCount?: number;

	/** Tolerance for considering values as zero (default: 1e-10) */
	readonly tolerance?: number;
}

/**
 * Determine sign by numeric sampling (fallback when algebraic analysis fails).
 *
 * Called on intervals between consecutive zeros where the function is continuous.
 * By the IVT, the sign is constant on such intervals, so sampling is reliable.
 *
 * Strategy:
 * 1. Generate `sampleCount` (default 5) evenly-spaced points inside the interval
 * 2. Evaluate the expression at each point via substitute() + evaluate()
 * 3. Determine sign of each result (values < tolerance treated as zero)
 * 4. If all non-zero samples agree → return that sign
 * 5. If samples disagree → return 'unknown' (should not happen if all zeros
 *    were found and the function is continuous — indicates a missed zero or
 *    a discontinuous function)
 *
 * @param expr - The expression to sample
 * @param variable - The variable name
 * @param interval - The interval to sample on (bounds are symbolic, converted
 *                   to numeric for generating sample points)
 * @param options - Sampling options
 * @returns The determined sign
 */
export function sampleSignOnInterval(
	expr: MathNode,
	variable: string,
	interval: Interval,
	options?: SamplingOptions
): Sign {
	const sampleCount = options?.sampleCount ?? DEFAULT_SAMPLE_COUNT;
	const tolerance = options?.tolerance ?? DEFAULT_TOLERANCE;

	// Get sample points
	const points = getSamplePoints(interval, sampleCount);

	if (points.length === 0) {
		return 'unknown';
	}

	// Evaluate at each point
	const signs: Sign[] = [];

	for (const point of points) {
		try {
			const value = decimalValueAt(expr, variable, point);
			if (value !== null) {
				signs.push(signFromNumber(value, tolerance));
			}
		} catch {
			// If evaluation fails, skip this point
			continue;
		}
	}

	if (signs.length === 0) {
		return 'unknown';
	}

	// Check if all signs are the same
	const sign = determineConsensusSign(signs);

	// ⚠️ Sur un intervalle infini, les points sont tirés jusqu'à ±100 : une
	// exponentielle y passe sous la tolérance (e^{−34}·(−33) ≈ 10⁻¹³) et le
	// signe sortait « 0 » — f « constante » sur ]−∞ ; −1/2[ pour x e^{2x},
	// sur ℝ pour e^{−x²}. On reprend alors des points PROCHES de la borne
	// finie, où la valeur se mesure. Une expression vraiment nulle sur
	// l'intervalle (x + |x| sur ]−∞ ; 0[) y reste nulle.
	if (sign === 'zero') {
		const near = getNearSamplePoints(interval);
		if (near.length > 0) {
			const nearSigns = near
				.map((point) => decimalValueAt(expr, variable, point))
				.filter((value): value is number => value !== null)
				.map((value) => signFromNumber(value, tolerance));
			if (nearSigns.length > 0) return afterFarBound(determineConsensusSign(nearSigns), interval);
		}
	}

	return afterFarBound(sign, interval);
}

/**
 * Le signe d'un produit ou d'un quotient, lu FACTEUR PAR FACTEUR : chaque
 * facteur que les règles ne tranchent pas est échantillonné seul, puis la
 * règle des signes conclut. Le reste : `sampleSignOnInterval` sur le tout.
 *
 * ⚠️ Échantillonner le produit entier lisait « nul » quand un facteur est
 * minuscule : (x − 50)·e^{−x} vaut ≈ 10⁻²³ sur ]50 ; +∞[, sous la tolérance,
 * et `(x-50)*e^(-x) > 0` répondait S = ∅ (V164, 2026-12-06). Seul, chaque
 * facteur se mesure.
 *
 * Pourquoi c'est sûr : l'intervalle est pris entre deux zéros ou valeurs
 * interdites consécutifs de f. Un zéro d'un facteur, là où les autres sont
 * définis, est un zéro de f ; un zéro d'un dénominateur est une valeur
 * interdite. Aucun facteur ne change donc de signe sur l'intervalle.
 */
export function sampleSignByFactors(
	expr: MathNode,
	variable: string,
	interval: Interval,
	options?: SamplingOptions
): Sign {
	const structure = analyzeExpressionStructure(expr, variable);
	const factors = structure.components ?? [];
	// Un « nul » lu par échantillonnage ne se croit pas pour un facteur : un
	// facteur minuscule de signe certain (e^{−x} − e^{−2x} ≈ 10⁻³¹ vers 70)
	// rendait tout le produit « nul », et `(e^(-x)-e^(-2x))*(x-70) > 0` une
	// réponse fausse donnée pour complète (revue de V164). Il vaut « inconnu »,
	// et le « nul » du produit entier échantillonné, minuscule lui aussi, ne se
	// croit pas davantage : le signe reste inconnu, la réponse « partielle ».
	let sampledZeroFactor = false;
	const factorSign = (factor: MathNode): Sign => {
		const sign = determineSignOnInterval(factor, variable, interval);
		if (sign !== 'unknown') return sign;
		const sampled = sampleSignByFactors(factor, variable, interval, options);
		if (sampled !== 'zero') return sampled;
		sampledZeroFactor = true;
		return 'unknown';
	};

	let combined: Sign = 'unknown';
	if (structure.type === 'product' && factors.length === 1 && isOpposite(factors[0])) {
		combined = negateSign(factorSign(factors[0].operand));
	} else if (structure.type === 'product' && factors.length > 1) {
		combined = factors.map(factorSign).reduce((acc, sign) => signOfProduct(acc, sign));
	} else if (structure.type === 'quotient' && factors.length === 2) {
		combined = signOfQuotient(factorSign(factors[0]), factorSign(factors[1]));
	}
	if (combined !== 'unknown') return combined;
	const whole = sampleSignOnInterval(expr, variable, interval, options);
	return whole === 'zero' && sampledZeroFactor ? 'unknown' : whole;
}

/**
 * Au-delà de ±100, « nul sur tout l'intervalle » ne se croit pas : une
 * exponentielle y est sous la tolérance même près de la borne finie
 * (`(x − 100)·e^{−x}` sur ]100 ; +∞[ ≈ 10⁻⁴⁴), et le signe sortait « 0 » —
 * `S = ∅` pour `(x − 100)·e^{−x} > 0`, f « constante » sur ]102 ; +∞[ (revue
 * de V162, 2026-12-01). Le signe y reste inconnu, comme quand aucun point n'y
 * était tiré.
 */
function afterFarBound(sign: Sign, interval: Interval): Sign {
	if (sign !== 'zero') return sign;
	const lower = getNumericBound(interval.lower.value, 'lower');
	const upper = getNumericBound(interval.upper.value, 'upper');
	if (lower === null || upper === null) return sign;
	const far =
		(upper === Infinity && lower >= MAX_SAMPLE_BOUND) ||
		(lower === -Infinity && upper <= -MAX_SAMPLE_BOUND);
	return far ? 'unknown' : sign;
}

/** Les écarts à la borne finie où reprendre l'échantillonnage. */
const NEAR_OFFSETS = [0.5, 1, 2, 4, 8] as const;

/**
 * Des points proches de la borne FINIE d'un intervalle infini (ou autour de 0
 * sur ℝ), `[]` pour un intervalle borné : là, les points sont déjà proches.
 */
function getNearSamplePoints(interval: Interval): number[] {
	const lower = getNumericBound(interval.lower.value, 'lower');
	const upper = getNumericBound(interval.upper.value, 'upper');
	if (lower === null || upper === null) return [];
	const lowerInfinite = lower === -Infinity;
	const upperInfinite = upper === Infinity;
	if (lowerInfinite && upperInfinite) return [-2, -1, 0, 1, 2];
	if (lowerInfinite) return NEAR_OFFSETS.map((d) => upper - d);
	if (upperInfinite) return NEAR_OFFSETS.map((d) => lower + d);
	return [];
}

// =============================================================================
// Sample Point Generation
// =============================================================================

/**
 * Get sample points within an interval (avoiding endpoints if open).
 *
 * @param interval - The interval to sample from
 * @param count - Number of sample points to generate
 * @returns Array of numeric sample points
 *
 * @example
 * // Get 5 sample points in ]0, 10[
 * const points = getSamplePoints(openInterval(0, 10), 5);
 * // Returns points like [1, 2.5, 5, 7.5, 9]
 */
export function getSamplePoints(interval: Interval, count: number): number[] {
	const lower = getNumericBound(interval.lower.value, 'lower');
	const upper = getNumericBound(interval.upper.value, 'upper');

	// Handle invalid bounds
	if (lower === null || upper === null) {
		return [];
	}

	// Handle infinite bounds with reasonable defaults
	const effectiveLower = lower === -Infinity ? infinityStandIn(upper, -1) : lower;
	const effectiveUpper = upper === Infinity ? infinityStandIn(lower, 1) : upper;

	// Add margin for open endpoints
	let sampleLower = effectiveLower;
	let sampleUpper = effectiveUpper;

	if (interval.lower.type === 'open') {
		const range = effectiveUpper - effectiveLower;
		sampleLower = effectiveLower + Math.min(BOUNDARY_MARGIN, range * 0.01);
	}

	if (interval.upper.type === 'open') {
		const range = effectiveUpper - effectiveLower;
		sampleUpper = effectiveUpper - Math.min(BOUNDARY_MARGIN, range * 0.01);
	}

	// Check if interval is valid
	if (sampleLower >= sampleUpper) {
		// Degenerate interval - return midpoint if possible
		if (interval.lower.type === 'closed' && interval.upper.type === 'closed') {
			return [sampleLower];
		}
		return [];
	}

	// Generate evenly spaced sample points
	const points: number[] = [];
	const step = (sampleUpper - sampleLower) / (count + 1);

	for (let i = 1; i <= count; i++) {
		const point = sampleLower + i * step;
		points.push(point);
	}

	return points;
}

/**
 * Ce qui tient lieu de ±∞ pour tirer des points : ±100, sauf quand la borne
 * FINIE de l'intervalle est déjà au-delà. (V162, 2026-12-01 : sur ]100 ; +∞[
 * il ne restait aucun point, le signe de x − 100 y était « inconnu » et
 * `x > 100` était refusée.) On part alors de la borne finie, d'autant qu'elle
 * est grande : ]100 ; +∞[ se lit jusqu'à 200, ]1000 ; +∞[ jusqu'à 2000.
 *
 * @param finite - L'autre borne de l'intervalle (±∞ sur ℝ entier)
 * @param direction - `1` pour +∞, `-1` pour −∞
 */
function infinityStandIn(finite: number, direction: 1 | -1): number {
	const standIn = direction * MAX_SAMPLE_BOUND;
	if (!Number.isFinite(finite) || direction * finite < MAX_SAMPLE_BOUND) return standIn;
	return finite + direction * Math.abs(finite);
}

/**
 * Get a single representative sample point from an interval.
 *
 * @param interval - The interval to sample from
 * @returns A sample point, or null if interval is empty
 */
export function getSamplePoint(interval: Interval): number | null {
	const points = getSamplePoints(interval, 1);
	return points.length > 0 ? points[0] : null;
}

// =============================================================================
// Sign Determination
// =============================================================================

/**
 * Determine sign from a numeric value.
 *
 * @param value - The numeric value
 * @param tolerance - Tolerance for zero comparison
 * @returns The sign of the value
 *
 * @example
 * signFromNumber(5, 1e-10)   // 'positive'
 * signFromNumber(-3, 1e-10)  // 'negative'
 * signFromNumber(1e-15, 1e-10) // 'zero'
 */
export function signFromNumber(value: number, tolerance: number = DEFAULT_TOLERANCE): Sign {
	if (!Number.isFinite(value)) {
		return 'unknown';
	}

	if (Math.abs(value) < tolerance) {
		return 'zero';
	}

	return value > 0 ? 'positive' : 'negative';
}

/**
 * Determine consensus sign from multiple samples.
 * Returns the sign if all samples agree, 'unknown' otherwise.
 */
function determineConsensusSign(signs: readonly Sign[]): Sign {
	if (signs.length === 0) {
		return 'unknown';
	}

	const firstNonZero = signs.find((s) => s !== 'zero');

	if (firstNonZero === undefined) {
		// All samples are zero
		return 'zero';
	}

	// Check if all non-zero samples have the same sign
	for (const sign of signs) {
		if (sign === 'unknown') {
			return 'unknown';
		}
		if (sign !== 'zero' && sign !== firstNonZero) {
			// Sign change detected - shouldn't happen between zeros
			return 'unknown';
		}
	}

	return firstNonZero;
}

// =============================================================================
// Evaluation Helpers
// =============================================================================

/**
 * Evaluate an expression at a specific point.
 *
 * @param expr - The expression to evaluate
 * @param variable - The variable name
 * @param value - The value to substitute
 * @returns The numeric result, or null if evaluation fails
 */
function decimalValueAt(expr: MathNode, variable: string, value: number): number | null {
	try {
		// Substitute the value
		const substituted = substitute(expr, { [variable]: value });

		// Evaluate to numeric
		const result = evaluate(substituted, { mode: 'decimal' });

		// Extract numeric value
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
 * Get numeric value from an endpoint, handling infinity.
 *
 * @param value - The endpoint MathNode
 * @param _bound - Whether this is a 'lower' or 'upper' bound (unused but kept for API consistency)
 * @returns The numeric value (possibly +/- Infinity), or null if cannot convert
 */
function getNumericBound(value: MathNode, _bound: 'lower' | 'upper'): number | null {
	// Handle infinity nodes
	if (value.type === 'infinity') {
		return value.sign === 'positive' ? Infinity : -Infinity;
	}

	// Handle number nodes
	if (value.type === 'number') {
		return parseFloat(value.value);
	}

	// Handle opposite nodes
	if (value.type === 'opposite' && value.operand.type === 'number') {
		return -parseFloat(value.operand.value);
	}

	// Handle math constants
	if (value.type === 'constant') {
		return value.constant === 'pi' ? Math.PI : Math.E;
	}

	// Try to evaluate symbolically
	try {
		const result = evaluate(value, { mode: 'decimal' });
		if (
			result.status === 'value' &&
			typeof result.value === 'number' &&
			Number.isFinite(result.value)
		) {
			return result.value;
		}
	} catch {
		// Evaluation failed
	}

	// Cannot determine numeric value
	return null;
}

// =============================================================================
// Adaptive Sampling
// =============================================================================

/**
 * Perform adaptive sampling to get more reliable sign determination.
 * Unlike the basic version, places samples strategically:
 * - Near the lower bound (catches sign close to zeros/discontinuities)
 * - At the midpoint
 * - Near the upper bound
 * - Two intermediate points for extra reliability
 *
 * Same IVT-based reasoning as sampleSignOnInterval: between consecutive
 * zeros, a continuous function has constant sign, so all samples should agree.
 *
 * @param expr - The expression to sample
 * @param variable - The variable name
 * @param interval - The interval to sample on
 * @param tolerance - Tolerance for zero comparison
 * @returns The determined sign
 */
export function adaptiveSampleSign(
	expr: MathNode,
	variable: string,
	interval: Interval,
	tolerance: number = DEFAULT_TOLERANCE
): Sign {
	const bounds = getBoundsFromInterval(interval);
	if (bounds === null) {
		return 'unknown';
	}

	const { lower, upper } = bounds;

	// Generate adaptive sample points
	const points: number[] = [];

	// Sample near lower bound
	if (lower !== -Infinity) {
		const margin = interval.lower.type === 'open' ? BOUNDARY_MARGIN : 0;
		points.push(lower + margin + 0.001);
	} else {
		points.push(-1000);
	}

	// Sample at midpoint
	const mid =
		(lower === -Infinity ? -MAX_SAMPLE_BOUND : lower) +
		(upper === Infinity ? MAX_SAMPLE_BOUND : upper);
	points.push(mid / 2);

	// Sample near upper bound
	if (upper !== Infinity) {
		const margin = interval.upper.type === 'open' ? BOUNDARY_MARGIN : 0;
		points.push(upper - margin - 0.001);
	} else {
		points.push(1000);
	}

	// Add a few more points for reliability
	points.push((points[0] + points[1]) / 2);
	points.push((points[1] + points[2]) / 2);

	// Evaluate at each point
	const signs: Sign[] = [];
	for (const point of points) {
		try {
			const value = decimalValueAt(expr, variable, point);
			if (value !== null) {
				signs.push(signFromNumber(value, tolerance));
			}
		} catch {
			continue;
		}
	}

	return determineConsensusSign(signs);
}

/**
 * Get numeric bounds from an interval.
 */
function getBoundsFromInterval(interval: Interval): { lower: number; upper: number } | null {
	const lower = getNumericBound(interval.lower.value, 'lower');
	const upper = getNumericBound(interval.upper.value, 'upper');

	if (lower === null || upper === null) {
		return null;
	}

	return { lower, upper };
}
