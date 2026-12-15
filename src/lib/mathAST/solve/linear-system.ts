/**
 * Systèmes de deux équations du premier degré à deux inconnues (K9b du
 * chantier `calculatrice`, phase 0 validée par David le 2026-12-06).
 *
 * Chaque équation est lue sous la forme a·u + b·v + c = 0 (forme canonique,
 * développée), puis résolue par les formules de Cramer, en valeurs exactes.
 * Le déterminant nul est tranché sur les valeurs numériques des coefficients :
 * ce sont des constantes (aucune lettre), l'écart à zéro d'un calcul exact
 * est nul ou franc.
 *
 * @module mathAST/solve/linear-system
 */

import type { MathNode, RelationNode } from '../types';
import { add, fraction, multiply, opposite, subtract, variable } from '../factory';
import { canonicalForm, polynomialCoefficients } from '../normal/canonical-form';
import { computeNumericValue } from '../eval/numeric-value';
import { exactValueToShow } from '../eval/exact-value';
import { getVariables } from '../eval/substitute';

/** Les coefficients d'une équation a·u + b·v + c = 0, constants. */
export interface LinearCoefficients {
	readonly a: MathNode;
	readonly b: MathNode;
	readonly c: MathNode;
}

/**
 * L'issue d'un système, couples dans l'ordre des inconnues reçues :
 * - `unique` : un couple de valeurs exactes ;
 * - `none` : aucune solution ;
 * - `line` : une infinité, le couple écrit en fonction de l'inconnue `free`
 *   (`(x ; 1 − x)`, ou `(1 ; y)` quand la seconde ne s'écrit pas en fonction
 *   de la première) ;
 * - `plane` : tout couple convient (deux identités) ;
 * - `not-linear` : une équation n'est pas du premier degré en u et v.
 */
export type LinearSystemResult =
	| { readonly kind: 'unique'; readonly couple: readonly [MathNode, MathNode] }
	| { readonly kind: 'none' }
	| {
			readonly kind: 'line';
			readonly free: string;
			readonly couple: readonly [MathNode, MathNode];
	  }
	| { readonly kind: 'plane' }
	| { readonly kind: 'not-linear' };

/** Écart à zéro en deçà duquel un coefficient calculé est nul. */
const ZERO_TOLERANCE = 1e-10;

/**
 * Les coefficients de `equation` en a·u + b·v + c = 0 ; `null` si elle n'est
 * pas du premier degré en u et v (`xy`, `x²`, `1/x`, `√x`) ou si un
 * coefficient n'a pas de valeur numérique (une autre lettre).
 */
export function linearCoefficientsOf(
	equation: RelationNode,
	unknowns: readonly [string, string]
): LinearCoefficients | null {
	const [u, v] = unknowns;
	let expanded: MathNode;
	try {
		expanded = canonicalForm(subtract(equation.left, equation.right));
	} catch {
		return null;
	}
	const inU = polynomialCoefficients(expanded, u, 1);
	if (inU === null) return null;
	const [rest, a] = inU;
	const inV = polynomialCoefficients(rest, v, 1);
	if (inV === null) return null;
	const [c, b] = inV;
	const coefficients = [a, b, c];
	// Un coefficient de x qui contient y (`xy`) : pas du premier degré
	if (coefficients.some((node) => getVariables(node).size > 0)) return null;
	if (coefficients.some((node) => computeNumericValue(node) === null)) return null;
	return { a, b, c };
}

/** Le système résolu, couples dans l'ordre de `unknowns`. */
export function solveLinearSystem(
	equations: readonly [RelationNode, RelationNode],
	unknowns: readonly [string, string]
): LinearSystemResult {
	const first = linearCoefficientsOf(equations[0], unknowns);
	const second = linearCoefficientsOf(equations[1], unknowns);
	if (first === null || second === null) return { kind: 'not-linear' };

	const determinant = difference(first.a, second.b, second.a, first.b);
	if (!isZero(determinant)) {
		// Cramer : a·u + b·v = −c
		const u = exact(fraction(difference(first.b, second.c, second.b, first.c), determinant));
		const v = exact(fraction(difference(second.a, first.c, first.a, second.c), determinant));
		return { kind: 'unique', couple: [u, v] };
	}
	return degenerateSystem(first, second, unknowns);
}

