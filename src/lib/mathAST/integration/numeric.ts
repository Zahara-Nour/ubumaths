/**
 * Numeric Integration (Simpson's Rule)
 *
 * Provides numeric integration methods for definite integrals when symbolic integration
 * is not available or fails.
 *
 * @module mathAST/integration/numeric
 */

import type { MathNode } from '../types';
import { evaluate } from '../eval/evaluate';
import { substitute } from '../eval/substitute';
import { getVariables } from '../eval/substitute';

// =============================================================================
// Types
// =============================================================================

/**
 * Result of numeric integration.
 */
export interface NumericResult {
	/** Computed numeric value of the integral */
	readonly value: number;
	/** Estimated error (absolute) */
	readonly error: number;
	/** Integration method used */
	readonly method: 'simpson' | 'adaptive-simpson';
}

/**
 * Options for numeric integration.
 */
export interface NumericIntegrateOptions {
	/** Tolerance for adaptive methods (default: 1e-6) */
	tolerance?: number;
	/** Maximum recursion depth for adaptive methods (default: 15) */
	maxDepth?: number;
	/** Force specific method ('simpson' or 'adaptive-simpson', default: 'adaptive-simpson') */
	method?: 'simpson' | 'adaptive-simpson';
	/** Number of subintervals for basic Simpson (must be even, default: 100) */
	intervals?: number;
}

// =============================================================================
// Simpson's Rule (Basic)
// =============================================================================

/**
 * Integrate using Simpson's rule.
 *
 * Simpson's rule is exact for polynomials of degree ≤ 3.
 * Formula: (h/3)[f(x₀) + 4f(x₁) + 2f(x₂) + 4f(x₃) + ... + 4f(xₙ₋₁) + f(xₙ)]
 * where h = (b-a)/n and n must be even.
 *
 * @param f - Function to integrate
 * @param a - Lower bound
 * @param b - Upper bound
 * @param n - Number of subintervals (must be even)
 * @returns Approximate integral value
 *
 * @throws Error if n is not even
 *
 * @example
 * ```typescript
 * // ∫₀¹ x² dx = 1/3
 * const result = simpson(x => x*x, 0, 1, 10);
 * // result ≈ 0.333333...
 * ```
 */
export function simpson(f: (x: number) => number, a: number, b: number, n: number): number {
	// Validate n is even
	if (n % 2 !== 0) {
		throw new Error(`Simpson's rule requires an even number of subintervals, got ${n}`);
	}

	// Handle edge cases
	if (a === b) return 0;

	// Calculate step size
	const h = (b - a) / n;

	// Initialize sum with endpoints
	let sum = f(a) + f(b);

	// Add interior points with alternating coefficients 4 and 2
	for (let i = 1; i < n; i++) {
		const x = a + i * h;
		const coefficient = i % 2 === 1 ? 4 : 2;
		sum += coefficient * f(x);
	}

	// Apply Simpson's formula
	return (h / 3) * sum;
}

// =============================================================================
// Adaptive Simpson's Rule
// =============================================================================

/**
 * Recursive helper for adaptive Simpson's rule.
 *
 * @param f - Function to integrate
 * @param a - Lower bound
 * @param b - Upper bound
 * @param tolerance - Error tolerance
 * @param fa - f(a) (cached)
 * @param fm - f((a+b)/2) (cached)
 * @param fb - f(b) (cached)
 * @param depth - Current recursion depth
 * @param maxDepth - Maximum allowed depth
 * @returns Approximate integral value
 */
