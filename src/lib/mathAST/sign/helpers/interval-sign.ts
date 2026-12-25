/**
 * Interval Sign Determination Helpers
 *
 * Determines the sign of an expression on an interval by **algebraic structural
 * analysis** — no numeric evaluation is performed here. The expression's AST is
 * recursively decomposed and sign rules are applied:
 *
 * | Structure   | Rule                                      | Deterministic? |
 * |-------------|-------------------------------------------|----------------|
 * | Constant    | sign from value (>0, <0, =0)              | Yes            |
 * | Variable    | sign deduced from interval bounds          | Yes            |
 * | Product a·b | sign(a)·sign(b)                           | Yes            |
 * | Quotient a/b| sign(a)·sign(b)                           | Yes            |
 * | Power a^n   | depends on parity of n and sign(a)        | Yes            |
 * | Power a^u   | a > 0 → positive (eˣ, 2^{−x})             | Yes            |
 * | Function f  | known sign rules (exp→+, etc.)            | Yes            |
 * | Affine      | signe de a à droite de la racine          | Yes            |
 * | Trinôme     | signe de a hors des racines (Δ < 0 : partout) | Yes        |
 * | Sum a+b     | termes tous ≥ 0 dont un > 0 → > 0 (idem ≤) | Yes            |
 * | Sum (autre) | **'unknown'** — cannot determine           | No             |
 *
 * **Sommes (lot `ecarts-mathast-solveur`, 2026-12-06)** : un polynôme de degré 1
 * ou 2 a son signe par la règle de la classe ; une autre somme a un signe quand
 * tous ses termes sont du même côté de 0 — avec « positif ou nul » interne
 * (x⁴ ≥ 0, |u| ≥ 0, √u ≥ 0), pour que x⁴ + eˣ > 0 se démontre. Sinon :
 *
 * **Why the other sums/differences return 'unknown':**
 * Knowing sign(a) and sign(b) does NOT determine sign(a+b). For example,
 * if a > 0 and b < 0, then a+b can be positive (5+(-3)=2), negative (3+(-5)=-2),
 * or zero (3+(-3)=0) depending on their magnitudes. Comparing magnitudes would
 * require symbolic inequality solving, which is beyond the scope of this module.
 * Instead, the caller falls back to numeric sampling (see sampling.ts).
 *
 * @module mathAST/sign/helpers/interval-sign
 */

import type { MathNode } from '../../types';
import type { Interval } from '#lib/math/intervals/types.ts';
import type { Sign } from '../types';
import {
	isNumber,
	isVariable,
	isGreek,
	isAddition,
	isSubtraction,
	isMultiplication,
	isDivision,
	isOpposite,
	isPositive,
	isFunction,
	isSuperscript,
	isDelimiter,
	isMathConstant
} from '../../guards';
import { isOddRootIndex } from '../../eval/real-root';
import { signOfProduct, signOfQuotient, signOfPower, signOfFunction, negateSign } from '../rules';
import { toPolynomial, polyDegree, type Poly } from '../../factor/polynomial';
import { mulRational, subRational, rationalToNumber } from '../../normal/rational';
import { computeNumericValue } from '../../eval/numeric-value';
import { isVariablePower } from '../../common/variable-base-and-exponent';

// =============================================================================
// Expression Structure Analysis
// =============================================================================

/**
 * Analyzed structure of an expression for sign determination.
 */
export interface ExpressionStructure {
	/** The type of expression structure */
	readonly type:
		| 'product'
		| 'quotient'
		| 'sum'
		| 'difference'
		| 'power'
		| 'function'
		| 'polynomial'
		| 'constant'
		| 'variable'
		| 'other';

	/** Component expressions (for composite types) */
	readonly components?: readonly MathNode[];

	/** Function name (for function type) */
	readonly funcName?: string;

	/** Constant value if determinable */
	readonly constantValue?: number;

	/** Exponent value for power (if constant) */
	readonly exponent?: number;
}

/**
 * Analyze expression structure to extract sign-determining components.
 *
 * @param expr - The expression to analyze
 * @param variable - The variable name
 * @returns Analysis of the expression structure
 *
 * @example
 * // Analyze x * (x - 2)
 * const structure = analyzeExpressionStructure(expr, 'x');
 * // Returns: { type: 'product', components: [x, (x-2)] }
 */
