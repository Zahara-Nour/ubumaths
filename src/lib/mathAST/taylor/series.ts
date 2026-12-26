/**
 * Les coefficients de Taylor EXACTS d'une expression, par le calcul sur les séries (V325).
 *
 * Chaque nœud rend la liste f(a), f′(a), f″(a)/2!… tronquée à l'ordre voulu ; une somme, un
 * produit, une exponentielle se calculent par récurrence sur les listes de leurs opérandes.
 * Aucune dérivée symbolique : elle grossit à chaque ordre (`tan(x)` en 1 remplissait la mémoire
 * vers l'ordre 10), une liste de valeurs exactes non.
 *
 * Une expression que ce calcul ne sait pas suivre (valeur absolue, fonction non analytique au
 * point, `√x` en 0) rend `null` : l'appelant garde le chemin des dérivées.
 *
 * @module mathAST/taylor/series
 */

import type { FunctionNode, MathNode } from '../types';
import { rewriteFunctionPower } from '../common/function-power';
import { numericNode } from '../common/numeric';
import { evaluate, exactRationalOrNull, guaranteedSign } from '../eval/evaluate';
import { hasVariable, substitute } from '../eval/substitute';
import {
	add,
	divide,
	func,
	ln,
	multiply,
	number,
	opposite,
	parentheses,
	subtract,
	superscript
} from '../factory';
import { isEulerConstant, isNumber } from '../guards';

// =============================================================================
// Types et constantes
// =============================================================================

/** f(a), f′(a), f″(a)/2!… : valeurs exactes, sans variable. */
type Series = readonly MathNode[];

interface SeriesContext {
	readonly variable: string;
	readonly center: MathNode;
	readonly order: number;
	/** L'heure limite (ms) : au-delà, le calcul exact est abandonné. */
	readonly deadline: number;
}

/** Le calcul sur les séries ne sait pas suivre l'expression. */
class NoSeries extends Error {}

/** Le temps donné au calcul entier. */
const TIME_BUDGET_MS = 3000;

/** Au plus grand exposant entier multiplié terme à terme, quand la base s'annule au point. */
const MAX_PRODUCT_EXPONENT = 100n;

const ZERO = number('0');
const ONE = number('1');

// =============================================================================
// Entrée
// =============================================================================

/**
 * Les coefficients f⁽ⁿ⁾(a)/n! de `expr`, n de 0 à `order`, ou `null`.
 */
export function seriesCoefficients(
	expr: MathNode,
	variable: string,
	center: MathNode,
	order: number
): Series | null {
	const ctx = { variable, center, order, deadline: Date.now() + TIME_BUDGET_MS };
	try {
		return seriesOf(expr, { ...ctx, center: valueOf(center, ctx) });
	} catch (error) {
		if (error instanceof NoSeries) return null;
		throw error;
	}
}

// =============================================================================
// Les nœuds
// =============================================================================

function seriesOf(node: MathNode, ctx: SeriesContext): Series {
	if (!hasVariable(node, ctx.variable)) return constant(valueOf(node, ctx), ctx);
	switch (node.type) {
		case 'variable':
			return coefficients(ctx, (n) => (n === 0 ? ctx.center : n === 1 ? ONE : ZERO));
		case 'delimiter':
			return seriesOf(node.content, ctx);
		case 'positive':
			return seriesOf(node.operand, ctx);
		case 'opposite':
			return seriesOf(node.operand, ctx).map((c) => valueOf(opposite(grouped(c)), ctx));
		case 'addition':
		case 'subtraction': {
			const [left, right] = [seriesOf(node.left, ctx), seriesOf(node.right, ctx)];
			const combine = node.type === 'addition' ? add : subtract;
			return left.map((c, n) => valueOf(combine(grouped(c), grouped(right[n])), ctx));
		}
		case 'multiplication':
			return product(seriesOf(node.left, ctx), seriesOf(node.right, ctx), ctx);
		case 'division':
			return quotient(seriesOf(node.numerator, ctx), seriesOf(node.denominator, ctx), ctx);
		case 'superscript':
			return powerSeries(node.base, node.superscript, ctx);
		case 'function': {
			const asPower = rewriteFunctionPower(node);
			return asPower === null ? functionSeries(node, ctx) : seriesOf(asPower, ctx);
		}
		default:
			throw new NoSeries();
	}
}