function adaptiveSimpsonRecursive(
	f: (x: number) => number,
	a: number,
	b: number,
	tolerance: number,
	fa: number,
	fm: number,
	fb: number,
	depth: number,
	maxDepth: number
): number {
	// Check recursion depth
	if (depth >= maxDepth) {
		// Return basic Simpson estimate for this interval
		const h = (b - a) / 6;
		return h * (fa + 4 * fm + fb);
	}

	// Calculate midpoint and quarter points
	const m = (a + b) / 2;
	const lm = (a + m) / 2;
	const rm = (m + b) / 2;

	// Evaluate at quarter points
	const flm = f(lm);
	const frm = f(rm);

	// Compute Simpson estimates
	const h = (b - a) / 6;
	const whole = h * (fa + 4 * fm + fb);
	const left = (h / 2) * (fa + 4 * flm + fm);
	const right = (h / 2) * (fm + 4 * frm + fb);

	// Error estimate: |S(a,m) + S(m,b) - S(a,b)| / 15
	const delta = left + right - whole;
	const error = Math.abs(delta) / 15;

	// If error is acceptable, return refined estimate with Richardson extrapolation
	if (error <= tolerance) {
		return left + right + delta / 15;
	}

	// Otherwise, recurse on both halves with tighter tolerance
	const leftResult = adaptiveSimpsonRecursive(
		f,
		a,
		m,
		tolerance / 2,
		fa,
		flm,
		fm,
		depth + 1,
		maxDepth
	);

	const rightResult = adaptiveSimpsonRecursive(
		f,
		m,
		b,
		tolerance / 2,
		fm,
		frm,
		fb,
		depth + 1,
		maxDepth
	);

	return leftResult + rightResult;
}

/**
 * Integrate using adaptive Simpson's rule.
 *
 * Recursively subdivides the interval until the error estimate is below the tolerance.
 * Error estimate: |S(a,m) + S(m,b) - S(a,b)| / 15 where m = (a+b)/2.
 *
 * This method is more efficient than basic Simpson's rule for functions with
 * varying behavior across the interval.
 *
 * @param f - Function to integrate
 * @param a - Lower bound
 * @param b - Upper bound
 * @param tolerance - Error tolerance (default: 1e-6)
 * @param maxDepth - Maximum recursion depth (default: 15)
 * @returns Approximate integral value
 *
 * @example
 * ```typescript
 * // ∫₀^π sin(x) dx = 2
 * const result = adaptiveSimpson(Math.sin, 0, Math.PI, 1e-6, 10);
 * // result ≈ 2 (within 1e-6)
 * ```
 */
export function adaptiveSimpson(
	f: (x: number) => number,
	a: number,
	b: number,
	tolerance: number = 1e-6,
	maxDepth: number = 15
): number {
	// Handle edge cases
	if (a === b) return 0;

	// Evaluate at initial points
	const m = (a + b) / 2;
	const fa = f(a);
	const fm = f(m);
	const fb = f(b);

	// Start recursive refinement
	return adaptiveSimpsonRecursive(f, a, b, tolerance, fa, fm, fb, 0, maxDepth);
}

// =============================================================================
// Gauss-Kronrod adaptatif (G7-K15)
// =============================================================================

/**
 * Nœuds positifs de Kronrod à 15 points sur [−1 ; 1] (0 compris), et leurs
 * poids ; les nœuds d'indice impair sont ceux de Gauss à 7 points (QUADPACK,
 * `xgk`, `wgk`, `wg`, arrondis à la double précision).
 */
const KRONROD_NODES = [
	0.9914553711208126, 0.9491079123427585, 0.8648644233597691, 0.7415311855993945,
	0.5860872354676911, 0.4058451513773972, 0.20778495500789848, 0
] as const;
const KRONROD_WEIGHTS = [
	0.022935322010529224, 0.06309209262997856, 0.10479001032225019, 0.14065325971552592,
	0.1690047266392679, 0.19035057806478542, 0.20443294007529889, 0.20948214108472782
] as const;
/** Poids de Gauss à 7 points, pour les nœuds de Kronrod 1, 3, 5 et 0. */
const GAUSS_WEIGHTS = [
	0.1294849661688697, 0.27970539148927664, 0.3818300505051189, 0.4179591836734694
] as const;

/** Un morceau de [a ; b] : son estimation, son erreur, et celle de son jumeau. */
interface Piece {
	readonly a: number;
	readonly b: number;
	readonly value: number;
	readonly error: number;
	/** L'estimation de l'autre moitié née de la même coupe (∞ pour le morceau de départ). */
	readonly sibling: number;
}

