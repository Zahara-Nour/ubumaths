/**
 * MathAST Normal Form - Normalization Algorithm
 *
 * Main normalization function that converts a MathNode into canonical NormalForm.
 * The algorithm is recursive: we normalize sub-expressions first.
 *
 * The normal form is a fraction of polynomials where:
 * - Each polynomial is a sum of NormalTerms
 * - Each NormalTerm has an AlgebraicCoefficient (handling radicals) and a Monomial (handling variables)
 * - All like terms are combined
 * - Everything is sorted canonically
 */

import type { MathNode } from '../types';
import type {
	AlgebraicTerm,
	NormalForm,
	NormalTerm,
	Rational,
	NormalizationStep,
	SymbolicFactor
} from './types';
import { type Verbosity, shouldIncludeStep } from '../common/verbosity.js';
import { inverseNotationAsFunction, isInverseNotation } from '../common/function-power.js';
import {
	type AbortChecker,
	AbortError,
	checkAbort,
	getActiveAbortChecker,
	makeAbortChecker,
	withActiveAbortChecker
} from '../common/abort.js';
import { hashPolynomial, hashNormalForm, hashMathNode } from './hash';
import { StepRecorder, getRuleDescription } from './step-recorder.js';
import {
	ALGEBRAIC_ONE,
	ALGEBRAIC_IMAGINARY,
	algebraicFromRational,
	algebraicTerm,
	addAlgebraic,
	subAlgebraic,
	negAlgebraic,
	mulAlgebraic,
	algebraicFromRadical,
	divAlgebraic,
	isPureRational,
	getRationalValue
} from './algebraic';
import {
	ZERO_POLYNOMIAL,
	ONE_POLYNOMIAL,
	addPolynomials,
	collectLikeTerms,
	subPolynomials,
	mulPolynomials,
	negPolynomial,
	powPolynomial,
	isZeroPolynomial,
	isOnePolynomial,
	isConstantPolynomial,
	gcdPolynomials,
	divPolynomialByMonomial,
	exactDividePolynomials,
	gcdPolynomialsMultivariate
} from './polynomial';
import { ZERO_TERM, mulTerms } from './term';
import { EMPTY_MONOMIAL, symbolicFactor, sortSymbolicFactors } from './monomial';
import { hashMonomial } from './hash';
import {
	rational,
	fromInteger,
	ONE,
	isOne,
	gcd as gcdBigInt,
	lcm as lcmBigInt,
	negRational,
	absRational,
	floorRational,
	ceilRational,
	roundRational,
	roundHalfAwayFromZero,
	floatToRational,
	divRational,
	powRational,
	addRational,
	subRational,
	mulRational,
	parseRational,
	ZERO
} from './rational';
import { simplifyRadical, integerNthRoot, reduceRadicalIndex, equalRadicals } from './radical';
import { preprocess, expandTrigDefinitions, expandCommensurableArcs } from './rules/index.js';
import { denormalize, denormalizeMonomial } from './denormalize';
import { tryUnivariateGcd, dividePolynomials } from './univariate-gcd';
import {
	evaluateNodeToApproximatedNumber,
	exactRationalOrNull,
	exactBinomial,
	exactFactorial,
	sureIntegerPart
} from '../eval/evaluate';
import { parse as parseUnit } from '../units/parser';
import { exactConversion } from '../units/exact';
import { isMultipliedTemperature } from '../units/conversion';
import { format as formatUnit } from '../units/formatter';
import {
	divide,
	euler,
	func,
	number,
	opposite,
	parentheses,
	piConstant,
	superscript
} from '../factory';
import { isDelimiter, isEulerConstant, isNumber, isOpposite, isSuperscript } from '../guards';
import { findFirst, mapNode } from '../transforms';
import { isNonPositiveConstant } from '../common/numeric';
import { expandEulerPowers } from './rules/euler-power';
import { applyEulerIdentities } from './rules/euler-identities';
import { expandImaginaryExponentials } from './rules/euler-formula';
import { expandPositiveBasePowers } from './rules/general-power';
import {
	computeConstantExponents,
	splitIntegerShifts,
	type IntegerShiftContext
} from './rules/integer-shift-power';
import { expandFractionalPowers } from './rules/fractional-power';
import { expandNthRootPowers } from './rules/nth-root-power';
import { expandLogBases } from './rules/log-base';
import type { AssumptionOracle } from '../assumptions';
import { canFactorOutNegative, isEvenFunction, isOddFunction } from './parity.js';

// =============================================================================
// Constants
// =============================================================================

/** Normal form representing zero */
export const ZERO_NORMAL_FORM: NormalForm = {
	numerator: ZERO_POLYNOMIAL,
	denominator: ONE_POLYNOMIAL,
	hash: '0'
};

/** Normal form representing one */
export const ONE_NORMAL_FORM: NormalForm = {
	numerator: ONE_POLYNOMIAL,
	denominator: ONE_POLYNOMIAL,
	hash: '1'
};

// =============================================================================
// Normalization Context (Step Recording)
// =============================================================================

/**
 * Context for normalization with optional step recording and/or interruption.
 *
 * Pass this to normalize() to record transformation steps for pedagogical display
 * and/or to enable cooperative interruption on long-running normalizations.
 *
 * @example
 * // Step recording for pedagogical display
 * const recorder = new StepRecorder();
 * const ctx: NormalizeContext = { recorder, verbosity: 'summarized' };
 *
 * @example
 * // Cooperative interruption only
 * const ctx: NormalizeContext = { abortChecker: makeAbortChecker(undefined, 200) };
 */
export interface NormalizeContext {
	/** Step recorder instance (optional — only required when verbosity != 'result') */
	readonly recorder?: StepRecorder;
	/** Verbosity level for filtering. Defaults to 'result' (no recording). */
	readonly verbosity?: Verbosity;
	/**
	 * Abort checker called at the start of every recursive node visit.
	 * Throws AbortError when work should stop. Build with `makeAbortChecker`.
	 */
	readonly abortChecker?: AbortChecker;
	/**
	 * Hypothèses de l'énoncé (ADR 0012) : les prédicats de `numtype` sur le
	 * `TypeContext` qu'elles définissent (`assumptionOracle`). Posé par
	 * `areEquivalent` seul, donc sur le chemin de la comparaison seul
	 * (ADR 0006) : la forme affichée n'en dépend jamais. Absent, le
	 * comportement est celui d'avant les hypothèses.
	 */
	readonly assumptions?: AssumptionOracle;
	/**
	 * Puissance opaque (exposant non rationnel) bâtie sur sa base et son exposant
	 * mis sous forme normale, pour que `x^{i/2}` rencontre `x^{\frac12 i}` et
	 * `x^{y+1}` rencontre `x^{1+y}` (écart L137). Posé par `equivalenceForm` seul :
	 * sur le chemin de l'affichage, le nœud opaque est rendu tel quel par
	 * `denormalize`, et l'écriture de l'élève (`x^{1.5}`, `\ln(0.1)`) doit rester.
	 */
	readonly canonicalOpaquePowers?: boolean;
	/**
	 * Facteur numérique k > 0 sorti d'un logarithme : `ln(k·u) = ln k + ln u` (V447).
	 * Posé par `equivalenceForm` seul : à l'affichage, `x ln(2x) − x` deviendrait
	 * `x ln(x) + x ln(2) − x` (primitives de l'Atelier).
	 */
	readonly splitLogNumericFactors?: boolean;
}

/**
 * Public abort options for callers that do not need step recording.
 * Used by `isZeroExpression`, `isOneExpression`, and via `areEquivalent`.
 */
export interface NormalizeAbortOptions {
	readonly signal?: AbortSignal;
	readonly timeoutMs?: number;
}

/**
 * Helper to record a normalization step if conditions are met:
 * - Context exists
 * - Verbosity is not 'result'
 * - before and after are actually different
 *
 * @param ctx - Normalization context (may be undefined)
 * @param rule - Rule name (e.g., 'combine-like-terms')
 * @param originalNode - The original MathNode before transformation
 * @param result - The NormalForm result after transformation
 * @param stepVerbosity - Minimum verbosity level for this step
 */
function recordNormalizationStep(
	ctx: NormalizeContext | undefined,
	rule: string,
	originalNode: MathNode,
	result: NormalForm,
	stepVerbosity: Verbosity
): void {
	// Fast path: no recording needed
	if (!ctx || !ctx.recorder || !ctx.verbosity || ctx.verbosity === 'result') return;

	// Skip if this step's verbosity is higher than requested
	// (detailed steps not shown when 'summarized' is requested)
	if (!shouldIncludeStep(stepVerbosity, ctx.verbosity)) return;

	// Denormalize result for the "after" display
	const resultNode = denormalize(result);

	// Use hash comparison to check if transformation actually occurred
	const beforeHash = hashMathNode(originalNode);
	const afterHash = hashMathNode(resultNode);

	if (beforeHash !== afterHash) {
		ctx.recorder.recordStep(
			rule,
			getRuleDescription(rule),
			originalNode,
			resultNode,
			stepVerbosity
		);
	}
}

// =============================================================================
// Helper Functions
// =============================================================================

/**
 * Applies function parity rules when the argument is detected as negative.
 * For even functions f(-x) = f(x), for odd functions f(-x) = -f(x).
 *
 * @returns The simplified NormalForm if parity applies, null otherwise
 */
function applyFunctionParity(
	argForm: NormalForm,
	name: string,
	canonicalNode: MathNode & { type: 'function' },
	originalNode: MathNode,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	const negativeArg = canFactorOutNegative(argForm);
	if (negativeArg === null) return null;

	const posArgNode = denormalize(
		normalFormFromFraction(negativeArg.positiveNumerator, negativeArg.denominator)
	);
	const posNode: MathNode = { ...canonicalNode, args: [posArgNode] };
	const posResult = normalizeOpaqueNode(posNode);

	if (isEvenFunction(name)) {
		recordNormalizationStep(ctx, 'even-function-parity', originalNode, posResult, 'summarized');
		return posResult;
	}
	if (isOddFunction(name)) {
		const result = negNormalForm(posResult);
		recordNormalizationStep(ctx, 'odd-function-parity', originalNode, result, 'summarized');
		return result;
	}

	return null;
}

/**
 * Vrai quand l'écriture commence par un signe moins (`−x + 1`, `−3x + 2`) :
 * on descend au terme le plus à gauche.
 */
function leadsWithMinus(node: MathNode): boolean {
	switch (node.type) {
		case 'opposite':
			return true;
		case 'number':
			return node.value.startsWith('-');
		case 'addition':
		case 'subtraction':
		case 'multiplication':
			return leadsWithMinus(node.left);
		case 'division':
			return leadsWithMinus(node.numerator);
		default:
			return false;
	}
}

/**
 * Valeur absolue d'un argument aux termes des deux signes (`3 − x`) : des deux
 * opposés `u` et `−u`, on garde celui qui s'écrit sans signe moins en tête
 * (`x − 3`), pour que `|3 − x|` et `|x − 3|` donnent le même facteur opaque
 * (outil n° 79) et que `|x − 1|` reste écrit `|x − 1|`. Si les deux écritures
 * commencent pareil, l'empreinte départage.
 * Un argument aux termes tous de même signe ne passe pas ici : `|−x − 1|` est
 * déjà retourné par la parité, `|x + 1|` reste tel quel.
 *
 * @returns la forme normale de `|u|` orientée, null si l'argument n'est pas mixte
 */
function absOfMixedSignArgument(
	argForm: NormalForm,
	canonicalNode: MathNode & { type: 'function' },
	originalNode: MathNode,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	const opposite = negNormalForm(argForm);
	if (canFactorOutNegative(argForm) !== null || canFactorOutNegative(opposite) !== null) {
		return null;
	}
	const argNode = denormalize(argForm);
	const oppositeNode = denormalize(opposite);
	const argLeadsWithMinus = leadsWithMinus(argNode);
	const keepArg =
		argLeadsWithMinus === leadsWithMinus(oppositeNode)
			? hashNormalForm(argForm) <= hashNormalForm(opposite)
			: !argLeadsWithMinus;
	const absNode: MathNode = { ...canonicalNode, args: [keepArg ? argNode : oppositeNode] };
	const result = normalizeOpaqueNode(absNode);
	recordNormalizationStep(ctx, 'even-function-parity', originalNode, result, 'summarized');
	return result;
}

// =============================================================================
// Trigonometric π-shift Reduction
// =============================================================================

/**
 * Checks if a monomial is exactly π^1.
 */
function isPiMonomial(monomial: readonly SymbolicFactor[]): boolean {
	if (monomial.length !== 1) return false;
	const f = monomial[0];
	if (f.exponent.n !== 1n || f.exponent.d !== 1n) return false;
	return f.base.type === 'constant' && f.base.constant === 'pi';
}

/**
 * Extracts a π/2 multiple from a trig function argument.
 *
 * Given a NormalForm representing an argument like (x + kπ/2),
 * finds the integer k (number of half-turns) and returns the reduced
 * argument (without the π term).
 *
 * Only works when:
 * - The denominator is 1 (polynomial form)
 * - There is exactly one π-term with a pure rational coefficient
 * - The coefficient is a multiple of 1/2
 *
 * @returns { reducedForm, halfTurns } or null
 */
function extractPiHalfTurns(argForm: NormalForm): {
	reducedForm: NormalForm;
	halfTurns: number;
} | null {
	if (!isOnePolynomial(argForm.denominator)) return null;
	if (argForm.numerator.length < 2) return null; // need at least π-term + something else

	// Find the π-term
	let piIdx = -1;
	for (let i = 0; i < argForm.numerator.length; i++) {
		if (isPiMonomial(argForm.numerator[i].monomial)) {
			piIdx = i;
			break;
		}
	}
	if (piIdx === -1) return null;

	const piTerm = argForm.numerator[piIdx];

	// Coefficient must be a single pure rational (no radicals, no imaginary)
	if (piTerm.coefficient.terms.length !== 1) return null;
	const at = piTerm.coefficient.terms[0];
	if (at.radicals.length !== 0) return null;
	if (at.hasImaginaryUnit) return null;

	const r = at.rational;

	// Check if 2 * r is an integer: 2 * (n/d) = 2n/d must be integer
	const twoN = 2n * r.n;
	if (twoN % r.d !== 0n) return null;

	const halfTurns = Number(twoN / r.d);

	// Reduce mod 4 (period 2π = 4 half-turns)
	const reduced = ((halfTurns % 4) + 4) % 4;

	// Build reduced NormalForm (remove the π-term)
	const newNumerator = [
		...argForm.numerator.slice(0, piIdx),
		...argForm.numerator.slice(piIdx + 1)
	];

	const reducedForm =
		newNumerator.length > 0 ? normalFormFromPolynomial(newNumerator) : ZERO_NORMAL_FORM;

	return { reducedForm, halfTurns: reduced };
}

/**
 * Applies a π/2-shift transformation to a trig function.
 *
 * Uses the circular shift pattern:
 *   sin(u + kπ/2): [sin(u), cos(u), -sin(u), -cos(u)] for k = 0,1,2,3
 *   cos(u + kπ/2): [cos(u), -sin(u), -cos(u), sin(u)] for k = 0,1,2,3
 *   tan(u + kπ):   tan(u) for any k (period π), i.e. only even halfTurns
 *
 * @returns The simplified NormalForm, or null if not applicable
 */
function applyTrigPiShift(
	argForm: NormalForm,
	name: string,
	originalNode: MathNode,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	const shift = extractPiHalfTurns(argForm);
	if (!shift) return null;

	const { reducedForm, halfTurns } = shift;

	// tan: only handle even halfTurns (multiples of π, since tan has period π)
	if (name === 'tan' && halfTurns % 2 !== 0) return null;

	// Denormalize the reduced argument to build the new function node
	const reducedArgNode = denormalize(reducedForm);

	// Determine the result function and sign
	// sin shift table: [sin, cos, -sin, -cos]
	// cos shift table: [cos, -sin, -cos, sin]
	let resultName: string;
	let negate: boolean;

	if (name === 'sin') {
		const table: [string, boolean][] = [
			['sin', false], // 0: sin(u)
			['cos', false], // 1: cos(u)
			['sin', true], // 2: -sin(u)
			['cos', true] // 3: -cos(u)
		];
		[resultName, negate] = table[halfTurns];
	} else if (name === 'cos') {
		const table: [string, boolean][] = [
			['cos', false], // 0: cos(u)
			['sin', true], // 1: -sin(u)
			['cos', true], // 2: -cos(u)
			['sin', false] // 3: sin(u)
		];
		[resultName, negate] = table[halfTurns];
	} else {
		// tan with even halfTurns: tan(u + kπ) = tan(u)
		resultName = 'tan';
		negate = false;
	}

	// Build and normalize the result
	const resultFuncNode: MathNode = {
		type: 'function',
		name: resultName,
		args: [reducedArgNode]
	};
	const resultForm = normalizeNode(resultFuncNode, ctx);
	const finalResult = negate ? negNormalForm(resultForm) : resultForm;

	recordNormalizationStep(ctx, 'trig-pi-shift', originalNode, finalResult, 'summarized');
	return finalResult;
}

/**
 * Une fonction trigonométrique d'une réciproque, en un rationnel `t` :
 *
 * | f \ g | arcsin t      | arccos t      | arctan t      |
 * |-------|---------------|---------------|---------------|
 * | sin   | t             | √(1 − t²)     | t / √(1 + t²) |
 * | cos   | √(1 − t²)     | t             | 1 / √(1 + t²) |
 * | tan   | t / √(1 − t²) | √(1 − t²) / t | t             |
 *
 * L'argument peut être l'OPPOSÉ de la réciproque (sin et tan impaires, cos
 * paire) ; un décalage de 2π (π pour tan) est retiré avant par
 * `applyTrigPiShift`, qui renormalise la fonction du reste. `sin(−2π − arccos(−1/5))`
 * vaut ainsi `−2√6/5` (chantier registre-reference, C10b-2 : ordonnée d'un
 * extremum réduite).
 *
 * `null` — rien ne change — hors du domaine (`arccos 2`), là où tan n'est pas
 * définie (`tan(arccos 0)`, `tan(arcsin 1)`), ou quand `t` n'est pas un
 * rationnel exact.
 */
function reduceTrigOfInverseTrig(
	argForm: NormalForm,
	name: string,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	if (argForm.numerator.length !== 1 || !isOnePolynomial(argForm.denominator)) return null;
	const term = argForm.numerator[0];
	const sign = getPureRationalCoeff(term.coefficient);
	if (sign === null || sign.d !== 1n || (sign.n !== 1n && sign.n !== -1n)) return null;
	if (term.monomial.length !== 1 || !isOneRational(term.monomial[0].exponent)) return null;
	const inner = term.monomial[0].base;
	if (inner.type !== 'function' || inner.args.length !== 1) return null;
	if (inner.power !== undefined || inner.base !== undefined) return null;
	const inverse = inner.name;
	if (inverse !== 'arcsin' && inverse !== 'arccos' && inverse !== 'arctan') return null;

	const t = constantRationalOfForm(normalizeNode(inner.args[0], ctx));
	if (t === null) return null;

	const tSquared = mulRational(t, t);
	const radicand = inverse === 'arctan' ? addRational(ONE, tSquared) : subRational(ONE, tSquared);
	if (radicand.n < 0n) return null;

	const tForm = rationalNormalForm(t);
	const rootForm = (): NormalForm =>
		normalizeNode(func('sqrt', [rationalToExponentNode(radicand)]), ctx);

	let value: NormalForm | null;
	const key = `${name}:${inverse}`;
	switch (key) {
		case 'sin:arcsin':
		case 'cos:arccos':
		case 'tan:arctan':
			value = tForm;
			break;
		case 'cos:arcsin':
		case 'sin:arccos':
			value = rootForm();
			break;
		case 'tan:arcsin':
			value = radicand.n === 0n ? null : divNormalForms(tForm, rootForm());
			break;
		case 'tan:arccos':
			value = t.n === 0n ? null : divNormalForms(rootForm(), tForm);
			break;
		case 'sin:arctan':
			value = divNormalForms(tForm, rootForm());
			break;
		case 'cos:arctan':
			value = divNormalForms(ONE_NORMAL_FORM, rootForm());
			break;
		default:
			value = null;
	}
	if (value === null) return null;

	const negate = sign.n === -1n && (name === 'sin' || name === 'tan');
	return negate ? negNormalForm(value) : value;
}

/** La forme normale d'un rationnel (0 compris). */
function rationalNormalForm(r: Rational): NormalForm {
	if (r.n === 0n) return ZERO_NORMAL_FORM;
	return normalFormFromPolynomial(polynomialFromTerm(termFromRational(r)));
}

// =============================================================================
// Rationalization - Clearing fractional exponents from denominator
// =============================================================================

/**
 * Computes the exponent needed to rationalize a fractional exponent.
 *
 * For p/q where p mod q != 0, returns (q - (p mod q)) / q
 * which when added to p/q gives an integer.
 *
 * @param exp - A rational exponent (possibly fractional)
 * @returns The complement exponent to add to get an integer, or null if already integer
 *
 * @example
 * getRationalizingExponent(1/2) = 1/2  // 1/2 + 1/2 = 1
 * getRationalizingExponent(2/3) = 1/3  // 2/3 + 1/3 = 1
 * getRationalizingExponent(5/2) = 1/2  // 5/2 + 1/2 = 3
 * getRationalizingExponent(2/1) = null // already integer
 */
function getRationalizingExponent(exp: Rational): Rational | null {
	// If denominator is 1, exponent is already integer
	if (exp.d === 1n) return null;

	// p mod q (remainder)
	// Handle negative numerators by taking absolute value for mod
	const absN = exp.n < 0n ? -exp.n : exp.n;
	const remainder = absN % exp.d;

	// If no remainder, exponent is already integer
	if (remainder === 0n) return null;

	// Complement: (q - remainder) / q
	const complementN = exp.d - remainder;
	return rational(complementN, exp.d);
}

/**
 * Computes the rationalizing monomial for a given denominator monomial.
 *
 * Returns a monomial that, when multiplied with the denominator monomial,
 * produces a monomial with all integer exponents.
 *
 * @param monomial - The denominator monomial to rationalize
 * @returns The rationalizing monomial, or null if no rationalization needed
 *
 * @example
 * // For x^{1/2}, returns x^{1/2} (multiply both by sqrt(x) to get x)
 * // For x^{1/2}y^{2/3}, returns x^{1/2}y^{1/3}
 */
function getRationalizingMonomial(
	monomial: readonly import('./types').SymbolicFactor[]
): import('./types').SymbolicFactor[] | null {
	const factors: import('./types').SymbolicFactor[] = [];
	let needsRationalization = false;

	for (const factor of monomial) {
		const complement = getRationalizingExponent(factor.exponent);
		if (complement !== null) {
			needsRationalization = true;
			factors.push(symbolicFactor(factor.base, complement));
		}
	}

	if (!needsRationalization) return null;
	return factors.length > 0 ? sortSymbolicFactors(factors) : null;
}

/**
 * Rationalizes a fraction by clearing fractional exponents from the denominator.
 *
 * For single-term denominators with fractional exponents like x^{1/2},
 * multiplies both numerator and denominator by the appropriate factor
 * to clear the fractional exponents.
 *
 * @example
 * 1 / sqrt(x) = 1 / x^{1/2}
 * Multiply by x^{1/2} / x^{1/2}:
 * = x^{1/2} / x = sqrt(x) / x
 *
 * @param numerator - The numerator polynomial
 * @param denominator - The denominator polynomial
 * @returns Object with rationalized numerator and denominator, or originals if no change
 */
function rationalizeDenominator(
	numerator: NormalTerm[],
	denominator: NormalTerm[]
): { numerator: NormalTerm[]; denominator: NormalTerm[] } {
	// Only handle single-term denominators for now
	// Multi-term denominators (like 1/(1+√2)) require conjugate multiplication
	// which is more complex and not implemented here
	if (denominator.length !== 1) {
		return { numerator, denominator };
	}

	const denTerm = denominator[0];

	// Skip if denominator has no symbolic factors (constant denominator)
	if (denTerm.monomial.length === 0) {
		return { numerator, denominator };
	}

	// Get the rationalizing monomial
	const rationalizingMon = getRationalizingMonomial(denTerm.monomial);
	if (rationalizingMon === null) {
		return { numerator, denominator };
	}

	// Create the rationalizing term (coefficient = 1)
	const rationalizingTerm: NormalTerm = {
		coefficient: ALGEBRAIC_ONE,
		monomial: rationalizingMon
	};

	// Multiply numerator and denominator by the rationalizing term
	const newNumerator = mulPolynomials(numerator, [rationalizingTerm]);
	const newDenominator = mulPolynomials(denominator, [rationalizingTerm]);

	return { numerator: newNumerator, denominator: newDenominator };
}

// =============================================================================
// Rationalisation d'un dénominateur monôme radical
// =============================================================================

/**
 * Rationalise un dénominateur réduit à **un seul terme algébrique portant des
 * racines carrées** : `1/√2 → √2/2`, `1/(2√2) → √2/4`, `x/√2 → x√2/2`.
 *
 * C'est la convention enseignée — on ne laisse pas de radical au dénominateur —
 * et c'est ce que `tidy` écrit. Sans ce pas, `areEquivalent(1/√2, √2/2)`
 * rendait faux et un élève qui rationalisait était compté faux (relevé du
 * 2026-09-20, §6.8). La rationalisation par conjugué ne couvre que les
 * **binômes** (`1/(1+√2)`), qui ont deux termes algébriques.
 *
 * Le multiplicateur est le produit des radicaux du dénominateur : son carré est
 * rationnel, donc `a∏√rᵢ × ∏√rᵢ = a∏rᵢ`. Le monôme symbolique éventuel reste
 * au dénominateur (`1/(x√2) → √2/(2x)`) ; les exposants fractionnaires des
 * variables sont l'affaire de `rationalizeDenominator`.
 *
 * Rend `null` — et laisse la fraction intacte — s'il y a plus d'un terme
 * algébrique, aucun radical, une racine d'indice autre que 2 (`1/∛2` demande
 * `∛4`, pas `∛2`), ou l'unité imaginaire, dont
 * `rationalizeComplexDenominator` s'occupe.
 */
function rationalizeMonomialRadical(
	numerator: NormalTerm[],
	denominator: NormalTerm[]
): { numerator: NormalTerm[]; denominator: NormalTerm[] } | null {
	if (denominator.length !== 1) return null;

	const denTerm = denominator[0];
	if (denTerm.coefficient.terms.length !== 1) return null;

	const algebraic = denTerm.coefficient.terms[0];
	if (algebraic.radicals.length === 0) return null;
	if (algebraic.hasImaginaryUnit === true) return null;
	if (algebraic.radicals.some((radical) => radical.index !== 2n)) return null;

	// Le produit des racines, coefficient rationnel 1 : (∏√rᵢ)² = ∏rᵢ.
	const multiplier: NormalTerm = {
		coefficient: { terms: [algebraicTerm(ONE, [...algebraic.radicals])] },
		monomial: EMPTY_MONOMIAL
	};

	const newDenominator = mulPolynomials(denominator, [multiplier]);
	if (newDenominator.length !== 1 || !isPureRationalCoeff(newDenominator[0].coefficient)) {
		return null;
	}

	return { numerator: mulPolynomials(numerator, [multiplier]), denominator: newDenominator };
}

/**
 * Le pendant de `rationalizeMonomialRadical` pour les indices supérieurs à 2 :
 * `1/∛2 → ∛4/2` (multiplicateur `ⁿ√(rⁿ⁻¹)` pour chaque `ⁿ√r` du dénominateur).
 * Sans ce pas, `1/∛2 ≢ ∛4/2` et `1/∛2 ≢ ∛(1/2)` (écart V199).
 *
 * Chemin de l'équivalence SEUL (`equivalenceForm`) : l'affichage garde `1/∛2`,
 * la rationalisation des racines n-ièmes n'est pas une écriture de lycée.
 *
 * Dénominateur à plusieurs monômes : le PREMIER coefficient devient rationnel,
 * ce qui réunit `∛4·P/(∛4·(1-q))` et `P/(1-q)` (numérateur et dénominateur
 * multipliés par une même constante non nulle : la valeur ne change pas).
 *
 * Forme rendue telle quelle si ce coefficient n'est pas un seul terme
 * algébrique, porte l'unité imaginaire, ou si `rⁿ⁻¹` dépasse
 * `MAX_RATIONALIZED_RADICAND`.
 */
function rationalizeNthRootDenominator(form: NormalForm): NormalForm {
	if (form.denominator.length === 0) return form;
	const { terms } = form.denominator[0].coefficient;
	if (terms.length !== 1 || terms[0].hasImaginaryUnit === true) return form;
	const { radicals } = terms[0];
	// Un seul monôme à racines carrées : `rationalizeMonomialRadical` l'a déjà fait
	if (radicals.length === 0) return form;

	let multiplier = ALGEBRAIC_ONE;
	for (const { radicand, index } of radicals) {
		if (index > MAX_SPLIT_ROOT_INDEX) return form;
		const complement = radicand ** (index - 1n);
		if (complement > MAX_RATIONALIZED_RADICAND) return form;
		const simplified = simplifyRadical(complement, index);
		multiplier = mulAlgebraic(
			multiplier,
			algebraicFromRational(rational(simplified.coefficient, 1n))
		);
		if (simplified.radicand !== 1n) {
			multiplier = mulAlgebraic(
				multiplier,
				algebraicFromRadical(reduceRadicalIndex(simplified.radicand, index))
			);
		}
	}

	const factor: NormalTerm[] = [{ coefficient: multiplier, monomial: EMPTY_MONOMIAL }];
	const denominator = mulPolynomials([...form.denominator], factor);
	if (denominator.length === 0 || !isPureRationalCoeff(denominator[0].coefficient)) return form;
	return normalFormFromFraction(mulPolynomials([...form.numerator], factor), denominator);
}

// =============================================================================
// Rationalization by Conjugate - For binomial denominators with radicals
// =============================================================================

/**
 * Checks if an AlgebraicCoefficient is a pure rational (no radicals, no imaginary).
 */
function isPureRationalCoeff(coeff: import('./types').AlgebraicCoefficient): boolean {
	if (coeff.terms.length === 0) return true; // Zero is rational
	if (coeff.terms.length !== 1) return false;
	const term = coeff.terms[0];
	return term.radicals.length === 0 && term.hasImaginaryUnit !== true;
}

/**
 * Attempts to rationalize a binomial denominator containing square roots
 * by multiplying by the conjugate.
 *
 * For denominator (a + b) where a and/or b contain √:
 * - Conjugate: (a - b)
 * - Product: (a + b)(a - b) = a² - b²
 *
 * Works when the result a² - b² is rational (no remaining radicals).
 *
 * @example
 * 1/(1 + √2):
 *   Conjugate = (1 - √2)
 *   Product = 1² - (√2)² = 1 - 2 = -1
 *   Result = (1 - √2)/(-1) = √2 - 1
 *
 * 1/(√3 - √2):
 *   Conjugate = (√3 + √2)
 *   Product = (√3)² - (√2)² = 3 - 2 = 1
 *   Result = √3 + √2
 *
 * @param numerator - The numerator polynomial
 * @param denominator - The denominator polynomial
 * @returns Rationalized fraction, or null if not applicable
 */
function rationalizeByConjugate(
	numerator: NormalTerm[],
	denominator: NormalTerm[]
): { numerator: NormalTerm[]; denominator: NormalTerm[] } | null {
	// The denominator must be a single NormalTerm with empty monomial (pure algebraic)
	// and its coefficient must have exactly 2 AlgebraicTerms (binomial like 1+√2)
	if (denominator.length !== 1) return null;

	const denTerm = denominator[0];

	// Must have empty monomial (no variables)
	if (denTerm.monomial.length !== 0) return null;

	// Must have exactly 2 AlgebraicTerms in the coefficient
	if (denTerm.coefficient.terms.length !== 2) return null;

	const [algTerm1, algTerm2] = denTerm.coefficient.terms;

	// At least one must contain radicals
	const hasRadical1 = algTerm1.radicals.length > 0;
	const hasRadical2 = algTerm2.radicals.length > 0;

	if (!hasRadical1 && !hasRadical2) {
		return null; // Both pure rational - not applicable here
	}

	// All radicals must be square roots (index = 2)
	for (const radical of algTerm1.radicals) {
		if (radical.index !== 2n) return null;
	}
	for (const radical of algTerm2.radicals) {
		if (radical.index !== 2n) return null;
	}

	// Wrap each AlgebraicTerm in an AlgebraicCoefficient for computation
	const coeff1: import('./types').AlgebraicCoefficient = { terms: [algTerm1] };
	const coeff2: import('./types').AlgebraicCoefficient = { terms: [algTerm2] };

	// Compute conjugate: (coeff1 - coeff2)
	const negCoeff2 = negAlgebraic(coeff2);
	const conjugateCoeff = addAlgebraic(coeff1, negCoeff2);

	// Compute product: coeff1² - coeff2² = (a+b)(a-b) formula result
	const coeff1Squared = mulAlgebraic(coeff1, coeff1);
	const coeff2Squared = mulAlgebraic(coeff2, coeff2);
	const newDenomCoeff = subAlgebraic(coeff1Squared, coeff2Squared);

	// Verify result is pure rational
	if (!isPureRationalCoeff(newDenomCoeff)) {
		return null; // Rationalization didn't eliminate all radicals
	}

	// Check for zero denominator (shouldn't happen with valid input)
	if (newDenomCoeff.terms.length === 0) {
		return null; // Would be division by zero
	}

	// Build conjugate polynomial (single term with conjugate coefficient)
	const conjugatePoly: NormalTerm[] = [
		{
			coefficient: conjugateCoeff,
			monomial: EMPTY_MONOMIAL
		}
	];

	// Multiply numerator by conjugate
	const newNumerator = mulPolynomials(numerator, conjugatePoly);

	// New denominator is single rational term
	const newDenominator: NormalTerm[] = [
		{
			coefficient: newDenomCoeff,
			monomial: EMPTY_MONOMIAL
		}
	];

	return { numerator: newNumerator, denominator: newDenominator };
}