/** Déterminant nul : aucune solution, une droite de solutions, ou tout le plan. */
function degenerateSystem(
	first: LinearCoefficients,
	second: LinearCoefficients,
	unknowns: readonly [string, string]
): LinearSystemResult {
	const isIdentityLeft = (row: LinearCoefficients) => isZero(row.a) && isZero(row.b);
	const reference = isIdentityLeft(first) ? second : first;
	const other = reference === first ? second : first;
	if (isIdentityLeft(reference)) {
		// 0 = c dans les deux équations
		return isZero(first.c) && isZero(second.c) ? { kind: 'plane' } : { kind: 'none' };
	}
	// Les deux lignes proportionnelles (déterminant nul) : compatibles si les
	// seconds membres le sont aussi
	const compatible =
		isZero(difference(reference.a, other.c, other.a, reference.c)) &&
		isZero(difference(reference.b, other.c, other.b, reference.c));
	if (!compatible) return { kind: 'none' };

	const [u, v] = unknowns;
	if (!isZero(reference.b)) {
		// v = −c/b − (a/b)·u
		const constant = exact(fraction(opposite(reference.c), reference.b));
		const slope = exact(fraction(opposite(reference.a), reference.b));
		return { kind: 'line', free: u, couple: [variable(u), affine(constant, slope, u)] };
	}
	// b = 0 : u est fixé, v libre
	const fixed = exact(fraction(opposite(reference.c), reference.a));
	return { kind: 'line', free: v, couple: [fixed, variable(v)] };
}

/** p·q − r·s, mis en forme canonique. */
function difference(p: MathNode, q: MathNode, r: MathNode, s: MathNode): MathNode {
	return canonicalForm(subtract(multiply(p, q, 'cross'), multiply(r, s, 'cross')));
}

/** La valeur exacte, mise au propre comme les solutions d'une équation. */
function exact(node: MathNode): MathNode {
	return exactValueToShow(canonicalForm(node));
}

function isZero(node: MathNode): boolean {
	const value = computeNumericValue(node);
	return value !== null && Math.abs(value) < ZERO_TOLERANCE;
}

function isNegative(node: MathNode): boolean {
	const value = computeNumericValue(node);
	return value !== null && value < 0;
}

/** |node|, exact. */
function absolute(node: MathNode): MathNode {
	return isNegative(node) ? exact(opposite(node)) : node;
}

/** k·u, écrit `u` pour k = 1. */
function term(coefficient: MathNode, name: string): MathNode {
	const value = computeNumericValue(coefficient);
	return value !== null && Math.abs(value - 1) < ZERO_TOLERANCE
		? variable(name)
		: multiply(coefficient, variable(name), 'implicit');
}

/**
 * p + q·u écrit comme au lycée, le terme positif en tête : `2 x − 3`,
 * `x + 1`, `1 − x`, `−2 x − 3`.
 */
function affine(constant: MathNode, slope: MathNode, name: string): MathNode {
	if (isZero(slope)) return constant;
	const slopeTerm = term(absolute(slope), name);
	const signedTerm = isNegative(slope) ? opposite(slopeTerm) : slopeTerm;
	if (isZero(constant)) return signedTerm;
	if (!isNegative(slope)) {
		return isNegative(constant)
			? subtract(slopeTerm, absolute(constant))
			: add(slopeTerm, constant);
	}
	return isNegative(constant)
		? subtract(opposite(slopeTerm), absolute(constant))
		: subtract(constant, slopeTerm);
}