/** Ce que rend `adaptiveGaussKronrod`. */
export interface GaussKronrodResult {
	readonly value: number;
	/**
	 * L'erreur estimée : |K − G| des morceaux restants, plus, pour chaque
	 * morceau laissé de côté faute de pouvoir le couper, sa part supposée
	 * (celle de son jumeau, même largeur, juste à côté de la singularité).
	 */
	readonly error: number;
}

/** G7-K15 sur [a ; b] : estimation de Kronrod, erreur |K − G|. */
function kronrod15(f: (x: number) => number, a: number, b: number, sibling: number): Piece {
	const center = (a + b) / 2;
	const half = (b - a) / 2;
	const fc = f(center);
	let kronrod = KRONROD_WEIGHTS[7] * fc;
	let gauss = GAUSS_WEIGHTS[3] * fc;
	for (let i = 0; i < 7; i++) {
		const dx = half * KRONROD_NODES[i];
		const sum = f(center - dx) + f(center + dx);
		kronrod += KRONROD_WEIGHTS[i] * sum;
		if (i % 2 === 1) gauss += GAUSS_WEIGHTS[(i - 1) / 2] * sum;
	}
	const value = kronrod * half;
	// Un nœud sur la singularité (f(∛2) = ∞ en flottants) : à couper d'abord
	if (!Number.isFinite(value)) {
		return { a, b, value: Number.NaN, error: Number.POSITIVE_INFINITY, sibling };
	}
	return { a, b, value, error: Math.abs((kronrod - gauss) * half), sibling };
}

/** Les deux moitiés d'un morceau, chacune connaissant l'estimation de l'autre. */
function halves(f: (x: number) => number, piece: Piece, middle: number): [Piece, Piece] {
	const left = kronrod15(f, piece.a, middle, Number.POSITIVE_INFINITY);
	const right = kronrod15(f, middle, piece.b, Math.abs(left.value));
	return [{ ...left, sibling: Math.abs(right.value) }, right];
}

/**
 * Intégrale de f sur [a ; b] par Gauss-Kronrod adaptatif global : on coupe en
 * deux le morceau à la plus grande erreur, jusqu'à ce que l'erreur passe sous
 * `max(absolute, relative·|I|)` ou que `maxPieces` soit atteint ; l'erreur
 * estimée est rendue avec la valeur, à l'appelant de juger.
 *
 * Les extrémités d'un morceau ne sont jamais évaluées : une singularité
 * INTÉGRABLE intérieure (1/√|x³ − 2| en ∛2) est cernée par les coupes, là où le
 * Simpson adaptatif, borné en profondeur, gardait une erreur de 10⁻³
 * (registre-reference, après #3648). Un morceau trop étroit pour être coupé en
 * flottants (10⁻¹⁶) garde son estimation ; s'il touche la singularité (f non
 * finie en un nœud), il est laissé de côté et sa part, supposée celle de son
 * jumeau, va dans l'erreur : ≈ 10⁻⁸ pour un ordre 1/2, 10⁻³ pour un ordre 0,8.
 * ⚠️ C'est l'appelant qui refuse les pôles (`numericIntegrand`) : ici, une
 * singularité est supposée intégrable. Des morceaux non finis au bout de
 * `maxPieces` (f non définie sur tout un intervalle) : valeur NaN.
 */