// =============================================================================
// Rationalization by Complex Conjugate - For denominators with imaginary terms
// =============================================================================

/**
 * Checks if a polynomial contains any imaginary terms.
 */
function hasImaginaryTerms(terms: readonly NormalTerm[]): boolean {
	for (const term of terms) {
		for (const algTerm of term.coefficient.terms) {
			if (algTerm.hasImaginaryUnit === true) {
				return true;
			}
		}
	}
	return false;
}

/**
 * Computes the complex conjugate of a polynomial.
 * For each term with hasImaginaryUnit, negates the rational coefficient.
 * This transforms a+bi to a-bi.
 */
function complexConjugate(terms: NormalTerm[]): NormalTerm[] {
	return terms.map((term) => {
		const conjugatedCoeff: import('./types').AlgebraicCoefficient = {
			terms: term.coefficient.terms.map((algTerm) => {
				if (algTerm.hasImaginaryUnit === true) {
					return {
						rational: negRational(algTerm.rational),
						radicals: algTerm.radicals,
						hasImaginaryUnit: true as const
					};
				}
				return algTerm;
			})
		};
		return {
			coefficient: conjugatedCoeff,
			monomial: term.monomial
		};
	});
}

/**
 * Attempts to rationalize a complex denominator by multiplying by the complex conjugate.
 *
 * For denominator (a + bi):
 * - Conjugate: (a - bi)
 * - Product: (a + bi)(a - bi) = a² + b²
 *
 * @example
 * 1/i:
 *   Conjugate = -i
 *   Product = i × (-i) = -i² = 1
 *   Result = -i/1 = -i
 *
 * 1/(1 + i):
 *   Conjugate = (1 - i)
 *   Product = 1² + 1² = 2
 *   Result = (1 - i)/2
 *
 * (2 + 3i)/(1 - i):
 *   Conjugate = (1 + i)
 *   Product = 1² + 1² = 2
 *   Numerator = (2 + 3i)(1 + i) = 2 + 2i + 3i + 3i² = 2 + 5i - 3 = -1 + 5i
 *   Result = (-1 + 5i)/2 = -1/2 + (5/2)i
 *
 * @param numerator - The numerator polynomial
 * @param denominator - The denominator polynomial
 * @returns Rationalized fraction, or null if not applicable
 */
function rationalizeComplexDenominator(
	numerator: NormalTerm[],
	denominator: NormalTerm[]
): { numerator: NormalTerm[]; denominator: NormalTerm[] } | null {
	// Check if denominator has any imaginary terms
	if (!hasImaginaryTerms(denominator)) {
		return null; // Nothing to rationalize
	}

	// Compute complex conjugate of denominator
	const conjugate = complexConjugate(denominator);

	// Multiply numerator by conjugate
	const newNumerator = mulPolynomials(numerator, conjugate);

	// Multiply denominator by conjugate: (a+bi)(a-bi) = a² + b²
	const newDenominator = mulPolynomials(denominator, conjugate);

	// Verify the denominator is now real (no imaginary terms)
	if (hasImaginaryTerms(newDenominator)) {
		return null; // Rationalization failed (shouldn't happen for simple complex numbers)
	}

	return { numerator: newNumerator, denominator: newDenominator };
}

// =============================================================================
// Réduction de Pythagore
// =============================================================================

/**
 * Les deux couples liés par une identité de Pythagore.
 *
 * Clé = la fonction qu'on ÉLIMINE (son exposant retombe à 0 ou 1),
 * valeur = sa partenaire, qui reste la variable du polynôme.
 *
 *   sin(u)²  = 1 − cos(u)²
 *   sinh(u)² = cosh(u)² − 1
 *
 * Choisir `sin`/`sinh` comme éliminée n'est pas arbitraire : c'est ce qui donne
 * la forme canonique unique `A(cos u) + sin(u)·B(cos u)` de l'anneau quotient
 * R[s,c]/(s²+c²−1). Deux écritures d'un même élément y ont le même hash.
 *
 * Les relations valent À ARGUMENT CONSTANT : pour Pythagore, `sin(2x)` et
 * `sin(x)` restent deux atomes indépendants. C'est `expandCommensurableArcs`
 * qui, en amont, les a déjà ramenés au même générateur quand c'était possible.
 */
const PYTHAGOREAN_PARTNERS: Readonly<Record<string, string>> = {
	sin: 'cos',
	sinh: 'cosh'
};

/**
 * Plafond de développement. `sin(u)^k` produit un polynôme de degré k en cos(u)
 * avec ⌊k/2⌋+1 termes : c'est borné, mais un exposant absurde ferait exploser la
 * mémoire avant de rendre un verdict utile. Au-delà, on laisse le monôme tel
 * quel — la forme reste correcte, elle n'est simplement plus canonique.
 */
const MAX_PYTHAGOREAN_EXPANSION_DEGREE = 64;

/**
 * Plafond sur le nombre de termes qu'un seul monôme peut produire en se
 * réduisant. 4 096 couvre très largement toute expression scolaire (`sin^20`
 * seul en produit 11) et borne le pire cas à quelques millisecondes.
 */
const MAX_PYTHAGOREAN_EXPANSION_TERMS = 4096;

/**
 * Reconnaît un facteur réductible : `sin(u)^k` ou `sinh(u)^k` avec k entier ≥ 2.
 *
 * Écarté volontairement :
 * - exposant FRACTIONNAIRE (`sqrt(sin u)`) — Pythagore ne passe pas la racine ;
 * - exposant négatif — il vit déjà au dénominateur, qui est réduit de son côté ;
 * - `sin` portant une puissance, une dérivée ou la notation de réciproque.
 */
function pythagoreanReducibleFactor(factor: SymbolicFactor): {
	functionName: string;
	partnerNode: MathNode;
	halfPower: number;
	keepsOddFactor: boolean;
} | null {
	const exponent = factor.exponent;
	if (exponent.d !== 1n || exponent.n < 2n) {
		return null;
	}

	const base = factor.base;
	if (base.type !== 'function' || base.args.length !== 1) {
		return null;
	}
	if (base.power !== undefined || base.base !== undefined) {
		return null;
	}
	if (base.isInverse === true || base.derivativeOrder !== undefined) {
		return null;
	}

	const partnerName = PYTHAGOREAN_PARTNERS[base.name];
	if (partnerName === undefined) {
		return null;
	}
	if (exponent.n > BigInt(MAX_PYTHAGOREAN_EXPANSION_DEGREE)) {
		return null;
	}

	const power = Number(exponent.n);
	return {
		functionName: base.name,
		// L'argument est DÉJÀ canonicalisé (canonicalizeFunctionNode l'a passé par
		// normalize puis denormalize), donc `cos(u)` construit ici a exactement le
		// même hash que celui qu'aurait produit la normalisation de `cos(u)`.
		partnerNode: { type: 'function', name: partnerName, args: [base.args[0]] },
		halfPower: Math.floor(power / 2),
		keepsOddFactor: power % 2 === 1
	};
}

/**
 * Le polynôme qui remplace `sin(u)²` : `1 − cos(u)²`, ou `cosh(u)² − 1`.
 */
function pythagoreanIdentityPolynomial(functionName: string, partnerNode: MathNode): NormalTerm[] {
	const partnerSquared: readonly SymbolicFactor[] = [symbolicFactor(partnerNode, fromInteger(2))];
	const one: NormalTerm = { coefficient: ALGEBRAIC_ONE, monomial: EMPTY_MONOMIAL };
	const plusPartnerSquared: NormalTerm = {
		coefficient: ALGEBRAIC_ONE,
		monomial: partnerSquared
	};
	const minusPartnerSquared: NormalTerm = {
		coefficient: algebraicFromRational(fromInteger(-1)),
		monomial: partnerSquared
	};
	const minusOne: NormalTerm = {
		coefficient: algebraicFromRational(fromInteger(-1)),
		monomial: EMPTY_MONOMIAL
	};

	// sinh(u)² = cosh(u)² − 1 ; sin(u)² = 1 − cos(u)²
	return functionName === 'sinh' ? [plusPartnerSquared, minusOne] : [one, minusPartnerSquared];
}

/**
 * Réduit UN terme. Un monôme devient un POLYNÔME : `sin(u)^k` s'y remplace par
 * `(1−cos²u)^⌊k/2⌋ · sin(u)^(k mod 2)`, qui a plusieurs termes.
 *
 * Terminaison : l'exposant de `sin` dans le résultat vaut 0 ou 1, jamais plus,
 * et le facteur produit ne porte que `cos`. Une seule passe par facteur suffit,
 * il n'y a pas de point fixe à chercher.
 */
/**
 * Combien de termes la réduction d'un monôme va produire.
 *
 * Le coût est le **produit** des demi-degrés des facteurs réductibles, pas leur
 * maximum : quatre `sin^40` dans un même monôme, c'est 21⁴ termes, cinq `sin^64`
 * et le processus meurt d'un dépassement mémoire. Le plafond par facteur ne
 * borne donc rien ; c'est le produit qu'il faut compter, avant de développer.
 */
function pythagoreanExpansionSize(term: NormalTerm): number {
	let size = 1;
	for (const factor of term.monomial) {
		const reducible = pythagoreanReducibleFactor(factor);
		if (reducible === null) continue;
		size *= reducible.halfPower + 1;
		if (size > MAX_PYTHAGOREAN_EXPANSION_TERMS) return size;
	}
	return size;
}

function reducePythagorasInTerm(term: NormalTerm): NormalTerm[] {
	// Au-delà du plafond, le monôme est laissé tel quel : un faux négatif, jamais
	// un faux positif — deux expressions égales gardent alors deux empreintes.
	if (pythagoreanExpansionSize(term) > MAX_PYTHAGOREAN_EXPANSION_TERMS) {
		return [term];
	}

	const keptFactors: SymbolicFactor[] = [];
	const expansions: Array<{ identity: NormalTerm[]; halfPower: number }> = [];

	for (const factor of term.monomial) {
		const reducible = pythagoreanReducibleFactor(factor);
		if (reducible === null) {
			keptFactors.push(factor);
			continue;
		}

		if (reducible.keepsOddFactor) {
			keptFactors.push(symbolicFactor(factor.base, ONE));
		}
		expansions.push({
			identity: pythagoreanIdentityPolynomial(reducible.functionName, reducible.partnerNode),
			halfPower: reducible.halfPower
		});
	}

	if (expansions.length === 0) {
		return [term];
	}

	let result: NormalTerm[] = [
		{ coefficient: term.coefficient, monomial: sortSymbolicFactors(keptFactors) }
	];
	for (const expansion of expansions) {
		result = mulPolynomials(result, powPolynomial(expansion.identity, expansion.halfPower));
	}

	return result;
}

/**
 * Garde bon marché : y a-t-il seulement quelque chose à réduire ?
 *
 * Appelée à chaque construction de forme normale, elle doit coûter presque rien
 * sur les expressions sans trigonométrie — d'où le test d'exposant (comparaison
 * de bigints) AVANT tout examen du nœud de base.
 */
function polynomialNeedsPythagoras(terms: readonly NormalTerm[]): boolean {
	for (const term of terms) {
		for (const factor of term.monomial) {
			if (factor.exponent.d !== 1n || factor.exponent.n < 2n) {
				continue;
			}
			const base = factor.base;
			if (base.type === 'function' && PYTHAGOREAN_PARTNERS[base.name] !== undefined) {
				return true;
			}
		}
	}
	return false;
}

/**
 * Réduit un polynôme entier par Pythagore, terme par terme.
 *
 * Même patron que `combineExpInPolynomial` pour les exponentielles : la relation
 * entre atomes se règle sur le polynôme normalisé, pas dans l'arbre.
 */
function reducePythagorasInPolynomial(
	terms: readonly NormalTerm[],
	ctx?: NormalizeContext
): NormalTerm[] {
	if (!polynomialNeedsPythagoras(terms)) {
		return [...terms];
	}

	let result: NormalTerm[] = [];
	for (const term of terms) {
		// La réduction tourne APRÈS le retour de `normalize` : sans ce contrôle,
		// aucun `timeoutMs` ne la couvre. C'est la seule protection contre le gel
		// du navigateur pendant la correction d'une copie.
		checkAbort(ctx?.abortChecker);
		result = addPolynomials(result, reducePythagorasInTerm(term));
	}

	// `addPolynomials` court-circuite quand l'accumulateur est vide et rend alors
	// ses termes DANS L'ORDRE REÇU. Or le hash d'un polynôme est l'ordre de ses
	// termes : sans ce dernier tri, `1−cos²x` issu de `sin²x` et `1−cos²x` écrit
	// tel quel avaient deux hash. Le tri canonique est donc obligatoire ici.
	return collectLikeTerms(result);
}

/**
 * Réduit la forme normale FINALE par Pythagore, numérateur et dénominateur.
 *
 * Pourquoi à la SORTIE, et pas dans les constructeurs internes : la réduction
 * quitte l'anneau libre R[s,c] pour son quotient, et la simplification de
 * fraction (pgcd) n'y a plus le même sens. Réduire un intermédiaire détruirait
 * les facteurs communs — `sin²(x)/sin(x)` verrait son numérateur devenir
 * `1−cos²x`, premier avec `sin x`, et ne vaudrait plus `sin(x)`. On laisse donc
 * tout le calcul se faire dans l'anneau libre, où le pgcd fonctionne, et on ne
 * passe au quotient qu'une fois, sur le résultat.
 *
 * Le repassage par `normalFormFromFraction` est nécessaire : après réduction,
 * `cos²x/(1−sin²x)` devient `cos²x/cos²x`, que seul le pgcd ramène à 1.
 */
function reducePythagorasInNormalForm(form: NormalForm, ctx?: NormalizeContext): NormalForm {
	if (!polynomialNeedsPythagoras(form.numerator) && !polynomialNeedsPythagoras(form.denominator)) {
		return form;
	}

	const numerator = reducePythagorasInPolynomial(form.numerator, ctx);
	if (numerator.length === 0) {
		return ZERO_NORMAL_FORM;
	}

	const denominator = reducePythagorasInPolynomial(form.denominator, ctx);
	if (denominator.length === 0) {
		// Le dénominateur s'annule une fois réduit : l'expression n'est pas
		// définie. Ce n'est pas au décideur de trancher ça — il rend la forme
		// NON réduite, et deux écritures identiques restent identiques.
		// `areEquivalent(e, e)` doit valoir vrai, même pour `1/(sin²+cos²−1)`.
		throw new PythagoreanReductionError();
	}

	return normalFormFromFraction(numerator, denominator);
}

/**
 * La réduction a annulé un dénominateur : l'expression n'est pas définie.
 * Signalée à part d'une vraie division par zéro pour que le décideur retombe
 * sur la comparaison non réduite au lieu de propager une erreur.
 */
class PythagoreanReductionError extends Error {
	constructor() {
		super('normalize: pythagorean reduction cancels the denominator');
		this.name = 'PythagoreanReductionError';
	}
}

/**
 * Creates a NormalForm from a polynomial (denominator = 1).
 */
function normalFormFromPolynomial(terms: readonly NormalTerm[]): NormalForm {
	if (terms.length === 0) {
		return ZERO_NORMAL_FORM;
	}

	const numerator = [...terms];
	const denominator = ONE_POLYNOMIAL;

	return {
		numerator,
		denominator: [...denominator],
		hash: hashPolynomial(numerator)
	};
}

/**
 * Au-delà de ce produit « nombre de termes du numérateur × du dénominateur »,
 * on n'essaie plus le pgcd multivarié.
 *
 * Mesuré : le contrat des quotients multivariés ne consomme jamais plus de 16,
 * et une fraction dense à quatre variables et degré 3 en consomme 420 pour un
 * coût de plusieurs centaines de millisecondes. Le budget de correction d'une
 * réponse d'élève est de 500 ms ; le dépasser la compterait fausse.
 */
const GCD_MAX_PRODUCT_TERMS = 64;

/**
 * Creates a NormalForm from numerator and denominator polynomials.
 * Automatically reduces common monomial factors and numeric coefficients.
 */
function normalFormFromFraction(
	numerator: readonly NormalTerm[],
	denominator: readonly NormalTerm[]
): NormalForm {
	// Handle zero numerator
	if (numerator.length === 0) {
		return ZERO_NORMAL_FORM;
	}

	// Handle denominator = 1
	if (isOnePolynomial(denominator)) {
		return normalFormFromPolynomial(numerator);
	}

	// Combine exp factors across numerator/denominator: exp(a)/exp(b) → exp(a-b)
	const combined = combineExpAcrossFraction(numerator, denominator);
	const workingNumerator = combined.numerator;
	const workingDenominator = combined.denominator;

	// Re-check if denominator became 1 after exp combination
	if (isOnePolynomial(workingDenominator)) {
		return normalFormFromPolynomial(workingNumerator);
	}

	let reducedNumerator = workingNumerator;
	let reducedDenominator = workingDenominator;

	// Try univariate polynomial GCD first (for expressions like (x^2-1)/(x-1) = x+1)
	const univariateGcd = tryUnivariateGcd(workingNumerator, workingDenominator);
	if (univariateGcd !== null && !isOnePolynomial(univariateGcd)) {
		// Divide both by the GCD
		const newNumerator = dividePolynomials(workingNumerator, univariateGcd);
		const newDenominator = dividePolynomials(workingDenominator, univariateGcd);

		if (newNumerator !== null && newDenominator !== null) {
			reducedNumerator = newNumerator;
			reducedDenominator = newDenominator;
		}
	} else {
		// Fall back to monomial GCD only
		const gcd = gcdPolynomials(workingNumerator, workingDenominator);

		// If GCD is not 1, divide both by it
		if (!isOnePolynomial(gcd) && gcd.length === 1) {
			const gcdMonomial = gcd[0].monomial;
			reducedNumerator = divPolynomialByMonomial(workingNumerator, gcdMonomial);
			reducedDenominator = divPolynomialByMonomial(workingDenominator, gcdMonomial);
		}
	}

	// Dernier repli : division exacte multivariée. `tryUnivariateGcd` ne traite
	// qu'une seule variable et `gcdPolynomials` n'extrait qu'un monôme : un
	// facteur commun polynomial comme `x+y` n'était vu par personne, et
	// `(x+y)²/(x+y)` restait tel quel — le moteur refusait sa propre sortie.
	//
	// Limite assumée : `(x+y)²/(x+2y)` n'est PAS réduit, et c'est normal — ni
	// l'un ne divise l'autre. Un vrai pgcd multivarié le ferait, la division
	// exacte non. C'est un choix : le pgcd multivarié complet est coûteux et
	// délicat, la divisibilité couvre les écritures que les élèves produisent.
	//
	// ⚠️ Le repli travaille sur ce qui RESTE (`reducedNumerator` /
	// `reducedDenominator`), pas sur la fraction d'origine, et il tourne même
	// quand un chemin précédent a déjà réduit. La première version ne se
	// déclenchait que si personne n'avait rien trouvé, et ratait donc tout ce
	// dont `gcdPolynomials` avait extrait un monôme : `z(x+y)²/(z(x+y))` devient
	// `(x+y)²/(x+y)` une fois le `z` sorti, et plus personne ne le regardait.
	// Mesuré par une campagne aléatoire : 339 faux négatifs sur 1386 verdicts,
	// tous de cette forme. Partant du couple déjà réduit, il ne peut rien
	// défaire.
	{
		// Diviser par une CONSTANTE réussit toujours et défigurerait la
		// fraction (`2/(x+y)` deviendrait `1/(x/2+y/2)`) : les deux sens
		// n'acceptent qu'un diviseur portant au moins une variable. Les
		// dénominateurs constants sont traités plus bas, à leur place.
		const directQuotient = isConstantPolynomial(reducedDenominator)
			? null
			: exactDividePolynomials(reducedNumerator, reducedDenominator);

		let divided = false;
		if (directQuotient !== null) {
			// Le dénominateur divise le numérateur : la fraction vaut q/1
			reducedNumerator = directQuotient;
			reducedDenominator = [...ONE_POLYNOMIAL];
			divided = true;
		} else if (!isConstantPolynomial(reducedNumerator)) {
			// Sens inverse : le numérateur divise le dénominateur → 1/q
			const inverseQuotient = exactDividePolynomials(reducedDenominator, reducedNumerator);
			if (inverseQuotient !== null) {
				reducedNumerator = [...ONE_POLYNOMIAL];
				reducedDenominator = inverseQuotient;
				divided = true;
			}
		}

		// Aucun des deux ne divise l'autre : il reste le cas où ils PARTAGENT
		// un facteur. `(x²−y²)/(x²+2xy+y²)` n'était réduit par personne, alors
		// que `simplify` affiche `(x−y)/(x+y)` : le moteur refusait encore sa
		// propre sortie. Le pgcd multivarié s'en charge.
		//
		// ⚠️ Le candidat rendu par `gcdPolynomialsMultivariate` n'est PAS
		// prouvé. Il n'a pas à l'être : les DEUX divisions exactes ci-dessous
		// le vérifient, et une seule qui échoue fait tout abandonner — la
		// fraction reste telle quelle. Un candidat faux produit donc un faux
		// négatif, jamais un faux positif, et un faux positif du décideur
		// compterait une réponse d'élève FAUSSE.
		//
		// Comme le repli par divisibilité, il travaille sur ce qui RESTE, et
		// n'essaie rien quand un des deux côtés est constant : un diviseur
		// constant réussirait toujours et défigurerait la fraction.
		// ⚠️ Pré-filtre de TAILLE. Les plafonds internes du pgcd bornent sa
		// terminaison, pas son temps : sur une fraction dense à quatre variables
		// aucun n'est atteint et le calcul coûte des centaines de millisecondes.
		// Or `validation-rule-evaluator.ts` corrige une réponse d'élève avec un
		// budget de 500 ms, et un dépassement compte juste une réponse FAUSSE.
		//
		// Mesuré : le contrat de ce chantier ne dépasse jamais 16 (produit des
		// nombres de termes), tandis que la fraction dense qui coûte cher en
		// consomme 420. Soixante-quatre laisse donc quatre fois la marge du
		// contrat et exclut la zone dangereuse d'un facteur six. Sur le corpus
		// banal, ce pré-filtre ne change rien : le pgcd n'y était déjà jamais
		// atteint.
		const gcdSizeBudget = reducedNumerator.length * reducedDenominator.length;

		if (
			!divided &&
			gcdSizeBudget <= GCD_MAX_PRODUCT_TERMS &&
			!isConstantPolynomial(reducedNumerator) &&
			!isConstantPolynomial(reducedDenominator)
		) {
			const commonFactor = gcdPolynomialsMultivariate(reducedNumerator, reducedDenominator);
			if (commonFactor !== null) {
				const gcdNumerator = exactDividePolynomials(reducedNumerator, commonFactor);
				const gcdDenominator = exactDividePolynomials(reducedDenominator, commonFactor);
				if (
					gcdNumerator !== null &&
					gcdDenominator !== null &&
					gcdNumerator.length > 0 &&
					gcdDenominator.length > 0
				) {
					reducedNumerator = gcdNumerator;
					reducedDenominator = gcdDenominator;
				}
			}
		}
	}

	// After reduction, check if denominator became 1
	if (isOnePolynomial(reducedDenominator)) {
		return normalFormFromPolynomial(reducedNumerator);
	}

	// Handle constant denominator: polynomial / constant → divide each term by constant
	// This handles cases like (4x-6)/2 → 2x-3 or (x+1)/(-1) → -x-1
	if (reducedDenominator.length === 1 && reducedDenominator[0].monomial.length === 0) {
		const denCoeff = reducedDenominator[0].coefficient;
		const denRational = getPureRationalCoeff(denCoeff);

		if (denRational) {
			// Try to divide all numerator terms by the constant denominator
			const dividedTerms: NormalTerm[] = [];
			let canDivideAll = true;

			for (const term of reducedNumerator) {
				const numRational = getPureRationalCoeff(term.coefficient);
				if (numRational) {
					// Pure rational coefficient: divide the rationals
					const resultN = numRational.n * denRational.d;
					const resultD = numRational.d * denRational.n;
					const newCoeff = algebraicFromRational(rational(resultN, resultD));
					dividedTerms.push({
						coefficient: newCoeff,
						monomial: term.monomial
					});
				} else {
					// Has radicals - try divAlgebraic
					const divided = divAlgebraic(term.coefficient, denCoeff);
					if (divided !== null) {
						dividedTerms.push({
							coefficient: divided,
							monomial: term.monomial
						});
					} else {
						canDivideAll = false;
						break;
					}
				}
			}

			if (canDivideAll) {
				return normalFormFromPolynomial(dividedTerms);
			}
		}
	}

	// Special case: single term numerator and single term constant denominator
	// e.g., 6x / 2 → 3x / 1 = 3x
	if (
		reducedNumerator.length === 1 &&
		reducedDenominator.length === 1 &&
		reducedDenominator[0].monomial.length === 0
	) {
		const numTerm = reducedNumerator[0];
		const denTerm = reducedDenominator[0];

		// Both must have pure rational coefficients for simplification
		const numCoeff = getPureRationalCoeff(numTerm.coefficient);
		const denCoeff = getPureRationalCoeff(denTerm.coefficient);

		if (numCoeff && denCoeff) {
			// Divide rational coefficients: (n1/d1) / (n2/d2) = (n1*d2) / (d1*n2)
			const resultN = numCoeff.n * denCoeff.d;
			const resultD = numCoeff.d * denCoeff.n;

			// Create the simplified result
			const newCoeff = algebraicFromRational(rational(resultN, resultD));
			const simplifiedTerm: NormalTerm = {
				coefficient: newCoeff,
				monomial: numTerm.monomial
			};
			return normalFormFromPolynomial([simplifiedTerm]);
		}
	}

	// Rationalize denominator: clear fractional exponents
	// e.g., 1/sqrt(x) = 1/x^{1/2} → sqrt(x)/x = x^{1/2}/x
	const rationalized = rationalizeDenominator(reducedNumerator, reducedDenominator);
	reducedNumerator = rationalized.numerator;
	reducedDenominator = rationalized.denominator;

	// After rationalization, check if denominator became 1
	if (isOnePolynomial(reducedDenominator)) {
		return normalFormFromPolynomial(reducedNumerator);
	}

	// Rationalise un dénominateur monôme radical : 1/√2 → √2/2.
	const monomialRationalized = rationalizeMonomialRadical(reducedNumerator, reducedDenominator);
	if (monomialRationalized !== null) {
		// Le dénominateur est désormais rationnel : on repasse par la porte
		// d'entrée pour la réduction par le pgcd et le repli d'un dénominateur
		// constant, comme le fait la rationalisation par conjugué.
		return normalFormFromFraction(monomialRationalized.numerator, monomialRationalized.denominator);
	}

	// Rationalize by conjugate: clear radicals from binomial denominators
	// e.g., 1/(1+√2) → (1-√2)/(1-2) = √2-1
	const conjugateRationalized = rationalizeByConjugate(reducedNumerator, reducedDenominator);
	if (conjugateRationalized !== null) {
		// After rationalization, the denominator is now a pure rational (no radicals)
		// Recursively call normalFormFromFraction to apply remaining simplifications
		// like division by constant denominator and GCD reduction
		return normalFormFromFraction(
			conjugateRationalized.numerator,
			conjugateRationalized.denominator
		);
	}

	// Rationalize complex denominator: clear imaginary terms from denominator
	// e.g., 1/i → -i, 1/(1+i) → (1-i)/2, (2+3i)/(1-i) → (-1+5i)/2
	const complexRationalized = rationalizeComplexDenominator(reducedNumerator, reducedDenominator);
	if (complexRationalized !== null) {
		// After rationalization, the denominator is now real (no imaginary terms)
		// Recursively call normalFormFromFraction to apply remaining simplifications
		return normalFormFromFraction(complexRationalized.numerator, complexRationalized.denominator);
	}

	// Dernier pas : signe et contenu numérique des coefficients. Sans lui,
	// (2x)/(4y) et x/(2y), ou (-x)/(-y) et x/y, avaient deux formes normales
	// différentes — donc n'étaient pas « équivalents » (relevé du 2026-09-20).
	const primitive = normalizeQuotientCoefficients(reducedNumerator, reducedDenominator);

	const form: NormalForm = {
		numerator: primitive.numerator,
		denominator: primitive.denominator,
		hash: '' // Will be computed below
	};

	// Compute hash
	return {
		...form,
		hash: hashNormalForm(form)
	};
}

/**
 * Met un quotient à dénominateur symbolique sous forme canonique du point de
 * vue de ses coefficients numériques :
 *
 * - **signe** : le premier terme du dénominateur est positif
 *   (`x/(-y)` → `(-x)/y`, `(-x)/(-y)` → `x/y`) ;
 * - **contenu** : les parties rationnelles de tous les coefficients
 *   (numérateur et dénominateur, radicaux compris) deviennent des entiers
 *   premiers entre eux (`(2x)/(4y)` → `x/(2y)`, `(x/2)/(y/3)` → `(3x)/(2y)`,
 *   `(2√2·x)/(4y)` → `(√2·x)/(2y)`).
 *
 * Les dénominateurs constants ne passent pas ici : ils sont repliés dans les
 * coefficients en amont, et un polynôme garde ses coefficients rationnels.
 */
function normalizeQuotientCoefficients(
	numerator: readonly NormalTerm[],
	denominator: readonly NormalTerm[]
): { numerator: readonly NormalTerm[]; denominator: readonly NormalTerm[] } {
	let num = numerator;
	let den = denominator;

	// (a) Signe : le premier terme du dénominateur commande.
	const lead = den[0]?.coefficient.terms[0];
	if (lead !== undefined && lead.rational.n < 0n) {
		num = negPolynomial(num);
		den = negPolynomial(den);
	}

	// (b) Contenu : entiers premiers entre eux. On lit la partie rationnelle de
	// CHAQUE terme algébrique (2√2 → 2, 3i → 3) : (2√2·x)/(4y) et (√2·x)/(2y)
	// tombent ainsi sur la même forme. Multiplier par un rationnel positif
	// préserve le signe posé en (a) et ne crée aucun facteur commun.
	const rationals = [...num, ...den].flatMap((term) =>
		term.coefficient.terms.map((algebraic) => algebraic.rational)
	);
	if (rationals.length === 0) {
		return { numerator: num, denominator: den };
	}

	let commonDenominator = 1n;
	for (const r of rationals) commonDenominator = lcmBigInt(commonDenominator, r.d);
	let commonNumerator = 0n;
	for (const r of rationals) {
		commonNumerator = gcdBigInt(commonNumerator, (r.n * commonDenominator) / r.d);
	}
	if (commonNumerator === 0n || (commonDenominator === 1n && commonNumerator === 1n)) {
		return { numerator: num, denominator: den };
	}

	// Multiplier chaque coefficient par lcm/pgcd : un polynôme constant fait l'affaire.
	const scale: NormalTerm = {
		coefficient: algebraicFromRational(rational(commonDenominator, commonNumerator)),
		monomial: EMPTY_MONOMIAL
	};
	return { numerator: mulPolynomials(num, [scale]), denominator: mulPolynomials(den, [scale]) };
}

/**
 * Extracts a pure rational coefficient from an AlgebraicCoefficient.
 * Returns null if the coefficient contains radicals or multiple terms.
 */
function getPureRationalCoeff(coeff: import('./types').AlgebraicCoefficient): Rational | null {
	if (coeff.terms.length !== 1) return null;
	const term = coeff.terms[0];
	if (term.radicals.length !== 0) return null;
	if (term.hasImaginaryUnit) return null;
	return term.rational;
}

/**
 * Creates a NormalTerm with a single symbolic factor.
 */
function termFromVariable(name: string): NormalTerm {
	return {
		coefficient: ALGEBRAIC_ONE,
		monomial: [symbolicFactor({ type: 'variable', name }, ONE)]
	};
}

/**
 * Creates a NormalTerm from a symbolic factor with exponent.
 */
function termFromSymbolicFactor(base: MathNode, exponent: Rational): NormalTerm {
	return {
		coefficient: ALGEBRAIC_ONE,
		monomial: [symbolicFactor(base, exponent)]
	};
}

/**
 * Creates a NormalTerm from a rational number.
 */
function termFromRational(r: Rational): NormalTerm {
	if (r.n === 0n) {
		return ZERO_TERM;
	}
	return {
		coefficient: algebraicFromRational(r),
		monomial: EMPTY_MONOMIAL
	};
}

/**
 * Creates a polynomial from a single term.
 */
function polynomialFromTerm(term: NormalTerm): NormalTerm[] {
	if (term.coefficient.terms.length === 0) {
		return [];
	}
	return [term];
}

/**
 * Parses a number string to a Rational.
 */
