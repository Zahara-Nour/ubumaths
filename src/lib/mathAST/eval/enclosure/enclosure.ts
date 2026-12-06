/**
 * L'encadrement garanti d'une expression numérique : deux nombres binaires qui contiennent
 * TOUJOURS la valeur exacte, chaque opération arrondie vers l'extérieur.
 *
 * Deux usages :
 * - `enclosure` (lot « défauts des grandes fractions », 2026-10-12) : à 256 bits, les seules
 *   opérations (`+ − × ÷`, l'opposé, les parenthèses, une puissance d'exposant entier), pour
 *   trancher une comparaison dont un membre est trop long à calculer exactement
 *   (`cli/bounded-comparison.ts`) ;
 * - `encloseNode` (PR 2 de `ecarts-mathast-refus-valeurs`, V170 à V173) : à la précision demandée,
 *   avec π, e, les racines et les fonctions de la calculatrice (`functions.ts`) — la valeur
 *   approchée garantie (`guaranteed.ts`).
 *
 * ⚠️ Pourquoi pas la valeur approchée du flottant : un membre lu par le flottant puis soustrait
 * d'un nombre presque égal perd toute précision — `(1+1/20000)^{20000}×10^{16} − 27182138745278831
 * < 0` répondait `false` (revue), `ln(1 + 10^{-12})` valait 1,0001 × 10⁻¹² (V170).
 *
 * Ce qui ne s'encadre pas (une variable, une fonction inconnue, hors du domaine) : `null`.
 *
 * @module mathAST/eval/enclosure/enclosure
 */

import type { FunctionNode, MathNode } from '../../types';
import {
	isAddition,
	isDelimiter,
	isDerivativeFunction,
	isDivision,
	isFunction,
	isInverseFunction,
	isMathConstant,
	isMultiplication,
	isNumber,
	isOpposite,
	isPercentage,
	isPositive,
	isSubtraction,
	isSuperscript
} from '../../guards';
import { rewriteFunctionPower } from '../../common/function-power';
import { compare, ONE } from './binary';
import {
	checkTime,
	containsZero,
	fromFraction,
	integerOf,
	isPoint,
	maximum,
	minimum,
	ONE_ENCLOSURE,
	opposite,
	power,
	product,
	ratio,
	reciprocal,
	sum,
	type Context,
	type Enclosure
} from './arithmetic';
import {
	abs,
	acos,
	acosh,
	asin,
	asinh,
	atan,
	atanh,
	cos,
	cosh,
	exp,
	generalPower,
	integerPart,
	ln,
	logBase,
	MAX_ROOT_INDEX,
	piEnclosure,
	root,
	sign,
	sin,
	sinh,
	tan,
	tanh
} from './functions';

// =============================================================================
// Types
// =============================================================================

/** La valeur exacte d'une sous-expression sans flottant (`binom(10;3)`), ou `null`. */
export type ExactValue = (node: MathNode) => { readonly n: bigint; readonly d: bigint } | null;

interface Options {
	/** Les seules opérations (`enclosure`), sans π, e, racine ni fonction. */
	readonly arithmeticOnly: boolean;
	/** Pour ce que l'encadrement ne connaît pas : sa valeur exacte, s'il en a une. */
	readonly exact?: ExactValue;
}

// =============================================================================
// Constantes
// =============================================================================

/** La précision de `enclosure` : 2⁻²⁵⁶ d'erreur relative par opération. */
const ARITHMETIC_PRECISION = 256;

/** Un exposant de puissance plus grand n'est pas encadré (`2^{10^{300}}`). */
const MAX_POWER = 2n ** 50n;

/** Au-delà, `factorial` n'est pas encadrée (le calcul exact a son propre plafond). */
const MAX_FACTORIAL = 10000n;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La fraction exacte d'un nombre écrit (`3`, `2.5`, `1e-12`, `2,5`), ou `null`. Lue ici, sans
 * passer par `evaluate.ts` : l'évaluation importe l'encadrement (parties entières), pas l'inverse.
 */