export function analyzeExpressionStructure(expr: MathNode, variable: string): ExpressionStructure {
	// Number constant
	if (isNumber(expr)) {
		const value = parseFloat(expr.value);
		return { type: 'constant', constantValue: value };
	}

	// Mathematical constants (pi, e)
	if (isMathConstant(expr)) {
		const value = expr.constant === 'pi' ? Math.PI : Math.E;
		return { type: 'constant', constantValue: value };
	}

	// Greek letters are treated as variables
	if (isGreek(expr)) {
		return { type: 'variable' };
	}

	// Variable
	if (isVariable(expr)) {
		return { type: 'variable' };
	}

	// Opposite (negation)
	if (isOpposite(expr)) {
		return { type: 'product', components: [expr] };
	}

	// Positive
	if (isPositive(expr)) {
		return analyzeExpressionStructure(expr.operand, variable);
	}

	// Delimiter (parentheses)
	if (isDelimiter(expr)) {
		return analyzeExpressionStructure(expr.content, variable);
	}

	// Multiplication - product type
	if (isMultiplication(expr)) {
		const components = flattenProduct(expr);
		return { type: 'product', components };
	}

	// Division - quotient type
	if (isDivision(expr)) {
		return {
			type: 'quotient',
			components: [expr.numerator, expr.denominator]
		};
	}

	// Addition
	if (isAddition(expr)) {
		return {
			type: 'sum',
			components: [expr.left, expr.right]
		};
	}

	// Subtraction
	if (isSubtraction(expr)) {
		return {
			type: 'difference',
			components: [expr.left, expr.right]
		};
	}

	// Power/Superscript
	if (isSuperscript(expr)) {
		const exponent = tryGetNumericValue(expr.superscript);
		return {
			type: 'power',
			components: [expr.base],
			exponent: exponent ?? undefined
		};
	}

	// Function
	if (isFunction(expr)) {
		// Racine d'indice impair `\sqrt[5]{u}` : du signe de u, comme cbrt —
		// lue en `sqrt` (≥ 0), 1/⁵√x restait de signe inconnu
		const oddRoot =
			expr.name === 'sqrt' &&
			expr.base !== undefined &&
			isNumber(expr.base) &&
			isOddRootIndex(Number(expr.base.value));
		return {
			type: 'function',
			funcName: oddRoot ? 'cbrt' : expr.name,
			components: [...expr.args]
		};
	}

	// Default: unknown structure
	return { type: 'other' };
}

// =============================================================================
// Sign Determination on Interval
// =============================================================================

/**
 * Determine the sign of an expression on an interval by analyzing its structure.
 * Uses algebraic rules for products, quotients, powers, and known functions.
 *
 * @param expr - The expression to analyze
 * @param variable - The variable name
 * @param interval - The interval to determine sign on. Signe lu à l’INTÉRIEUR de
 *   l’intervalle : une borne fermée où l’expression s’annule n’est pas vue
 *   (`x − 2` sur [2 ; 5] rend `positive`) ; `analyzeSign` découpe les zéros en points.
 * @returns The sign of the expression on the interval
 *
 * @example
 * // Determine sign of x^2 on ]-infinity, 0[
 * const sign = determineSignOnInterval(parse('x^2'), 'x', lessThanInterval(0));
 * // Returns 'positive' (since x^2 >= 0 for all x)
 */
export function determineSignOnInterval(
	expr: MathNode,
	variable: string,
	interval: Interval
): Sign {
	const structure = analyzeExpressionStructure(expr, variable);

	switch (structure.type) {
		case 'constant':
			return signFromConstant(structure.constantValue ?? 0);

		case 'variable':
			return signOfVariableOnInterval(variable, interval);

		case 'product':
			return determineProductSign(structure.components ?? [], variable, interval);

		case 'quotient':
			return determineQuotientSign(structure.components ?? [], variable, interval);

		case 'power':
			return isVariablePower(expr, variable)
				? 'positive'
				: determinePowerSign(structure.components?.[0], structure.exponent, variable, interval);

		case 'function':
			return determineFunctionSign(
				structure.funcName ?? '',
				structure.components ?? [],
				variable,
				interval
			);

		case 'sum':
		case 'difference':
			// Affine, trinôme, ou termes tous du même côté de 0 ; sinon
			// sign(a) et sign(b) ne déterminent pas sign(a ± b) — (+) + (−) peut
			// être +, − ou 0 — et l'appelant se replie sur l'échantillonnage.
			return strictSign(signBoundOnInterval(expr, variable, interval));

		case 'polynomial':
		case 'other':
			return 'unknown';
	}
}