function parseNumberToRational(value: string): Rational {
	// Handle scientific notation (BigInt doesn't support 'e' notation)
	if (value.includes('e') || value.includes('E')) {
		const num = parseFloat(value);
		return floatToRational(num);
	}

	// Handle integers
	if (!value.includes('.')) {
		return fromInteger(BigInt(value));
	}

	// Handle decimals by converting to fraction
	const [intPart, decPart] = value.split('.');
	const decPlaces = decPart.length;
	const numerator = BigInt(intPart + decPart);
	const denominator = 10n ** BigInt(decPlaces);
	return rational(numerator, denominator);
}

/**
 * Checks if an exponent is a non-negative integer (0, 1, 2, ...).
 * Returns the integer value or null if not a non-negative integer.
 */
function getNonNegativeIntExponent(node: MathNode): number | null {
	if (node.type === 'number') {
		const val = parseFloat(node.value);
		if (Number.isInteger(val) && val >= 0) {
			return val;
		}
	}
	return null;
}

/**
 * Checks if an exponent is a rational number.
 */
function getRationalExponent(node: MathNode): Rational | null {
	if (node.type === 'number') {
		// Un nombre `"p/q"` ne doit jamais être lu par `parseFloat`, qui rend `p`
		// et efface la puissance. On le lit exactement, ou pas du tout.
		if (node.value.includes('/')) {
			try {
				return parseRational(node.value);
			} catch {
				return null;
			}
		}
		const whole = exactIntegerOf(node.value);
		if (whole !== null) return fromInteger(whole);
		const val = parseFloat(node.value);
		if (Number.isInteger(val)) {
			return fromInteger(val);
		}
	}

	// Handle opposite nodes (e.g., -1, -2)
	if (node.type === 'opposite' && node.operand.type === 'number') {
		const whole = exactIntegerOf(node.operand.value);
		if (whole !== null) return fromInteger(-whole);
		const val = parseFloat(node.operand.value);
		if (Number.isInteger(val)) {
			return fromInteger(-val);
		}
	}

	// Handle fraction nodes (e.g., 1/2, 2/3) — en entiers EXACTS : `1/10^{30}` lu par
	// `parseInt` donnait 1/1000000000000000019884624838656 (PR 2 de `ecarts-mathast-refus-valeurs`)
	if (node.type === 'division') {
		if (node.numerator.type === 'number' && node.denominator.type === 'number') {
			const num = exactIntegerOf(node.numerator.value);
			const den = exactIntegerOf(node.denominator.value);
			if (num !== null && den !== null && den !== 0n) {
				return rational(num, den);
			}
		}
	}

	return null;
}

/** L'entier exact d'une écriture en chiffres seuls (`"42"`, `"-3"`), ou `null`. */
function exactIntegerOf(value: string): bigint | null {
	return /^-?\d+$/.test(value) ? BigInt(value) : null;
}

// =============================================================================
// Perfect Square Trinomial Helpers
// =============================================================================

/**
 * Checks if a rational number is a perfect square (both n and d are perfect squares).
 * Returns the square root if yes, null otherwise.
 */
function sqrtPerfectSquareRational(r: Rational): Rational | null {
	if (r.n < 0n) return null; // Negative numbers don't have real square roots

	const sqrtN = integerNthRoot(r.n, 2n);
	const sqrtD = integerNthRoot(r.d, 2n);

	if (sqrtN !== null && sqrtD !== null) {
		return { n: sqrtN, d: sqrtD };
	}
	return null;
}

/**
 * Checks if a NormalTerm is a perfect square.
 * A term is a perfect square if:
 * - Its coefficient is a pure rational that's a perfect square
 * - All exponents in the monomial are even integers
 */
function isPerfectSquareTermForTrinomial(term: NormalTerm): boolean {
	const { coefficient, monomial } = term;

	// Check coefficient is a pure positive rational perfect square
	if (!isPureRational(coefficient)) return false;
	const ratValue = getRationalValue(coefficient);
	if (ratValue === null || ratValue.n <= 0n) return false;
	if (sqrtPerfectSquareRational(ratValue) === null) return false;

	// Check all exponents are even integers
	for (const factor of monomial) {
		if (factor.exponent.d !== 1n) return false; // Must be integer exponent
		if (factor.exponent.n % 2n !== 0n) return false; // Must be even
	}

	return true;
}

/**
 * Takes the square root of a perfect square term.
 * Returns null if the term is not a perfect square.
 */
function sqrtPerfectSquareTerm(term: NormalTerm): NormalTerm | null {
	const { coefficient, monomial } = term;

	// Get the rational coefficient
	if (!isPureRational(coefficient)) return null;
	const ratValue = getRationalValue(coefficient);
	if (ratValue === null || ratValue.n <= 0n) return null;

	// Take sqrt of coefficient
	const sqrtRat = sqrtPerfectSquareRational(ratValue);
	if (sqrtRat === null) return null;

	// Halve all exponents in monomial
	const newMonomial: SymbolicFactor[] = [];
	for (const factor of monomial) {
		if (factor.exponent.d !== 1n || factor.exponent.n % 2n !== 0n) return null;
		newMonomial.push(symbolicFactor(factor.base, { n: factor.exponent.n / 2n, d: 1n }));
	}

	return {
		coefficient: algebraicFromRational(sqrtRat),
		monomial: sortSymbolicFactors(newMonomial)
	};
}

/**
 * Tries to factor a 3-term polynomial as a perfect square trinomial.
 * Returns (a + b) or (a - b) if the polynomial equals (a ± b)², null otherwise.
 *
 * Pattern: a² ± 2ab + b² = (a ± b)²
 *
 * @param terms - Array of 3 NormalTerms (the polynomial)
 * @returns The factored form as a NormalForm, or null
 */
function tryFactorPerfectSquareTrinomial(
	terms: readonly NormalTerm[],
	_ctx?: NormalizeContext
): NormalForm | null {
	if (terms.length !== 3) return null;

	// Find the two "square" terms and the "middle" term
	// In a perfect square trinomial a² ± 2ab + b²:
	// - Two terms should be perfect squares (a² and b²)
	// - The middle term should be ±2ab

	const squareTermIndices: number[] = [];
	for (let i = 0; i < 3; i++) {
		if (isPerfectSquareTermForTrinomial(terms[i])) {
			squareTermIndices.push(i);
		}
	}

	// We need exactly 2 perfect square terms
	if (squareTermIndices.length !== 2) return null;

	const middleIndex = [0, 1, 2].find((i) => !squareTermIndices.includes(i))!;
	const [sqIdx1, sqIdx2] = squareTermIndices;

	const term1 = terms[sqIdx1]; // a²
	const term2 = terms[sqIdx2]; // b²
	const middleTerm = terms[middleIndex]; // ±2ab

	// Take square roots
	const a = sqrtPerfectSquareTerm(term1);
	const b = sqrtPerfectSquareTerm(term2);
	if (a === null || b === null) return null;

	// Compute 2ab
	// First multiply a and b
	const twoAB = mulTerms(
		{ coefficient: algebraicFromRational({ n: 2n, d: 1n }), monomial: EMPTY_MONOMIAL },
		mulTerms(a, b)
	);

	// Check if middleTerm equals 2ab or -2ab
	// Compare by checking if they have the same monomial and coefficients match
	const middleCoeff = getRationalValue(middleTerm.coefficient);
	const twoABCoeff = getRationalValue(twoAB.coefficient);

	if (middleCoeff === null || twoABCoeff === null) return null;
	if (!isPureRational(middleTerm.coefficient) || !isPureRational(twoAB.coefficient)) return null;

	// Check monomials are equal
	if (hashMonomial(middleTerm.monomial) !== hashMonomial(twoAB.monomial)) return null;

	// Check coefficients: middle should be +2ab or -2ab
	const isPositive = middleCoeff.n * twoABCoeff.d === twoABCoeff.n * middleCoeff.d;
	const isNegative = middleCoeff.n * twoABCoeff.d === -twoABCoeff.n * middleCoeff.d;

	if (!isPositive && !isNegative) return null;

	// Success! Build the result: (a + b) or (a - b)
	// As a NormalForm, this is the polynomial [a, b] or [a, -b]
	if (isPositive) {
		// (a + b)
		const resultPoly = addPolynomials([a], [b]);
		return normalFormFromPolynomial(resultPoly);
	} else {
		// (a - b)
		const resultPoly = subPolynomials([a], [b]);
		return normalFormFromPolynomial(resultPoly);
	}
}

// =============================================================================
// Logarithm Expansion Helpers
// =============================================================================

/** Maximum integer to factorize for performance (10^6) */
const FACTORIZATION_LIMIT = 1_000_000n;

/**
 * Factorizes an integer into prime factors.
 * Returns array of [prime, exponent] pairs sorted by prime.
 * Example: 12 → [[2, 2], [3, 1]]
 */
function primeFactorization(n: bigint): [bigint, bigint][] {
	if (n <= 1n) return [];

	const factors: [bigint, bigint][] = [];
	let remaining = n;
	let d = 2n;

	while (d * d <= remaining) {
		let count = 0n;
		while (remaining % d === 0n) {
			remaining = remaining / d;
			count++;
		}
		if (count > 0n) factors.push([d, count]);
		d++;
	}

	if (remaining > 1n) factors.push([remaining, 1n]);

	return factors;
}

/**
 * Extracts a pure positive integer from a NormalForm.
 * Returns the integer value or null if not a pure positive integer.
 */
function extractPositiveInteger(form: NormalForm): bigint | null {
	// Must be: single term, no denominator, no monomial
	if (form.numerator.length !== 1) return null;
	if (!isOnePolynomial(form.denominator)) return null;

	const term = form.numerator[0];
	if (term.monomial.length !== 0) return null;
	if (term.coefficient.terms.length !== 1) return null;

	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return null;

	// Must be a positive integer (n > 0, d = 1)
	if (coeff.rational.d !== 1n) return null;
	if (coeff.rational.n <= 0n) return null;

	return coeff.rational.n;
}

/**
 * Extracts a positive rational (non-integer) from a NormalForm.
 * Returns { n: bigint, d: bigint } or null if not a pure positive rational or if it's an integer.
 */
function extractPositiveRational(form: NormalForm): { n: bigint; d: bigint } | null {
	// Must be: single term, no denominator polynomial, no monomial
	if (form.numerator.length !== 1) return null;
	if (!isOnePolynomial(form.denominator)) return null;

	const term = form.numerator[0];
	if (term.monomial.length !== 0) return null;
	if (term.coefficient.terms.length !== 1) return null;

	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return null;

	// Must be positive and non-integer (d > 1)
	if (coeff.rational.d === 1n) return null; // It's an integer
	if (coeff.rational.n <= 0n) return null;

	return { n: coeff.rational.n, d: coeff.rational.d };
}

/**
 * Plus grand n calculé pour `n!` / `binom(n, k)` dans la normalisation : 200! a
 * 375 chiffres, calculé en BigInt sans délai ; au-delà (une saisie hostile comme
 * `1000000000!`), le nœud reste opaque.
 */
const MAX_COMBINATORIAL_ARGUMENT = 200n;

/** Entier d'une forme normale purement numérique (0 compris), sinon `null` */
function integerOfForm(form: NormalForm): bigint | null {
	if (form.numerator.length === 0 && isOnePolynomial(form.denominator)) return 0n;
	const rational = extractPureRational(form);
	return rational !== null && rational.d === 1n ? rational.n : null;
}

/**
 * Extracts a pure rational (exact, no radicals) from a NormalForm.
 * Returns the Rational or null if the form contains variables or radicals.
 */
function extractPureRational(form: NormalForm): Rational | null {
	// Must be: single term, no denominator polynomial, no monomial, no radicals
	if (form.numerator.length !== 1) return null;
	if (!isOnePolynomial(form.denominator)) return null;

	const term = form.numerator[0];
	if (term.monomial.length !== 0) return null; // Has variables
	if (term.coefficient.terms.length !== 1) return null;

	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return null; // Has radicals

	return coeff.rational;
}

/**
 * Extracts power info from a NormalForm if it's a simple x^n pattern.
 * Returns { base: MathNode, exponent: Rational } or null.
 *
 * Detects patterns like:
 * - x^2 → { base: x, exponent: 2 }
 * - (x^3) → { base: x, exponent: 3 }
 */
function extractSimplePower(form: NormalForm): { base: MathNode; exponent: Rational } | null {
	// Must be: single term, no denominator, coefficient = 1
	if (form.numerator.length !== 1) return null;
	if (!isOnePolynomial(form.denominator)) return null;

	const term = form.numerator[0];

	// Coefficient must be 1
	if (term.coefficient.terms.length !== 1) return null;
	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return null;
	if (coeff.rational.n !== 1n || coeff.rational.d !== 1n) return null;

	// Monomial must have exactly one factor
	if (term.monomial.length !== 1) return null;

	const factor = term.monomial[0];
	return {
		base: factor.base,
		exponent: factor.exponent
	};
}

/**
 * Extracts all factors from a product NormalForm.
 * Returns array of MathNodes representing each factor.
 *
 * For example, x*y*z returns [x, y, z]
 */
function extractProductFactors(form: NormalForm): MathNode[] {
	// Must be: single term, no denominator
	if (form.numerator.length !== 1) return [];
	if (!isOnePolynomial(form.denominator)) return [];

	const term = form.numerator[0];

	// Coefficient must be 1
	if (term.coefficient.terms.length !== 1) return [];
	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return [];
	if (coeff.rational.n !== 1n || coeff.rational.d !== 1n) return [];

	// Extract each factor from the monomial
	const factors: MathNode[] = [];
	for (const factor of term.monomial) {
		// Convert back to MathNode with exponent
		if (factor.exponent.n === 1n && factor.exponent.d === 1n) {
			factors.push(factor.base);
		} else {
			// x^n → superscript node
			factors.push({
				type: 'superscript',
				base: factor.base,
				superscript: {
					type: 'number',
					value:
						factor.exponent.d === 1n
							? factor.exponent.n.toString()
							: `${factor.exponent.n}/${factor.exponent.d}`
				}
			});
		}
	}

	return factors;
}

// =============================================================================
// Exponential of Linear Combination of Logarithms
// =============================================================================

/**
 * Tries to extract a single ln term from a NormalTerm.
 * Returns { base, coeff } if the term is of the form: rational * ln(something)^1
 * Returns null if the term is not a valid ln term.
 */
function tryExtractLnTerm(term: NormalTerm): { base: MathNode; coeff: Rational } | null {
	// Coefficient must be pure rational (no radicals, no imaginary)
	if (term.coefficient.terms.length !== 1) return null;
	const coeffTerm = term.coefficient.terms[0];
	if (coeffTerm.radicals.length !== 0) return null;
	if (coeffTerm.hasImaginaryUnit) return null;

	// Monomial must have exactly one factor with exponent 1
	if (term.monomial.length !== 1) return null;
	const factor = term.monomial[0];
	if (factor.exponent.n !== 1n || factor.exponent.d !== 1n) return null;

	// The base must be a ln function
	const base = factor.base;
	if (base.type !== 'function') return null;
	if ((base as { name?: string }).name !== 'ln') return null;
	const args = (base as { args?: readonly MathNode[] }).args;
	if (!args || args.length !== 1) return null;
	// `ln(−3)` n'existe pas : `e^{2 ln(−3)}` ne vaut pas 9
	if (isNonPositiveConstant(args[0])) return null;

	// Extract the argument of ln and the coefficient
	return {
		base: args[0],
		coeff: coeffTerm.rational
	};
}

/**
 * Extracts ln terms from a NormalForm, separating them from non-ln terms.
 * Returns both the extracted ln terms and the remainder.
 *
 * For example, 2·ln(x) + y → { lnTerms: [{ base: x, coeff: 2 }], remainder: y }
 *
 * This enables partial extraction for exp: exp(2·ln(x) + y) = x² · exp(y)
 */
function extractPartialLinearCombinationOfLn(form: NormalForm): {
	lnTerms: { base: MathNode; coeff: Rational }[];
	remainder: NormalForm;
} {
	// If there's a denominator, we can't extract ln terms
	if (!isOnePolynomial(form.denominator)) {
		return { lnTerms: [], remainder: form };
	}

	// Empty numerator = 0
	if (form.numerator.length === 0) {
		return { lnTerms: [], remainder: ZERO_NORMAL_FORM };
	}

	const lnTerms: { base: MathNode; coeff: Rational }[] = [];
	const remainderTerms: NormalTerm[] = [];

	for (const term of form.numerator) {
		const extracted = tryExtractLnTerm(term);
		if (extracted !== null) {
			lnTerms.push(extracted);
		} else {
			remainderTerms.push(term);
		}
	}

	const remainder = normalFormFromPolynomial(remainderTerms);
	return { lnTerms, remainder };
}

/** |k| au-delà duquel `e^{k ln a}` n'est pas calculé (plafond du mode décimal). */
const MAX_EXACT_LOG_COEFFICIENT = 1000n;

/** Valeur absolue d'un entier. */
function absBigInt(value: bigint): bigint {
	return value < 0n ? -value : value;
}

/**
 * Sépare d'un exposant ses termes `k ln a`, k et a > 0 RATIONNELS : `power`
 * = Π aᵏ, `remainder` = le reste (`null` s'il est nul). `null` sans tel terme.
 *
 * Pour `e^{…}` (`rules/euler-identities.ts`) : `e^{2 ln 3}` → `9`,
 * `e^{1 + ln 2}` → `2e`. Un `ln x` reste dans l'exposant : `e^{2 ln x}` garde
 * son écriture (tidy-conditions, L6, décision du 2026-10-26).
 */
function splitRationalLogs(
	exponent: MathNode,
	ctx: NormalizeContext | undefined
): { power: MathNode; remainder: MathNode | null } | null {
	const form = normalize(exponent, arcDecompositionContext(ctx));
	if (!isOnePolynomial(form.denominator)) return null;

	let power = ONE_NORMAL_FORM;
	let found = false;
	const remainderTerms: NormalTerm[] = [];
	for (const term of form.numerator) {
		const log = tryExtractLnTerm(term);
		const base = log === null ? null : exactRationalValue(log.base, ctx);
		// Plafond : `e^{10000000 ln 2}` calculait un entier de 3 millions de
		// chiffres (2,5 s, hors budget d'interruption) ; au-delà, l'écriture reste
		const tooLarge =
			log !== null && absBigInt(log.coeff.n) > MAX_EXACT_LOG_COEFFICIENT * log.coeff.d;
		if (log === null || base === null || base.n <= 0n || tooLarge) {
			remainderTerms.push(term);
			continue;
		}
		power = mulNormalForms(
			power,
			normalize(buildPowerNode(log.base, log.coeff), arcDecompositionContext(ctx))
		);
		found = true;
	}
	if (!found) return null;
	const remainder =
		remainderTerms.length === 0 ? null : denormalize(normalFormFromPolynomial(remainderTerms));
	return { power: denormalize(power), remainder };
}

/**
 * Builds a MathNode representing base^(n/d).
 * For negative exponents, creates 1/base^|n/d| to ensure proper normalization.
 */
function buildPowerNode(base: MathNode, exponent: Rational): MathNode {
	// x^0 = 1
	if (exponent.n === 0n) {
		return { type: 'number', value: '1' };
	}

	// x^1 = x
	if (exponent.n === 1n && exponent.d === 1n) {
		return base;
	}

	// x^(-1) = 1/x
	if (exponent.n === -1n && exponent.d === 1n) {
		return {
			type: 'division',
			numerator: { type: 'number', value: '1' },
			denominator: base,
			displayStyle: 'fraction'
		};
	}

	// For negative exponents: x^(-n/d) = 1 / x^(n/d)
	if (exponent.n < 0n) {
		const positiveExp: Rational = { n: -exponent.n, d: exponent.d };
		const positivePower = buildPowerNode(base, positiveExp);
		return {
			type: 'division',
			numerator: { type: 'number', value: '1' },
			denominator: positivePower,
			displayStyle: 'fraction'
		};
	}

	// Build exponent node for positive exponents
	const expNode: MathNode =
		exponent.d === 1n
			? { type: 'number', value: exponent.n.toString() }
			: {
					type: 'division',
					numerator: { type: 'number', value: exponent.n.toString() },
					denominator: { type: 'number', value: exponent.d.toString() },
					displayStyle: 'fraction'
				};

	return {
		type: 'superscript',
		base: base,
		superscript: expNode
	};
}

// =============================================================================
// Main Normalization Algorithm
// =============================================================================

/**
 * Normalizes a MathNode into canonical NormalForm.
 *
 * The algorithm recursively normalizes sub-expressions and combines them
 * according to the algebraic structure.
 *
 * @param node - The MathNode to normalize
 * @param ctx - Optional context for step recording
 * @returns The canonical NormalForm
 */
export function normalize(node: MathNode, ctx?: NormalizeContext): NormalForm {
	// L'arithmétique polynomiale ne reçoit pas `ctx` : `mulPolynomials`,
	// `powPolynomial` et leurs voisins sont appelés depuis une centaine
	// d'endroits qui n'en ont pas. Le signal d'interruption leur est donc rendu
	// lisible par le canal ambiant prévu pour ça dans `common/abort.ts`, comme
	// le lit déjà l'appariement de motifs (`combinations()` de `pattern/match.ts`).
	//
	// Sans ça, `timeoutMs` ne bornait rien sur le chemin le plus coûteux :
	// mesuré, `(x+y+z+w+a+b+c+d)^8` tuait le processus avec un budget de 500 ms
	// exactement comme sans budget.
	// ⚠️ Quand l'appelant ne demande AUCUN budget, on ne masque pas pour autant
	// un signal ambiant déjà installé : c'est voulu. Un `simplify(x, {timeoutMs})`
	// installe le sien, et tout ce qu'il appelle doit être borné avec lui, sans
	// quoi le budget ne vaudrait que pour le premier étage.
	//
	// La contrepartie : un `areEquivalent` sans budget, imbriqué dans un extent
	// budgété dont le délai est écoulé, rend `false` faute d'avoir pu conclure.
	// C'est conservateur partout où ce `false` est lu tel quel. Le seul endroit
	// où il était NIÉ — donc transformé en affirmation — est la relation `!=` de
	// `eval/evaluate.ts`, qui rend désormais « non évaluable » dans ce cas.
	const abortChecker = ctx?.abortChecker;
	if (abortChecker === undefined || getActiveAbortChecker() === abortChecker) {
		return normalizeInner(node, ctx);
	}
	return withActiveAbortChecker(abortChecker, () => normalizeInner(node, ctx));
}

function normalizeInner(node: MathNode, ctx?: NormalizeContext): NormalForm {
	// First, apply preprocessing rules (Phase 1)
	const preprocessed = preprocess(node);

	// Record pre-simplification step if anything changed
	if (ctx?.recorder && ctx.verbosity && ctx.verbosity !== 'result') {
		const beforeHash = hashMathNode(node);
		const afterHash = hashMathNode(preprocessed);
		if (beforeHash !== afterHash) {
			ctx.recorder.recordStep(
				'preprocess',
				getRuleDescription('preprocess'),
				node,
				preprocessed,
				'detailed'
			);
		}
	}

	// Puis les identités de la base d'Euler écrite `e^{…}` (ln(eᵃ) = a, eᵃ·eᵇ,
	// (eᵃ)ⁿ, e^{ln a}), comme pour `exp(…)` — en gardant l'écriture `e^{…}`.
	// Décision de David (option A, 2026-10-05), détail dans
	// `rules/euler-identities.ts`. Sans base d'Euler, le nœud passe inchangé.
	const eulerContext = {
		// eslint-disable-next-line no-restricted-syntax -- canonical-form.ts importe ce module : canonicalForm ici serait un import circulaire
		canonicalExponent: (exponent: MathNode) => denormalize(normalize(exponent)),
		splitRationalLogs: (exponent: MathNode) => splitRationalLogs(exponent, ctx)
	};
	const simplified = applyEulerIdentities(preprocessed, eulerContext);
	recordTreeStep(ctx, 'euler-identities', preprocessed, simplified, 'summarized');

	// Then normalize (Phase 2)
	const form = normalizeNode(simplified, ctx);

	// Le développement fabrique de NOUVEAUX produits d'exponentielles :
	// `eˣ(eˣ + 1) − e^{2x}` donnait `(eˣ)² − e^{2x} + eˣ`, le `eˣ·eˣ` né de la
	// distribution restant `(eˣ)²`, sans rencontre avec le `e^{2x}` déjà réduit
	// (bug quot-04, lot 5a de simplify-carte). Les identités repassent donc sur
	// la forme développée, une fois ; sans base d'Euler, rien n'est relu.
	if (findFirst(simplified, isEulerConstant) === undefined) return form;
	const written = denormalize(form);
	const combined = applyEulerIdentities(written, eulerContext);
	if (hashMathNode(combined) === hashMathNode(written)) return form;
	recordTreeStep(ctx, 'euler-identities', written, combined, 'summarized');
	return normalizeNode(combined, ctx);
}

/** Enregistre la réécriture d'arbre d'une règle, si l'arbre a changé. */
function recordTreeStep(
	ctx: NormalizeContext | undefined,
	rule: string,
	before: MathNode,
	after: MathNode,
	stepVerbosity: Verbosity
): void {
	if (!ctx?.recorder || !ctx.verbosity || ctx.verbosity === 'result') return;
	if (!shouldIncludeStep(stepVerbosity, ctx.verbosity)) return;
	if (hashMathNode(before) === hashMathNode(after)) return;
	ctx.recorder.recordStep(rule, getRuleDescription(rule), before, after, stepVerbosity);
}

/**
 * La forme qui **décide l'équivalence**, et elle seule.
 *
 * `areEquivalent` ne compare que des empreintes : il suffit donc de réduire ici,
 * sans toucher à la forme que `normalize` rend et que tout le reste affiche.
 * Deux gestes, dans cet ordre :
 *
 * 1. les **définitions** — `tan`, `cot`, `sec`, `csc` s'écrivent avec `sin` et
 *    `cos`, et leurs hyperboliques avec `sinh` et `cosh` ; il faut que l'arbre
 *    le dise avant que la normalisation ne fige ses atomes ;
 * 2. **Pythagore** — passage au quotient `R[s,c]/(s²+c²−1)`, qui donne à tout
 *    polynôme trigonométrique l'écriture unique `A(cos u) + sin(u)·B(cos u)`.
 *
 * Pourquoi pas dans `normalize` : la réduction y réécrirait `sin²(x)` en
 * `1 − cos²(x)` et `tan(x)` en `sin(x)/cos(x)` pour **tout le monde**. Mesuré :
 * `tan(-x)` perdait sa parité, `cosh²+sinh²` s'affichait `2cosh²−1`, l'option
 * qui coupe la trigonométrie pour le primaire ne coupait plus rien, et la
 * reconnaissance de motifs de l'intégration lit cette même forme. Décision de
 * David du 2026-09-20 : réduire pour comparer, pas pour écrire.
 *
 * S'y ajoute, entre les deux, les **arcs commensurables** : tout `sin(k·u)` et
 * `cos(k·u)` à coefficient entier se réécrit en polynôme de `sin(u)` et
 * `cos(u)`, et les arguments à plusieurs termes passent par les formules
 * d'addition (`rules/trig-multiple-arcs.ts`). C'est une réécriture d'ARBRE, donc
 * elle vient avant la normalisation et donc avant Pythagore.
 *
 * Limites assumées, toutes deux des faux négatifs : un coefficient non entier
 * (`sin(x/2)`) et un multiple au-delà du plafond (`sin(40x)`) laissent le nœud
 * opaque.
 */
export function equivalenceForm(node: MathNode, ctx?: NormalizeContext): NormalForm {
	// `e^{x}` est parsé comme une puissance de la constante `euler` : la
	// machinerie qui combine les exponentielles, qui ne connaît que les nœuds
	// fonction `exp`, ne le voyait jamais passer. Ici, et ici seulement — la forme
	// affichée garde la notation de l'élève.
	// `\log_{b}(a)` devient `ln(a)/ln(b)`, `\log(a)` devient `ln(a)/ln(10)` :
	// même domaine des deux côtés (a > 0, b > 0, b ≠ 1), et la décomposition
	// des `ln` fait le reste (`\log_{4}(x) ≡ \frac{1}{2}\log_{2}(x)`). Détail
	// dans `rules/log-base.ts`.
	// Formule d'Euler : `exp(a + iθ)` (θ constant) devient `exp(a)(cos θ + i sin θ)`,
	// et `2e^{i\frac{\pi}{3}}` rencontre `1+i\sqrt{3}`. Détail dans
	// `rules/euler-formula.ts`.
	// `cbrt(u)` et `root(u, n)` — écritures de `denormalize` et du solveur —
	// prennent d'abord la forme `ⁿ√u` des parseurs : les réécritures qui
	// suivent (dont `rules/nth-root-power.ts`) ne connaissent qu'elle. Sans ce
	// pas, `cbrt(x²) ≢ x^{\frac23}` (2026-12-14).
	const isNamedRoot = (current: MathNode): boolean =>
		current.type === 'function' && namedRootAsSqrt(current) !== null;
	const withWrittenRoots =
		findFirst(node, isNamedRoot) === undefined
			? node
			: mapNode(node, (current) =>
					current.type === 'function' ? (namedRootAsSqrt(current) ?? current) : current
				);
	const withEuler = expandImaginaryExponentials(
		expandEulerPowers(expandLogBases(withWrittenRoots)),
		{
			normalizeArgument: (argument) => normalize(argument, arcDecompositionContext(ctx))
		}
	);
	const shiftContext: IntegerShiftContext = {
		rationalValue: (candidate) => exactRationalValue(candidate, ctx),
		splitExponent: (exponent) => splitExponentNode(exponent, ctx),
		termCount: (base) => normalizedTermCount(base, ctx)
	};
	// `2^{3!}` devient `2^{6}` : la suite ne lit un exposant que s'il est écrit
	// comme un nombre. Détail dans `rules/integer-shift-power.ts`.
	const withExponents = computeConstantExponents(withEuler, shiftContext);
	// `2^{x}` devient `exp(x·ln 2)` : sans ça, un exposant symbolique sur une
	// base numérique restait opaque (`2^{x+1} ≢ 2·2^{x}`). Bases rationnelles
	// strictement positives seulement — détail dans `rules/general-power.ts`.
	const assumptions = ctx?.assumptions;
	const withPositiveBases = expandPositiveBasePowers(withExponents, {
		rationalValue: (candidate) => exactRationalValue(candidate, ctx),
		// Base variable : seulement si l'énoncé la déclare strictement positive
		...(assumptions && { isPositiveBase: assumptions.isPositive })
	});
	// `q^{k-1}` devient `q^{k}/q` : la partie entière d'un exposant littéral sort
	// du nœud opaque, sans hypothèse sur la base (même module).
	const withShifts = splitIntegerShifts(withPositiveBases, shiftContext);
	// `x^{-\frac12}`, `x^{0.5}`, `(4x+1)^{\frac12}` deviennent des radicaux :
	// une seule porte d'entrée pour les deux écritures d'une racine. Après
	// `expandPositiveBasePowers`, qui laisse les exposants rationnels intacts.
	// Détail dans `rules/fractional-power.ts`.
	const withRoots = expandFractionalPowers(withShifts, {
		rationalValue: (candidate) => exactRationalValue(candidate, ctx)
	});
	// `∛(x²)`, `∛(8x³)`, `⁴√(x³)` se distribuent en `(∛x)²`, `∛8·x`, `(⁴√x)³` :
	// sans ça, un radical d'indice ≥ 3 sur autre chose qu'une variable restait
	// opaque et ne rencontrait jamais `x^{\frac23}`. Après `expandFractionalPowers`,
	// qui fabrique ces radicaux (`(x²)^{\frac13}`). Détail dans
	// `rules/nth-root-power.ts`.
	const withDistributedRoots = expandNthRootPowers(withRoots, {
		rationalValue: (candidate) => exactRationalValue(candidate, ctx)
	});
	const withDefinitions = expandTrigDefinitions(withDistributedRoots);
	const withArcs = expandCommensurableArcs(withDefinitions, {
		// La décomposition d'un argument ne doit rien raconter à l'élève : on ne
		// passe que l'interruption, jamais l'enregistreur d'étapes.
		normalizeArgument: (argument) => normalize(argument, arcDecompositionContext(ctx)),
		abortChecker: ctx?.abortChecker
	});
	const form = canonicalizeDenominatorExponentials(
		promoteEulerPowers(
			mergeNegativeBasePowers(
				rationalizeNthRootDenominator(
					normalize(withArcs, { ...ctx, canonicalOpaquePowers: true, splitLogNumericFactors: true })
				),
				ctx
			)
		),
		ctx
	);
	return reducePythagorasInNormalForm(form, ctx);
}

// =============================================================================
// Puissances de la constante d'Euler (chemin de l'équivalence seul)
// =============================================================================

/**
 * `euler^k` (k ≠ 1) devient `exp(k)` dans chaque monôme.
 *
 * `e\times e` arrive ici comme `exp(1)·exp(1)`, que la normalisation range en
 * `euler²` (`exp(1)` s'écrit `e`, cf. `expNodeFor`) ; `e^{2}` arrive comme
 * `exp(2)`. Sans vraie exponentielle dans le monôme, `combineExpInMonomial` ne
 * promeut pas la constante, et les deux formes ne se rencontraient jamais :
 * `e\times e ≢ e^{2}` rendait faux.
 *
 * ⚠️ Ici seulement : sur la forme NORMALE, promouvoir `e²` cassait le solveur
 * (cf. `hasRealExpFactor`). `euler¹` reste la constante, forme canonique de
 * `exp(1)` — sauf au DÉNOMINATEUR : `1/e` doit rencontrer `e^{-1}` (devenu
 * `exp(-1)`), et `combineExpAcrossFraction` ne fait descendre au numérateur
 * qu'une vraie exponentielle (`1/e` garde sa forme à l'écriture). Le
 * dénominateur porte donc `exp(1)` en nœud fonction, que la recombinaison de
 * la fraction remonte en `exp(-1)`.
 */
