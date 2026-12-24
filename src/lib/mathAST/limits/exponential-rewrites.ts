/**
 * Réécritures des limites de lycée où une exponentielle se compense (V212)
 *
 * Trois égalités, proposées sans être évaluées (l'appelant calcule la limite) :
 *
 * - **taux d'accroissement de exp** : A·eᵛ + R = A·(eᵛ − 1) + (A + R), et
 *   (eᵛ − 1)/v → 1 quand v → 0 : x e^{1/x} − x se comporte comme x·(1/x) ;
 * - **logarithme d'une exponentielle** : ln u + R = ln(u·e^R) :
 *   ln(1 + eˣ) − x = ln(e^{−x} + 1) ;
 * - **changement de variable** t = 1/x en 0 : x e^{1/x} en 0⁺ devient eᵗ/t en +∞.
 *
 * @module mathAST/limits/exponential-rewrites
 */

import type { MathNode } from '../types';
import {
	isAddition,
	isDelimiter,
	isDivision,
	isFunction,
	isOpposite,
	isSubtraction,
	isSuperscript,
	isVariable
} from '../guards';
import {
	add,
	divide,
	ln,
	mathConstant,
	multiply,
	number,
	opposite,
	parentheses,
	power,
	subtract,
	variable as variableNode
} from '../factory';
import { flattenProductShallow, flattenSumShallow } from '../flatten';
import { isEulerBase } from '../differentiation/rules';
import { containsVariable } from '../common/contains-variable';
import { substitute } from '../eval/substitute';
import { canonicalForm } from '../normal';
import { nodesEqual } from '../pattern/match';
import { findNodes, mapNode } from '../transforms';

/** Exposant `u` de `e^u` ou `exp(u)`, sinon null. */
export function exponentialArgument(node: MathNode): MathNode | null {
	if (isSuperscript(node) && isEulerBase(node.base)) return node.superscript;
	if (isFunction(node) && node.name.toLowerCase() === 'exp' && node.args.length === 1) {
		return node.args[0];
	}
	return null;
}

/** Une exponentielle dont l'exposant dépend de la variable, quelque part. */
export function containsExponentialOf(expr: MathNode, varName: string): boolean {
	return (
		findNodes(expr, (node) => {
			const argument = exponentialArgument(node);
			return argument !== null && containsVariable(argument, varName);
		}).length > 0
	);
}

/** Au-delà, la forme canonique coûte trop (développements en chaîne). */
const MAX_REWRITTEN_NODES = 60;

/** La forme canonique, ou null si elle est trop chère ou ne s'écrit pas. */
export function canonicalOrNull(expr: MathNode): MathNode | null {
	if (findNodes(expr, () => true).length > MAX_REWRITTEN_NODES) return null;
	try {
		return canonicalForm(expr);
	} catch {
		return null;
	}
}

/** Retire les signes `−` et parenthèses de tête : `−(−A)` → { sign: 1, node: A }. */
function peelSign(node: MathNode): { sign: 1 | -1; node: MathNode } {
	if (isDelimiter(node)) return peelSign(node.content);
	if (isOpposite(node)) {
		const inner = peelSign(node.operand);
		return { sign: inner.sign === 1 ? -1 : 1, node: inner.node };
	}
	return { sign: 1, node };
}

/** Les termes d'une somme, signes de tête compris ; null si ce n'en est pas une. */
function signedTerms(expr: MathNode): { sign: 1 | -1; node: MathNode }[] | null {
	if (!isAddition(expr) && !isSubtraction(expr)) return null;
	return flattenSumShallow(expr).map(({ sign, term }) => {
		const peeled = peelSign(term);
		return { sign: sign === '+' ? peeled.sign : peeled.sign === 1 ? -1 : 1, node: peeled.node };
	});
}

/** La somme des termes signés ; 0 sans terme. */
function sumOf(terms: readonly { sign: 1 | -1; node: MathNode }[]): MathNode {
	return terms.reduce<MathNode>(
		(acc, { sign, node }) => add(acc, sign === 1 ? node : opposite(node)),
		number('0')
	);
}

/** Une décomposition A·eᵛ + R, à justifier par v → 0 et A·v de limite finie. */
export interface ExponentialRate {
	/** v : doit tendre vers 0. */
	readonly exponent: MathNode;
	/** A·v : doit avoir une limite finie, que A·(eᵛ − 1) partage alors. */
	readonly linearPart: MathNode;
	/** A·v + (A + R) : de même limite que l'expression sous ces deux conditions. */
	readonly equivalent: MathNode;
}

/** Les décompositions A·eᵛ + R d'une somme, une par terme exponentiel. */
export function exponentialRates(expr: MathNode, varName: string): ExponentialRate[] {
	const terms = signedTerms(expr);
	if (terms === null) return [];
	const rates: ExponentialRate[] = [];
	terms.forEach((term, index) => {
		const factors = flattenProductShallow(term.node).map((f) => f.factor);
		const position = factors.findIndex((factor) => {
			const argument = exponentialArgument(peelSign(factor).node);
			return argument !== null && containsVariable(argument, varName);
		});
		if (position === -1) return;
		const exponential = peelSign(factors[position]);
		const exponent = exponentialArgument(exponential.node);
		if (exponent === null) return;
		const coefficient = factors
			.filter((_, i) => i !== position)
			.reduce<MathNode>((acc, f) => multiply(acc, f, 'dot'), number('1'));
		const amplitude = term.sign * exponential.sign === 1 ? coefficient : opposite(coefficient);
		const linearPart = canonicalOrNull(
			multiply(parentheses(amplitude), parentheses(exponent), 'dot')
		);
		if (linearPart === null) return;
		const others = terms.filter((_, i) => i !== index);
		const equivalent = canonicalOrNull(add(add(linearPart, amplitude), sumOf(others)));
		if (equivalent !== null) rates.push({ exponent, linearPart, equivalent });
	});
	return rates;
}