// =============================================================================
// Sign Helpers for Different Expression Types
// =============================================================================

/**
 * Get sign from a constant value.
 */
function signFromConstant(value: number): Sign {
	if (value > 0) return 'positive';
	if (value < 0) return 'negative';
	return 'zero';
}

/**
 * Determine sign of a variable on an interval.
 * Uses interval bounds to determine if variable is always positive/negative.
 */
function signOfVariableOnInterval(variable: string, interval: Interval): Sign {
	const bounds = getIntervalBounds(interval);

	if (bounds === null) {
		return 'unknown';
	}

	const { lower, upper } = bounds;

	// If lower bound > 0, variable is positive on interval
	if (lower !== null && lower > 0) {
		return 'positive';
	}

	// If upper bound < 0, variable is negative on interval
	if (upper !== null && upper < 0) {
		return 'negative';
	}

	// If both bounds are 0 (degenerate interval), variable is zero
	if (lower === 0 && upper === 0) {
		return 'zero';
	}

	// Otherwise, sign may change within interval
	return 'unknown';
}

/**
 * Determine sign of a product on an interval.
 */
function determineProductSign(
	factors: readonly MathNode[],
	variable: string,
	interval: Interval
): Sign {
	if (factors.length === 0) {
		return 'positive'; // Empty product = 1
	}

	// Special case : single `opposite(...)` factor — handled BEFORE the mapping
	// to avoid infinite recursion. `analyzeExpressionStructure` returns
	// `{ type: 'product', components: [expr] }` for an `opposite` node so that
	// the sign analysis can negate the inner sign here ; mapping
	// `determineSignOnInterval` over `[opposite(...)]` would recurse forever.
	if (factors.length === 1 && isOpposite(factors[0])) {
		const innerSign = determineSignOnInterval(factors[0].operand, variable, interval);
		return negateSign(innerSign);
	}

	const factorSigns: Sign[] = factors.map((factor) =>
		determineSignOnInterval(factor, variable, interval)
	);

	// Use the sign rule for products
	if (factorSigns.length === 1) {
		return factorSigns[0];
	}

	return factorSigns.reduce((acc, sign) => signOfProduct(acc, sign));
}

/**
 * Determine sign of a quotient on an interval.
 */
function determineQuotientSign(
	components: readonly MathNode[],
	variable: string,
	interval: Interval
): Sign {
	if (components.length !== 2) {
		return 'unknown';
	}

	const [numerator, denominator] = components;
	const numSign = determineSignOnInterval(numerator, variable, interval);
	const denSign = determineSignOnInterval(denominator, variable, interval);

	return signOfQuotient(numSign, denSign);
}

/**
 * Determine sign of a power on an interval.
 */
function determinePowerSign(
	base: MathNode | undefined,
	exponent: number | undefined,
	variable: string,
	interval: Interval
): Sign {
	if (!base) {
		return 'unknown';
	}

	const baseSign = determineSignOnInterval(base, variable, interval);

	// Exposant non numérique (eˣ, 2^{−x}) : a^u > 0 dès que a > 0 ; sinon
	// inconnu. Sans cette règle, e^{−x} s'échantillonnait — ≈ 10⁻²⁶ en 60,
	// « nul » (V164)
	if (exponent === undefined) {
		return baseSign === 'positive' ? 'positive' : 'unknown';
	}

	return signOfPower(baseSign, exponent);
}

/**
 * Determine sign of a function on an interval.
 */
function determineFunctionSign(
	funcName: string,
	args: readonly MathNode[],
	variable: string,
	interval: Interval
): Sign {
	if (args.length === 0) {
		return 'unknown';
	}

	// Get sign of argument
	const argSign = determineSignOnInterval(args[0], variable, interval);

	// For functions that need domain information (like ln), we would need to
	// convert the interval to a Domain. For now, pass undefined.
	// More sophisticated handling could create an interval domain from bounds.
	return signOfFunction(funcName, argSign);
}

// =============================================================================
// Utility Functions
// =============================================================================

/**
 * Flatten a nested multiplication into an array of factors.
 */
function flattenProduct(expr: MathNode): MathNode[] {
	if (!isMultiplication(expr)) {
		return [expr];
	}

	const leftFactors = flattenProduct(expr.left);
	const rightFactors = flattenProduct(expr.right);

	return [...leftFactors, ...rightFactors];
}