function promoteEulerPowers(form: NormalForm): NormalForm {
	const numerator = promoteEulerPowersInPolynomial(form.numerator, false);
	// Dénominateur monôme seulement : c'est le seul que `combineExpAcrossFraction` remonte
	const denominator = promoteEulerPowersInPolynomial(
		form.denominator,
		form.denominator.length === 1
	);
	if (numerator === null && denominator === null) return form;
	return normalFormFromFraction(numerator ?? form.numerator, denominator ?? form.denominator);
}

/** Le polynôme réécrit, ou `null` si aucun monôme n'a bougé. */
function promoteEulerPowersInPolynomial(
	polynomial: readonly NormalTerm[],
	includeFirstPower: boolean
): NormalTerm[] | null {
	let changed = false;
	const terms = polynomial.map((term) => {
		const monomial = term.monomial.map((factor) => {
			if (!isEulerConstant(factor.base)) return factor;
			if (isOne(factor.exponent) && !includeFirstPower) return factor;
			changed = true;
			const argument = denormalize(
				normalizeNode(scaleNodeByRational(number('1'), factor.exponent))
			);
			// `func`, pas `expNodeFor` : celui-ci rendrait `euler()` pour `exp(1)`
			return symbolicFactor(func('exp', [argument]), ONE);
		});
		return { coefficient: term.coefficient, monomial: sortSymbolicFactors(monomial) };
	});
	return changed ? collectLikeTerms(terms) : null;
}

// =============================================================================
// Exponentielles d'un dénominateur somme (chemin de l'équivalence seul)
// =============================================================================

/**
 * Au-delà, on ne cherche pas de représentant : le choix coûte une
 * normalisation par paire de termes.
 */
const DENOMINATOR_EXP_SHIFT_MAX_TERMS = 8;

/**
 * Ramène une fraction dont le dénominateur est une SOMME portant des
 * exponentielles à un représentant canonique, en multipliant haut et bas par
 * une même exponentielle `exp(-s)`.
 *
 * `combineExpAcrossFraction` ne traite qu'un dénominateur monôme. Or
 * `(x+1)e^{x}` est développé en `x·exp(x)+exp(x)`, et
 * `\frac{1}{(x+1)e^{x}} ≢ \frac{e^{-x}}{x+1}` rendait faux (mesuré sur `main`
 * à `112827ef4`) ; de même `\frac{1}{e^{x}+1} ≢ \frac{e^{-x}}{1+e^{-x}}`.
 *
 * Le geste est sûr : une exponentielle ne s'annule jamais, multiplier haut et
 * bas par elle ne change ni la valeur ni le domaine.
 *
 * Le choix de `s` est canonique : chaque terme du dénominateur porte un
 * argument exponentiel `aᵢ` (`0` sans exponentielle) ; parmi les candidats
 * `s ∈ {aᵢ}`, on garde celui qui rend la liste triée des empreintes de
 * `aᵢ − s` la plus petite. Deux dénominateurs qui ne diffèrent que d'un
 * facteur `exp(t)` ont des arguments translatés de `t` : ils tombent sur le
 * même représentant.
 *
 * Ici seulement (ADR 0006) : la forme affichée garde l'écriture de l'élève.
 */
function canonicalizeDenominatorExponentials(
	form: NormalForm,
	ctx: NormalizeContext | undefined
): NormalForm {
	const denominator = form.denominator;
	if (denominator.length < 2 || denominator.length > DENOMINATOR_EXP_SHIFT_MAX_TERMS) return form;
	if (!denominator.some((term) => hasRealExpFactor(term.monomial))) return form;

	const zero: MathNode = number('0');
	const exponents = denominator.map((term) => termExpArgument(term) ?? zero);
	const argumentContext = arcDecompositionContext(ctx);

	try {
		let best: { shift: MathNode; key: string } | null = null;
		const seen = new Set<string>();
		for (const shift of exponents) {
			const shiftHash = hashNormalForm(normalize(shift, argumentContext));
			if (seen.has(shiftHash)) continue;
			seen.add(shiftHash);
			const key = exponents
				.map((exponent) =>
					hashNormalForm(
						normalize(
							{ type: 'addition', left: exponent, right: { type: 'opposite', operand: shift } },
							argumentContext
						)
					)
				)
				.sort()
				.join('|');
			if (best === null || key < best.key) best = { shift, key };
		}
		if (best === null) return form;

		const negatedShift = normalize({ type: 'opposite', operand: best.shift }, argumentContext);
		if (isZeroNormalForm(negatedShift)) return form;
		const factor = symbolicFactor(expNodeFor(denormalize(negatedShift)), ONE);
		const multiplyByFactor = (polynomial: readonly NormalTerm[]): NormalTerm[] =>
			collectLikeTerms(
				polynomial.map((term) => ({
					coefficient: term.coefficient,
					monomial: sortSymbolicFactors(combineExpInMonomial([...term.monomial, factor]))
				}))
			);
		return normalFormFromFraction(multiplyByFactor(form.numerator), multiplyByFactor(denominator));
	} catch (error) {
		if (error instanceof AbortError) throw error;
		return form;
	}
}

/**
 * L'argument exponentiel total d'un terme (`exp(a)²·e` → `2a+1`), ou `null`
 * s'il n'en porte pas. La constante d'Euler ne compte que s'il y a une vraie
 * exponentielle dans le terme, comme dans `combineExpInMonomial`.
 */
function termExpArgument(term: NormalTerm): MathNode | null {
	if (!hasRealExpFactor(term.monomial)) return null;
	let sum: MathNode | null = null;
	for (const factor of term.monomial) {
		if (!isExpLikeBase(factor.base)) continue;
		const scaled = scaleNodeByRational(getExpLikeArg(factor.base), factor.exponent);
		sum = sum === null ? scaled : { type: 'addition', left: sum, right: scaled };
	}
	return sum;
}

// =============================================================================
// Puissances de base négative (chemin de l'équivalence seul)
// =============================================================================

/**
 * Regroupe, dans chaque monôme, les puissances d'une même base rationnelle
 * NÉGATIVE à exposant non rationnel, et sort la partie entière de l'exposant
 * dans le coefficient : `-10·(-2)^{n-1}` devient `5·(-2)^{n}`.
 *
 * Une telle puissance n'a pas d'écriture exponentielle réelle (contrairement
 * aux bases positives, `rules/general-power.ts`) : elle reste un facteur opaque
 * dont la base est le nœud `(-2)^{n-1}` tel qu'écrit. On ne s'autorise que deux
 * identités, vraies pour toute base `a ≠ 0`, que `a^u` soit lu comme puissance
 * réelle (dénominateur impair) ou comme valeur principale complexe :
 *
 * - `a^{u+k} = a^{u}·a^{k}` pour `k` ENTIER — même domaine des deux côtés ;
 * - `(a^{u})^{p}·(a^{v})^{q} = a^{pu+qv}` pour `p`, `q` ENTIERS — le membre de
 *   droite est défini partout où le gauche l'est, ce que la convention permet.
 *
 * Jamais `(a^{u})^{v} → a^{uv}` pour `v` non entier, jamais de positivité :
 * `(-2)^{2n} ≢ 4^{n}` (en `n = 1/2`, `-2` contre `2`) reste faux.
 *
 * Limite assumée (faux négatif) : pas de regroupement entre numérateur et
 * dénominateur quand les exposants diffèrent, `(-2)^{n}/(-2)^{m}` reste tel
 * quel. À exposants égaux, la simplification de la fraction s'en charge.
 */
function mergeNegativeBasePowers(form: NormalForm, ctx: NormalizeContext | undefined): NormalForm {
	const numerator = mergeNegativeBasePowersInPolynomial(form.numerator, ctx);
	const denominator = mergeNegativeBasePowersInPolynomial(form.denominator, ctx);
	if (numerator === null && denominator === null) return form;
	return normalFormFromFraction(numerator ?? form.numerator, denominator ?? form.denominator);
}

/** Le polynôme réécrit, ou `null` si aucun monôme n'a bougé. */
function mergeNegativeBasePowersInPolynomial(
	polynomial: readonly NormalTerm[],
	ctx: NormalizeContext | undefined
): NormalTerm[] | null {
	let changed = false;
	const terms = polynomial.flatMap((term) => {
		const merged = mergeNegativeBasePowersInTerm(term, ctx);
		if (merged === null) return [term];
		changed = true;
		return merged;
	});
	return changed ? collectLikeTerms(terms) : null;
}

/** Une puissance opaque de base rationnelle négative, repérée dans un monôme. */
interface NegativeBasePower {
	readonly base: Rational;
	/** Somme des `p·u` rencontrés pour cette base. */
	exponent: MathNode;
	count: number;
}

/**
 * Le terme réécrit — un polynôme, car une puissance repliée par l'hypothèse
 * « entier » (`foldEvenIntegerPower`) revient comme une forme normale —, ou
 * `null` s'il n'y a rien à faire.
 */
function mergeNegativeBasePowersInTerm(
	term: NormalTerm,
	ctx: NormalizeContext | undefined
): NormalTerm[] | null {
	const groups = new Map<string, NegativeBasePower>();
	const others: SymbolicFactor[] = [];

	for (const factor of term.monomial) {
		const base = isSuperscript(factor.base) ? negativeRationalBase(factor.base.base, ctx) : null;
		// Exposant du facteur ENTIER seulement : `√((-2)^{n})` ne se replie pas.
		if (base === null || factor.exponent.d !== 1n || !isSuperscript(factor.base)) {
			others.push(factor);
			continue;
		}
		const scaled = scaleNodeByRational(factor.base.superscript, factor.exponent);
		const key = `${base.n}/${base.d}`;
		const group = groups.get(key);
		if (group) {
			group.exponent = { type: 'addition', left: group.exponent, right: scaled };
			group.count++;
		} else {
			groups.set(key, { base, exponent: scaled, count: 1 });
		}
	}

	if (groups.size === 0) return null;

	let coefficient = term.coefficient;
	const monomial = [...others];
	const folded: NormalForm[] = [];
	for (const { base, exponent } of groups.values()) {
		let exponentForm: NormalForm;
		try {
			exponentForm = normalize(exponent, arcDecompositionContext(ctx));
		} catch (error) {
			if (error instanceof AbortError) throw error;
			return null;
		}
		const { shift, rest } = splitIntegerShift(exponentForm);
		// Garde-fou : un décalage démesuré ferait exploser le coefficient.
		if (shift > 1000n || shift < -1000n) return null;
		if (shift !== 0n) {
			coefficient = mulAlgebraic(
				coefficient,
				algebraicFromRational(powRational(base, Number(shift)))
			);
		}
		if (rest.numerator.length === 0) continue; // a^0 = 1
		// Un reste constant non entier (`(-2)^{n}·(-2)^{1/2-n}`) n'a de sens
		// qu'en valeur complexe : on n'invente rien, le terme reste tel quel.
		if (isConstantPolynomial(rest.numerator) && isConstantPolynomial(rest.denominator)) return null;
		const foldedPower = foldEvenIntegerPower(base, rest, ctx);
		if (foldedPower !== null) {
			folded.push(foldedPower);
			continue;
		}
		monomial.push(symbolicFactor(superscript(rationalBaseNode(base), denormalize(rest)), ONE));
	}

	const merged: NormalTerm = { coefficient, monomial: sortSymbolicFactors(monomial) };
	if (folded.length === 0) return [merged];
	let product = normalFormFromPolynomial([merged]);
	for (const form of folded) product = mulNormalForms(product, form);
	// Un dénominateur ne se range pas dans un terme : on n'invente rien.
	if (!isOnePolynomial(product.denominator)) return null;
	return [...product.numerator];
}

/**
 * Hypothèse de l'énoncé « n entier » (ADR 0012) : `a^{2k} = |a|^{2k}` quand
 * `2k` est un entier PAIR, quelles que soient les valeurs entières des
 * variables. La base devient positive, donc une exponentielle
 * (`rules/general-power.ts`) : `(-2)^{2n} ≡ 4^{n}`, `(-1)^{2n} ≡ 1`,
 * `((-2)^{n})^{2} ≡ 4^{n}`.
 *
 * La condition est exactement celle de l'identité : l'exposant (partie
 * entière constante déjà sortie) est un polynôme à coefficients entiers PAIRS
 * en variables déclarées entières, à exposants entiers naturels — il prend
 * donc une valeur entière paire en tout point du domaine déclaré. Rien pour
 * un coefficient impair (`(-2)^{n} ≢ 2^{n}`), une variable non déclarée
 * (`(-2)^{2x}`) ou une fraction (`(-2)^{n/2}`).
 *
 * `null` quand la condition n'est pas remplie, ou sans hypothèse.
 */
function foldEvenIntegerPower(
	base: Rational,
	exponent: NormalForm,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	const assumptions = ctx?.assumptions;
	if (!assumptions || !isOnePolynomial(exponent.denominator)) return null;
	for (const term of exponent.numerator) {
		const coefficient = getRationalValue(term.coefficient);
		if (coefficient === null || coefficient.d !== 1n || coefficient.n % 2n !== 0n) return null;
		for (const factor of term.monomial) {
			if (factor.exponent.d !== 1n || factor.exponent.n < 0n) return null;
			if (!assumptions.isInteger(factor.base)) return null;
		}
	}
	// |a|, écrit sans signe : `2`, `\frac{1}{2}`
	const numerator = number((-base.n).toString());
	const magnitude =
		base.d === 1n ? numerator : divide(numerator, number(base.d.toString()), 'fraction');
	const power = superscript(magnitude, denormalize(exponent));
	try {
		return equivalenceForm(power, arcDecompositionContext(ctx));
	} catch (error) {
		if (error instanceof AbortError) throw error;
		return null;
	}
}

/**
 * La valeur de la base si c'est un rationnel strictement NÉGATIF, sinon
 * `null`. Les bases positives sont déjà devenues des exponentielles.
 */
function negativeRationalBase(node: MathNode, ctx: NormalizeContext | undefined): Rational | null {
	const value = exactRationalValue(node, ctx);
	return value !== null && value.n < 0n ? value : null;
}

/**
 * Sépare l'exposant en partie entière constante et reste : `n - 1` donne
 * `{ shift: -1, rest: n }`. Rien n'est extrait d'un exposant fractionnaire
 * (`(n+1)/2`) ni d'une constante non entière (`n + 1/2`).
 */
function splitIntegerShift(form: NormalForm): { shift: bigint; rest: NormalForm } {
	if (!isOnePolynomial(form.denominator)) return { shift: 0n, rest: form };
	const constantTerm = form.numerator.find((term) => term.monomial.length === 0);
	const constant = constantTerm ? getRationalValue(constantTerm.coefficient) : null;
	if (!constantTerm || constant === null || constant.d !== 1n) return { shift: 0n, rest: form };
	const rest = form.numerator.filter((term) => term !== constantTerm);
	return { shift: constant.n, rest: normalFormFromPolynomial(rest) };
}

/**
 * Le nombre de termes d'une base normalisée, radicaux comptés un à un (`√2+√3`
 * est UN monôme à deux termes algébriques) ; `null` si elle ne se normalise pas.
 */
function normalizedTermCount(base: MathNode, ctx: NormalizeContext | undefined): number | null {
	try {
		const form = normalize(base, arcDecompositionContext(ctx));
		const count = (polynomial: readonly NormalTerm[]) =>
			polynomial.reduce((sum, term) => sum + term.coefficient.terms.length, 0);
		return Math.max(count(form.numerator), count(form.denominator));
	} catch (error) {
		if (error instanceof AbortError) throw error;
		return null;
	}
}

/**
 * L'exposant d'une puissance, séparé en partie entière constante et reste ;
 * `null` si cette partie est nulle ou si l'exposant ne se normalise pas.
 */
function splitExponentNode(
	exponent: MathNode,
	ctx: NormalizeContext | undefined
): { shift: bigint; rest: MathNode } | null {
	let form: NormalForm;
	try {
		form = normalize(exponent, arcDecompositionContext(ctx));
	} catch (error) {
		if (error instanceof AbortError) throw error;
		return null;
	}
	const { shift, rest } = splitIntegerShift(form);
	return shift === 0n ? null : { shift, rest: denormalize(rest) };
}

/**
 * Le nœud canonique d'une base rationnelle négative, écrit comme le parseur
 * l'écrit (`(-2)`, `(-1/2)`) : les deux membres comparés doivent produire le
 * MÊME nœud, quelle que soit l'écriture de l'élève (`-0.5` ou `-\frac{1}{2}`).
 */
function rationalBaseNode(base: Rational): MathNode {
	const magnitude = number((-base.n).toString());
	const content =
		base.d === 1n ? magnitude : divide(magnitude, number(base.d.toString()), 'fraction');
	return parentheses(opposite(content));
}

/**
 * La valeur rationnelle exacte d'un nœud, ou `null` s'il n'en a pas une :
 * variable, radical, `π`, unité imaginaire, ou normalisation impossible.
 *
 * Sert de garde à `expandPositiveBasePowers` : une base n'est réécrite en
 * exponentielle que si cette valeur existe et est strictement positive.
 */
function exactRationalValue(node: MathNode, ctx: NormalizeContext | undefined): Rational | null {
	let form: NormalForm;
	try {
		form = normalize(node, arcDecompositionContext(ctx));
	} catch (error) {
		// L'interruption doit remonter : l'avaler ferait tourner la suite hors
		// budget.
		if (error instanceof AbortError) throw error;
		return null;
	}
	if (form.numerator.length === 0) return ZERO;
	const numerator = constantRational(form.numerator);
	const denominator = constantRational(form.denominator);
	if (numerator === null || denominator === null || denominator.n === 0n) return null;
	return divRational(numerator, denominator);
}

/** Le rationnel porté par un polynôme réduit à une constante, ou `null`. */
function constantRational(polynomial: readonly NormalTerm[]): Rational | null {
	if (polynomial.length !== 1) return null;
	const [term] = polynomial;
	if (term.monomial.length !== 0) return null;
	return getRationalValue(term.coefficient);
}

/**
 * Le contexte réduit sous lequel tournent les décompositions d'arguments :
 * l'interruption seule, sans enregistreur ni verbosité.
 */
function arcDecompositionContext(ctx: NormalizeContext | undefined): NormalizeContext | undefined {
	if (!ctx?.abortChecker && !ctx?.assumptions) return undefined;
	return {
		...(ctx.abortChecker && { abortChecker: ctx.abortChecker }),
		...(ctx.assumptions && { assumptions: ctx.assumptions })
	};
}

/**
 * Les deux formes qui décident si `a` et `b` sont équivalentes.
 *
 * Normalement les formes **réduites**. Mais la réduction peut annuler un
 * dénominateur (`1/(sin²+cos²−1)` devient `1/0`) : l'expression n'est alors pas
 * définie, et ce n'est pas au décideur d'en juger. Dans ce cas il retombe sur
 * les deux formes **non réduites**, des deux côtés à la fois — sans quoi il
 * comparerait des formes de natures différentes. `areEquivalent(e, e)` reste
 * ainsi vrai, comme il se doit.
 */
export function equivalenceForms(
	a: MathNode,
	b: MathNode,
	ctx?: NormalizeContext
): readonly [NormalForm, NormalForm] {
	try {
		return [equivalenceForm(a, ctx), equivalenceForm(b, ctx)];
	} catch (error) {
		if (error instanceof PythagoreanReductionError) {
			const comparisonCtx: NormalizeContext = {
				...ctx,
				canonicalOpaquePowers: true,
				splitLogNumericFactors: true
			};
			return [normalize(a, comparisonCtx), normalize(b, comparisonCtx)];
		}
		throw error;
	}
}

/**
 * Internal normalization of a simplified node.
 *
 * Cooperative interruption: when `ctx.abortChecker` is set, called at the
 * start of every recursive visit. Throws AbortError if work should stop.
 */
function normalizeNode(node: MathNode, ctx?: NormalizeContext): NormalForm {
	checkAbort(ctx?.abortChecker);
	switch (node.type) {
		case 'number': {
			const r = parseNumberToRational(node.value);
			if (r.n === 0n) {
				return ZERO_NORMAL_FORM;
			}
			const term = termFromRational(r);
			return normalFormFromPolynomial(polynomialFromTerm(term));
		}

		case 'variable': {
			// La lettre `i` hors indice arrive ici en `complex(0, 1)` (parseurs) :
			// une variable `i` est une vraie variable (base indicée `i_1`)
			const term = termFromVariable(node.name);
			return normalFormFromPolynomial(polynomialFromTerm(term));
		}

		case 'greek': {
			// Greek letters like alpha, beta are treated as symbolic constants
			const term: NormalTerm = {
				coefficient: ALGEBRAIC_ONE,
				monomial: [symbolicFactor(node, ONE)]
			};
			return normalFormFromPolynomial(polynomialFromTerm(term));
		}

		case 'constant': {
			// Mathematical constants (pi, euler) are treated as symbolic constants
			const term: NormalTerm = {
				coefficient: ALGEBRAIC_ONE,
				monomial: [symbolicFactor(node, ONE)]
			};
			return normalFormFromPolynomial(polynomialFromTerm(term));
		}

		case 'symbol': {
			// Symbols treated as opaque symbolic factors
			const term: NormalTerm = {
				coefficient: ALGEBRAIC_ONE,
				monomial: [symbolicFactor(node, ONE)]
			};
			return normalFormFromPolynomial(polynomialFromTerm(term));
		}

		case 'hole': {
			// Holes treated as symbolic placeholders
			const term: NormalTerm = {
				coefficient: ALGEBRAIC_ONE,
				monomial: [symbolicFactor(node, ONE)]
			};
			return normalFormFromPolynomial(polynomialFromTerm(term));
		}

		case 'complex': {
			// ComplexNode { real, imaginary } -> real + imaginary * i
			const realForm = normalizeNode(node.real, ctx);
			const imagForm = normalizeNode(node.imaginary, ctx);
			// Create imaginary unit term
			const iTerm: NormalTerm = {
				coefficient: ALGEBRAIC_IMAGINARY,
				monomial: []
			};
			const iForm = normalFormFromPolynomial(polynomialFromTerm(iTerm));
			// imaginary * i
			const imagTimesI = mulNormalForms(imagForm, iForm);
			// real + imaginary * i
			return addNormalForms(realForm, imagTimesI);
		}

		case 'addition': {
			// §D.2 — une composition interdite laisse ses grandeurs affines opaques.
			const left = sumOperand(node.left, false);
			const right = sumOperand(node.right, false);
			const allowed = allowsAffineReading(left, right);
			const leftForm = normalizeSumOperand(left, allowed, ctx);
			const rightForm = normalizeSumOperand(right, allowed, ctx);
			const result = addNormalForms(leftForm, rightForm);
			// Record combine-like-terms step
			recordNormalizationStep(ctx, 'combine-like-terms', node, result, 'detailed');
			return result;
		}

		case 'subtraction': {
			// §D.2 — `d K − a°C` est interdit : la grandeur affine reste opaque.
			const left = sumOperand(node.left, false);
			const right = sumOperand(node.right, true);
			const allowed = allowsAffineReading(left, right);
			const leftForm = normalizeSumOperand(left, allowed, ctx);
			const rightForm = normalizeSumOperand(right, allowed, ctx);
			const result = subNormalForms(leftForm, rightForm);
			// Record combine-like-terms step
			recordNormalizationStep(ctx, 'combine-like-terms', node, result, 'detailed');
			return result;
		}

		case 'positive': {
			// §D.2 / finding F1 — une grandeur affine seule sous une chaîne de
			// signes est une température de valeur signée : `+(-20[°C])` vaut
			// 253,15 K. Dans une somme, c'est le cas `addition` qui intercepte ces
			// signes avant d'arriver ici.
			const signedPositive = signedAffineQuantity(node);
			if (signedPositive !== null) {
				return normalizeUnit(signedAffineNode(signedPositive), ctx);
			}
			// Positive sign is identity
			return normalizeOperand(node.operand, ctx);
		}

		// Pourcentage : `20 %` vaut 20/100 (valeur exacte, pour l'équivalence)
		case 'percentage':
			return normalizeOperand(divide(node.operand, number('100'), 'fraction'), ctx);

		case 'opposite': {
			// §D.2 / findings B2 et F1 — `-20[°C]` et `-(-20[°C])` sont des
			// températures : le signe porte sur la VALEUR, pas sur l'absolu.
			const signedOpposite = signedAffineQuantity(node);
			if (signedOpposite !== null) {
				return normalizeUnit(signedAffineNode(signedOpposite), ctx);
			}
			const form = normalizeOperand(node.operand, ctx);
			return negNormalForm(form);
		}

		case 'multiplication': {
			// §D.2 — `2 × 20[°C]` n'est ni `40[°C]` ni `586,3 K` : opaque.
			const leftForm = normalizeOperand(node.left, ctx);
			const rightForm = normalizeOperand(node.right, ctx);
			const result = mulNormalForms(leftForm, rightForm);
			// Record combine-like-terms step (for coefficient multiplication)
			recordNormalizationStep(ctx, 'combine-like-terms', node, result, 'detailed');
			return result;
		}

		case 'division': {
			const numForm = normalizeOperand(node.numerator, ctx);
			const denForm = normalizeOperand(node.denominator, ctx);
			const result = divNormalForms(numForm, denForm);
			// Record simplify-fraction step
			recordNormalizationStep(ctx, 'simplify-fraction', node, result, 'summarized');
			return result;
		}

		case 'superscript': {
			// §D.2 — `(20[°C])^2` n'a pas de sens : la puissance entière reste opaque.
			if (signedAffineQuantity(node.base) !== null) {
				return normalizeOpaqueNode(node);
			}

			// Special case: exp(arg)^n → exp(n*arg) (combination approach)
			const ratExp = getRationalExponent(node.superscript);
			if (ratExp !== null && isExpFunction(node.base)) {
				// exp(arg)^(n/d) → exp((n/d)*arg)
				const expArg = getExpArg(node.base);
				const scaledArg = scaleNodeByRational(expArg, ratExp);
				const newExpNode: MathNode = { type: 'function', name: 'exp', args: [scaledArg] };
				return normalizeNode(newExpNode, ctx);
			}

			// Special case: (ⁿ√a)^k → a^{k/n}
			const radicalBase = isSqrtFunction(node.base)
				? radicalIndex(node.base as MathNode & { type: 'function' })
				: null;
			if (ratExp !== null && radicalBase !== null) {
				// Radicande déjà réductible à un nombre — `∛8` vaut `2` : on élève
				// ce nombre, au lieu de partir sur `8^{2/3}` que personne ne sait
				// ensuite évaluer (l'extraction de puissance parfaite ne traite que
				// les carrés). Sans ça, `(∛8)² ≡ 4` restait faux.
				if (ratExp.d === 1n && ratExp.n >= 0n) {
					const radicalForm = normalizeNode(node.base, ctx);
					// ⚠️ Radicande NÉGATIF exclu. `∛(−8)` vaut `−2`, mais élever ce que
					// rend une forme normale de radical négatif fabrique une valeur
					// fausse — mesuré, `(∛−8)²` donnait `64` au lieu de `4`.
					const radicalValue =
						radicalForm.numerator.length === 1
							? getPureRationalCoeff(radicalForm.numerator[0].coefficient)
							: null;
					if (
						isConstantPolynomial(radicalForm.numerator) &&
						isOnePolynomial(radicalForm.denominator) &&
						radicalValue !== null &&
						radicalValue.n > 0n
					) {
						const result = powNormalForm(radicalForm, Number(ratExp.n));
						recordNormalizationStep(ctx, 'power-of-sqrt', node, result, 'summarized');
						return result;
					}
				}

				const sqrtArg = (node.base as MathNode & { type: 'function' }).args[0];

				// ⚠️ Radicande NÉGATIF et indice ≠ 2 : on ne conclut pas.
				// `(∛−8)²` vaut `4`, mais `normalizeSymbolicPower(−8, 2/3)` rend
				// `64` — il applique le numérateur de l'exposant et perd le
				// dénominateur. Mesuré aussi sur `(∛−x)²`, qui donnait `x²` au lieu
				// de `x^{2/3}`. Tant que cette voie est fausse, le nœud reste opaque.
				if (radicalBase !== 2n) {
					const argForm = normalizeNode(sqrtArg, ctx);
					const argValue =
						argForm.numerator.length === 1 && isOnePolynomial(argForm.denominator)
							? getPureRationalCoeff(argForm.numerator[0].coefficient)
							: null;
					const negativeConstant = argValue !== null && argValue.n < 0n;
					if (negativeConstant || isOpposite(sqrtArg)) {
						return normalizeOpaqueNode(node);
					}
				}
				// L'exposant se divise par l'INDICE du radical, pas par 2 :
				// `(∛x)²` vaut `x^{2/3}`, et le 2 en dur le rendait `x`.
				const newExp: Rational = { n: ratExp.n, d: ratExp.d * radicalBase };
				// Simplify the rational
				const g = gcdBigInt(newExp.n < 0n ? -newExp.n : newExp.n, newExp.d);
				const simplifiedExp: Rational = { n: newExp.n / g, d: newExp.d / g };

				// If exponent becomes integer, use the standard power path
				if (simplifiedExp.d === 1n) {
					if (simplifiedExp.n >= 0n) {
						const baseForm = normalizeNode(sqrtArg, ctx);
						const result = powNormalForm(baseForm, Number(simplifiedExp.n));
						recordNormalizationStep(ctx, 'power-of-sqrt', node, result, 'summarized');
						return result;
					}
					// Negative integer: handled by normalizeSymbolicPower
				}

				// Fractional exponent
				const result = normalizeSymbolicPower(sqrtArg, simplifiedExp, ctx);
				recordNormalizationStep(ctx, 'power-of-sqrt', node, result, 'summarized');
				return result;
			}

			// Special case: |x|^n → x^n when n is a positive even integer
			// |x|^n is always non-negative, and equals x^n for even n
			if (
				ratExp !== null &&
				ratExp.d === 1n &&
				ratExp.n > 0n &&
				ratExp.n % 2n === 0n &&
				node.base.type === 'function' &&
				node.base.name === 'abs' &&
				node.base.args.length === 1
			) {
				const innerForm = normalizeNode(node.base.args[0], ctx);
				const result = powNormalForm(innerForm, Number(ratExp.n));
				recordNormalizationStep(ctx, 'abs-even-power', node, result, 'summarized');
				return result;
			}

			const baseForm = normalizeNode(node.base, ctx);

			// Check for non-negative integer exponent (handles x^0 = 1, x^1 = x, x^n)
			const intExp = getNonNegativeIntExponent(node.superscript);
			if (intExp !== null) {
				const result = powNormalForm(baseForm, intExp);
				// Record power step based on exponent value
				if (intExp === 0) {
					recordNormalizationStep(ctx, 'power-zero', node, result, 'summarized');
				} else if (intExp === 1) {
					recordNormalizationStep(ctx, 'power-one', node, result, 'detailed');
				} else {
					recordNormalizationStep(ctx, 'expand-power', node, result, 'summarized');
				}
				return result;
			}

			// Check for rational exponent (already checked above for exp case)
			if (ratExp !== null) {
				// Special case: n^{p/q} where n is a positive integer
				// Try to compute exact q-th root if n is a perfect q-th power
				if (node.base.type === 'number' && ratExp.n > 0n && ratExp.d > 1n) {
					const baseVal = parseFloat(node.base.value);
					if (Number.isInteger(baseVal) && baseVal >= 0) {
						const baseBigInt = BigInt(Math.floor(baseVal));
						// Try to extract the q-th root
						const exactRoot = integerNthRoot(baseBigInt, ratExp.d);
						if (exactRoot !== null) {
							// n^{p/q} = (n^{1/q})^p = exactRoot^p
							const rootForm = normalFormFromPolynomial(
								polynomialFromTerm(termFromRational(fromInteger(exactRoot)))
							);
							const pNum = Number(ratExp.n);
							if (Number.isSafeInteger(pNum) && pNum <= 1000) {
								const result = powNormalForm(rootForm, pNum);
								recordNormalizationStep(
									ctx,
									'fractional-power-simplify',
									node,
									result,
									'summarized'
								);
								return result;
							}
						}
					}
				}
				// For non-integer rational exponent, treat as symbolic
				return normalizeSymbolicPower(node.base, ratExp, ctx);
			}

			// Cas général : terme opaque. Pour la comparaison seule
			// (`canonicalOpaquePowers`), bâti sur la base et l'exposant mis sous forme
			// normale, comme les arguments d'une fonction (`canonicalizeFunctionNode`) :
			// sur l'arbre brut, `x^{i/2}` ≢ `x^{\frac12 i}` (son tidy) et `x^{y+1}` ≢
			// `x^{1+y}` (écart L137).
			if (!ctx?.canonicalOpaquePowers) return normalizeOpaqueNode(node);
			return normalizeOpaqueNode(
				superscript(denormalize(baseForm), denormalize(normalizeNode(node.superscript, ctx)))
			);
		}

		case 'function': {
			return normalizeFunction(node, ctx);
		}

		case 'delimiter': {
			// Delimiters (parentheses) just normalize their content
			return normalizeNode(node.content, ctx);
		}

		case 'subscript': {
			// Subscripted expressions are treated as opaque symbolic factors
			return normalizeOpaqueNode(node);
		}

		case 'relation': {
			// Relations are not algebraic expressions - treat as opaque
			return normalizeOpaqueNode(node);
		}

		case 'unit': {
			return normalizeUnit(node, ctx);
		}

		case 'composition':
			// Composition (f composed with g) is treated as an opaque symbolic factor
			// since the composition itself represents a new function
			return normalizeOpaqueNode(node);

		default:
			return normalizeOpaqueNode(node);
	}
}