function literalFraction(value: string): { n: bigint; d: bigint } | null {
	const match = /^(-?)(\d*)(?:[.,](\d*))?(?:[eE]([+-]?\d+))?$/.exec(value.trim());
	if (match === null) return null;
	const [, minus, whole, decimals = '', exponentText] = match;
	if (whole === '' && decimals === '') return null;
	const exponent = exponentText === undefined ? 0 : Number(exponentText);
	if (!Number.isSafeInteger(exponent) || Math.abs(exponent) > 100000) return null;
	let n = BigInt(`${whole}${decimals}` || '0') * (minus === '-' ? -1n : 1n);
	let d = 10n ** BigInt(decimals.length);
	if (exponent >= 0) n *= 10n ** BigInt(exponent);
	else d *= 10n ** BigInt(-exponent);
	return { n, d };
}

/** La fraction exacte d'un exposant écrit (`1/3`, `-2/3`, `0.5`), ou `null`. */
function exactFraction(node: MathNode): { n: bigint; d: bigint } | null {
	if (isNumber(node)) return literalFraction(node.value);
	if (isDelimiter(node)) return exactFraction(node.content);
	if (isOpposite(node)) {
		const inner = exactFraction(node.operand);
		return inner === null ? null : { n: -inner.n, d: inner.d };
	}
	if (isDivision(node)) {
		const top = exactFraction(node.numerator);
		const bottom = exactFraction(node.denominator);
		if (top === null || bottom === null || bottom.n === 0n) return null;
		const n = top.n * bottom.d;
		const d = top.d * bottom.n;
		return d < 0n ? { n: -n, d: -d } : { n, d };
	}
	return null;
}

function gcd(a: bigint, b: bigint): bigint {
	let x = a < 0n ? -a : a;
	let y = b < 0n ? -b : b;
	while (y !== 0n) [x, y] = [y, x % y];
	return x;
}

/** a^k, k entier (négatif : par l'inverse). */
function integerPower(base: Enclosure, k: bigint, ctx: Context): Enclosure | null {
	if (k > MAX_POWER || -k > MAX_POWER) return null;
	if (k === 0n) return containsZero(base) ? null : ONE_ENCLOSURE;
	if (k > 0n) return power(base, k, ctx);
	const inverse = reciprocal(base, ctx);
	if (inverse === null) return null;
	return power(inverse, -k, ctx);
}

function encloseSuperscript(
	baseNode: MathNode,
	exponentNode: MathNode,
	ctx: Context,
	options: Options
): Enclosure | null {
	const exponent = enclose(exponentNode, ctx, options);
	if (exponent === null) return null;
	const k = integerOf(exponent);
	// e^x : l'exponentielle elle-même, pas e^(x ln e)
	if (
		k === null &&
		!options.arithmeticOnly &&
		isMathConstant(baseNode) &&
		baseNode.constant === 'euler'
	) {
		return exp(exponent, ctx);
	}
	const base = enclose(baseNode, ctx, options);
	if (base === null) return null;
	if (k !== null) return integerPower(base, k, ctx);
	if (options.arithmeticOnly) return null;
	// Exposant p/q écrit : (ᵠ√x)^p, q impair défini pour x < 0 (décision du 2026-10-08)
	const fraction = exactFraction(exponentNode);
	if (fraction !== null) {
		const divisor = gcd(fraction.n, fraction.d);
		const n = fraction.n / divisor;
		const d = fraction.d / divisor;
		if (d <= BigInt(MAX_ROOT_INDEX) || n === 1n) {
			const radical = root(base, d, ctx);
			return radical === null ? null : integerPower(radical, n, ctx);
		}
	}
	return generalPower(base, exponent, ctx);
}

/** L'entier ⩾ 0 d'un encadrement, ou `null`. */
function naturalOf(a: Enclosure): bigint | null {
	const value = integerOf(a);
	return value !== null && value >= 0n ? value : null;
}

/** log_b(x), base écrite (`\log_{2}(8)`) ; base 1 : hors du domaine. */
function encloseLog(
	x: Enclosure,
	baseNode: MathNode,
	ctx: Context,
	options: Options
): Enclosure | null {
	const base = enclose(baseNode, ctx, options);
	if (base === null) return null;
	if (isPoint(base) && compare(base.lo, ONE) === 0) return null;
	return logBase(x, base, ctx);
}

