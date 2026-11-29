/**
 * Les bornes exactes d'une expression, lues sur sa forme : sin et cos restent
 * entre −1 et 1 (chantier registre-reference, 2026-11-29 : une condition
 * toujours vraie ne se dit pas). `sin(x) + 2` est dans [1 ; 3], donc
 * strictement positif ; `1 − sin(x)` dans [0 ; 2], donc positif ou nul.
 *
 * Calcul en rationnels exacts, jamais en flottants : `sin(x) + 1 − 10⁻²⁰`
 * descend sous 0, un flottant le lirait `≥ 0` (revue du 2026-11-29). D'où un
 * module à part de `limits/bounded.ts`, qui borne en flottants pour les
 * limites.
 *
 * Prudent : `null` veut dire « pas borné, ou pas su ». Une lettre hors d'un
 * sinus ou d'un cosinus (`a·sin(x) + 2`, `sin(x) + a`) et une constante qui
 * n'est pas un rationnel (`π`, `√2`) rendent `null`.
 *
 * @module mathAST/tidy/bounds
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import { extractRational } from '../common/numeric';
import {
	addRational,
	compareRational,
	divRational,
	fromInteger,
	isInteger,
	mulRational,
	negRational,
	subRational
} from '../normal/rational';

/** Intervalle fermé [min ; max] qui contient toutes les valeurs de l'expression. */
export type ExactBounds = {
	readonly min: Rational;
	readonly max: Rational;
};

/** Les fonctions à valeurs dans [−1 ; 1], quel que soit leur argument. */
const UNIT_BOUNDED_FUNCTIONS = new Set(['sin', 'cos']);

/** Au-delà, une puissance n'est pas bornée ici (taille des entiers). */
const MAX_EXPONENT = 16n;

const ZERO = fromInteger(0);
const ONE = fromInteger(1);

/** Les bornes de `node`, partout où il est défini, ou `null`. */
export function exactBounds(node: MathNode): ExactBounds | null {
	switch (node.type) {
		case 'number': {
			const value = extractRational(node);
			return value === null ? null : { min: value, max: value };
		}
		case 'delimiter':
			return exactBounds(node.content);
		case 'positive':
			return exactBounds(node.operand);
		case 'opposite': {
			const inner = exactBounds(node.operand);
			return inner === null ? null : negate(inner);
		}
		case 'addition':
		case 'subtraction': {
			const left = exactBounds(node.left);
			const right = exactBounds(node.right);
			if (left === null || right === null) return null;
			return node.type === 'addition'
				? { min: addRational(left.min, right.min), max: addRational(left.max, right.max) }
				: { min: subRational(left.min, right.max), max: subRational(left.max, right.min) };
		}
		case 'multiplication': {
			const left = exactBounds(node.left);
			const right = exactBounds(node.right);
			return left === null || right === null ? null : product(left, right);
		}
		case 'division': {
			const numerator = exactBounds(node.numerator);
			const denominator = exactBounds(node.denominator);
			if (numerator === null || denominator === null || !hasStrictSign(denominator)) return null;
			// 1/[a ; b] = [1/b ; 1/a] quand a et b ont le même signe strict
			return product(numerator, {
				min: divRational(ONE, denominator.max),
				max: divRational(ONE, denominator.min)
			});
		}
		case 'superscript': {
			const base = exactBounds(node.base);
			return base === null ? null : power(base, node.superscript);
		}
		case 'function': {
			if (node.args.length !== 1 || node.isInverse || node.base !== undefined) return null;
			if (node.derivativeOrder !== undefined && node.derivativeOrder !== 0) return null;
			const plain = plainFunctionBounds(node.name, node.args[0]);
			// `\sin^2 x` : la puissance portée par le nœud fonction vaut `(\sin x)^2`
			if (plain === null || node.power === undefined) return plain;
			return power(plain, node.power);
		}
		default:
			return null;
	}
}

/** Les bornes excluent 0 : l'expression garde un signe strict. */
export function hasStrictSign(bounds: ExactBounds): boolean {
	return compareRational(bounds.min, ZERO) > 0 || compareRational(bounds.max, ZERO) < 0;
}

/** `bounds.min > 0`. */
export function isStrictlyPositive(bounds: ExactBounds): boolean {
	return compareRational(bounds.min, ZERO) > 0;
}

/** `bounds.min ≥ 0`. */
export function isNonNegative(bounds: ExactBounds): boolean {
	return compareRational(bounds.min, ZERO) >= 0;
}

function plainFunctionBounds(name: string, arg: MathNode): ExactBounds | null {
	if (UNIT_BOUNDED_FUNCTIONS.has(name)) return { min: negRational(ONE), max: ONE };
	if (name === 'abs') {
		const inner = exactBounds(arg);
		return inner === null ? null : absolute(inner);
	}
	return null;
}

function negate(bounds: ExactBounds): ExactBounds {
	return { min: negRational(bounds.max), max: negRational(bounds.min) };
}

function absolute(bounds: ExactBounds): ExactBounds {
	if (compareRational(bounds.min, ZERO) >= 0) return bounds;
	if (compareRational(bounds.max, ZERO) <= 0) return negate(bounds);
	const low = negRational(bounds.min);
	return { min: ZERO, max: compareRational(low, bounds.max) > 0 ? low : bounds.max };
}

function product(a: ExactBounds, b: ExactBounds): ExactBounds {
	const products = [
		mulRational(a.min, b.min),
		mulRational(a.min, b.max),
		mulRational(a.max, b.min),
		mulRational(a.max, b.max)
	];
	let min = products[0];
	let max = products[0];
	for (const value of products) {
		if (compareRational(value, min) < 0) min = value;
		if (compareRational(value, max) > 0) max = value;
	}
	return { min, max };
}

/** `base^exposant` pour un exposant entier de 1 à `MAX_EXPONENT` ; `null` sinon. */
function power(base: ExactBounds, exponentNode: MathNode): ExactBounds | null {
	const exponent = extractRational(exponentNode);
	if (exponent === null || !isInteger(exponent)) return null;
	if (exponent.n < 1n || exponent.n > MAX_EXPONENT) return null;
	// Une puissance paire ne voit que la valeur absolue ; une impaire est croissante
	const from = exponent.n % 2n === 0n ? absolute(base) : base;
	let min = ONE;
	let max = ONE;
	for (let i = 0n; i < exponent.n; i++) {
		min = mulRational(min, from.min);
		max = mulRational(max, from.max);
	}
	return { min, max };
}