// =============================================================================
// Unités
// =============================================================================

/**
 * Une grandeur avec unité : l'expression **convertie en unités de base**,
 * multipliée par un facteur symbolique opaque par unité **de base**, élevé à
 * son exposant signé.
 *
 * `12[km]` → `12000 · U(m)` ; `90[km/h]` → `25 · U(m) · U(s)⁻¹` ;
 * `2[km]·3[km]` et `6[km^2]` → `6000000 · U(m)²` — la même forme, c'est le but.
 *
 * Le coefficient est **rationnel exact**, composé unité nommée par unité
 * nommée (`exactConversion`) : `km/h` vaut `5/18`, jamais le flottant
 * `0,2777…`. Les angles portent π en facteur symbolique, ce qui rend
 * `180[°] ≡ π rad`.
 *
 * Deux grandeurs de même dimension ont donc la même forme normale à
 * conversion près : `12[km] ≡ 12000[m]` (§D.1). L'écriture propre — choisir
 * `12 km` plutôt que `12000 m` — est le travail de `tidy`, pas du décideur.
 *
 * Une grandeur **affine** (°C, °F) se lit ici en **absolu** : `20[°C]` vaut
 * `(20 + 273,15) K`. Ce n'est légitime que pour une grandeur SEULE ; opérande
 * d'une opération, elle est interceptée en amont par `normalizeOperand`.
 */
function normalizeUnit(node: MathNode & { type: 'unit' }, ctx?: NormalizeContext): NormalForm {
	const writing = node.unit.original ?? formatUnit(node.unit);
	const conversion = exactConversion(writing);
	// §D.2 — `2*20[°C]` n'est ni `40[°C]` ni `586,3 K` : opaque
	if (conversion === null || isMultipliedTemperature(node)) {
		return normalizeOpaqueNode(node);
	}

	let form = normalizeNode(node.expression, ctx);

	// Décalage affine : la lecture absolue d'une grandeur seule (20 °C = 293,15 K).
	if (conversion.offset !== null) {
		form = addNormalForms(form, normalFormFromRational(conversion.offset));
	}

	form = mulNormalForms(form, normalFormFromRational(conversion.coefficient));

	// π en facteur symbolique : le degré vaut π/180 rad exactement.
	if (conversion.piPower !== 0) {
		const piForm = normalizeNode(piConstant(), ctx);
		const raised = powNormalForm(piForm, Math.abs(conversion.piPower));
		form = mulNormalForms(
			form,
			conversion.piPower > 0 ? raised : divNormalForms(ONE_NORMAL_FORM, raised)
		);
	}

	for (const [symbol, exponent] of conversion.components) {
		if (exponent === 0) continue;
		const base = parseUnit(symbol);
		if (base === null) {
			return normalizeOpaqueNode(node);
		}
		const factor: MathNode = {
			type: 'unit',
			expression: { type: 'number', value: '1' },
			unit: base
		};
		const raised = powNormalForm(normalizeOpaqueNode(factor), Math.abs(exponent));
		form = mulNormalForms(form, exponent > 0 ? raised : divNormalForms(ONE_NORMAL_FORM, raised));
	}

	return form;
}

// =============================================================================
// Grandeurs affines (°C, °F) — §D.2
// =============================================================================

/**
 * La grandeur affine (°C, °F) que porte ce nœud, délimiteurs traversés.
 *
 * Une valeur en °C se lit soit comme une température **absolue** (20 °C =
 * 293,15 K), soit comme un **écart** (une hausse de 20 °C = 20 K). La décision
 * 2 choisit l'absolu pour une grandeur seule ; c'est la convention de
 * `evaluateWithUnits`.
 */
function affineQuantity(node: MathNode): (MathNode & { type: 'unit' }) | null {
	let current = node;
	while (current.type === 'delimiter') current = current.content;
	if (current.type !== 'unit') return null;
	return (current.unit.offset ?? 0) === 0 ? null : current;
}

/**
 * La grandeur affine que porte ce nœud sous une **chaîne de signes**, et la
 * parité de cette chaîne. `-(-20[°C])` rend `20[°C]` non nié, `+(-20[°C])`
 * rend `20[°C]` nié (finding F1 de la seconde revue).
 */
type SignedAffine = {
	readonly quantity: MathNode & { type: 'unit' };
	readonly negated: boolean;
};

function signedAffineQuantity(node: MathNode): SignedAffine | null {
	let current = node;
	let negated = false;

	for (;;) {
		if (current.type === 'delimiter') {
			current = current.content;
			continue;
		}
		if (current.type === 'positive') {
			current = current.operand;
			continue;
		}
		if (current.type === 'opposite') {
			negated = !negated;
			current = current.operand;
			continue;
		}
		break;
	}

	const quantity = affineQuantity(current);
	return quantity === null ? null : { quantity, negated };
}

/**
 * La grandeur affine, signe replié **dans la valeur** : `-(+20[°C])` est la
 * température −20 °C, soit 253,15 K — pas l'opposé de 293,15 K.
 */
function signedAffineNode(signed: SignedAffine): MathNode & { type: 'unit' } {
	return signed.negated
		? { ...signed.quantity, expression: opposite(signed.quantity.expression) }
		: signed.quantity;
}

/**
 * Normalise un opérande de produit, de quotient ou de puissance. Une grandeur
 * affine y reste **opaque en bloc** : lue en absolu elle donnerait
 * `2 × 20[°C] = 586,3 K`, ce que §D.2 interdit. Son opposé aussi
 * (`2 × (−20[°C])`). Aucune exception n'est levée — c'est la différence
 * assumée avec `evaluateWithUnits`, qui refuse bruyamment.
 */
function normalizeOperand(node: MathNode, ctx?: NormalizeContext): NormalForm {
	let current = node;
	while (current.type === 'delimiter') current = current.content;

	// Signes compris : `2 × (−20[°C])` n'est pas `−2 × 20[°C]` (finding F2).
	if (signedAffineQuantity(current) !== null) return normalizeOpaqueNode(current);
	return normalizeNode(node, ctx);
}

/**
 * Un opérande d'une somme : le nœud tel quel, la grandeur affine qu'il porte
 * éventuellement, et le signe que les opposés et la soustraction lui donnent.
 *
 * `-20[°C]` **dans une somme** n'est pas la température −20 °C : c'est le
 * retranchement de 20 °C (finding B2). Seul, sous un opposé, il redevient une
 * température, et c'est le cas `opposite` de `normalizeNode` qui le lit.
 */
type SumOperand = {
	readonly original: MathNode;
	readonly affine: (MathNode & { type: 'unit' }) | null;
	/** Le signe EFFECTIF dans la somme : opposés internes et soustraction. */
	readonly negated: boolean;
	/** Le signe porté par les opposés internes SEULS — l'opérateur l'ignore. */
	readonly stripped: boolean;
};

function sumOperand(node: MathNode, negatedByOperator: boolean): SumOperand {
	let current = node;
	let stripped = false;

	for (;;) {
		if (current.type === 'delimiter') {
			current = current.content;
			continue;
		}
		if (current.type === 'positive') {
			current = current.operand;
			continue;
		}
		if (current.type === 'opposite') {
			stripped = !stripped;
			current = current.operand;
			continue;
		}
		break;
	}

	const affine = affineQuantity(current);
	// Sans grandeur affine, rien ne change : le nœud d'origine est normalisé tel
	// quel, signe compris.
	if (affine === null) {
		return { original: node, affine: null, negated: negatedByOperator, stripped: false };
	}
	return { original: node, affine, negated: negatedByOperator !== stripped, stripped };
}

/**
 * Cette somme compose-t-elle ses grandeurs affines d'une façon que §D.2
 * autorise ? Les règles reprises de `evaluateWithUnits`, en termes de signe
 * **effectif** de chaque opérande (opposés et soustraction compris) :
 *
 * | opération        | lecture                                         |
 * | ---------------- | ----------------------------------------------- |
 * | `a°C − b°C`      | absolue − absolue → écart (`(a−b) K`)           |
 * | `−a°C + b°C`     | la même chose (finding B2)                      |
 * | `a°C ± d K`      | absolue ± écart → absolue                       |
 * | `d K + a°C`      | écart + absolue → absolue                       |
 * | `a°C + b°C`      | **interdit** (somme de deux absolues)           |
 * | `d K − a°C`      | **interdit** (écart − absolue) : seule la droite |
 * |                  | reste opaque, `d K` garde sa valeur             |
 *
 * Dans les deux formes interdites, la grandeur affine reste opaque — le nœud
 * n'est alors équivalent qu'à lui-même.
 */
function allowsAffineReading(left: SumOperand, right: SumOperand): boolean {
	const leftAffine = left.affine !== null;
	const rightAffine = right.affine !== null;
	if (!leftAffine && !rightAffine) return true;

	// Deux absolues : leur différence est un écart, leur somme n'a pas de sens.
	if (leftAffine && rightAffine) return left.negated !== right.negated;

	// Une seule absolue : on lui ajoute ou retranche un écart, jamais l'inverse.
	return leftAffine ? !left.negated : !right.negated;
}

/** La forme d'un opérande de somme, opaque si §D.2 interdit la lecture. */
function normalizeSumOperand(
	operand: SumOperand,
	allowed: boolean,
	ctx?: NormalizeContext
): NormalForm {
	if (operand.affine === null) return normalizeNode(operand.original, ctx);

	// Seuls les opposés internes sont appliqués ici : le signe de l'opérateur
	// reste porté par `addNormalForms` / `subNormalForms`.
	const form = allowed ? normalizeNode(operand.affine, ctx) : normalizeOpaqueNode(operand.affine);
	return operand.stripped ? negNormalForm(form) : form;
}

// =============================================================================
// Transcendental Function Simplification (Phase 2)
// =============================================================================

/**
 * Checks if a NormalForm represents a multiple of π.
 * Returns the coefficient k such that value = k*π, or null if not a multiple of π.
 */
function getPiCoefficient(form: NormalForm): Rational | null {
	// Must be: single term, coefficient rational only, monomial = [π^1]
	if (form.numerator.length !== 1) return null;
	if (!isOnePolynomial(form.denominator)) return null;

	const term = form.numerator[0];
	// Coefficient must be pure rational (no radicals)
	if (term.coefficient.terms.length !== 1) return null;
	if (term.coefficient.terms[0].radicals.length !== 0) return null;

	// Monomial must be exactly π^1
	if (term.monomial.length !== 1) return null;
	const factor = term.monomial[0];
	const isPi = factor.base.type === 'constant' && factor.base.constant === 'pi';
	if (!isPi) return null;
	if (factor.exponent.n !== 1n || factor.exponent.d !== 1n) return null;

	return term.coefficient.terms[0].rational;
}

/**
 * Checks if a NormalForm represents 'e' (Euler's number).
 */
function isEulerNumber(form: NormalForm): boolean {
	if (form.numerator.length !== 1) return false;
	if (!isOnePolynomial(form.denominator)) return false;

	const term = form.numerator[0];
	// Coefficient must be 1
	if (term.coefficient.terms.length !== 1) return false;
	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return false;
	if (coeff.rational.n !== 1n || coeff.rational.d !== 1n) return false;

	// Monomial must be exactly e^1
	if (term.monomial.length !== 1) return false;
	const factor = term.monomial[0];
	if (factor.base.type !== 'constant' || factor.base.constant !== 'euler') return false;
	if (factor.exponent.n !== 1n || factor.exponent.d !== 1n) return false;

	return true;
}

/**
 * Checks if a NormalForm represents a specific integer.
 */
function isIntegerValue(form: NormalForm, value: bigint): boolean {
	if (form.numerator.length !== 1) return false;
	if (!isOnePolynomial(form.denominator)) return false;

	const term = form.numerator[0];
	if (term.monomial.length !== 0) return false;
	if (term.coefficient.terms.length !== 1) return false;

	const coeff = term.coefficient.terms[0];
	if (coeff.radicals.length !== 0) return false;
	// `i` n'est pas 1 : `exp(i)` lu comme `exp(1)` répondait e, `ln(i)` 0 (V213)
	if (coeff.hasImaginaryUnit) return false;

	return coeff.rational.n === value && coeff.rational.d === 1n;
}

/**
 * Creates a NormalForm from a Rational value.
 */
function normalFormFromRational(r: Rational): NormalForm {
	const term = termFromRational(r);
	return normalFormFromPolynomial(polynomialFromTerm(term));
}

/**
 * Creates NormalForm for √2/2
 * Uses fraction form: √2 / 2 (to match canonical representation)
 */
function normalFormSqrt2Over2(): NormalForm {
	// Numerator: 1*√2
	const numTerm: NormalTerm = {
		coefficient: {
			terms: [
				{
					rational: rational(1n, 1n),
					radicals: [{ radicand: 2n, index: 2n }]
				}
			]
		},
		monomial: EMPTY_MONOMIAL
	};
	// Denominator: 2
	const denTerm: NormalTerm = {
		coefficient: algebraicFromRational(rational(2n, 1n)),
		monomial: EMPTY_MONOMIAL
	};
	return normalFormFromFraction([numTerm], [denTerm]);
}

/**
 * Creates NormalForm for √3/2
 * Uses fraction form: √3 / 2 (to match canonical representation)
 */
function normalFormSqrt3Over2(): NormalForm {
	// Numerator: 1*√3
	const numTerm: NormalTerm = {
		coefficient: {
			terms: [
				{
					rational: rational(1n, 1n),
					radicals: [{ radicand: 3n, index: 2n }]
				}
			]
		},
		monomial: EMPTY_MONOMIAL
	};
	// Denominator: 2
	const denTerm: NormalTerm = {
		coefficient: algebraicFromRational(rational(2n, 1n)),
		monomial: EMPTY_MONOMIAL
	};
	return normalFormFromFraction([numTerm], [denTerm]);
}

/**
 * Normalizes a Rational to canonical form (reduced, positive denominator).
 */
function normalizeRational(r: Rational): Rational {
	return rational(r.n, r.d);
}

/**
 * Reduces angle coefficient to [0, 2) range for periodic functions.
 * Returns the reduced coefficient.
 */
function reduceAngleCoefficient(coeff: Rational): Rational {
	// Reduce n/d mod 2 (since sin/cos have period 2π)
	// Result should be in [0, 2)
	let n = coeff.n;
	const d = coeff.d;

	// Handle negative coefficients
	if (n < 0n) {
		// Add multiples of 2d to make positive
		const periods = -n / (2n * d) + 1n;
		n = n + periods * 2n * d;
	}

	// Reduce to [0, 2d)
	n = n % (2n * d);

	return normalizeRational(rational(n, d));
}

/**
 * Gets sine value for angle = coeff * π
 * Returns null if not a known remarkable value.
 */
function getSineValue(coeff: Rational): NormalForm | null {
	const reduced = reduceAngleCoefficient(coeff);
	const n = reduced.n;
	const d = reduced.d;

	// sin(0) = 0
	if (n === 0n) return ZERO_NORMAL_FORM;

	// sin(π/6) = 1/2
	if (n === 1n && d === 6n) return normalFormFromRational(rational(1n, 2n));

	// sin(π/4) = √2/2
	if (n === 1n && d === 4n) return normalFormSqrt2Over2();

	// sin(π/3) = √3/2
	if (n === 1n && d === 3n) return normalFormSqrt3Over2();

	// sin(π/2) = 1
	if (n === 1n && d === 2n) return ONE_NORMAL_FORM;

	// sin(2π/3) = √3/2
	if (n === 2n && d === 3n) return normalFormSqrt3Over2();

	// sin(3π/4) = √2/2
	if (n === 3n && d === 4n) return normalFormSqrt2Over2();

	// sin(5π/6) = 1/2
	if (n === 5n && d === 6n) return normalFormFromRational(rational(1n, 2n));

	// sin(π) = 0
	if (n === 1n && d === 1n) return ZERO_NORMAL_FORM;

	// sin(7π/6) = -1/2
	if (n === 7n && d === 6n) return normalFormFromRational(rational(-1n, 2n));

	// sin(5π/4) = -√2/2
	if (n === 5n && d === 4n) return negNormalForm(normalFormSqrt2Over2());

	// sin(4π/3) = -√3/2
	if (n === 4n && d === 3n) return negNormalForm(normalFormSqrt3Over2());

	// sin(3π/2) = -1
	if (n === 3n && d === 2n) return negNormalForm(ONE_NORMAL_FORM);

	// sin(5π/3) = -√3/2
	if (n === 5n && d === 3n) return negNormalForm(normalFormSqrt3Over2());

	// sin(7π/4) = -√2/2
	if (n === 7n && d === 4n) return negNormalForm(normalFormSqrt2Over2());

	// sin(11π/6) = -1/2
	if (n === 11n && d === 6n) return normalFormFromRational(rational(-1n, 2n));

	// sin(2π) = 0
	if (n === 2n && d === 1n) return ZERO_NORMAL_FORM;

	return null;
}

/**
 * Gets cosine value for angle = coeff * π
 * Returns null if not a known remarkable value.
 */
function getCosineValue(coeff: Rational): NormalForm | null {
	const reduced = reduceAngleCoefficient(coeff);
	const n = reduced.n;
	const d = reduced.d;

	// cos(0) = 1
	if (n === 0n) return ONE_NORMAL_FORM;

	// cos(π/6) = √3/2
	if (n === 1n && d === 6n) return normalFormSqrt3Over2();

	// cos(π/4) = √2/2
	if (n === 1n && d === 4n) return normalFormSqrt2Over2();

	// cos(π/3) = 1/2
	if (n === 1n && d === 3n) return normalFormFromRational(rational(1n, 2n));

	// cos(π/2) = 0
	if (n === 1n && d === 2n) return ZERO_NORMAL_FORM;

	// cos(2π/3) = -1/2
	if (n === 2n && d === 3n) return normalFormFromRational(rational(-1n, 2n));

	// cos(3π/4) = -√2/2
	if (n === 3n && d === 4n) return negNormalForm(normalFormSqrt2Over2());

	// cos(5π/6) = -√3/2
	if (n === 5n && d === 6n) return negNormalForm(normalFormSqrt3Over2());

	// cos(π) = -1
	if (n === 1n && d === 1n) return negNormalForm(ONE_NORMAL_FORM);

	// cos(7π/6) = -√3/2
	if (n === 7n && d === 6n) return negNormalForm(normalFormSqrt3Over2());

	// cos(5π/4) = -√2/2
	if (n === 5n && d === 4n) return negNormalForm(normalFormSqrt2Over2());

	// cos(4π/3) = -1/2
	if (n === 4n && d === 3n) return normalFormFromRational(rational(-1n, 2n));

	// cos(3π/2) = 0
	if (n === 3n && d === 2n) return ZERO_NORMAL_FORM;

	// cos(5π/3) = 1/2
	if (n === 5n && d === 3n) return normalFormFromRational(rational(1n, 2n));

	// cos(7π/4) = √2/2
	if (n === 7n && d === 4n) return normalFormSqrt2Over2();

	// cos(11π/6) = √3/2
	if (n === 11n && d === 6n) return normalFormSqrt3Over2();

	// cos(2π) = 1
	if (n === 2n && d === 1n) return ONE_NORMAL_FORM;

	return null;
}

/**
 * Gets tangent value for angle = coeff * π
 * Returns null if not a known remarkable value or if undefined (π/2, 3π/2).
 */
function getTangentValue(coeff: Rational): NormalForm | null {
	const reduced = reduceAngleCoefficient(coeff);
	const n = reduced.n;
	const d = reduced.d;

	// tan(0) = 0
	if (n === 0n) return ZERO_NORMAL_FORM;

	// tan(π/6) = √3/3 = 1/√3
	if (n === 1n && d === 6n) {
		// √3/3
		const term: NormalTerm = {
			coefficient: {
				terms: [
					{
						rational: rational(1n, 3n),
						radicals: [{ radicand: 3n, index: 2n }]
					}
				]
			},
			monomial: EMPTY_MONOMIAL
		};
		return normalFormFromPolynomial([term]);
	}

	// tan(π/4) = 1
	if (n === 1n && d === 4n) return ONE_NORMAL_FORM;

	// tan(π/3) = √3
	if (n === 1n && d === 3n) {
		const term: NormalTerm = {
			coefficient: {
				terms: [
					{
						rational: rational(1n, 1n),
						radicals: [{ radicand: 3n, index: 2n }]
					}
				]
			},
			monomial: EMPTY_MONOMIAL
		};
		return normalFormFromPolynomial([term]);
	}

	// tan(π/2) = undefined (return null)
	if (n === 1n && d === 2n) return null;

	// tan(π) = 0
	if (n === 1n && d === 1n) return ZERO_NORMAL_FORM;

	// tan(3π/2) = undefined (return null)
	if (n === 3n && d === 2n) return null;

	// tan(2π) = 0
	if (n === 2n && d === 1n) return ZERO_NORMAL_FORM;

	return null;
}

// =============================================================================
// Inverse Trigonometric Special Values
// =============================================================================

/**
 * Creates a NormalForm representing k*π.
 */
function normalFormPiMultiple(k: Rational): NormalForm {
	if (k.n === 0n) return ZERO_NORMAL_FORM;
	const piNode: MathNode = { type: 'constant', constant: 'pi' };
	const term: NormalTerm = {
		coefficient: algebraicFromRational(k),
		monomial: [symbolicFactor(piNode, rational(1n, 1n))]
	};
	return normalFormFromPolynomial([term]);
}

/**
 * Creates NormalForm for √3/3 (used by arctan).
 */
function normalFormSqrt3Over3(): NormalForm {
	const term: NormalTerm = {
		coefficient: {
			terms: [
				{
					rational: rational(1n, 3n),
					radicals: [{ radicand: 3n, index: 2n }]
				}
			]
		},
		monomial: EMPTY_MONOMIAL
	};
	return normalFormFromPolynomial([term]);
}

/**
 * Creates NormalForm for √3.
 */
function normalFormSqrt3(): NormalForm {
	const term: NormalTerm = {
		coefficient: {
			terms: [
				{
					rational: rational(1n, 1n),
					radicals: [{ radicand: 3n, index: 2n }]
				}
			]
		},
		monomial: EMPTY_MONOMIAL
	};
	return normalFormFromPolynomial([term]);
}

/**
 * Compare two NormalForms for equivalence (by hash).
 */
function formsEqual(a: NormalForm, b: NormalForm): boolean {
	return hashNormalForm(a) === hashNormalForm(b);
}

/**
 * Gets arcsin value for a known remarkable argument.
 * arcsin range: [-π/2, π/2]
 *
 * Remarkable values:
 *   arcsin(0) = 0
 *   arcsin(1/2) = π/6
 *   arcsin(√2/2) = π/4
 *   arcsin(√3/2) = π/3
 *   arcsin(1) = π/2
 *   Negative values handled by parity: arcsin(-x) = -arcsin(x)
 */
function getArcSineValue(argForm: NormalForm): NormalForm | null {
	if (formsEqual(argForm, ZERO_NORMAL_FORM)) return ZERO_NORMAL_FORM;
	if (formsEqual(argForm, normalFormFromRational(rational(1n, 2n))))
		return normalFormPiMultiple(rational(1n, 6n));
	if (formsEqual(argForm, normalFormSqrt2Over2())) return normalFormPiMultiple(rational(1n, 4n));
	if (formsEqual(argForm, normalFormSqrt3Over2())) return normalFormPiMultiple(rational(1n, 3n));
	if (formsEqual(argForm, ONE_NORMAL_FORM)) return normalFormPiMultiple(rational(1n, 2n));
	// Negative values: arcsin(-x) = -arcsin(x)
	if (formsEqual(argForm, normalFormFromRational(rational(-1n, 2n))))
		return negNormalForm(normalFormPiMultiple(rational(1n, 6n)));
	if (formsEqual(argForm, negNormalForm(normalFormSqrt2Over2())))
		return negNormalForm(normalFormPiMultiple(rational(1n, 4n)));
	if (formsEqual(argForm, negNormalForm(normalFormSqrt3Over2())))
		return negNormalForm(normalFormPiMultiple(rational(1n, 3n)));
	if (formsEqual(argForm, negNormalForm(ONE_NORMAL_FORM)))
		return negNormalForm(normalFormPiMultiple(rational(1n, 2n)));
	return null;
}

/**
 * Gets arccos value for a known remarkable argument.
 * arccos range: [0, π]
 *
 * Remarkable values:
 *   arccos(1) = 0
 *   arccos(√3/2) = π/6
 *   arccos(√2/2) = π/4
 *   arccos(1/2) = π/3
 *   arccos(0) = π/2
 *   arccos(-1/2) = 2π/3
 *   arccos(-√2/2) = 3π/4
 *   arccos(-√3/2) = 5π/6
 *   arccos(-1) = π
 */
function getArcCosineValue(argForm: NormalForm): NormalForm | null {
	if (formsEqual(argForm, ONE_NORMAL_FORM)) return ZERO_NORMAL_FORM;
	if (formsEqual(argForm, normalFormSqrt3Over2())) return normalFormPiMultiple(rational(1n, 6n));
	if (formsEqual(argForm, normalFormSqrt2Over2())) return normalFormPiMultiple(rational(1n, 4n));
	if (formsEqual(argForm, normalFormFromRational(rational(1n, 2n))))
		return normalFormPiMultiple(rational(1n, 3n));
	if (formsEqual(argForm, ZERO_NORMAL_FORM)) return normalFormPiMultiple(rational(1n, 2n));
	if (formsEqual(argForm, normalFormFromRational(rational(-1n, 2n))))
		return normalFormPiMultiple(rational(2n, 3n));
	if (formsEqual(argForm, negNormalForm(normalFormSqrt2Over2())))
		return normalFormPiMultiple(rational(3n, 4n));
	if (formsEqual(argForm, negNormalForm(normalFormSqrt3Over2())))
		return normalFormPiMultiple(rational(5n, 6n));
	if (formsEqual(argForm, negNormalForm(ONE_NORMAL_FORM)))
		return normalFormPiMultiple(rational(1n, 1n));
	return null;
}

/**
 * Gets arctan value for a known remarkable argument.
 * arctan range: (-π/2, π/2)
 *
 * Remarkable values:
 *   arctan(0) = 0
 *   arctan(√3/3) = π/6
 *   arctan(1) = π/4
 *   arctan(√3) = π/3
 *   Negative values handled by parity: arctan(-x) = -arctan(x)
 */
function getArcTangentValue(argForm: NormalForm): NormalForm | null {
	if (formsEqual(argForm, ZERO_NORMAL_FORM)) return ZERO_NORMAL_FORM;
	if (formsEqual(argForm, normalFormSqrt3Over3())) return normalFormPiMultiple(rational(1n, 6n));
	if (formsEqual(argForm, ONE_NORMAL_FORM)) return normalFormPiMultiple(rational(1n, 4n));
	if (formsEqual(argForm, normalFormSqrt3())) return normalFormPiMultiple(rational(1n, 3n));
	// Negative values: arctan(-x) = -arctan(x)
	if (formsEqual(argForm, negNormalForm(normalFormSqrt3Over3())))
		return negNormalForm(normalFormPiMultiple(rational(1n, 6n)));
	if (formsEqual(argForm, negNormalForm(ONE_NORMAL_FORM)))
		return negNormalForm(normalFormPiMultiple(rational(1n, 4n)));
	if (formsEqual(argForm, negNormalForm(normalFormSqrt3())))
		return negNormalForm(normalFormPiMultiple(rational(1n, 3n)));
	return null;
}

// =============================================================================
// Logarithm Expansion Functions
// =============================================================================

/** Type for logarithm function names */
type LogFunctionName = 'ln' | 'log';

/**
 * Checks if n is a perfect power of base (n = base^k).
 * Returns k if found, null otherwise.
 * Example: isPerfectPowerOf(100n, 10n) → 2n (because 100 = 10²)
 */
function isPerfectPowerOf(n: bigint, base: bigint): bigint | null {
	if (base <= 1n || n <= 0n) return null;
	if (n === 1n) return 0n; // base^0 = 1
	if (n === base) return 1n; // base^1 = base

	let power = 0n;
	let current = 1n;
	while (current < n) {
		current *= base;
		power++;
		if (current === n) return power;
	}
	return null;
}

/**
 * Gets the numeric base value from a MathNode, or 10 if not specified.
 * Returns null for non-numeric bases (they need special handling).
 */
function getNumericBase(base: MathNode | undefined): bigint | null {
	if (!base) return 10n; // Default base 10
	// Entier littéral seulement : `parseInt('2.5')` vaudrait 2, et
	// `\log_{2.5}(8)` serait devenu `\log_{2}(8) = 3`
	if (base.type === 'number' && /^\d+$/.test(base.value)) {
		const val = parseInt(base.value, 10);
		if (Number.isInteger(val) && val > 1) return BigInt(val);
	}
	return null; // Non-numeric base
}

/**
 * Creates an opaque logarithm function NormalForm.
 * Works for both ln and log (with optional base).
 */
function createOpaqueLogFunction(
	arg: MathNode,
	logName: LogFunctionName,
	base?: MathNode
): NormalForm {
	const node: MathNode & { type: 'function' } = { type: 'function', name: logName, args: [arg] };
	if (base) {
		(node as MathNode & { type: 'function'; base?: MathNode }).base = base;
	}
	return normalizeOpaqueNode(node);
}

/**
 * Creates a NormalForm from a bigint integer.
 */
function normalFormFromInteger(n: bigint): NormalForm {
	return normalFormFromRational(fromInteger(n));
}

/**
 * Checks if a Rational equals 1.
 */
function isOneRational(r: Rational): boolean {
	return r.n === 1n && r.d === 1n;
}

/**
 * Expands log(n) where n is a positive integer > 1.
 * Uses prime factorization: log(12) = log(2²·3) = 2·log(2) + log(3)
 *
 * For log with numeric base, first checks if n is a perfect power of the base.
 * E.g., log_2(8) = 3 because 8 = 2³
 */
function expandLogInteger(n: bigint, logName: LogFunctionName, base?: MathNode): NormalForm {
	// For log (not ln), check if n is a perfect power of the base first
	if (logName === 'log') {
		const numericBase = getNumericBase(base);
		if (numericBase !== null) {
			const power = isPerfectPowerOf(n, numericBase);
			if (power !== null) {
				return normalFormFromInteger(power);
			}
		}
	}

	const factors = primeFactorization(n);

	// If no factors (n=1), this shouldn't happen but return 0
	if (factors.length === 0) return ZERO_NORMAL_FORM;

	// If single prime with exponent 1, just return log(prime) opaque
	if (factors.length === 1 && factors[0][1] === 1n) {
		const prime = factors[0][0];
		return createOpaqueLogFunction({ type: 'number', value: prime.toString() }, logName, base);
	}

	// Build: sum of (exp * log(prime))
	let result = ZERO_NORMAL_FORM;

	for (const [prime, exp] of factors) {
		// Use recursive normalization to handle log_b(b) = 1
		const logPrimeNode: MathNode & { type: 'function'; base?: MathNode } = {
			type: 'function',
			name: logName,
			args: [{ type: 'number', value: prime.toString() }]
		};
		if (base) logPrimeNode.base = base;

		const logPrime = normalizeNode(logPrimeNode);

		if (exp === 1n) {
			result = addNormalForms(result, logPrime);
		} else {
			const expForm = normalFormFromInteger(exp);
			const term = mulNormalForms(expForm, logPrime);
			result = addNormalForms(result, term);
		}
	}

	return result;
}

/**
 * a² ± 2ab + b² → a ± b (forme développée d'un carré, comme pour √) ; null
 * sinon. Sert à ln((x − 1)²) = ln(x² − 2x + 1) = 2 ln|x − 1|.
 */
function perfectSquareTrinomialBase(form: NormalForm, ctx?: NormalizeContext): MathNode | null {
	if (!isOnePolynomial(form.denominator) || form.numerator.length !== 3) return null;
	const factored = tryFactorPerfectSquareTrinomial(form.numerator, ctx);
	return factored === null ? null : denormalize(factored);
}

/** Base d'un facteur strictement positive pour tout réel : e^…, exp(…), b^… (b > 0), π */
function isPositiveFactorBase(node: MathNode): boolean {
	if (isExpLikeBase(node)) return true;
	if (node.type === 'constant') return node.constant === 'pi';
	if (isSuperscript(node)) {
		return isEulerConstant(node.base) || (isNumber(node.base) && Number(node.base.value) > 0);
	}
	return false;
}

/**
 * u > 0 pour tout réel, prouvé sur la forme normale (jamais supposé) : chaque
 * terme a un coefficient rationnel > 0 et des facteurs positifs ou de
 * puissance paire, et au moins un terme est strictement positif (x² + 1,
 * eˣ + x², 3). Un paramètre littéral n'est jamais supposé positif.
 */