function functionSeries(node: FunctionNode, ctx: SeriesContext): Series {
	if (node.args.length !== 1) throw new NoSeries();
	const u = seriesOf(node.args[0], ctx);
	// La valeur au point : la fonction elle-même, calculée
	const atCenter = () => valueOf(substitute(node, { [ctx.variable]: ctx.center }), ctx);
	switch (node.name) {
		case 'exp':
			return exponential(u, atCenter(), ctx);
		case 'ln':
			if (node.base !== undefined) throw new NoSeries();
			return logarithm(u, atCenter(), ctx);
		case 'sqrt': {
			const index = node.base ?? number('2');
			if (hasVariable(index, ctx.variable)) throw new NoSeries();
			return constantPower(u, valueOf(divide(ONE, grouped(index), 'fraction'), ctx), ctx);
		}
		case 'sin':
			return sineAndCosine(u, 'sin', 'cos', -1, ctx).sine;
		case 'cos':
			return sineAndCosine(u, 'sin', 'cos', -1, ctx).cosine;
		case 'sinh':
			return sineAndCosine(u, 'sinh', 'cosh', 1, ctx).sine;
		case 'cosh':
			return sineAndCosine(u, 'sinh', 'cosh', 1, ctx).cosine;
		case 'tan':
			return tangent(u, atCenter(), 1, ctx);
		case 'tanh':
			return tangent(u, atCenter(), -1, ctx);
		case 'arctan':
			return integrated(
				quotient(derived(u, ctx), plusOne(product(u, u, ctx), 1, ctx), ctx),
				atCenter(),
				ctx
			);
		case 'arcsin':
		case 'arccos': {
			const half = valueOf(divide(ONE, number('2'), 'fraction'), ctx);
			const root = constantPower(plusOne(product(u, u, ctx), -1, ctx), half, ctx);
			const slope = quotient(derived(u, ctx), root, ctx);
			const signed =
				node.name === 'arcsin' ? slope : slope.map((c) => valueOf(opposite(grouped(c)), ctx));
			return integrated(signed, atCenter(), ctx);
		}
		default:
			throw new NoSeries();
	}
}

function powerSeries(base: MathNode, exponent: MathNode, ctx: SeriesContext): Series {
	if (!hasVariable(exponent, ctx.variable)) {
		return constantPower(seriesOf(base, ctx), valueOf(exponent, ctx), ctx);
	}
	const atCenter = valueOf(
		substitute(superscript(base, exponent), { [ctx.variable]: ctx.center }),
		ctx
	);
	const g = seriesOf(exponent, ctx);
	if (isEulerConstant(ungrouped(base))) return exponential(g, atCenter, ctx);
	// f^g = e^{g ln f}
	const f = seriesOf(base, ctx);
	return exponential(product(g, logarithm(f, valueOf(ln(f[0]), ctx), ctx), ctx), atCenter, ctx);
}

// =============================================================================
// Les récurrences
// =============================================================================

function product(f: Series, g: Series, ctx: SeriesContext): Series {
	return coefficients(ctx, (n) => sumOf(n + 1, (k) => times(f[k], g[n - k]), ctx));
}

/** y·g = f : yₙ = (fₙ − Σ gₖ yₙ₋ₖ)/g₀. */
function quotient(f: Series, g: Series, ctx: SeriesContext): Series {
	if (signAt(g[0]) === 0) throw new NoSeries();
	return recurrence(ctx, (n, y) => {
		const known = sumOf(n, (k) => times(g[k + 1], y[n - k - 1]), ctx);
		return divide(subtract(grouped(f[n]), grouped(known)), grouped(g[0]), 'fraction');
	});
}