/**
 * Try to get a numeric value from a MathNode.
 */
function tryGetNumericValue(node: MathNode): number | null {
	if (isNumber(node)) {
		return parseFloat(node.value);
	}

	if (isOpposite(node) && isNumber(node.operand)) {
		return -parseFloat(node.operand.value);
	}

	if (isMathConstant(node)) {
		return node.constant === 'pi' ? Math.PI : Math.E;
	}

	return null;
}

/**
 * Get numeric bounds from an interval.
 */
function getIntervalBounds(
	interval: Interval
): { lower: number | null; upper: number | null } | null {
	const lower = getEndpointValue(interval.lower.value);
	const upper = getEndpointValue(interval.upper.value);

	return { lower, upper };
}

/**
 * Get numeric value from an endpoint.
 */
function getEndpointValue(value: MathNode): number | null {
	// Check for infinity
	if (value.type === 'infinity') {
		return value.sign === 'positive' ? Infinity : -Infinity;
	}

	// Bornes exactes du découpage (7/3, √2, π/4) : la valeur se calcule
	return tryGetNumericValue(value) ?? computeNumericValue(value);
}

// =============================================================================
// Sommes : affine, trinôme, termes de même signe
// =============================================================================

/**
 * Signe élargi, interne au module : « positif ou nul », « négatif ou nul ».
 * x⁴ sur ℝ n'est ni positif (il s'annule en 0) ni nul ; sans ces deux valeurs,
 * x⁴ + eˣ restait de signe inconnu.
 */
type SignBound = Sign | 'nonnegative' | 'nonpositive';

/** Le signe public : « positif ou nul » n'en est pas un. */
function strictSign(bound: SignBound): Sign {
	return bound === 'nonnegative' || bound === 'nonpositive' ? 'unknown' : bound;
}

function negateBound(bound: SignBound): SignBound {
	if (bound === 'nonnegative') return 'nonpositive';
	if (bound === 'nonpositive') return 'nonnegative';
	return negateSign(bound);
}

/**
 * Le signe de `expr` sur l'intervalle, « positif ou nul » compris. Les sommes
 * passent par la règle du polynôme puis par celle des termes ; le reste par
 * `determineSignOnInterval`, puis par ce qui est au moins ≥ 0 (puissance paire,
 * |u|, √u) et les produits qui en sont faits.
 */
function signBoundOnInterval(expr: MathNode, variable: string, interval: Interval): SignBound {
	const structure = analyzeExpressionStructure(expr, variable);
	if (structure.type === 'sum' || structure.type === 'difference') {
		const polynomial = polynomialSignOnInterval(expr, variable, interval);
		if (polynomial !== 'unknown') return polynomial;
		const terms = signedTerms(expr);
		return signBoundOfSum(
			terms.map(({ node, negated }) => {
				const bound = signBoundOnInterval(node, variable, interval);
				return negated ? negateBound(bound) : bound;
			})
		);
	}

	const sign = determineSignOnInterval(expr, variable, interval);
	if (sign !== 'unknown') return sign;

	switch (structure.type) {
		case 'power': {
			const exponent = structure.exponent;
			const evenPositive =
				exponent !== undefined && Number.isInteger(exponent) && exponent > 0 && exponent % 2 === 0;
			return evenPositive ? 'nonnegative' : 'unknown';
		}
		case 'function':
			return structure.funcName === 'abs' || structure.funcName === 'sqrt'
				? 'nonnegative'
				: 'unknown';
		case 'product': {
			const factors = structure.components ?? [];
			if (factors.length === 1 && isOpposite(factors[0])) {
				return negateBound(signBoundOnInterval(factors[0].operand, variable, interval));
			}
			return signBoundOfProduct(factors.map((f) => signBoundOnInterval(f, variable, interval)));
		}
		default:
			return 'unknown';
	}
}

/** Les termes d'une somme, une soustraction retournant le signe du terme de droite. */
function signedTerms(
	expr: MathNode,
	negated = false
): { readonly node: MathNode; readonly negated: boolean }[] {
	if (isDelimiter(expr)) return signedTerms(expr.content, negated);
	if (isAddition(expr))
		return [...signedTerms(expr.left, negated), ...signedTerms(expr.right, negated)];
	if (isSubtraction(expr)) {
		return [...signedTerms(expr.left, negated), ...signedTerms(expr.right, !negated)];
	}
	return [{ node: expr, negated }];
}