function isProvablyPositiveForm(form: NormalForm): boolean {
	if (!isOnePolynomial(form.denominator)) return false;
	if (form.numerator.length === 0) return false;
	let hasStrictlyPositiveTerm = false;
	for (const term of form.numerator) {
		if (term.coefficient.terms.some((t) => t.hasImaginaryUnit)) return false;
		if (!isPureRational(term.coefficient)) return false;
		const value = getRationalValue(term.coefficient);
		if (value === null || value.n <= 0n) return false;
		let strictlyPositive = true;
		for (const factor of term.monomial) {
			if (isPositiveFactorBase(factor.base)) continue;
			if (factor.exponent.n % 2n !== 0n) return false;
			strictlyPositive = false;
		}
		if (strictlyPositive) hasStrictlyPositiveTerm = true;
	}
	return hasStrictlyPositiveTerm;
}

/**
 * Expands log(u^r) = r·log(u), ou r·log|u| quand le numérateur de r est pair
 * (décision de David, 2026-10-08) : ln(x²) est définie sur ℝ*, 2 ln x sur
 * ]0 ; +∞[ seulement — ln(x²) = 2 ln|x|. Base prouvée positive : |u| = u, la
 * valeur absolue n'est pas écrite. Puissance impaire : le domaine de ln(uⁿ)
 * impose déjà u > 0, n·ln u est juste.
 * Uses recursive normalization to handle composition (e.g., ln(exp(x)) = x)
 */
function expandLogPower(
	info: { base: MathNode; exponent: Rational },
	logName: LogFunctionName,
	logBase?: MathNode,
	ctx?: NormalizeContext
): NormalForm {
	const evenNumerator = info.exponent.n % 2n === 0n;
	const argument: MathNode =
		evenNumerator && !isProvablyPositiveForm(normalizeNode(info.base, ctx))
			? { type: 'function', name: 'abs', args: [info.base] }
			: info.base;

	// Use normalizeNode to allow ln(exp(x)) = x composition rule
	const logNode: MathNode & { type: 'function'; base?: MathNode } = {
		type: 'function',
		name: logName,
		args: [argument]
	};
	if (logBase) logNode.base = logBase;

	// ctx transmis : sous l'hypothèse u ≥ 0 (ADR 0012), |u| → u
	const logBaseForm = normalizeNode(logNode, ctx);
	const expForm = normalFormFromRational(info.exponent);
	return mulNormalForms(expForm, logBaseForm);
}

/**
 * Expands log(a·b·c) = log(a) + log(b) + log(c)
 * Uses recursive normalization to handle nested expansions (e.g., log(x^2) in log(x^2·y))
 */
function expandLogProduct(
	factors: MathNode[],
	logName: LogFunctionName,
	base?: MathNode,
	ctx?: NormalizeContext
): NormalForm {
	if (factors.length === 0) return ZERO_NORMAL_FORM;

	// Use recursive normalization to handle nested expansions
	const normalizeLogFactor = (f: MathNode): NormalForm => {
		const logNode: MathNode & { type: 'function'; base?: MathNode } = {
			type: 'function',
			name: logName,
			args: [f]
		};
		if (base) logNode.base = base;
		return normalizeNode(logNode, ctx);
	};

	if (factors.length === 1) return normalizeLogFactor(factors[0]);

	let result = normalizeLogFactor(factors[0]);
	for (let i = 1; i < factors.length; i++) {
		result = addNormalForms(result, normalizeLogFactor(factors[i]));
	}
	return result;
}

/**
 * Expands log(n/d) where n and d are positive integers.
 * Uses: log(n/d) = log(n) - log(d)
 */
function expandLogRational(
	n: bigint,
	d: bigint,
	logName: LogFunctionName,
	base?: MathNode
): NormalForm {
	// Recursively normalize log(n) and log(d) to handle prime factorization
	const logNNode: MathNode & { type: 'function'; base?: MathNode } = {
		type: 'function',
		name: logName,
		args: [{ type: 'number', value: n.toString() }]
	};
	if (base) logNNode.base = base;

	const logDNode: MathNode & { type: 'function'; base?: MathNode } = {
		type: 'function',
		name: logName,
		args: [{ type: 'number', value: d.toString() }]
	};
	if (base) logDNode.base = base;

	const logN: NormalForm = normalizeNode(logNNode);
	const logD: NormalForm = normalizeNode(logDNode);
	return subNormalForms(logN, logD);
}

/** Un nombre k > 0 (`rational` fois les `radicals`) et ce qu'il multiplie */
interface PositiveNumericFactor {
	readonly rational: Rational;
	readonly radicals: AlgebraicTerm['radicals'];
	readonly rest: NormalForm;
}

/**
 * Facteur numérique k > 0 mis en évidence dans un polynôme : `2x + 2 = 2(x + 1)`,
 * `(e + 3)/4 = (1/4)(e + 3)`, `2√3 = 2·√3·1`. Le signe reste dans le facteur
 * restant (`−2x = 2·(−x)`). `null` s'il n'y a rien à sortir, sur un nombre
 * négatif (`ln(−2)` reste écrit) et avec i.
 */
function extractPositiveNumericFactor(form: NormalForm): PositiveNumericFactor | null {
	if (form.numerator.length === 0 || !isOnePolynomial(form.denominator)) return null;
	const algebraicTerms = form.numerator.flatMap((term) => term.coefficient.terms);
	if (algebraicTerms.some((t) => t.hasImaginaryUnit)) return null;

	let n = 0n;
	let d = 1n;
	for (const { rational: r } of algebraicTerms) {
		n = gcdBigInt(n, r.n < 0n ? -r.n : r.n);
		d = lcmBigInt(d, r.d);
	}
	// Une racine ne sort que si elle est écrite dans tous les termes
	const [first] = algebraicTerms;
	const sameRadicals = algebraicTerms.every(
		(t) =>
			t.radicals.length === first.radicals.length &&
			t.radicals.every((radical, i) => equalRadicals(radical, first.radicals[i]))
	);
	const radicals = sameRadicals ? first.radicals : [];
	const content: Rational = { n, d };
	if (isOneRational(content) && radicals.length === 0) return null;

	const rest = normalFormFromPolynomial(
		form.numerator.map((term) => ({
			...term,
			coefficient: {
				terms: term.coefficient.terms.map((t) => ({
					...t,
					rational: divRational(t.rational, content),
					radicals: sameRadicals ? [] : t.radicals
				}))
			}
		}))
	);
	const restValue = extractPureRational(rest);
	if (restValue !== null) {
		if (restValue.n < 0n) return null;
		// Nombre rationnel seul : déjà traité, ou au-delà de FACTORIZATION_LIMIT
		if (radicals.length === 0) return null;
	}
	return { rational: content, radicals, rest };
}

/**
 * Le facteur numérique à sortir de l'argument d'un logarithme : le sien, ou celui
 * de `u` quand l'argument est `|u|` (`|2x + 2| = 2·|x + 1|`). Sans ce second cas,
 * `ln((2x + 2)²)` et `2 ln|2x + 2|` auraient deux formes.
 */
function logArgumentNumericFactor(
	argForm: NormalForm,
	ctx?: NormalizeContext
): PositiveNumericFactor | null {
	const direct = extractPositiveNumericFactor(argForm);
	if (direct !== null) return direct;

	const single = extractSimplePower(argForm);
	if (single === null || !isOneRational(single.exponent)) return null;
	const { base } = single;
	if (base.type !== 'function' || base.name !== 'abs' || base.args.length !== 1) return null;
	const inner = extractPositiveNumericFactor(normalizeNode(base.args[0], ctx));
	if (inner === null) return null;
	return {
		...inner,
		rest: normalizeNode({ type: 'function', name: 'abs', args: [denormalize(inner.rest)] }, ctx)
	};
}

/**
 * Expands log(k·u) = log(k) + log(u) pour un nombre k > 0 en facteur (V447) :
 * vrai partout où log(k·u) existe, le domaine ne change pas.
 */
function expandLogNumericFactor(
	factor: PositiveNumericFactor,
	logName: LogFunctionName,
	base?: MathNode,
	ctx?: NormalizeContext
): NormalForm {
	const logOf = (argument: MathNode): NormalForm => {
		const logNode: MathNode & { type: 'function'; base?: MathNode } = {
			type: 'function',
			name: logName,
			args: [argument]
		};
		if (base) logNode.base = base;
		return normalizeNode(logNode, ctx);
	};

	let result = addNormalForms(
		expandLogRational(factor.rational.n, factor.rational.d, logName, base),
		logOf(denormalize(factor.rest))
	);
	for (const { radicand, index } of factor.radicals) {
		result = addNormalForms(
			result,
			mulNormalForms(
				normalFormFromRational({ n: 1n, d: index }),
				logOf({ type: 'number', value: radicand.toString() })
			)
		);
	}
	return result;
}

/**
 * Expands log(a/b) = log(a) - log(b)
 */
function expandLogDivision(
	form: NormalForm,
	logName: LogFunctionName,
	base?: MathNode,
	ctx?: NormalizeContext
): NormalForm {
	const numNode = denormalize(normalFormFromFraction(form.numerator, ONE_POLYNOMIAL));
	const denNode = denormalize(normalFormFromFraction(form.denominator, ONE_POLYNOMIAL));

	// Recursively normalize log(numerator) and log(denominator)
	// This handles cases like log(12/9) = log(12) - log(9) = (2log2 + log3) - 2log3
	const logNumNode: MathNode & { type: 'function'; base?: MathNode } = {
		type: 'function',
		name: logName,
		args: [numNode]
	};
	if (base) logNumNode.base = base;

	const logDenNode: MathNode & { type: 'function'; base?: MathNode } = {
		type: 'function',
		name: logName,
		args: [denNode]
	};
	if (base) logDenNode.base = base;

	const logNum: NormalForm = normalizeNode(logNumNode, ctx);
	const logDen: NormalForm = normalizeNode(logDenNode, ctx);

	return subNormalForms(logNum, logDen);
}

// NOTE: Exp expansion functions (expandExpSum, extractExpCoefficient, expandExpCoefficient)
// have been removed in favor of the combination approach.
// Canonical form for exp is now exp(polynomial), not product of exp terms.
// See combineExpInMonomial, combineExpInPolynomial, combineExpAcrossFraction.

// =============================================================================
// Function Node Canonicalization
// =============================================================================

/**
 * Creates a canonical FunctionNode with normalized arguments.
 * This ensures that sin(x+x) and sin(2x) produce the same hash.
 */
function canonicalizeFunctionNode(
	node: MathNode & { type: 'function' },
	ctx?: NormalizeContext
): MathNode & { type: 'function' } {
	const normalizedArgs = node.args.map((arg) => denormalize(normalizeNode(arg, ctx)));

	return {
		type: 'function' as const,
		name: node.name,
		args: normalizedArgs,
		...(node.power && { power: denormalize(normalizeNode(node.power, ctx)) }),
		...(node.base && { base: denormalize(normalizeNode(node.base, ctx)) }),
		...(node.derivativeOrder !== undefined && { derivativeOrder: node.derivativeOrder }),
		...(node.isInverse !== undefined && { isInverse: node.isInverse })
	};
}

/**
 * Normalizes a sqrt function call.
 *
 * Handles several cases:
 * - √(a × a) = a (before canonicalization, to avoid expanding a²)
 * - √(a^{2n}) = a^n (before canonicalization)
 * - √n for positive integer n (simplify radical)
 * - √(variable) = variable^{1/2} (fractional exponent in monomial)
 * - √(expression) = (expression)^{1/2} (for arbitrary expressions)
 */
/**
 * Retire les signes moins de tête (`−(−u)`, délimiteurs compris) : le nœud
 * restant, et si leur nombre est impair.
 */
function stripOpposites(node: MathNode): { node: MathNode; negated: boolean } {
	let current = node;
	let negated = false;
	for (;;) {
		if (isOpposite(current)) {
			negated = !negated;
			current = current.operand;
		} else if (isDelimiter(current)) {
			current = current.content;
		} else {
			return { node: current, negated };
		}
	}
}

/** Un littéral entier positif ou nul (`8`, pas `8.5`). */
function isNonNegativeIntegerLiteral(node: MathNode): boolean {
	return isNumber(node) && /^\d+$/.test(node.value);
}

function normalizeSqrt(node: MathNode & { type: 'function' }, ctx?: NormalizeContext): NormalForm {
	const originalArg = node.args[0];

	// Get the root index from node.base (defaults to 2 for sqrt)
	// For \sqrt[3]{x}, base contains the index 3
	//
	// ⚠️ Un indice PRÉSENT mais illisible — symbolique (`ⁿ√x`), nul, négatif,
	// fractionnaire — ne doit PAS retomber sur 2. Le défaut silencieux rendait
	// `true` à `ⁿ√x² ≡ x`, `¹√x² ≡ x` et `⁰√x² ≡ x` : trois faux positifs, donc
	// trois réponses fausses comptées justes. On rend le nœud opaque : on ne
	// sait pas, on ne conclut pas.
	// L'indice se lit en ENTIER EXACT : par son flottant, 10³⁰ devenait
	// 1000000000000000019884624838656 (`e^{10^{-30}}`, PR 2 de `ecarts-mathast-refus-valeurs`)
	let rootIndex = 2n;
	if (node.base !== undefined) {
		const indexValue = getRationalExponent(node.base);
		if (indexValue === null || indexValue.d !== 1n || indexValue.n < 2n) {
			return normalizeOpaqueNode(node);
		}
		rootIndex = indexValue.n;
	}

	// A0. Indice IMPAIR d'un entier négatif : ⁿ√(−m) = −ⁿ√m. La racine impaire
	// est définie sur ℝ entier et impaire — ∛(−8) = −2, ⁵√(−32) = −2. Sans ce
	// cas, le radicande négatif tombait sur le garde `rootIndex !== 2n` plus bas
	// et le nœud restait opaque. Une racine PAIRE d'un négatif n'est pas
	// concernée. L'évaluation numérique (`eval/`) n'est pas touchée.
	const oddRootOfNegative = (radicand: MathNode): NormalForm | null => {
		if (rootIndex % 2n !== 1n) return null;
		const unsigned = stripOpposites(radicand);
		if (!unsigned.negated || !isNonNegativeIntegerLiteral(unsigned.node)) return null;
		const positiveRoot = normalizeSqrt({ ...node, args: [unsigned.node] }, ctx);
		const result = negNormalForm(positiveRoot);
		recordNormalizationStep(ctx, 'radical-simplify', node, result, 'summarized');
		return result;
	};
	const written = oddRootOfNegative(originalArg);
	if (written !== null) return written;

	// ════════ PHASE A: Check BEFORE canonicalization ════════
	// These checks must happen before canonicalization to avoid
	// expanding squares like (x+1)² into x² + 2x + 1

	// A1. √(a × a) = |a| — detect identical factors in multiplication
	// Only applies to square roots (index 2)
	// Mathematical correctness: √(a²) = |a|
	if (rootIndex === 2n && originalArg.type === 'multiplication') {
		const leftHash = hashMathNode(originalArg.left);
		const rightHash = hashMathNode(originalArg.right);
		if (leftHash === rightHash) {
			// Wrap in absolute value
			const absNode: MathNode = {
				type: 'function',
				name: 'abs',
				args: [originalArg.left]
			};
			const result = normalizeNode(absNode, ctx);
			recordNormalizationStep(ctx, 'sqrt-of-square', node, result, 'summarized');
			return result;
		}
	}

	// A2. √(a^{2n}) = |a^n| or a^n — detect even power exponent
	// Only applies to square roots (index 2)
	// Mathematical correctness: √(x²) = |x|, not x
	// √(x^{2k}) = |x^k| when k is odd, x^k when k is even (since x^k ≥ 0 for even k)
	if (rootIndex === 2n && originalArg.type === 'superscript') {
		const exp = getRationalExponent(originalArg.superscript);
		if (exp && exp.d === 1n && exp.n >= 2n && exp.n % 2n === 0n) {
			// Even integer exponent: √(a^{2k}) = |a^k| or a^k
			const halfExp: Rational = { n: exp.n / 2n, d: 1n };
			const needsAbsoluteValue = halfExp.n % 2n === 1n; // k is odd

			if (halfExp.n === 1n) {
				// √(a²) = |a|
				const absNode: MathNode = {
					type: 'function',
					name: 'abs',
					args: [originalArg.base]
				};
				const result = normalizeNode(absNode, ctx);
				recordNormalizationStep(ctx, 'sqrt-of-square', node, result, 'summarized');
				return result;
			} else if (needsAbsoluteValue) {
				// √(a^{2k}) = |a^k| where k > 1 and k is odd
				const powerNode: MathNode = {
					type: 'superscript',
					base: originalArg.base,
					superscript: { type: 'number', value: halfExp.n.toString() }
				};
				const absNode: MathNode = {
					type: 'function',
					name: 'abs',
					args: [powerNode]
				};
				const result = normalizeNode(absNode, ctx);
				recordNormalizationStep(ctx, 'sqrt-of-even-power', node, result, 'summarized');
				return result;
			} else {
				// √(a^{2k}) = a^k where k > 1 and k is even (a^k ≥ 0 always)
				const result = normalizeSymbolicPower(originalArg.base, halfExp, ctx);
				recordNormalizationStep(ctx, 'sqrt-of-even-power', node, result, 'summarized');
				return result;
			}
		}
	}

	// ════════ PHASE B: Canonicalize and process ════════
	const canonicalNode = canonicalizeFunctionNode(node, ctx);
	const arg = canonicalNode.args[0];

	// B0. Le même cas qu'en A0, le radicande une fois calculé : ⁵√((−1)³) = −1 (V419)
	const computed = oddRootOfNegative(arg);
	if (computed !== null) return computed;

	// B1. √[n]{m} for positive integer m — use AlgebraicCoefficient (existing logic)
	if (arg.type === 'number' && /^\d+$/.test(arg.value)) {
		{
			// Le radicande entier, exact (son flottant arrondit au-delà de 2⁵³)
			const n = BigInt(arg.value);

			// √0 = 0
			if (n === 0n) {
				recordNormalizationStep(ctx, 'radical-simplify', node, ZERO_NORMAL_FORM, 'summarized');
				return ZERO_NORMAL_FORM;
			}

			const simplified = simplifyRadical(n, rootIndex);

			if (simplified.radicand === 1n) {
				// Perfect power: √[k]{n} = coefficient
				const term = termFromRational(fromInteger(simplified.coefficient));
				const result = normalFormFromPolynomial(polynomialFromTerm(term));
				recordNormalizationStep(ctx, 'radical-simplify', node, result, 'summarized');
				return result;
			}

			// Not a perfect power: coefficient × √[k]{radicand}, indice réduit
			// à son minimum (`∜4 = √2`, `⁶√8 = √2` : écart V137)
			const coeffTerm = algebraicFromRational(fromInteger(simplified.coefficient));
			const radicalCoeff = algebraicFromRadical(reduceRadicalIndex(simplified.radicand, rootIndex));
			const combined = mulAlgebraic(coeffTerm, radicalCoeff);

			const term: NormalTerm = {
				coefficient: combined,
				monomial: EMPTY_MONOMIAL
			};

			const result = normalFormFromPolynomial(polynomialFromTerm(term));
			if (simplified.coefficient !== 1n) {
				recordNormalizationStep(ctx, 'radical-simplify', node, result, 'summarized');
			}
			return result;
		}
	}

	// B2. √[n](variable) = variable^{1/n}
	if (arg.type === 'variable') {
		const term = termFromSymbolicFactor(arg, { n: 1n, d: rootIndex });
		const result = normalFormFromPolynomial(polynomialFromTerm(term));
		recordNormalizationStep(ctx, 'sqrt-to-half-power', node, result, 'detailed');
		return result;
	}

	// B3. √[n](symbolic constant like π, e, α) = symbol^{1/n}
	if (arg.type === 'greek' || arg.type === 'constant') {
		const term = termFromSymbolicFactor(arg, { n: 1n, d: rootIndex });
		const result = normalFormFromPolynomial(polynomialFromTerm(term));
		recordNormalizationStep(ctx, 'sqrt-to-half-power', node, result, 'detailed');
		return result;
	}

	// ⚠️ Passé ce point, les branches ci-dessous raisonnent en RACINE CARRÉE :
	// extraction de carrés parfaits, exposants pairs, conjugués. Appliquées à un
	// indice ≠ 2, elles perdent l'indice en silence — mesuré, `∛(−8)` devenait
	// `√(−8)`. Un radical d'indice supérieur dont le radicande n'est ni un entier
	// positif, ni une variable, ni un symbole, reste donc opaque.
	if (rootIndex !== 2n) {
		const rationalized = rationalizeNthRootOfFraction(arg, rootIndex, ctx);
		if (rationalized !== null) {
			recordNormalizationStep(ctx, 'radical-simplify', node, rationalized, 'summarized');
			return rationalized;
		}
		return normalizeOpaqueNode(node);
	}

	// B4. √(n·monomial) — extract perfect square factors
	// For expressions like √(4x) → 2√x, √(9x²) → 3x, √(4x²y) → 2x√y
	{
		const argForm = normalizeNode(arg, ctx);

		// Check if it's a single-term polynomial (not a sum, not a fraction)
		if (
			argForm.denominator.length === 1 &&
			isOnePolynomial(argForm.denominator) &&
			argForm.numerator.length === 1
		) {
			const singleTerm = argForm.numerator[0];
			const { coefficient, monomial } = singleTerm;

			// Check if coefficient is a pure positive rational
			if (isPureRational(coefficient)) {
				const ratValue = getRationalValue(coefficient);
				if (ratValue !== null && ratValue.n > 0n && ratValue.d > 0n) {
					// Extract perfect square from numerator and denominator
					const numSimplified = simplifyRadical(ratValue.n, 2n);
					const denSimplified = simplifyRadical(ratValue.d, 2n);

					// Extract even exponents from monomial
					const extractedFactors: SymbolicFactor[] = [];
					const remainingFactors: SymbolicFactor[] = [];
					let hasOddExtractedExponent = false; // Track if any extracted exponent is odd

					for (const factor of monomial) {
						const { base, exponent } = factor;
						// Only process integer exponents >= 2
						if (exponent.d === 1n && exponent.n >= 2n) {
							const halfExp = exponent.n / 2n;
							const remainderExp = exponent.n % 2n;

							if (halfExp >= 1n) {
								// Extract x^halfExp from √(x^exponent)
								extractedFactors.push(symbolicFactor(base, { n: halfExp, d: 1n }));
								// Track if this extracted exponent is odd (needs abs).
								// Un facteur d'unité (`U(m)`) n'est pas un nombre signé : il
								// est positif par construction, et `abs(1[m])` perdait l'unité
								// — `sqrt(4[m^2])` valait `2` (revue du 2026-09-20).
								if (halfExp % 2n === 1n && base.type !== 'unit') {
									hasOddExtractedExponent = true;
								}
							}
							if (remainderExp > 0n) {
								// Remaining odd part stays under sqrt
								remainingFactors.push(symbolicFactor(base, { n: remainderExp, d: 1n }));
							}
						} else if (exponent.d === 1n && exponent.n === 1n) {
							// Exponent is 1: stays under sqrt entirely
							remainingFactors.push(factor);
						} else {
							// Fractional exponents: stays under sqrt
							remainingFactors.push(factor);
						}
					}

					// Check if anything was extracted
					const hasExtractedCoeff =
						numSimplified.coefficient !== 1n || denSimplified.coefficient !== 1n;
					const hasExtractedMonomial = extractedFactors.length > 0;
					// Une fraction numérique dont aucun carré ne sort se rationalise
					// aussi : `√(1/3) = √3/3`. Restée opaque, elle n'était égale à
					// rien d'autre qu'elle-même (simplify-carte, § 40). Bornée : rationaliser
					// factorise n·d par divisions successives (revue, `√(100000007/99999989)`
					// prenait 0,2 s, au-delà les secondes)
					const isNumericFraction =
						ratValue.d !== 1n &&
						monomial.length === 0 &&
						ratValue.n * ratValue.d <= MAX_RATIONALIZED_RADICAND;

					if (hasExtractedCoeff || hasExtractedMonomial || isNumericFraction) {
						// Build the extracted coefficient: numCoeff / denCoeff
						const extractedCoeff = algebraicFromRational(
							rational(numSimplified.coefficient, denSimplified.coefficient)
						);

						// Build the extracted monomial term
						const sortedExtracted = sortSymbolicFactors(extractedFactors);
						const extractedTerm: NormalTerm = {
							coefficient: extractedCoeff,
							monomial: sortedExtracted
						};
						const extractedForm = normalFormFromPolynomial(polynomialFromTerm(extractedTerm));

						// Build the remaining part under sqrt
						const hasRemainingCoeff =
							numSimplified.radicand !== 1n || denSimplified.radicand !== 1n;
						const hasRemainingMonomial = remainingFactors.length > 0;

						if (!hasRemainingCoeff && !hasRemainingMonomial) {
							// Perfect square: √(4x²) = 2|x| or √(4x⁴) = 2x²
							// Need abs if any extracted symbolic exponent is odd
							let resultForm: NormalForm;
							if (hasOddExtractedExponent && sortedExtracted.length > 0) {
								// Build coefficient × |monomial| (e.g., 3|x| not |3x|)
								// Build just the monomial part
								const monomialTerm: NormalTerm = {
									coefficient: ALGEBRAIC_ONE,
									monomial: sortedExtracted
								};
								const monomialForm = normalFormFromPolynomial(polynomialFromTerm(monomialTerm));
								const monomialNode = denormalize(monomialForm);
								const absNode: MathNode = {
									type: 'function',
									name: 'abs',
									args: [monomialNode]
								};
								const absForm = normalizeNode(absNode, ctx);
								// Multiply by the coefficient
								resultForm = mulNormalForms(
									normalFormFromPolynomial(
										polynomialFromTerm({ coefficient: extractedCoeff, monomial: EMPTY_MONOMIAL })
									),
									absForm
								);
							} else {
								resultForm = extractedForm;
							}
							recordNormalizationStep(
								ctx,
								'sqrt-extract-perfect-square',
								node,
								resultForm,
								'summarized'
							);
							return resultForm;
						}

						// L120 : deux lettres au moins restent ENSEMBLE sous la racine —
						// √(4ab) = 2√(ab), jamais 2√a√b, qui n'existe pas pour a = b = −1
						// (√(ab) seule n'est déjà pas découpée, B6). Les autres facteurs
						// (π, unités, puissances fractionnaires) sortent comme avant.
						const letterGroup = remainingFactors.filter(
							(f) => f.exponent.d === 1n && (f.base.type === 'variable' || f.base.type === 'greek')
						);
						const groupedLetters = letterGroup.length >= 2;
						const ungrouped = groupedLetters
							? remainingFactors.filter((f) => !letterGroup.includes(f))
							: remainingFactors;
						const hasUngroupedMonomial = ungrouped.length > 0;

						// Build √(remaining)
						let remainingForm: NormalForm;

						if (!hasRemainingCoeff && !hasUngroupedMonomial) {
							// Tout le reste est dans le groupe de lettres, multiplié plus bas
							remainingForm = ONE_NORMAL_FORM;
						} else if (hasRemainingCoeff && !hasUngroupedMonomial) {
							// Only numeric remaining: √(radicand)
							const denRadicalCoeff =
								denSimplified.radicand !== 1n
									? divAlgebraic(
											ALGEBRAIC_ONE,
											algebraicFromRadical({ radicand: denSimplified.radicand, index: 2n })
										)
									: ALGEBRAIC_ONE;
							// If division fails, this optimization is not applicable
							// TypeScript: denRadicalCoeff is guaranteed non-null due to ALGEBRAIC_ONE fallback
							// In practice, divAlgebraic(1, sqrt(n)) should always succeed
							const radicalCoeff = mulAlgebraic(
								algebraicFromRadical({ radicand: numSimplified.radicand, index: 2n }),
								denRadicalCoeff ?? ALGEBRAIC_ONE
							);
							const radicalTerm: NormalTerm = {
								coefficient: radicalCoeff,
								monomial: EMPTY_MONOMIAL
							};
							remainingForm = normalFormFromPolynomial(polynomialFromTerm(radicalTerm));
						} else if (!hasRemainingCoeff && hasUngroupedMonomial) {
							// Only symbolic remaining: monomial^{1/2}
							const sortedRemaining = sortSymbolicFactors(ungrouped);
							// Convert each factor: x^n → x^{n/2}
							const halfPowFactors = sortedRemaining.map((f) =>
								symbolicFactor(f.base, { n: f.exponent.n, d: f.exponent.d * 2n })
							);
							const remainingTerm: NormalTerm = {
								coefficient: ALGEBRAIC_ONE,
								monomial: halfPowFactors
							};
							remainingForm = normalFormFromPolynomial(polynomialFromTerm(remainingTerm));
						} else {
							// Both numeric and symbolic remaining
							// Build √(numRadicand/denRadicand) * monomial^{1/2}
							const denRadicalCoeff2 =
								denSimplified.radicand !== 1n
									? divAlgebraic(
											ALGEBRAIC_ONE,
											algebraicFromRadical({ radicand: denSimplified.radicand, index: 2n })
										)
									: ALGEBRAIC_ONE;
							// In practice, divAlgebraic(1, sqrt(n)) should always succeed
							const radicalCoeff = mulAlgebraic(
								algebraicFromRadical({ radicand: numSimplified.radicand, index: 2n }),
								denRadicalCoeff2 ?? ALGEBRAIC_ONE
							);
							const sortedRemaining = sortSymbolicFactors(ungrouped);
							const halfPowFactors = sortedRemaining.map((f) =>
								symbolicFactor(f.base, { n: f.exponent.n, d: f.exponent.d * 2n })
							);
							const remainingTerm: NormalTerm = {
								coefficient: radicalCoeff,
								monomial: halfPowFactors
							};
							remainingForm = normalFormFromPolynomial(polynomialFromTerm(remainingTerm));
						}

						// Combine: extracted * √(remaining)
						// Check if abs is needed: only skip abs if the extracted variable
						// also appears in remaining factors (implying domain restriction)
						// E.g., √(x³) = x√x (x in remaining implies x ≥ 0, so no abs)
						// E.g., √(4x²y) = 2|x|√y (only y in remaining, x can be negative)
						let finalExtracted: NormalForm;
						if (hasOddExtractedExponent && sortedExtracted.length > 0) {
							// Check if all extracted variables with odd exponents appear in remaining
							// Une lettre du groupe ne dit pas son signe : √(x³y) = |x|√(xy)
							const remainingBases = new Set(ungrouped.map((f) => f.base));
							const needsAbs = sortedExtracted.some(
								(f) => f.exponent.n % 2n === 1n && !remainingBases.has(f.base)
							);

							if (needsAbs) {
								// Build coefficient × |monomial|
								const monomialTerm: NormalTerm = {
									coefficient: ALGEBRAIC_ONE,
									monomial: sortedExtracted
								};
								const monomialForm = normalFormFromPolynomial(polynomialFromTerm(monomialTerm));
								const monomialNode = denormalize(monomialForm);
								const absNode: MathNode = {
									type: 'function',
									name: 'abs',
									args: [monomialNode]
								};
								const absForm = normalizeNode(absNode, ctx);
								finalExtracted = mulNormalForms(
									normalFormFromPolynomial(
										polynomialFromTerm({ coefficient: extractedCoeff, monomial: EMPTY_MONOMIAL })
									),
									absForm
								);
							} else {
								finalExtracted = extractedForm;
							}
						} else {
							finalExtracted = extractedForm;
						}
						const groupNode = groupedLetters
							? denormalizeMonomial(sortSymbolicFactors(letterGroup))
							: null;
						const groupForm =
							groupNode === null ? ONE_NORMAL_FORM : normalizeSqrt(func('sqrt', [groupNode]), ctx);
						const result = mulNormalForms(mulNormalForms(finalExtracted, remainingForm), groupForm);
						recordNormalizationStep(ctx, 'sqrt-extract-perfect-square', node, result, 'summarized');
						return result;
					}
				}
			}
		}
	}

	// B5. √(a² ± 2ab + b²) = |a ± b| — perfect square trinomial
	// For expressions like √(x² + 2x + 1) → |x + 1|
	{
		const argForm = normalizeNode(arg, ctx);

		// Check if it's a 3-term polynomial (not a fraction)
		if (
			argForm.denominator.length === 1 &&
			isOnePolynomial(argForm.denominator) &&
			argForm.numerator.length === 3
		) {
			const factored = tryFactorPerfectSquareTrinomial(argForm.numerator, ctx);
			if (factored !== null) {
				// Wrap in absolute value: √((a±b)²) = |a±b|
				const factoredNode = denormalize(factored);
				const absNode: MathNode = {
					type: 'function',
					name: 'abs',
					args: [factoredNode]
				};
				const result = normalizeNode(absNode, ctx);
				recordNormalizationStep(ctx, 'sqrt-perfect-square-trinomial', node, result, 'summarized');
				return result;
			}
		}
	}

	// B6. √(expression) = (expression)^{1/2}
	// Unwrap delimiter if present, then create fractional power
	const baseExpr = arg.type === 'delimiter' ? arg.content : arg;
	const term = termFromSymbolicFactor(baseExpr, { n: 1n, d: 2n });
	const result = normalFormFromPolynomial(polynomialFromTerm(term));
	recordNormalizationStep(ctx, 'sqrt-to-half-power', node, result, 'detailed');
	return result;
}