/** Les fonctions à deux arguments dont l'encadrement est immédiat. */
function encloseBinaryFunction(name: string, a: Enclosure, b: Enclosure): Enclosure | null {
	switch (name) {
		case 'min':
			return { lo: minimum([a.lo, b.lo]), hi: minimum([a.hi, b.hi]) };
		case 'max':
			return { lo: maximum([a.lo, b.lo]), hi: maximum([a.hi, b.hi]) };
		default:
			return null;
	}
}

function encloseFunction(node: FunctionNode, ctx: Context, options: Options): Enclosure | null {
	const asPower = rewriteFunctionPower(node);
	if (asPower) return enclose(asPower, ctx, options);
	// (via MathNode : les gardes rétréciraient `node` à `never` dans la suite)
	if (isDerivativeFunction(node as MathNode) || isInverseFunction(node as MathNode)) return null;
	const name = node.name.toLowerCase();
	// `root(a, n)` : la racine n-ième du solveur, comme `\sqrt[n]{a}`
	if (name === 'root' && node.args.length === 2 && node.base === undefined) {
		const rewritten: FunctionNode = {
			...node,
			name: 'sqrt',
			args: [node.args[0]],
			base: node.args[1]
		};
		return encloseFunction(rewritten, ctx, options);
	}
	const args: Enclosure[] = [];
	for (const argument of node.args) {
		const value = enclose(argument, ctx, options);
		if (value === null) return exactEnclosure(node, ctx, options);
		args.push(value);
	}
	checkTime(ctx);
	if (args.length === 2) {
		return encloseBinaryFunction(name, args[0], args[1]) ?? exactEnclosure(node, ctx, options);
	}
	if (args.length !== 1) return exactEnclosure(node, ctx, options);
	const [x] = args;
	switch (name) {
		case 'sin':
			return sin(x, ctx);
		case 'cos':
			return cos(x, ctx);
		case 'tan':
			return tan(x, ctx);
		case 'sec':
			return ratio(ONE_ENCLOSURE, cos(x, ctx), ctx);
		case 'csc':
			return ratio(ONE_ENCLOSURE, sin(x, ctx), ctx);
		case 'cot':
			return ratio(cos(x, ctx), sin(x, ctx), ctx);
		case 'arcsin':
			return asin(x, ctx);
		case 'arccos':
			return acos(x, ctx);
		case 'arctan':
			return atan(x, ctx);
		case 'sinh':
			return sinh(x, ctx);
		case 'cosh':
			return cosh(x, ctx);
		case 'tanh':
			return tanh(x, ctx);
		case 'sech':
			return ratio(ONE_ENCLOSURE, cosh(x, ctx), ctx);
		case 'csch':
			return ratio(ONE_ENCLOSURE, sinh(x, ctx), ctx);
		case 'coth':
			return ratio(cosh(x, ctx), sinh(x, ctx), ctx);
		case 'arcsinh':
			return asinh(x, ctx);
		case 'arccosh':
			return acosh(x, ctx);
		case 'arctanh':
			return atanh(x, ctx);
		case 'exp':
			return exp(x, ctx);
		case 'ln':
			return node.base === undefined ? ln(x, ctx) : encloseLog(x, node.base, ctx, options);
		case 'log':
		case 'log10':
			return node.base === undefined
				? logBase(x, fromFraction(10n, 1n, ctx), ctx)
				: encloseLog(x, node.base, ctx, options);
		case 'log2':
			return logBase(x, fromFraction(2n, 1n, ctx), ctx);
		case 'sqrt': {
			if (node.base === undefined) return root(x, 2n, ctx);
			const index = enclose(node.base, ctx, options);
			const n = index === null ? null : naturalOf(index);
			return n === null ? null : root(x, n, ctx);
		}
		case 'cbrt':
			return root(x, 3n, ctx);
		case 'abs':
			return abs(x);
		case 'sign':
			return sign(x);
		case 'floor':
		case 'ceil':
		case 'round':
			return integerPart(x, name);
		case 'factorial': {
			const n = naturalOf(x);
			if (n === null || n > MAX_FACTORIAL) return null;
			let result = 1n;
			for (let i = 2n; i <= n; i += 1n) result *= i;
			return fromFraction(result, 1n, ctx);
		}
		case 'min':
		case 'max':
			return x;
		default:
			return exactEnclosure(node, ctx, options);
	}
}