/** y = eᵘ, y′ = u′y. */
function exponential(u: Series, atCenter: MathNode, ctx: SeriesContext): Series {
	return recurrence(ctx, (n, y) => (n === 0 ? atCenter : over(n, slopeTimes(u, y, n, ctx))));
}

/** y = ln u, u > 0 : y′ = u′/u. */
function logarithm(u: Series, atCenter: MathNode, ctx: SeriesContext): Series {
	if (signAt(u[0]) !== 1) throw new NoSeries();
	return integrated(quotient(derived(u, ctx), u, ctx), atCenter, ctx);
}

/** y = tan u ou tanh u : y′ = u′(1 ± y²). */
function tangent(u: Series, atCenter: MathNode, sign: 1 | -1, ctx: SeriesContext): Series {
	return recurrence(ctx, (n, y) => {
		if (n === 0) return atCenter;
		// 1 ± y² : ses n premiers coefficients ne demandent que ceux de y déjà connus
		const square = coefficients({ ...ctx, order: n - 1 }, (m) => {
			const squared = sumOf(m + 1, (k) => times(y[k], y[m - k]), ctx);
			const signed = sign === 1 ? squared : opposite(grouped(squared));
			return m === 0 ? add(ONE, signed) : signed;
		});
		return over(n, slopeTimes(u, square, n, ctx));
	});
}

/** sin u et cos u ensemble (`sign` −1), ou sinh u et cosh u (`sign` 1). */
function sineAndCosine(
	u: Series,
	sineName: string,
	cosineName: string,
	sign: 1 | -1,
	ctx: SeriesContext
): { readonly sine: Series; readonly cosine: Series } {
	const sine: MathNode[] = [valueOf(func(sineName, [u[0]]), ctx)];
	const cosine: MathNode[] = [valueOf(func(cosineName, [u[0]]), ctx)];
	for (let n = 1; n <= ctx.order; n++) {
		const nextSine = over(n, slopeTimes(u, cosine, n, ctx));
		const nextCosine = over(n, slopeTimes(u, sine, n, ctx));
		sine.push(valueOf(nextSine, ctx));
		cosine.push(valueOf(sign === 1 ? nextCosine : opposite(grouped(nextCosine)), ctx));
	}
	return { sine, cosine };
}

/**
 * y = u^α, α constant : n·u₀·yₙ = Σ (αk − (n − k)) uₖ yₙ₋ₖ. Une base nulle au point
 * n'a de série que pour un exposant entier positif (`√x` en 0 : refus).
 */
function constantPower(u: Series, exponent: MathNode, ctx: SeriesContext): Series {
	const rational = exactRationalOrNull(exponent);
	const sign = signAt(u[0]);
	if (sign === 0) {
		if (rational === null || rational.d !== 1n || rational.n < 0n) throw new NoSeries();
		if (rational.n > MAX_PRODUCT_EXPONENT) throw new NoSeries();
		let result = constant(ONE, ctx);
		for (let i = 0n; i < rational.n; i++) result = product(result, u, ctx);
		return result;
	}
	// Base négative : racine d'indice impair seulement, (−8)^{1/3} = −2
	if (sign === -1 && (rational === null || rational.d % 2n === 0n)) throw new NoSeries();
	const magnitude = valueOf(
		superscript(grouped(sign === 1 ? u[0] : valueOf(opposite(grouped(u[0])), ctx)), exponent),
		ctx
	);
	const isNegative = sign === -1 && rational !== null && rational.n % 2n !== 0n;
	const atCenter = isNegative ? opposite(grouped(magnitude)) : magnitude;
	return recurrence(ctx, (n, y) => {
		if (n === 0) return atCenter;
		const sum = sumOf(
			n,
			(i) => {
				const k = i + 1;
				const factor = subtract(times(exponent, numericNode(k)), numericNode(n - k));
				return times(times(grouped(factor), u[k]), y[n - k]);
			},
			ctx
		);
		return divide(grouped(sum), times(numericNode(n), u[0]), 'fraction');
	});
}

// =============================================================================
// Outils
// =============================================================================