/** `cbrt(a)` → `\sqrt[3]{a}` ; `root(a, n)`, n entier littéral ≥ 2 → `\sqrt[n]{a}`. */
function namedRootAsSqrt(
	node: MathNode & { type: 'function' }
): (MathNode & { type: 'function' }) | null {
	if (node.power !== undefined) return null;
	if (node.name === 'cbrt' && node.args.length === 1) {
		return { type: 'function', name: 'sqrt', args: [node.args[0]], base: number('3') };
	}
	if (node.name === 'root' && node.args.length === 2) {
		const index = node.args[1];
		if (index.type === 'number' && /^\d+$/.test(index.value) && Number(index.value) >= 2) {
			return { type: 'function', name: 'sqrt', args: [node.args[0]], base: index };
		}
	}
	return null;
}

/**
 * Normalizes a function call.
 * Arguments are normalized first to ensure canonical representation.
 */
function normalizeFunction(
	node: MathNode & { type: 'function' },
	ctx?: NormalizeContext
): NormalForm {
	const { name } = node;

	// 1. Une fonction élevée à une puissance — nœud `function` avec `power`,
	//    forme produite par les parseurs pour `\sin^2(x)` — a la même forme
	//    normale que `superscript(sin(x), 2)`. On la réécrit ainsi AVANT tout le
	//    reste : une seule forme, et l'exposant est porté par le facteur, donc
	//    sin²(x)·sin(x) → sin³(x). Sans ce pas, les deux écritures avaient deux
	//    hash (`^N(2)` contre `^2`) et n'étaient pas « équivalentes ».
	//    Exception : `f^{-1}` sur une fonction nommée est la notation de la
	//    réciproque (`\sin^{-1}` = arcsin), pas `1/f` — on la laisse opaque.
	if (node.power !== undefined && !isInverseNotation(node.power)) {
		const { power, ...withoutPower } = node;
		return normalizeNode({ type: 'superscript', base: withoutPower, superscript: power }, ctx);
	}

	// 1b. `\cos^{-1}(x)` a la forme normale de `arccos(x)` (même réciproque,
	//     deux écritures). Les autres `f^{-1}` (`\ln^{-1}`…) restent opaques :
	//     on n'invente pas de réciproque.
	const reciprocal = inverseNotationAsFunction(node);
	if (reciprocal !== null && reciprocal.name !== name) {
		return normalizeNode(reciprocal, ctx);
	}

	// 2. Handle sqrt specially (before canonicalization to detect √(a×a))
	if (name === 'sqrt' && node.args.length === 1) {
		return normalizeSqrt(node, ctx);
	}

	// 2b. `cbrt(a)` et `root(a, n)` — écritures que rend `denormalize` (une
	//     primitive ¾x·cbrt(x)) — ont la forme normale de `\sqrt[n]{a}` : sans
	//     ce pas, cbrt(−8) restait opaque (∫_{−8}^{1} x^{1/3} dx rendait
	//     ¾cbrt(1) + 6cbrt(−8) au lieu de −45/4).
	const asRoot = namedRootAsSqrt(node);
	if (asRoot !== null) return normalizeSqrt(asRoot, ctx);

	// 3. Canonicalize arguments for other functions
	// Exposant : ln(k·u) y reste entier (V447). Découpé, e^{½ ln(2x)} deviendrait
	// √2·x^{1/2}, que rien ne relie à √(2x) ; les bases, elles, gardent `ctx`.
	const argCtx =
		name === 'exp' && ctx?.splitLogNumericFactors ? { ...ctx, splitLogNumericFactors: false } : ctx;
	const canonicalNode = canonicalizeFunctionNode(node, argCtx);
	const canonicalArgs = canonicalNode.args;

	// 4. Handle trigonometric functions
	if ((name === 'sin' || name === 'cos' || name === 'tan') && canonicalArgs.length === 1) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Check for argument = k*π
		const piCoeff = getPiCoefficient(argForm);
		if (piCoeff !== null) {
			const result =
				name === 'sin'
					? getSineValue(piCoeff)
					: name === 'cos'
						? getCosineValue(piCoeff)
						: getTangentValue(piCoeff);
			if (result !== null) {
				// Record trig known value step
				recordNormalizationStep(ctx, 'trig-known-value', node, result, 'summarized');
				return result;
			}
		}

		// Also check for arg = 0 (sin(0) = 0, cos(0) = 1, tan(0) = 0)
		if (isZeroNormalForm(argForm)) {
			if (name === 'sin' || name === 'tan') {
				recordNormalizationStep(ctx, 'trig-known-value', node, ZERO_NORMAL_FORM, 'summarized');
				return ZERO_NORMAL_FORM;
			}
			if (name === 'cos') {
				recordNormalizationStep(ctx, 'trig-known-value', node, ONE_NORMAL_FORM, 'summarized');
				return ONE_NORMAL_FORM;
			}
		}

		// sin(arccos t) = √(1 − t²), cos(arctan t) = 1/√(1 + t²)… pour t rationnel
		const inverseResult = reduceTrigOfInverseTrig(argForm, name, ctx);
		if (inverseResult !== null) {
			recordNormalizationStep(ctx, 'trig-known-value', node, inverseResult, 'summarized');
			return inverseResult;
		}

		// Apply π-shift reduction: sin(x+π) = -sin(x), cos(x+π/2) = -sin(x), etc.
		const piShiftResult = applyTrigPiShift(argForm, name, node, ctx);
		if (piShiftResult !== null) return piShiftResult;

		// Apply parity rules: cos(-x) = cos(x), sin(-x) = -sin(x), tan(-x) = -tan(x)
		const parityResult = applyFunctionParity(argForm, name, canonicalNode, node, ctx);
		if (parityResult !== null) return parityResult;

		return normalizeOpaqueNode(canonicalNode);
	}

	// 4b. Handle secondary trigonometric functions (sec, csc, cot)
	const secondaryTrigFunctions = ['sec', 'csc', 'cot'];
	if (secondaryTrigFunctions.includes(name) && canonicalArgs.length === 1) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Apply parity rules: sec(-x) = sec(x), csc(-x) = -csc(x), cot(-x) = -cot(x)
		const parityResult2 = applyFunctionParity(argForm, name, canonicalNode, node, ctx);
		if (parityResult2 !== null) return parityResult2;

		return normalizeOpaqueNode(canonicalNode);
	}

	// 5. Handle logarithms
	if ((name === 'ln' || name === 'log') && canonicalArgs.length === 1) {
		const arg = canonicalArgs[0];

		// ln(exp(x)) = x — check BEFORE normalizing to avoid unnecessary work
		if (name === 'ln' && arg.type === 'function' && arg.name === 'exp' && arg.args.length === 1) {
			const result = normalizeNode(arg.args[0], ctx);
			// Record ln-exp-inverse step
			recordNormalizationStep(ctx, 'ln-exp-inverse', node, result, 'summarized');
			return result;
		}

		// log(base^x) = x — inverse rule, check BEFORE normalizing
		if (name === 'log' && arg.type === 'superscript') {
			const expBase = arg.base;
			const logBase = canonicalNode.base;
			const numericLogBase = getNumericBase(logBase);

			// Check if exp base matches log base (numeric case)
			if (numericLogBase !== null && expBase.type === 'number' && /^\d+$/.test(expBase.value)) {
				const expBaseVal = BigInt(expBase.value);
				if (expBaseVal === numericLogBase) {
					const result = normalizeNode(arg.superscript, ctx);
					recordNormalizationStep(ctx, 'log-simplify', node, result, 'summarized');
					return result; // log_b(b^x) = x
				}
			}

			// For symbolic bases: log_b(b^x) = x via hash comparison
			if (logBase && hashMathNode(expBase) === hashMathNode(logBase)) {
				const result = normalizeNode(arg.superscript, ctx);
				recordNormalizationStep(ctx, 'log-simplify', node, result, 'summarized');
				return result;
			}
		}

		const argForm = normalizeNode(arg, ctx);

		// ln(1) = 0, log(1) = 0
		if (isIntegerValue(argForm, 1n)) {
			recordNormalizationStep(ctx, 'ln-one', node, ZERO_NORMAL_FORM, 'detailed');
			return ZERO_NORMAL_FORM;
		}

		// ln(e) = 1
		if (name === 'ln' && isEulerNumber(argForm)) {
			recordNormalizationStep(ctx, 'ln-e', node, ONE_NORMAL_FORM, 'detailed');
			return ONE_NORMAL_FORM;
		}

		// === LN EXPANSION ===
		if (name === 'ln') {
			// ln(n) where n is integer > 1 → expand via prime factorization
			const intVal = extractPositiveInteger(argForm);
			if (intVal !== null && intVal > 1n && intVal <= FACTORIZATION_LIMIT) {
				return expandLogInteger(intVal, 'ln');
			}

			// ln(n/d) where n/d is a positive rational → expand as ln(n) - ln(d)
			const ratVal = extractPositiveRational(argForm);
			if (ratVal !== null && ratVal.n <= FACTORIZATION_LIMIT && ratVal.d <= FACTORIZATION_LIMIT) {
				return expandLogRational(ratVal.n, ratVal.d, 'ln');
			}

			// ln(k·u) = ln(k) + ln(u), k nombre > 0 (avant le carré : 2x² + 4x + 2)
			const numericFactor = ctx?.splitLogNumericFactors
				? logArgumentNumericFactor(argForm, ctx)
				: null;
			if (numericFactor !== null) {
				return expandLogNumericFactor(numericFactor, 'ln', undefined, ctx);
			}

			// ln(a² ± 2ab + b²) = 2·ln|a ± b|
			const squareBase = perfectSquareTrinomialBase(argForm, ctx);
			if (squareBase !== null) {
				return expandLogPower(
					{ base: squareBase, exponent: { n: 2n, d: 1n } },
					'ln',
					undefined,
					ctx
				);
			}

			// ln(x^n) = n·ln(x) — but only if exponent != 1
			const powerInfo = extractSimplePower(argForm);
			if (powerInfo && !isOneRational(powerInfo.exponent)) {
				return expandLogPower(powerInfo, 'ln', undefined, ctx);
			}

			// ln(a·b·c) = ln(a) + ln(b) + ln(c)
			const factors = extractProductFactors(argForm);
			if (factors.length > 1) {
				return expandLogProduct(factors, 'ln', undefined, ctx);
			}

			// ln(a/b) = ln(a) - ln(b)
			if (!isOnePolynomial(argForm.denominator)) {
				return expandLogDivision(argForm, 'ln', undefined, ctx);
			}
		}

		// === LOG EXPANSION ===
		if (name === 'log') {
			const logBase = canonicalNode.base;

			// log(10) = 1 (base 10) - check before expansion
			if (isIntegerValue(argForm, 10n)) {
				if (!logBase || (logBase.type === 'number' && logBase.value === '10')) {
					return ONE_NORMAL_FORM;
				}
			}

			// log_b(b) = 1 - check before expansion
			if (logBase) {
				const baseForm = normalizeNode(logBase);
				if (argForm.hash === baseForm.hash) return ONE_NORMAL_FORM;
			}

			// log(n) where n is integer > 1 → check perfect power of base OR expand via prime factorization
			const intVal = extractPositiveInteger(argForm);
			if (intVal !== null && intVal > 1n && intVal <= FACTORIZATION_LIMIT) {
				return expandLogInteger(intVal, 'log', logBase);
			}

			// log(n/d) where n/d is a positive rational → expand as log(n) - log(d)
			const ratVal = extractPositiveRational(argForm);
			if (ratVal !== null && ratVal.n <= FACTORIZATION_LIMIT && ratVal.d <= FACTORIZATION_LIMIT) {
				return expandLogRational(ratVal.n, ratVal.d, 'log', logBase);
			}

			// log(k·u) = log(k) + log(u), k nombre > 0 (avant le carré : 2x² + 4x + 2)
			const numericFactor = ctx?.splitLogNumericFactors
				? logArgumentNumericFactor(argForm, ctx)
				: null;
			if (numericFactor !== null) {
				return expandLogNumericFactor(numericFactor, 'log', logBase, ctx);
			}

			// log(a² ± 2ab + b²) = 2·log|a ± b|
			const squareBase = perfectSquareTrinomialBase(argForm, ctx);
			if (squareBase !== null) {
				return expandLogPower(
					{ base: squareBase, exponent: { n: 2n, d: 1n } },
					'log',
					logBase,
					ctx
				);
			}

			// log(x^n) = n·log(x) — but only if exponent != 1
			const powerInfo = extractSimplePower(argForm);
			if (powerInfo && !isOneRational(powerInfo.exponent)) {
				return expandLogPower(powerInfo, 'log', logBase, ctx);
			}

			// log(a·b·c) = log(a) + log(b) + log(c)
			const factors = extractProductFactors(argForm);
			if (factors.length > 1) {
				return expandLogProduct(factors, 'log', logBase, ctx);
			}

			// log(a/b) = log(a) - log(b)
			if (!isOnePolynomial(argForm.denominator)) {
				return expandLogDivision(argForm, 'log', logBase, ctx);
			}
		}

		return normalizeOpaqueNode(canonicalNode);
	}

	// 6. Handle exponentials
	if (name === 'exp' && node.args.length === 1) {
		// exp(ln(x)) = x — check ORIGINAL arg BEFORE canonicalization to avoid ln expansion
		const originalArg = node.args[0];
		if (
			originalArg.type === 'function' &&
			originalArg.name === 'ln' &&
			originalArg.args.length === 1 &&
			!isNonPositiveConstant(originalArg.args[0])
		) {
			const result = normalizeNode(originalArg.args[0], ctx);
			// Record exp-ln-inverse step
			recordNormalizationStep(ctx, 'exp-ln-inverse', node, result, 'summarized');
			return result;
		}

		const arg = canonicalArgs[0];
		const argForm = normalizeNode(arg, argCtx);

		// exp(0) = 1 (use isZeroNormalForm to handle both ZERO_NORMAL_FORM and explicit 0)
		if (isZeroNormalForm(argForm)) {
			recordNormalizationStep(ctx, 'exp-zero', node, ONE_NORMAL_FORM, 'detailed');
			return ONE_NORMAL_FORM;
		}

		// exp(1) = e
		if (isIntegerValue(argForm, 1n)) {
			const eForm = normalizeNode({ type: 'constant', constant: 'euler' }, ctx);
			recordNormalizationStep(ctx, 'exp-one', node, eForm, 'detailed');
			return eForm;
		}

		// Partial extraction of ln terms: exp(Σ aᵢ·ln(xᵢ) + remainder) = Π xᵢ^aᵢ · exp(remainder)
		const { lnTerms, remainder } = extractPartialLinearCombinationOfLn(argForm);

		if (lnTerms.length > 0) {
			// Build product: Π xᵢ^aᵢ
			let result = ONE_NORMAL_FORM;
			for (const { base, coeff } of lnTerms) {
				const powerNode = buildPowerNode(base, coeff);
				const powerForm = normalizeNode(powerNode, ctx);
				result = mulNormalForms(result, powerForm);
			}

			// If there's a non-zero remainder, multiply by exp(remainder)
			if (!isZeroNormalForm(remainder)) {
				const remainderNode = denormalize(remainder);
				const expRemainderNode: MathNode = { type: 'function', name: 'exp', args: [remainderNode] };
				// Recursively normalize exp(remainder) - this handles exp(0)=1, exp(1)=e, etc.
				const expRemainderForm = normalizeNode(expRemainderNode, ctx);
				result = mulNormalForms(result, expRemainderForm);
			}

			// Record exp-ln-inverse for partial extraction
			recordNormalizationStep(ctx, 'exp-ln-inverse', node, result, 'summarized');
			return result;
		}

		// === EXP COMBINATION APPROACH ===
		// No ln terms to extract - treat exp as opaque.
		// Canonical form: exp(polynomial)
		// Combination happens in:
		// - mulNormalForms: exp(a)·exp(b) → exp(a+b)
		// - combineExpAcrossFraction: exp(a)/exp(b) → exp(a-b)
		// - powNormalForm: exp(a)^n → exp(n·a)

		return normalizeOpaqueNode(canonicalNode);
	}

	// 7. Handle hyperbolic functions (sinh, cosh, tanh, etc.)
	const hyperbolicFunctions = ['sinh', 'cosh', 'tanh', 'coth', 'sech', 'csch'];
	if (hyperbolicFunctions.includes(name) && canonicalArgs.length === 1) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Apply parity rules: cosh(-x) = cosh(x), sinh(-x) = -sinh(x), etc.
		const parityResult3 = applyFunctionParity(argForm, name, canonicalNode, node, ctx);
		if (parityResult3 !== null) return parityResult3;

		return normalizeOpaqueNode(canonicalNode);
	}

	// 8. Handle inverse trigonometric functions (arcsin, arccos, arctan, etc.)
	const inverseTrigFunctions = ['arcsin', 'arccos', 'arctan', 'arcsinh', 'arctanh'];
	if (inverseTrigFunctions.includes(name) && canonicalArgs.length === 1) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Try special values: arcsin(1/2) = π/6, arccos(√2/2) = π/4, etc.
		let specialValue: NormalForm | null = null;
		if (name === 'arcsin') specialValue = getArcSineValue(argForm);
		else if (name === 'arccos') specialValue = getArcCosineValue(argForm);
		else if (name === 'arctan') specialValue = getArcTangentValue(argForm);

		if (specialValue !== null) {
			recordNormalizationStep(ctx, 'inverse-trig-special-value', node, specialValue, 'summarized');
			return specialValue;
		}

		// Apply parity rules: arcsin(-x) = -arcsin(x), arctan(-x) = -arctan(x)
		const parityResult4 = applyFunctionParity(argForm, name, canonicalNode, node, ctx);
		if (parityResult4 !== null) return parityResult4;

		return normalizeOpaqueNode(canonicalNode);
	}

	// 9. Handle absolute value function (abs)
	if (name === 'abs' && canonicalArgs.length === 1) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Try exact rational computation first (preferred for precision)
		const rationalArg = extractPureRational(argForm);
		if (rationalArg !== null) {
			const result = normalFormFromRational(absRational(rationalArg));
			recordNormalizationStep(ctx, 'abs-function', node, result, 'summarized');
			return result;
		}

		// Fall back to numeric evaluation (handles radicals, opaque functions like sin(1), etc.)
		try {
			const argNode = denormalize(argForm);
			const numericArg = evaluateNodeToApproximatedNumber(argNode);
			if (Number.isFinite(numericArg)) {
				const resultValue = Math.abs(numericArg);
				// Un entier : seulement s'il est exact, pas un flottant arrondi (`|e^40|`, V397)
				if (Number.isInteger(resultValue) && exactRationalOrNull(argNode) !== null) {
					const result = normalFormFromRational(fromInteger(BigInt(resultValue)));
					recordNormalizationStep(ctx, 'abs-function', node, result, 'summarized');
					return result;
				} else {
					// For non-integer results like abs(√2), re-normalize the absolute value
					// Since we're dealing with numeric evaluation, the result is positive
					// Re-normalize the argument - if it was negative, negate it
					if (numericArg < 0) {
						const negatedForm = negNormalForm(argForm);
						recordNormalizationStep(ctx, 'abs-function', node, negatedForm, 'summarized');
						return negatedForm;
					} else {
						recordNormalizationStep(ctx, 'abs-function', node, argForm, 'summarized');
						return argForm;
					}
				}
			}
		} catch {
			// Evaluation failed (free variables, etc.) - try symbolic parity
		}

		// ||x|| → |x| (idempotence): if the argument is itself an abs call, return it
		const canonicalArg0 = canonicalArgs[0];
		if (canonicalArg0.type === 'function' && canonicalArg0.name === 'abs') {
			recordNormalizationStep(ctx, 'abs-idempotent', node, argForm, 'summarized');
			return argForm;
		}

		// |u| → u quand l'énoncé déclare u ≥ 0 (ADR 0012) : `|x| ≡ x` et, par
		// `√(x²) = |x|`, `√(x²) ≡ x`. Le contexte n'est posé que par
		// `areEquivalent` : chemin de la comparaison seul.
		if (ctx?.assumptions) {
			const unsigned = stripOpposites(canonicalArg0);
			if (ctx.assumptions.isNonNegative(unsigned.node)) {
				// |−u| = |u| = u : un nombre impair de signes moins se retire
				return unsigned.negated ? negNormalForm(argForm) : argForm;
			}
		}

		// |x^n| → x^n when n is a literal positive even integer
		// Check original argument (before canonicalization) to preserve superscript structure
		const originalAbsArg = node.args[0];
		if (originalAbsArg.type === 'superscript') {
			const exp = getNonNegativeIntExponent(originalAbsArg.superscript);
			if (exp !== null && exp > 0 && exp % 2 === 0) {
				recordNormalizationStep(ctx, 'abs-even-power', node, argForm, 'summarized');
				return argForm;
			}
		}

		// Apply parity rule: abs(-x) = abs(x)
		const parityResult5 = applyFunctionParity(argForm, name, canonicalNode, node, ctx);
		if (parityResult5 !== null) return parityResult5;

		// |u| = |−u| quand u a des termes des deux signes : `|3 − x|` ≡ `|x − 3|`
		const oppositeResult = absOfMixedSignArgument(argForm, canonicalNode, node, ctx);
		if (oppositeResult !== null) return oppositeResult;

		// Contains variables or evaluation failed - treat as opaque
		return normalizeOpaqueNode(canonicalNode);
	}

	// 10. Handle rounding functions (floor, ceil, round)
	if ((name === 'floor' || name === 'ceil' || name === 'round') && canonicalArgs.length === 1) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Try exact rational computation first (preferred for precision)
		const rationalArg = extractPureRational(argForm);
		if (rationalArg !== null) {
			let resultValue: bigint;
			switch (name) {
				case 'floor':
					resultValue = floorRational(rationalArg);
					break;
				case 'ceil':
					resultValue = ceilRational(rationalArg);
					break;
				case 'round':
					resultValue = roundRational(rationalArg);
					break;
			}
			const result = normalFormFromRational(fromInteger(resultValue));
			recordNormalizationStep(ctx, 'rounding-function', node, result, 'summarized');
			return result;
		}

		// Une valeur garantie (radicaux, π, fonctions comme sin(1)) : l'encadrement tranche la
		// partie entière, jamais le flottant (V173 : `floor(e^40)`, `floor(1 − π·10^{-20})`) ;
		// à cheval sur un entier, la fonction reste écrite (la valeur approchée la refuse)
		try {
			const sure = sureIntegerPart(name, denormalize(argForm));
			if (sure === 'undecided') return normalizeOpaqueNode(canonicalNode);
			if (sure !== null) {
				const result = normalFormFromRational(fromInteger(sure));
				recordNormalizationStep(ctx, 'rounding-function', node, result, 'summarized');
				return result;
			}
		} catch {
			// Arbre que l'évaluation ne lit pas : le chemin d'avant
		}

		// Fall back to numeric evaluation (fonctions que l'encadrement ne connaît pas)
		try {
			const argNode = denormalize(argForm);
			const numericArg = evaluateNodeToApproximatedNumber(argNode);
			if (Number.isFinite(numericArg)) {
				let resultValue: number;
				switch (name) {
					case 'floor':
						resultValue = Math.floor(numericArg);
						break;
					case 'ceil':
						resultValue = Math.ceil(numericArg);
						break;
					case 'round':
						resultValue = roundHalfAwayFromZero(numericArg);
						break;
				}
				const result = normalFormFromRational(fromInteger(BigInt(resultValue)));
				recordNormalizationStep(ctx, 'rounding-function', node, result, 'summarized');
				return result;
			}
		} catch {
			// Evaluation failed (free variables, etc.) - treat as opaque
		}

		// Contains variables or evaluation failed - treat as opaque
		return normalizeOpaqueNode(canonicalNode);
	}

	// 10 bis. Factorielle et coefficient binomial (`6!`, `\binom{10}{3}`, `\frac{30!}{3!27!}`) :
	// calculés en entiers EXACTS (BigInt) quand les arguments sont des entiers, n naturel.
	// Borne sur n, pas sur le résultat : la forme normale garde des rationnels BigInt
	// (`30!` dépasse 2⁵³ mais `\frac{30!}{3!27!}` vaut 4060). Au-delà — ou `n!`, `(1/2)!` —
	// le nœud reste opaque, jamais une erreur.
	if (
		(name === 'factorial' && canonicalArgs.length === 1) ||
		(name === 'binom' && canonicalArgs.length === 2)
	) {
		const integers = canonicalArgs.map((arg) => integerOfForm(normalizeNode(arg, ctx)));
		const [top, bottom] = integers;
		if (top !== null && top >= 0n && top <= MAX_COMBINATORIAL_ARGUMENT) {
			const value =
				name === 'factorial'
					? exactFactorial(top, false)
					: bottom !== null
						? exactBinomial(top, bottom, false)
						: null;
			if (value !== null) {
				const result = normalFormFromRational(fromInteger(value));
				recordNormalizationStep(ctx, 'combinatorial-function', node, result, 'summarized');
				return result;
			}
		}
		return normalizeOpaqueNode(canonicalNode);
	}

	// 11. Complex number functions: Re, Im, conj, cabs
	if (
		(name === 'Re' || name === 'Im' || name === 'conj' || name === 'cabs') &&
		canonicalArgs.length === 1
	) {
		const argForm = normalizeNode(canonicalArgs[0], ctx);

		// Extract real and imaginary parts from the normalized form
		const { realPart, imagPart } = extractComplexParts(argForm);

		if (realPart !== null && imagPart !== null) {
			// Re(a + bi) = a
			if (name === 'Re') {
				const result = realPart;
				recordNormalizationStep(ctx, 'complex-re', node, result, 'summarized');
				return result;
			}

			// Im(a + bi) = b
			if (name === 'Im') {
				const result = imagPart;
				recordNormalizationStep(ctx, 'complex-im', node, result, 'summarized');
				return result;
			}

			// conj(a + bi) = a - bi
			if (name === 'conj') {
				const negImagPart = negNormalForm(imagPart);
				// Create a - bi by combining realPart + (-b)*i
				const result = addNormalFormsWithImaginary(realPart, negImagPart);
				recordNormalizationStep(ctx, 'complex-conj', node, result, 'summarized');
				return result;
			}

			// cabs(a + bi) = √(a² + b²)
			if (name === 'cabs') {
				// For pure real numbers, cabs reduces to abs
				if (isZeroNormalForm(imagPart)) {
					// cabs(a) = |a| for real a
					const absResult = computeAbsoluteValue(realPart, node, ctx);
					if (absResult !== null) {
						return absResult;
					}
				}

				// Compute a² + b²
				const aSquared = mulNormalForms(realPart, realPart);
				const bSquared = mulNormalForms(imagPart, imagPart);
				const sumSquares = addNormalForms(aSquared, bSquared);

				// Check if result is a perfect square (rational with perfect square numerator/denominator)
				const rationalSum = extractPureRational(sumSquares);
				if (rationalSum !== null && rationalSum.n >= 0n) {
					// Try to compute exact sqrt
					const sqrtNum = integerNthRoot(rationalSum.n, 2n);
					const sqrtDen = integerNthRoot(rationalSum.d, 2n);

					if (sqrtNum !== null && sqrtDen !== null) {
						// Perfect square! cabs(3+4i) = 5
						const result = normalFormFromRational(rational(sqrtNum, sqrtDen));
						recordNormalizationStep(ctx, 'complex-cabs', node, result, 'summarized');
						return result;
					}

					// Not a perfect square but rational - return √(sum) as simplified radical
					const simplifiedSqrt = simplifyRadical(rationalSum.n, 2n);
					// √(n/d) = √n / √d = (coefficient * √radicand) / √d
					// We need to handle the denominator too
					const denSqrt = simplifyRadical(rationalSum.d, 2n);
					if (denSqrt.radicand === 1n) {
						// Denominator is a perfect square
						const coeff = rational(simplifiedSqrt.coefficient, denSqrt.coefficient);
						if (simplifiedSqrt.radicand === 1n) {
							// Perfect square overall
							const result = normalFormFromRational(coeff);
							recordNormalizationStep(ctx, 'complex-cabs', node, result, 'summarized');
							return result;
						}
						// Has a radical: coeff * √(radicand)
						const term: NormalTerm = {
							coefficient: {
								terms: [
									{ rational: coeff, radicals: [{ radicand: simplifiedSqrt.radicand, index: 2n }] }
								]
							},
							monomial: EMPTY_MONOMIAL
						};
						const result = normalFormFromPolynomial([term]);
						recordNormalizationStep(ctx, 'complex-cabs', node, result, 'summarized');
						return result;
					}
				}
			}
		}

		// Complex extraction failed or couldn't simplify - treat as opaque
		return normalizeOpaqueNode(canonicalNode);
	}

	// 12. Other functions - opaque with normalized args
	return normalizeOpaqueNode(canonicalNode);
}

/** Au-delà, la racine d'une fraction numérique reste opaque (coût de la factorisation). */
const MAX_RATIONALIZED_RADICAND = 10n ** 12n;

/**
 * Normalizes a node with a symbolic (non-integer) power.
 */
function normalizeSymbolicPower(
	base: MathNode,
	exponent: Rational,
	ctx?: NormalizeContext
): NormalForm {
	// Handle negative integer exponents: base^(-n) = 1/base^n
	if (exponent.n < 0n && exponent.d === 1n) {
		const posExp: Rational = { n: -exponent.n, d: 1n };
		const baseForm = normalizeNode(base, ctx);

		// Create the positive power in denominator
		if (posExp.n === 1n) {
			// base^(-1) = 1/base
			return normalFormFromFraction(ONE_POLYNOMIAL, baseForm.numerator);
		} else {
			// base^(-n) = 1/base^n
			const posIntExp = Number(posExp.n);
			const poweredBase = powNormalForm(baseForm, posIntExp);
			return normalFormFromFraction(ONE_POLYNOMIAL, poweredBase.numerator);
		}
	}

	// Normalize the base first
	const baseForm = normalizeNode(base, ctx);

	// If base is a single variable, we can create a symbolic factor
	if (
		baseForm.numerator.length === 1 &&
		isOnePolynomial(baseForm.denominator) &&
		baseForm.numerator[0].coefficient.terms.length === 1 &&
		baseForm.numerator[0].coefficient.terms[0].radicals.length === 0 &&
		baseForm.numerator[0].coefficient.terms[0].rational.n === 1n &&
		baseForm.numerator[0].coefficient.terms[0].rational.d === 1n &&
		baseForm.numerator[0].monomial.length === 1 &&
		baseForm.numerator[0].monomial[0].exponent.n === 1n &&
		baseForm.numerator[0].monomial[0].exponent.d === 1n
	) {
		// Base is a simple variable: x^(a/b)
		const baseVar = baseForm.numerator[0].monomial[0].base;
		const term = termFromSymbolicFactor(baseVar, exponent);
		return normalFormFromPolynomial(polynomialFromTerm(term));
	}

	// Demi-entier : `b^{n/2}` = `b^k · √b` (et son inverse si n < 0). La racine
	// passe par la voie `sqrt`, qui sait rendre `√2` exact et `√(4x+1)` lisible,
	// au lieu d'un exposant fractionnaire opaque. Base complexe exclue : `√i`
	// n'a pas de sens réel, `i^{1/2}` reste une puissance.
	if (
		exponent.d === 2n &&
		!hasImaginaryTerms(baseForm.numerator) &&
		!hasImaginaryTerms(baseForm.denominator)
	) {
		const absN = exponent.n < 0n ? -exponent.n : exponent.n;
		const k = absN / 2n;
		const sqrtNode: MathNode = { type: 'function', name: 'sqrt', args: [base] };
		const sqrtForm = normalizeNode(sqrtNode, ctx);
		const positive =
			k === 0n ? sqrtForm : mulNormalForms(powNormalForm(baseForm, Number(k)), sqrtForm);
		return exponent.n < 0n ? divNormalForms(ONE_NORMAL_FORM, positive) : positive;
	}

	// Exposant p/q, q ≥ 3, base rationnelle STRICTEMENT positive : la même
	// réduction que le demi-entier, `b^{p/q} = b^k · ᵠ√(b^r)` (k, r : quotient et
	// reste de |p| par q). `∛2⁴ = 2∛2`, `∛2² = ∛4` (comme `∛2 · ∛2`),
	// `(1/5)^{5/4} = (1/5)·∜(1/5)`. Sans ce pas, la valeur restait une puissance
	// opaque `2^{4/3}`, que rien ne réunissait à `∛2` (chantier
	// registre-reference, C10b-2 : ordonnée d'un extremum réduite). Base nulle,
	// négative ou non numérique : rien ne change.
	const splitRoot = splitRationalBaseRoot(baseForm, exponent, ctx);
	if (splitRoot !== null) return splitRoot;

	// Complex base with rational exponent - treat as opaque
	//
	// ⚠️ L'exposant s'écrit en VRAI nœud (fraction, `opposite` si négatif),
	// jamais en nombre `"1/2"`. Ce nombre-là, relu par `getRationalExponent`
	// (`parseFloat("1/2")` = 1), faisait disparaître la puissance : mesuré le
	// 2026-10-02, `simplify((4x+1)^{1/2})` affichait `4x+1` et `2^{1/2}`
	// affichait `2` — une valeur FAUSSE montrée à l'élève. Un `"-1/2"` violait
	// en plus l'invariant « pas de nombre négatif ».
	const powerNode: MathNode = superscript(base, rationalToExponentNode(exponent));

	return normalizeOpaqueNode(powerNode);
}