/** Une sous-expression que l'encadrement ne connaît pas, si elle a une valeur exacte. */
function exactEnclosure(node: MathNode, ctx: Context, options: Options): Enclosure | null {
	if (options.exact === undefined) return null;
	const value = options.exact(node);
	if (value === null || value.d === 0n) return null;
	return fromFraction(value.n, value.d, ctx);
}

function enclose(node: MathNode, ctx: Context, options: Options): Enclosure | null {
	if (isNumber(node)) {
		const literal = literalFraction(node.value);
		if (literal === null) return null;
		return fromFraction(literal.n, literal.d, ctx);
	}
	if (isDelimiter(node)) return enclose(node.content, ctx, options);
	if (isOpposite(node)) {
		const operand = enclose(node.operand, ctx, options);
		return operand === null ? null : opposite(operand);
	}
	if (isAddition(node) || isSubtraction(node) || isMultiplication(node) || isDivision(node)) {
		const [leftNode, rightNode] = isDivision(node)
			? [node.numerator, node.denominator]
			: [node.left, node.right];
		const left = enclose(leftNode, ctx, options);
		if (left === null) return null;
		const right = enclose(rightNode, ctx, options);
		if (right === null) return null;
		if (isAddition(node)) return sum(left, right, ctx);
		if (isSubtraction(node)) return sum(left, opposite(right), ctx);
		if (isMultiplication(node)) return product(left, right, ctx);
		if (options.arithmeticOnly) {
			const inverse = reciprocal(right, ctx);
			return inverse === null ? null : product(left, inverse, ctx);
		}
		return ratio(left, right, ctx);
	}
	if (isSuperscript(node)) return encloseSuperscript(node.base, node.superscript, ctx, options);
	if (options.arithmeticOnly) return null;
	if (isMathConstant(node)) {
		if (node.constant === 'pi') return piEnclosure(ctx);
		if (node.constant === 'euler') return exp(ONE_ENCLOSURE, ctx);
		return null;
	}
	if (isPositive(node)) return enclose(node.operand, ctx, options);
	if (isPercentage(node)) {
		const operand = enclose(node.operand, ctx, options);
		return operand === null ? null : product(operand, fromFraction(1n, 100n, ctx), ctx);
	}
	if (isFunction(node)) return encloseFunction(node, ctx, options);
	return exactEnclosure(node, ctx, options);
}

/**
 * L'encadrement d'une expression à la précision du contexte, avec π, e, les racines et les
 * fonctions ; `null` si elle contient une partie non encadrée.
 *
 * @throws `Undecided`, `OutOfTime`, `OutOfRange` (le pilote `guaranteed.ts` les traite)
 */
export function encloseNode(node: MathNode, ctx: Context, exact?: ExactValue): Enclosure | null {
	return enclose(node, ctx, { arithmeticOnly: false, exact });
}

/**
 * L'encadrement d'une expression numérique, à 256 bits, par les seules opérations ; `null` si
 * elle contient une partie non encadrée (π, une racine, une fonction, une variable) ou sort des
 * exposants représentables.
 */
export function enclosure(node: MathNode): Enclosure | null {
	try {
		return enclose(
			node,
			{ p: ARITHMETIC_PRECISION, deadline: Number.POSITIVE_INFINITY },
			{ arithmeticOnly: true }
		);
	} catch {
		// Hors des exposants représentables (`OutOfRange`), un nombre illisible : pas d'encadrement
		return null;
	}
}

/**
 * −1 ou 1 si les encadrements sont disjoints (a < b, a > b) ; 0 si ce sont deux points égaux ;
 * `null` s'ils se recouvrent — le sens n'est pas sûr.
 */
export function compareEnclosures(a: Enclosure, b: Enclosure): number | null {
	if (compare(a.hi, b.lo) < 0) return -1;
	if (compare(b.hi, a.lo) < 0) return 1;
	const points = isPoint(a) && isPoint(b);
	return points && compare(a.lo, b.lo) === 0 ? 0 : null;
}