function coefficients(ctx: SeriesContext, at: (n: number) => MathNode): Series {
	return Array.from({ length: ctx.order + 1 }, (_, n) => valueOf(at(n), ctx));
}

/** Une liste dont chaque coefficient se calcule sur les précédents. */
function recurrence(
	ctx: SeriesContext,
	next: (n: number, known: readonly MathNode[]) => MathNode
): Series {
	const known: MathNode[] = [];
	for (let n = 0; n <= ctx.order; n++) known.push(valueOf(next(n, known), ctx));
	return known;
}

function constant(value: MathNode, ctx: SeriesContext): Series {
	return Array.from({ length: ctx.order + 1 }, (_, n) => (n === 0 ? value : ZERO));
}

/** Les coefficients de u′ ; le dernier, inconnu, n'est lu par aucune primitive. */
function derived(u: Series, ctx: SeriesContext): Series {
	return coefficients(ctx, (n) => (n < ctx.order ? times(numericNode(n + 1), u[n + 1]) : ZERO));
}

/** La primitive de `slope` qui vaut `atCenter` au point. */
function integrated(slope: Series, atCenter: MathNode, ctx: SeriesContext): Series {
	return coefficients(ctx, (n) => (n === 0 ? atCenter : over(n, slope[n - 1])));
}

/** 1 + f ou 1 − f. */
function plusOne(f: Series, sign: 1 | -1, ctx: SeriesContext): Series {
	return coefficients(ctx, (n) => {
		const term = sign === 1 ? f[n] : opposite(grouped(f[n]));
		return n === 0 ? add(ONE, grouped(term)) : term;
	});
}

/** Σ k uₖ yₙ₋ₖ, k de 1 à n : le coefficient n − 1 de u′y. */
function slopeTimes(u: Series, y: readonly MathNode[], n: number, ctx: SeriesContext): MathNode {
	return sumOf(n, (i) => times(times(numericNode(i + 1), u[i + 1]), y[n - i - 1]), ctx);
}

/** La somme des `count` termes, calculée d'un coup ; les produits nuls sautés. */
function sumOf(count: number, term: (k: number) => MathNode, ctx: SeriesContext): MathNode {
	let sum: MathNode | null = null;
	for (let k = 0; k < count; k++) {
		const next = term(k);
		if (isZeroNode(next)) continue;
		sum = sum === null ? next : add(sum, next);
	}
	return sum === null ? ZERO : valueOf(sum, ctx);
}

function times(a: MathNode, b: MathNode): MathNode {
	if (isZeroNode(a) || isZeroNode(b)) return ZERO;
	return multiply(grouped(a), grouped(b), 'implicit');
}

function over(n: number, node: MathNode): MathNode {
	return n === 1 ? node : divide(node, numericNode(n), 'fraction');
}

function grouped(node: MathNode): MathNode {
	return isNumber(node) || node.type === 'delimiter' ? node : parentheses(node);
}

function ungrouped(node: MathNode): MathNode {
	return node.type === 'delimiter' ? ungrouped(node.content) : node;
}

function isZeroNode(node: MathNode): boolean {
	return isNumber(node) && node.value === '0';
}

/** Le signe d'une valeur exacte ; une valeur qu'on ne sait pas comparer à 0 arrête le calcul. */
function signAt(node: MathNode): 1 | 0 | -1 {
	const rational = exactRationalOrNull(node);
	if (rational !== null) return rational.n === 0n ? 0 : rational.n > 0n ? 1 : -1;
	const sign = guaranteedSign(node);
	if (sign === null) throw new NoSeries();
	return sign;
}

function valueOf(node: MathNode, ctx: { readonly deadline: number }): MathNode {
	if (isNumber(node) && /^\d+$/.test(node.value)) return node;
	if (Date.now() > ctx.deadline) throw new NoSeries();
	let result;
	try {
		result = evaluate(node, { mode: 'exact' });
	} catch {
		throw new NoSeries();
	}
	if (result.status !== 'value') throw new NoSeries();
	return result.node;
}