/**
 * `ⁿ√(u/v) = ⁿ√(u·vⁿ⁻¹)/v` pour une fraction numérique positive non entière
 * et n ≥ 3 : la convention de la racine carrée (`√(1/5) = √5/5`, branche B4 de
 * `normalizeSqrt`) étendue aux indices supérieurs, `∜(1/5) = ∜125/5`. Le
 * radical devient un coefficient algébrique, que l'addition sait réunir :
 * `∜(1/5) − (1/5)∜(1/5) = (4/5)∜(1/5)`. `null` hors de ce cas ou au-delà de
 * `MAX_RATIONALIZED_RADICAND`.
 */
function rationalizeNthRootOfFraction(
	arg: MathNode,
	rootIndex: bigint,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	if (rootIndex > MAX_SPLIT_ROOT_INDEX) return null;
	const value = constantRationalOfForm(normalizeNode(arg, ctx));
	if (value === null || value.n <= 0n || value.d === 1n) return null;
	const radicand = value.n * value.d ** (rootIndex - 1n);
	if (radicand > MAX_RATIONALIZED_RADICAND) return null;
	const root = func('sqrt', [number(radicand.toString())], { base: number(rootIndex.toString()) });
	const inverse = normalFormFromPolynomial(
		polynomialFromTerm(termFromRational(rational(1n, value.d)))
	);
	return mulNormalForms(inverse, normalizeNode(root, ctx));
}

/** Plafonds de `splitRationalBaseRoot`, alignés sur `rules/fractional-power.ts`. */
const MAX_SPLIT_ROOT_INDEX = 12n;
const MAX_SPLIT_ROOT_POWER = 48n;

/**
 * La valeur rationnelle d'une forme normale constante (0 compris), sans
 * radical ni unité imaginaire, sinon `null`.
 */
function constantRationalOfForm(form: NormalForm): Rational | null {
	if (form.numerator.length === 0 && isOnePolynomial(form.denominator)) return ZERO;
	const value = extractPureRational(form);
	if (value === null) return null;
	if (form.numerator[0].coefficient.terms[0].hasImaginaryUnit === true) return null;
	return value;
}

/**
 * `b^{p/q} = b^k · ᵠ√(b^r)` pour une base rationnelle `b > 0` et `q ≥ 3`
 * (k, r : quotient et reste de |p| par q), son inverse si p < 0. La racine
 * passe par `normalizeSqrt`, qui sait extraire les puissances parfaites et
 * rationaliser une fraction. `null` hors de ce cas ou au-delà des plafonds.
 */
function splitRationalBaseRoot(
	baseForm: NormalForm,
	exponent: Rational,
	ctx: NormalizeContext | undefined
): NormalForm | null {
	const absN = exponent.n < 0n ? -exponent.n : exponent.n;
	const g = gcdBigInt(absN, exponent.d);
	const p = absN / g;
	const q = exponent.d / g;
	if (q < 3n || q > MAX_SPLIT_ROOT_INDEX || p > MAX_SPLIT_ROOT_POWER) return null;

	const base = constantRationalOfForm(baseForm);
	if (base === null || base.n <= 0n) return null;

	const k = p / q;
	const r = p % q;
	let positive = k === 0n ? ONE_NORMAL_FORM : powNormalForm(baseForm, Number(k));
	if (r !== 0n) {
		const radicand = powRational(base, Number(r));
		if (radicand.n > MAX_RATIONALIZED_RADICAND || radicand.d > MAX_RATIONALIZED_RADICAND) {
			return null;
		}
		const root = func('sqrt', [rationalToExponentNode(radicand)], {
			base: number(q.toString())
		});
		positive = mulNormalForms(positive, normalizeNode(root, ctx));
	}
	return exponent.n < 0n ? divNormalForms(ONE_NORMAL_FORM, positive) : positive;
}

/**
 * Un rationnel en nœud d'exposant : `n`, `\frac{n}{d}`, ou leur opposé.
 */
function rationalToExponentNode(r: Rational): MathNode {
	const absN = r.n < 0n ? -r.n : r.n;
	const magnitude: MathNode =
		r.d === 1n
			? number(absN.toString())
			: divide(number(absN.toString()), number(r.d.toString()), 'fraction');
	return r.n < 0n ? opposite(magnitude) : magnitude;
}

/**
 * Normalizes an opaque node (treated as a single symbolic factor).
 */
function normalizeOpaqueNode(node: MathNode): NormalForm {
	const term: NormalTerm = {
		coefficient: ALGEBRAIC_ONE,
		monomial: [symbolicFactor(node, ONE)]
	};
	return normalFormFromPolynomial(polynomialFromTerm(term));
}

// =============================================================================
// Normal Form Arithmetic
// =============================================================================

/**
 * Adds two normal forms.
 *
 * (a/b) + (c/d) = (ad + bc) / bd
 */
function addNormalForms(a: NormalForm, b: NormalForm): NormalForm {
	// If denominators are the same (both = 1), just add numerators
	if (isOnePolynomial(a.denominator) && isOnePolynomial(b.denominator)) {
		const sum = addPolynomials(a.numerator, b.numerator);
		return normalFormFromPolynomial(sum);
	}

	// General case: (a/b) + (c/d) = (ad + bc) / bd
	const ad = mulPolynomials(a.numerator, b.denominator);
	const bc = mulPolynomials(b.numerator, a.denominator);
	const numerator = addPolynomials(ad, bc);
	const denominator = mulPolynomials(a.denominator, b.denominator);

	return normalFormFromFraction(numerator, denominator);
}

/**
 * Subtracts two normal forms.
 *
 * (a/b) - (c/d) = (ad - bc) / bd
 */
function subNormalForms(a: NormalForm, b: NormalForm): NormalForm {
	// If denominators are the same (both = 1), just subtract numerators
	if (isOnePolynomial(a.denominator) && isOnePolynomial(b.denominator)) {
		const diff = subPolynomials(a.numerator, b.numerator);
		return normalFormFromPolynomial(diff);
	}

	// General case: (a/b) - (c/d) = (ad - bc) / bd
	const ad = mulPolynomials(a.numerator, b.denominator);
	const bc = mulPolynomials(b.numerator, a.denominator);
	const numerator = subPolynomials(ad, bc);
	const denominator = mulPolynomials(a.denominator, b.denominator);

	return normalFormFromFraction(numerator, denominator);
}

// =============================================================================
// Exp Combination
// =============================================================================

/**
 * Checks if a MathNode is an exp function call.
 */
function isExpFunction(node: MathNode): node is MathNode & { type: 'function'; name: 'exp' } {
	return node.type === 'function' && node.name === 'exp';
}

/**
 * Checks if a MathNode is a sqrt function call.
 */
function isSqrtFunction(node: MathNode): node is MathNode & { type: 'function'; name: 'sqrt' } {
	return node.type === 'function' && node.name === 'sqrt' && node.args.length === 1;
}

/**
 * L'indice d'un radical : 2 par défaut, la valeur de `base` quand elle est un
 * entier ≥ 2, `null` quand l'indice est là mais qu'on ne sait pas le lire.
 *
 * ⚠️ `parseLatex('\sqrt[3]{x}')` rend une fonction nommée `sqrt` avec **un
 * seul argument**, l'indice étant rangé à part dans `base`. Un test de la forme
 * `name === 'sqrt' && args.length === 1` confond donc `∛x` et `√x`. C'est le
 * même angle mort que celui fermé dans `rules/radicals.ts` : ici il faisait
 * diviser l'exposant par 2 au lieu de l'indice, et rendait `true` à
 * `(∛x)² ≡ x` — un faux positif, la seule faute qui compte JUSTE une réponse
 * FAUSSE d'élève.
 */
function radicalIndex(node: MathNode & { type: 'function' }): bigint | null {
	if (node.base === undefined) return 2n;
	const value = getRationalExponent(node.base);
	if (value === null || value.d !== 1n || value.n < 2n) return null;
	return value.n;
}

/**
 * Gets the argument of an exp function.
 */
function getExpArg(node: MathNode & { type: 'function'; name: 'exp' }): MathNode {
	return node.args[0];
}

/**
 * `e`, la constante, EST `exp(1)` — et la machinerie de combinaison ne le
 * voyait pas.
 *
 * `normalize` réécrit `exp(1)` en constante d'Euler, tandis que `exp(2)` reste
 * un nœud fonction. Les facteurs exponentiels d'un monôme n'en retenaient donc
 * qu'un côté sur deux, et seul l'exposant `1` faisait la différence. Mesuré sur
 * `main`, sans aucune lettre `e` en jeu :
 *
 *   exp(x+2)/exp(2) ≡ exp(x)   → true
 *   exp(x+1)/exp(1) ≡ exp(x)   → false
 */
function isExpLikeBase(node: MathNode): boolean {
	return isExpFunction(node) || isEulerConstant(node);
}

/**
 * La constante d'Euler ne se laisse traiter comme une exponentielle QUE s'il y
 * a une vraie exponentielle avec qui se combiner.
 *
 * ⚠️ Sans cette condition, `e²` devenait `exp(2)` dans la forme NORMALE, donc
 * sur le chemin d'écriture, alors que ce module n'a le droit de bouger que la
 * comparaison. Mesuré : `ln(x²+1) − 2 = 0` passait de deux solutions à zéro,
 * le solveur ne reconnaissant plus la forme qu'il attendait. Promouvoir un `e`
 * isolé ne sert à rien de toute façon : il n'a rien à absorber.
 */
function hasRealExpFactor(monomial: readonly import('./types').SymbolicFactor[]): boolean {
	return monomial.some((factor) => isExpFunction(factor.base));
}

/**
 * L'argument d'une base exponentielle, `1` pour la constante d'Euler.
 */
function getExpLikeArg(node: MathNode): MathNode {
	if (isEulerConstant(node)) return number('1');
	return getExpArg(node as MathNode & { type: 'function'; name: 'exp' });
}

/**
 * Le nœud exponentiel d'un argument, sous sa forme **canonique**.
 *
 * `exp(1)` s'écrit `e` partout ailleurs dans la bibliothèque — `types.ts` le
 * dit : « e (Euler's number) is MathConstant('euler'), not a variable ». Une
 * combinaison qui rendrait le nœud fonction produirait une empreinte différente
 * de celle du même nombre écrit directement, et `exp(x+1)/exp(x) ≡ exp(1)`
 * resterait faux après avoir été correctement combiné.
 */
function expNodeFor(argument: MathNode): MathNode {
	if (isNumber(argument) && argument.value === '1') return euler();
	return { type: 'function', name: 'exp', args: [argument] };
}

/**
 * Scales a MathNode by a rational exponent.
 * Returns exp * node where exp is represented as a MathNode.
 */
function scaleNodeByRational(node: MathNode, exp: Rational): MathNode {
	// exp = 1 → just return node
	if (exp.n === 1n && exp.d === 1n) {
		return node;
	}

	// exp = -1 → return -node
	if (exp.n === -1n && exp.d === 1n) {
		return { type: 'opposite', operand: node };
	}

	// exp = 0 → return 0
	if (exp.n === 0n) {
		return { type: 'number', value: '0' };
	}

	// General case: create exp * node
	const expNode: MathNode =
		exp.d === 1n
			? { type: 'number', value: exp.n.toString() }
			: {
					type: 'division',
					numerator: { type: 'number', value: exp.n.toString() },
					denominator: { type: 'number', value: exp.d.toString() },
					displayStyle: 'fraction'
				};

	return { type: 'multiplication', left: expNode, right: node, displayStyle: 'implicit' };
}

/**
 * Combines multiple exp factors in a monomial into a single exp(sum).
 * exp(a)^m * exp(b)^n → exp(m*a + n*b)
 *
 * This ensures canonical form for exponentials:
 * - exp(2) * exp(3) → exp(5)
 * - exp(x) * exp(y) → exp(x+y)
 */
function combineExpInMonomial(
	monomial: readonly import('./types').SymbolicFactor[]
): import('./types').SymbolicFactor[] {
	const expFactors: Array<{ arg: MathNode; exp: Rational }> = [];
	const otherFactors: import('./types').SymbolicFactor[] = [];
	const promoteEuler = hasRealExpFactor(monomial);

	// Separate exp factors from other factors
	for (const factor of monomial) {
		if (isExpFunction(factor.base) || (promoteEuler && isEulerConstant(factor.base))) {
			expFactors.push({ arg: getExpLikeArg(factor.base), exp: factor.exponent });
		} else {
			otherFactors.push(factor);
		}
	}

	// Nothing to do if no exp factors
	if (expFactors.length === 0) {
		return [...monomial];
	}

	// Single exp factor with exponent 1: nothing to transform
	// But exp(x)^n with n ≠ 1 should become exp(n*x)
	if (expFactors.length === 1 && isOne(expFactors[0].exp)) {
		return [...monomial];
	}

	// Combine exp factors: sum of (exponent * argument)
	// Build the sum AST node
	let sumNode: MathNode = scaleNodeByRational(expFactors[0].arg, expFactors[0].exp);

	for (let i = 1; i < expFactors.length; i++) {
		const scaledArg = scaleNodeByRational(expFactors[i].arg, expFactors[i].exp);
		sumNode = { type: 'addition', left: sumNode, right: scaledArg };
	}

	// Normalize the sum to get canonical form (e.g., 2+3 → 5)
	const sumForm = normalizeNode(sumNode);

	// Check if result is zero: exp(0) = 1, so no factor needed
	if (isZeroNormalForm(sumForm)) {
		return sortSymbolicFactors(otherFactors);
	}

	// Convert back to MathNode
	const normalizedSum = denormalize(sumForm);

	// Create the combined exp factor
	const combinedExpNode: MathNode = expNodeFor(normalizedSum);
	otherFactors.push(symbolicFactor(combinedExpNode, ONE));

	return sortSymbolicFactors(otherFactors);
}

/**
 * Checks if a NormalForm represents zero.
 */
function isZeroNormalForm(form: NormalForm): boolean {
	return form.numerator.length === 0 || form.hash === '0';
}

// =============================================================================
// Complex Number Helper Functions
// =============================================================================

/**
 * Extracts real and imaginary parts from a NormalForm.
 *
 * For a complex number a + bi:
 * - realPart contains terms without hasImaginaryUnit
 * - imagPart contains coefficients of terms with hasImaginaryUnit (without the i)
 *
 * Only works for single-term numerator and denominator = 1.
 *
 * @returns { realPart, imagPart } or { null, null } if extraction failed
 */
function extractComplexParts(form: NormalForm): {
	realPart: NormalForm | null;
	imagPart: NormalForm | null;
} {
	// Must have denominator = 1 for clean extraction
	if (!isOnePolynomial(form.denominator)) {
		return { realPart: null, imagPart: null };
	}

	// Must have no symbolic monomial factors (only pure algebraic coefficients)
	for (const term of form.numerator) {
		if (term.monomial.length > 0) {
			return { realPart: null, imagPart: null };
		}
	}

	// Separate real and imaginary algebraic terms
	const realTerms: NormalTerm[] = [];
	const imagTerms: NormalTerm[] = [];

	for (const term of form.numerator) {
		const realAlgTerms: import('./types').AlgebraicTerm[] = [];
		const imagAlgTerms: import('./types').AlgebraicTerm[] = [];

		for (const algTerm of term.coefficient.terms) {
			if (algTerm.hasImaginaryUnit === true) {
				// Imaginary term: extract coefficient without the i
				imagAlgTerms.push({
					rational: algTerm.rational,
					radicals: algTerm.radicals
					// Note: no hasImaginaryUnit here - we're extracting the coefficient
				});
			} else {
				realAlgTerms.push(algTerm);
			}
		}

		if (realAlgTerms.length > 0) {
			realTerms.push({
				coefficient: { terms: realAlgTerms },
				monomial: EMPTY_MONOMIAL
			});
		}
		if (imagAlgTerms.length > 0) {
			imagTerms.push({
				coefficient: { terms: imagAlgTerms },
				monomial: EMPTY_MONOMIAL
			});
		}
	}

	// Combine like terms in each part
	const realPoly = realTerms.length > 0 ? addPolynomials(realTerms, []) : ZERO_POLYNOMIAL;
	const imagPoly = imagTerms.length > 0 ? addPolynomials(imagTerms, []) : ZERO_POLYNOMIAL;

	return {
		realPart: normalFormFromPolynomial(realPoly),
		imagPart: normalFormFromPolynomial(imagPoly)
	};
}

/**
 * Combines a real part with an imaginary part: realPart + imagPart * i
 */
function addNormalFormsWithImaginary(realPart: NormalForm, imagPart: NormalForm): NormalForm {
	// imagPart should be multiplied by i to become the imaginary component
	// Create imagPart * i
	const imagTerms: NormalTerm[] = [];
	for (const term of imagPart.numerator) {
		const newAlgTerms: import('./types').AlgebraicTerm[] = [];
		for (const algTerm of term.coefficient.terms) {
			if (algTerm.hasImaginaryUnit === true) {
				// Already has i: i * i = -1, so negate the coefficient
				newAlgTerms.push({
					rational: negRational(algTerm.rational),
					radicals: algTerm.radicals
					// No hasImaginaryUnit - became real
				});
			} else {
				// Multiply by i
				newAlgTerms.push({
					rational: algTerm.rational,
					radicals: algTerm.radicals,
					hasImaginaryUnit: true
				});
			}
		}
		imagTerms.push({
			coefficient: { terms: newAlgTerms },
			monomial: term.monomial
		});
	}

	const imagForm = normalFormFromFraction(imagTerms, [...imagPart.denominator]);
	return addNormalForms(realPart, imagForm);
}

/**
 * Computes absolute value of a normal form.
 * Returns null if computation is not possible (e.g., contains variables).
 */
function computeAbsoluteValue(
	form: NormalForm,
	originalNode: MathNode,
	ctx?: NormalizeContext
): NormalForm | null {
	// Try exact rational computation first
	const rationalArg = extractPureRational(form);
	if (rationalArg !== null) {
		const result = normalFormFromRational(absRational(rationalArg));
		recordNormalizationStep(ctx, 'abs-function', originalNode, result, 'summarized');
		return result;
	}

	// Try numeric evaluation for radicals
	try {
		const argNode = denormalize(form);
		const numericArg = evaluateNodeToApproximatedNumber(argNode);
		if (Number.isFinite(numericArg)) {
			if (numericArg >= 0) {
				recordNormalizationStep(ctx, 'abs-function', originalNode, form, 'summarized');
				return form;
			} else {
				const result = negNormalForm(form);
				recordNormalizationStep(ctx, 'abs-function', originalNode, result, 'summarized');
				return result;
			}
		}
	} catch {
		// Evaluation failed
	}

	return null;
}

/**
 * Combines exp factors in all terms of a polynomial.
 */
function combineExpInPolynomial(terms: NormalTerm[]): NormalTerm[] {
	let changed = false;
	const result: NormalTerm[] = [];

	for (const term of terms) {
		// Check if monomial needs exp combination:
		// - 2+ exp factors: exp(a) * exp(b) → exp(a+b)
		// - 1 exp factor with exponent ≠ 1: exp(x)^n → exp(n*x)
		const promote = hasRealExpFactor(term.monomial);
		const expFactors = term.monomial.filter(
			(f) => isExpFunction(f.base) || (promote && isEulerConstant(f.base))
		);
		const needsCombination =
			expFactors.length >= 2 || (expFactors.length === 1 && !isOne(expFactors[0].exponent));

		if (needsCombination) {
			const newMonomial = combineExpInMonomial(term.monomial);
			result.push({ coefficient: term.coefficient, monomial: newMonomial });
			changed = true;
		} else {
			result.push(term);
		}
	}

	// Combiner peut rendre deux monômes SEMBLABLES qui ne l'étaient pas :
	// `exp(x)^2` et `exp(2x)` deviennent tous deux `exp(2x)`, `exp(x)·exp(-x)`
	// devient une constante. Sans ce regroupement, la forme n'était plus
	// canonique : `e^x(e^x+1) ≡ e^{2x}+e^x` rendait faux.
	return changed ? collectLikeTerms(result) : terms;
}

/**
 * `P / (c·exp(u)·R)` → `(P·exp(-u)) / (c·R)` quand `P` a plusieurs termes.
 *
 * ⚠️ Seulement si le dénominateur porte une VRAIE exponentielle (nœud `exp`) :
 * comme dans `combineExpInMonomial`, la constante d'Euler isolée n'est pas
 * promue — `(x+1)/e` garde sa forme. Chaque terme est ensuite recombiné par
 * `combineExpInMonomial`, puis les termes devenus semblables regroupés.
 */
function moveDenominatorExpIntoPolynomial(
	numerator: readonly NormalTerm[],
	denTerm: NormalTerm
): { numerator: NormalTerm[]; denominator: NormalTerm[] } {
	if (!hasRealExpFactor(denTerm.monomial)) {
		return { numerator: [...numerator], denominator: [denTerm] };
	}

	const movedFactors: import('./types').SymbolicFactor[] = [];
	const denOtherFactors: import('./types').SymbolicFactor[] = [];
	for (const factor of denTerm.monomial) {
		if (isExpLikeBase(factor.base)) {
			movedFactors.push(symbolicFactor(factor.base, negRational(factor.exponent)));
		} else {
			denOtherFactors.push(factor);
		}
	}

	const newNumerator: NormalTerm[] = numerator.map((term) => ({
		coefficient: term.coefficient,
		// `combineExpInMonomial` rend le monôme tel quel s'il n'a qu'une
		// exponentielle d'exposant 1 : le trier, il vient d'être concaténé.
		monomial: sortSymbolicFactors(combineExpInMonomial([...term.monomial, ...movedFactors]))
	}));

	return {
		numerator: collectLikeTerms(newNumerator),
		denominator: [
			{ coefficient: denTerm.coefficient, monomial: sortSymbolicFactors(denOtherFactors) }
		]
	};
}

/**
 * Combines exp factors across numerator and denominator.
 * exp(a)/exp(b) → exp(a-b)/1
 *
 * This handles cases like exp(5)/exp(2) → exp(3).
 * Works when both numerator and denominator are single terms with exp factors.
 */
function combineExpAcrossFraction(
	numerator: readonly NormalTerm[],
	denominator: readonly NormalTerm[]
): { numerator: NormalTerm[]; denominator: NormalTerm[] } {
	// Numérateur à plusieurs termes, dénominateur monôme : `(x+1)/exp(x)`.
	// Les exponentielles du dénominateur descendent dans CHAQUE terme du
	// numérateur, `(x+1)/exp(x) → x·exp(-x)+exp(-x)`. Sans ce cas, la forme
	// gardait la fraction là où `(x+1)e^{-x}` donne le polynôme : une réponse
	// juste était comptée fausse dès que le facteur devant l'exponentielle
	// était une somme.
	if (numerator.length > 1 && denominator.length === 1) {
		return moveDenominatorExpIntoPolynomial(numerator, denominator[0]);
	}

	// Only handle single-term cases for simplicity
	if (numerator.length !== 1 || denominator.length !== 1) {
		return { numerator: [...numerator], denominator: [...denominator] };
	}

	const numTerm = numerator[0];
	const denTerm = denominator[0];

	// ⚠️ Ici, contrairement à `combineExpInMonomial` et
	// `combineExpInPolynomial`, la promotion de la constante d'Euler n'est PAS
	// conditionnée à la présence d'une vraie exponentielle dans le même monôme :
	// les deux côtés d'une fraction forment un seul geste, et c'est justement
	// `exp(x+1)/exp(1)` qu'il s'agit de réduire — le dénominateur n'y porte
	// qu'une constante. L'asymétrie est donc voulue.
	//
	// Elle a un prix, mesuré et assumé : `exp(x+1)/exp(1)` s'affiche désormais
	// `exp(x)` là où `main` gardait la fraction. C'est le SEUL déplacement
	// exponentiel sur 139 témoins, il est juste, et il est plus court. Les
	// puissances `e^{…}` ne bougent pas (elles ne sont pas des nœuds `exp`) :
	// `e^{x+1}/e` garde sa forme.

	// Collect exp factors from numerator
	const numExpFactors: Array<{ arg: MathNode; exp: Rational }> = [];
	const numOtherFactors: import('./types').SymbolicFactor[] = [];

	for (const factor of numTerm.monomial) {
		if (isExpLikeBase(factor.base)) {
			numExpFactors.push({ arg: getExpLikeArg(factor.base), exp: factor.exponent });
		} else {
			numOtherFactors.push(factor);
		}
	}

	// Collect exp factors from denominator
	const denExpFactors: Array<{ arg: MathNode; exp: Rational }> = [];
	const denOtherFactors: import('./types').SymbolicFactor[] = [];

	for (const factor of denTerm.monomial) {
		if (isExpLikeBase(factor.base)) {
			denExpFactors.push({ arg: getExpLikeArg(factor.base), exp: factor.exponent });
		} else {
			denOtherFactors.push(factor);
		}
	}

	// No combination needed if no exp factors at all.
	// ⚠️ Ni sans VRAIE exponentielle d'un côté ou de l'autre : la constante
	// d'Euler seule n'a rien à absorber. `1/e` devenait `exp(-1)`, et `√e/…`
	// `exp(1/2)` — la solution de `ex = 1` s'affichait `\exp(-1)`, celles de
	// `x² = e` `±\exp(1/2)` au lieu de `±\sqrt{e}`.
	if (!hasRealExpFactor(numTerm.monomial) && !hasRealExpFactor(denTerm.monomial)) {
		return { numerator: [...numerator], denominator: [...denominator] };
	}

	// If only denominator has exp factors (e.g., 1/exp(x) → exp(-x))
	// we still want to combine - this is handled below by the sumNode logic

	// Build combined argument: sum of (num_exp * arg) - sum of (den_exp * arg)
	// Start with numerator exp factors
	let sumNode: MathNode | null = null;

	for (const { arg, exp } of numExpFactors) {
		const scaledArg = scaleNodeByRational(arg, exp);
		if (sumNode === null) {
			sumNode = scaledArg;
		} else {
			sumNode = { type: 'addition', left: sumNode, right: scaledArg };
		}
	}

	// Subtract denominator exp factors (negate the exponents)
	for (const { arg, exp } of denExpFactors) {
		const negExp: Rational = { n: -exp.n, d: exp.d };
		const scaledArg = scaleNodeByRational(arg, negExp);
		if (sumNode === null) {
			sumNode = scaledArg;
		} else {
			sumNode = { type: 'addition', left: sumNode, right: scaledArg };
		}
	}

	if (sumNode === null) {
		return { numerator: [...numerator], denominator: [...denominator] };
	}

	// Normalize the combined argument
	const sumForm = normalizeNode(sumNode);

	// Check if result is zero: exp(0) = 1
	if (isZeroNormalForm(sumForm)) {
		// exp factors cancel out completely
		const newNumTerm: NormalTerm = {
			coefficient: numTerm.coefficient,
			monomial: sortSymbolicFactors(numOtherFactors)
		};
		const newDenTerm: NormalTerm = {
			coefficient: denTerm.coefficient,
			monomial: sortSymbolicFactors(denOtherFactors)
		};
		return {
			numerator: [newNumTerm],
			denominator: [newDenTerm]
		};
	}

	// Create combined exp(sum) and put it in numerator
	const normalizedSum = denormalize(sumForm);
	const combinedExpNode: MathNode = expNodeFor(normalizedSum);

	const newNumMonomial = [...numOtherFactors, symbolicFactor(combinedExpNode, ONE)];
	const newNumTerm: NormalTerm = {
		coefficient: numTerm.coefficient,
		monomial: sortSymbolicFactors(newNumMonomial)
	};

	const newDenTerm: NormalTerm = {
		coefficient: denTerm.coefficient,
		monomial: sortSymbolicFactors(denOtherFactors)
	};

	return {
		numerator: [newNumTerm],
		denominator: [newDenTerm]
	};
}

/**
 * Negates a normal form.
 */
function negNormalForm(a: NormalForm): NormalForm {
	const numerator = negPolynomial(a.numerator);
	return normalFormFromFraction(numerator, [...a.denominator]);
}

/**
 * Multiplies two normal forms.
 *
 * (a/b) * (c/d) = ac / bd
 *
 * Also combines exp factors: exp(a) * exp(b) → exp(a+b)
 */
function mulNormalForms(a: NormalForm, b: NormalForm): NormalForm {
	let numerator = mulPolynomials(a.numerator, b.numerator);
	let denominator = mulPolynomials(a.denominator, b.denominator);

	// Combine exp factors in the result
	numerator = combineExpInPolynomial(numerator);
	denominator = combineExpInPolynomial(denominator);

	return normalFormFromFraction(numerator, denominator);
}

/**
 * Divides two normal forms.
 *
 * (a/b) / (c/d) = ad / bc
 *
 * Also combines exp factors: exp(a) / exp(b) → exp(a-b)
 */
function divNormalForms(a: NormalForm, b: NormalForm): NormalForm {
	// Division by zero check
	if (isZeroPolynomial(b.numerator)) {
		throw new Error('normalize: division by zero');
	}

	let numerator = mulPolynomials(a.numerator, b.denominator);
	let denominator = mulPolynomials(a.denominator, b.numerator);

	// Combine exp factors in the result
	numerator = combineExpInPolynomial(numerator);
	denominator = combineExpInPolynomial(denominator);

	return normalFormFromFraction(numerator, denominator);
}

/**
 * Raises a normal form to a non-negative integer power.
 */
function powNormalForm(a: NormalForm, n: number): NormalForm {
	if (n === 0) {
		return ONE_NORMAL_FORM;
	}

	if (n === 1) {
		return a;
	}

	let numerator = powPolynomial(a.numerator, n);
	let denominator = powPolynomial(a.denominator, n);

	// Combine exp factors: exp(x)^n → exp(n*x)
	numerator = combineExpInPolynomial(numerator);
	denominator = combineExpInPolynomial(denominator);

	return normalFormFromFraction(numerator, denominator);
}

// =============================================================================
// Semantic Expression Checks
// =============================================================================

/**
 * Checks if a MathNode expression evaluates to zero.
 * Uses full normalization for mathematical correctness.
 *
 * @example
 * isZeroExpression(parse("0"))     // true
 * isZeroExpression(parse("x-x"))   // true
 * isZeroExpression(parse("0*x"))   // true
 * isZeroExpression(parse("1"))     // false
 */
export function isZeroExpression(node: MathNode, options?: NormalizeAbortOptions): boolean {
	const abortChecker = makeAbortChecker(options?.signal, options?.timeoutMs);
	try {
		const form = equivalenceForm(node, abortChecker ? { abortChecker } : undefined);
		return form.numerator.length === 0;
	} catch (e) {
		// Conservative on abort: caller cannot prove zero in time.
		// Re-throw any other error to preserve previous behavior (callers may rely
		// on normalize throwing for genuinely undefined expressions).
		if (e instanceof AbortError) return false;
		throw e;
	}
}

/**
 * Checks if a MathNode expression evaluates to one.
 * Uses full normalization for mathematical correctness.
 *
 * @example
 * isOneExpression(parse("1"))      // true
 * isOneExpression(parse("x/x"))    // true (assuming x ≠ 0)
 * isOneExpression(parse("2/2"))    // true
 * isOneExpression(parse("0"))      // false
 */
export function isOneExpression(node: MathNode, options?: NormalizeAbortOptions): boolean {
	const abortChecker = makeAbortChecker(options?.signal, options?.timeoutMs);
	try {
		const form = equivalenceForm(node, abortChecker ? { abortChecker } : undefined);
		return isOnePolynomial(form.numerator) && isOnePolynomial(form.denominator);
	} catch (e) {
		// Conservative on abort: caller cannot prove one in time. Re-throw any
		// other error to preserve previous behavior (see isZeroExpression).
		if (e instanceof AbortError) return false;
		throw e;
	}
}

// =============================================================================
// Normalization with Step Recording (Public API)
// =============================================================================

/**
 * Normalizes a MathNode and records all transformation steps.
 *
 * This is the main API for pedagogical display of normalization.
 *
 * @param node - The MathNode to normalize
 * @param verbosity - Verbosity level for step filtering (default: 'summarized')
 * @returns Object with normalized form and recorded steps
 *
 * @example
 * const { result, steps } = normalizeWithSteps(parseLatex('x + x'), 'summarized');
 * // result: NormalForm for 2x
 * // steps: [{ rule: 'combine-like-terms', before: x+x, after: 2x, ... }]
 */
export function normalizeWithSteps(
	node: MathNode,
	verbosity: Verbosity = 'summarized'
): { result: NormalForm; steps: readonly NormalizationStep[] } {
	const recorder = new StepRecorder();
	const ctx: NormalizeContext = { recorder, verbosity };

	const result = normalize(node, ctx);

	return {
		result,
		steps: recorder.getStepsFiltered(verbosity)
	};
}

/**
 * Simplifies a MathNode and records all transformation steps.
 *
 * Returns a MathNode (via denormalize) instead of NormalForm,
 * convenient for display purposes.
 *
 * @param node - The MathNode to simplify
 * @param verbosity - Verbosity level for step filtering (default: 'summarized')
 * @returns Object with simplified MathNode and recorded steps
 *
 * @example
 * const { result, steps } = simplifyExpressionWithSteps(parseLatex('x + x'));
 * // result: MathNode for 2x
 * // steps: [{ rule: 'combine-like-terms', ... }]
 */
export function simplifyExpressionWithSteps(
	node: MathNode,
	verbosity: Verbosity = 'summarized'
): { result: MathNode; steps: readonly NormalizationStep[] } {
	const { result: form, steps } = normalizeWithSteps(node, verbosity);
	return {
		result: denormalize(form),
		steps
	};
}