/**
 * ±ln u + R réécrit ±ln(u·e^{±R}), produit développé, pour un seul logarithme
 * dont l'argument contient une exponentielle ; null sinon. Une égalité partout
 * où u > 0 : e^R est strictement positif.
 */
export function absorbIntoLogarithm(expr: MathNode, varName: string): MathNode | null {
	const terms = signedTerms(expr);
	if (terms === null) return null;
	const isLogarithm = (node: MathNode) =>
		isFunction(node) && node.name === 'ln' && node.args.length === 1;
	const logarithms = terms.filter(({ node }) => isLogarithm(node));
	if (logarithms.length !== 1) return null;
	const [{ sign, node: logarithm }] = logarithms;
	if (!isFunction(logarithm) || !containsExponentialOf(logarithm.args[0], varName)) return null;
	const rest = sumOf(terms.filter(({ node }) => !isLogarithm(node)));
	const exponent = canonicalOrNull(sign === 1 ? rest : opposite(rest));
	if (exponent === null) return null;
	const argument = canonicalOrNull(
		multiply(parentheses(logarithm.args[0]), power(mathConstant('euler'), exponent), 'dot')
	);
	if (argument === null) return null;
	return sign === 1 ? ln(argument) : opposite(ln(argument));
}

/**
 * Réécritures d'un quotient N/D à exponentielle, à essayer dans l'ordre : sa
 * forme canonique (le facteur commun simplifié), puis, si N = ln(… + eᵛ + …),
 * N = v + ln(u·e^{−v}). Des égalités partout où le quotient est défini.
 */
export function reducedQuotients(expr: MathNode, varName: string): MathNode[] {
	if (!isDivision(expr) || !containsExponentialOf(expr, varName)) return [];
	const rewrites: MathNode[] = [];
	const reduced = canonicalOrNull(expr);
	if (reduced !== null && !nodesEqual(reduced, expr)) rewrites.push(reduced);

	const numerator = isDelimiter(expr.numerator) ? expr.numerator.content : expr.numerator;
	if (!isFunction(numerator) || numerator.name !== 'ln' || numerator.args.length !== 1) {
		return rewrites;
	}
	for (const { node } of signedTerms(numerator.args[0]) ?? []) {
		const exponent = exponentialArgument(node);
		if (exponent === null || !containsVariable(exponent, varName)) continue;
		const remainder = absorbIntoLogarithm(subtract(numerator, exponent), varName);
		if (remainder === null) continue;
		rewrites.push(
			add(
				divide(exponent, expr.denominator, 'fraction'),
				divide(remainder, expr.denominator, 'fraction')
			)
		);
	}
	return rewrites;
}

/** Lettre interne de 1/x, qu'aucune saisie ne produit. */
const INVERSE_NAME = '__inverse';

/**
 * f(1/x), forme canonique, quand f a une exponentielle dont l'exposant porte
 * la variable au dénominateur ; null sinon. lim f en 0⁺ = lim f(1/x) en +∞,
 * lim f en 0⁻ = lim f(1/x) en −∞.
 */
export function invertVariable(expr: MathNode, varName: string): MathNode | null {
	const hasInverseExponent =
		findNodes(expr, (node) => {
			const argument = exponentialArgument(node);
			return (
				argument !== null &&
				findNodes(argument, (n) => isDivision(n) && containsVariable(n.denominator, varName))
					.length > 0
			);
		}).length > 0;
	if (!hasInverseExponent) return null;
	// sin(1/x) deviendrait sin t : le signe d'une oscillation ne se lit pas mieux en ±∞
	const oscillates =
		findNodes(
			expr,
			(n) =>
				isFunction(n) &&
				(n.name === 'sin' || n.name === 'cos' || n.name === 'tan') &&
				n.args.some((argument) => containsVariable(argument, varName))
		).length > 0;
	if (oscillates) return null;
	// Par une lettre intermédiaire : `substitute` relit ce qu'il écrit, et
	// x → 1/x s'y appliquerait en boucle. c/xⁿ devient c·tⁿ d'emblée : la forme
	// canonique ne réduit pas 1/(1/t) dans un exposant.
	const fresh = variableNode(INVERSE_NAME);
	const flipped = mapNode(expr, (node) => {
		if (!isDivision(node)) return node;
		const denominator = isDelimiter(node.denominator) ? node.denominator.content : node.denominator;
		if (isVariable(denominator) && denominator.name === varName) {
			return parentheses(multiply(node.numerator, fresh, 'dot'));
		}
		if (
			isSuperscript(denominator) &&
			isVariable(denominator.base) &&
			denominator.base.name === varName &&
			!containsVariable(denominator.superscript, varName)
		) {
			return parentheses(multiply(node.numerator, power(fresh, denominator.superscript), 'dot'));
		}
		return node;
	});
	const inverse = parentheses(divide(number('1'), fresh, 'fraction'));
	const inTermsOfInverse = canonicalOrNull(substitute(flipped, { [varName]: inverse }));
	return inTermsOfInverse === null
		? null
		: substitute(inTermsOfInverse, { [INVERSE_NAME]: variableNode(varName) });
}