/**
 * Une somme dont les termes sont tous ≥ 0 est ≥ 0, et > 0 si l'un l'est (de
 * même pour ≤ 0). Un terme de signe inconnu, ou deux termes de part et d'autre
 * de 0 : inconnu.
 */
function signBoundOfSum(bounds: readonly SignBound[]): SignBound {
	const terms = bounds.filter((b) => b !== 'zero');
	if (terms.length === 0) return 'zero';
	if (terms.every((b) => b === 'positive' || b === 'nonnegative')) {
		return terms.includes('positive') ? 'positive' : 'nonnegative';
	}
	if (terms.every((b) => b === 'negative' || b === 'nonpositive')) {
		return terms.includes('negative') ? 'negative' : 'nonpositive';
	}
	return 'unknown';
}

/** Règle des signes d'un produit, « ou nul » gardé dès qu'un facteur l'est. */
function signBoundOfProduct(bounds: readonly SignBound[]): SignBound {
	if (bounds.includes('zero')) return 'zero';
	if (bounds.includes('unknown')) return 'unknown';
	const negatives = bounds.filter((b) => b === 'negative' || b === 'nonpositive').length;
	const orZero = bounds.some((b) => b === 'nonnegative' || b === 'nonpositive');
	if (negatives % 2 === 0) return orZero ? 'nonnegative' : 'positive';
	return orZero ? 'nonpositive' : 'negative';
}

/** Écart relatif admis entre une borne et une racine qui lui est égale. */
const ROOT_TOLERANCE = 1e-9;

/**
 * Le signe d'un polynôme de degré 1 ou 2 sur l'intervalle, par la règle de la
 * classe : affine du signe de a à droite de sa racine (du signe opposé à
 * gauche) ; trinôme du signe de a hors de ses racines, du signe opposé entre
 * elles, partout si Δ < 0. Δ se calcule en exact. Un intervalle qui contient
 * une racine en son intérieur : inconnu.
 */
function polynomialSignOnInterval(expr: MathNode, variable: string, interval: Interval): Sign {
	const poly = toPolynomial(expr, variable);
	if (poly === null) return 'unknown';
	const degree = polyDegree(poly);
	if (degree !== 1 && degree !== 2) return 'unknown';

	const bounds = getIntervalBounds(interval);
	if (bounds === null || bounds.lower === null || bounds.upper === null) return 'unknown';
	const { lower, upper } = bounds;

	const leading = rationalToNumber(poly[degree]) > 0 ? 'positive' : 'negative';
	const roots = degree === 1 ? affineRoot(poly) : trinomialRoots(poly);

	const atOrAfter = (root: number) => lower >= root - ROOT_TOLERANCE * Math.max(1, Math.abs(root));
	const atOrBefore = (root: number) => upper <= root + ROOT_TOLERANCE * Math.max(1, Math.abs(root));

	if (roots.length === 0) return leading;
	const first = roots[0];
	const last = roots[roots.length - 1];
	if (atOrBefore(first) || atOrAfter(last)) {
		// Affine : à gauche de la racine, du signe opposé à a
		if (degree === 1 && atOrBefore(first)) return negateSign(leading);
		return leading;
	}
	if (roots.length === 2 && atOrAfter(first) && atOrBefore(last)) return negateSign(leading);
	return 'unknown';
}

function affineRoot(poly: Poly): number[] {
	return [-rationalToNumber(poly[0]) / rationalToNumber(poly[1])];
}

/** Racines réelles d'un trinôme, dans l'ordre ; Δ = 0 : la racine double, une fois. */
function trinomialRoots(poly: Poly): number[] {
	const [c, b, a] = poly;
	const delta = subRational(mulRational(b, b), mulRational(mulRational(a, c), { n: 4n, d: 1n }));
	if (delta.n < 0n) return [];
	const aNum = rationalToNumber(a);
	const bNum = rationalToNumber(b);
	if (delta.n === 0n) return [-bNum / (2 * aNum)];
	const sqrtDelta = Math.sqrt(rationalToNumber(delta));
	const roots = [(-bNum - sqrtDelta) / (2 * aNum), (-bNum + sqrtDelta) / (2 * aNum)];
	return roots.sort((x, y) => x - y);
}