export function adaptiveGaussKronrod(
	f: (x: number) => number,
	a: number,
	b: number,
	{
		absolute = 1e-10,
		relative = 1e-10,
		maxPieces = 2000
	}: { absolute?: number; relative?: number; maxPieces?: number } = {}
): GaussKronrodResult {
	if (a === b) return { value: 0, error: 0 };
	const open: Piece[] = [kronrod15(f, a, b, Number.POSITIVE_INFINITY)];
	let frozen = 0;
	let lost = 0;
	let pieces = 1;
	for (;;) {
		let value = frozen;
		let error = lost;
		let worst = 0;
		for (let i = 0; i < open.length; i++) {
			value += open[i].value;
			error += open[i].error;
			if (open[i].error > open[worst].error) worst = i;
		}
		if (open.length === 0 || pieces >= maxPieces) return { value, error };
		if (error <= Math.max(absolute, relative * Math.abs(value))) return { value, error };
		const piece = open[worst];
		const middle = (piece.a + piece.b) / 2;
		open.splice(worst, 1);
		// Trop étroit pour être coupé : son estimation gardée, ou, s'il touche la
		// singularité, rien — sa part supposée (le jumeau) passe dans l'erreur
		if (middle <= Math.min(piece.a, piece.b) || middle >= Math.max(piece.a, piece.b)) {
			if (Number.isFinite(piece.value)) {
				frozen += piece.value;
				lost += piece.error;
			} else {
				// Jumeau non fini aussi : part inconnue, erreur infinie
				lost += Number.isFinite(piece.sibling) ? piece.sibling : Number.POSITIVE_INFINITY;
			}
			continue;
		}
		open.push(...halves(f, piece, middle));
		pieces++;
	}
}

// =============================================================================
// MathNode Wrapper
// =============================================================================

/**
 * Numerically integrate a MathNode expression.
 *
 * Converts the expression to a function using evaluate(), then applies
 * adaptive Simpson's rule (or basic Simpson if specified).
 *
 * @param expr - Expression to integrate
 * @param variable - Variable of integration
 * @param a - Lower bound
 * @param b - Upper bound
 * @param options - Integration options
 * @returns Numeric result with value, error estimate, and method
 *
 * @throws Error if expression contains variables other than the integration variable
 *
 * @example
 * ```typescript
 * // ∫₀¹ x² dx = 1/3
 * const expr = power(variable('x'), number('2'));
 * const result = numericIntegrate(expr, 'x', 0, 1);
 * // result.value ≈ 0.333333
 * // result.error < 1e-6
 * // result.method = 'adaptive-simpson'
 * ```
 */
export function numericIntegrate(
	expr: MathNode,
	variable: string,
	a: number,
	b: number,
	options: NumericIntegrateOptions = {}
): NumericResult {
	// Merge with defaults
	const tolerance = options.tolerance ?? 1e-6;
	const maxDepth = options.maxDepth ?? 15;
	const method = options.method ?? 'adaptive-simpson';
	const intervals = options.intervals ?? 100;

	// Validate that expression only contains the integration variable
	const variables = getVariables(expr);
	const otherVars = Array.from(variables).filter((v) => v !== variable);
	if (otherVars.length > 0) {
		throw new Error(
			`Cannot numerically integrate: expression contains variables other than ${variable}: ${otherVars.join(', ')}`
		);
	}

	// Convert MathNode to function
	const f = (x: number): number => {
		// Substitute the variable with the numeric value
		const substituted = substitute(expr, { [variable]: { type: 'number', value: String(x) } });

		// Evaluate to get numeric result
		const result = evaluate(substituted, { mode: 'decimal' });

		if (result.status === 'value' && typeof result.value === 'number') {
			return result.value;
		}
		// Non-numeric / non-value result: propagate NaN through the numeric
		// quadrature (matches the previous behavior where a non-number value
		// flowed into the arithmetic as NaN).
		return NaN;
	};

	// Perform integration based on method
	let value: number;
	let error: number;

	if (method === 'simpson') {
		// Validate intervals is even
		if (intervals % 2 !== 0) {
			throw new Error(`Simpson's rule requires an even number of intervals, got ${intervals}`);
		}

		value = simpson(f, a, b, intervals);

		// For basic Simpson, estimate error using Richardson extrapolation
		// Compare with half the intervals
		const coarse = simpson(f, a, b, Math.max(2, Math.floor(intervals / 2)));
		error = Math.abs(value - coarse) / 15;
	} else {
		// Adaptive Simpson
		value = adaptiveSimpson(f, a, b, tolerance, maxDepth);

		// Error estimate is the tolerance (conservative)
		// In practice, adaptive Simpson often achieves better accuracy
		error = tolerance;
	}

	return {
		value,
		error,
		method
	};
}
