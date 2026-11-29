/**
 * Lecture et écriture exactes des points `c + q·π` (c, q rationnels).
 *
 * Déménagé de `domain/periodic-families.ts` (ADR 0047) : la brique des
 * points périodiques en a besoin, et elle n'importe ni le domaine ni le
 * solveur. Le domaine y lit et y écrit ses bases et ses périodes.
 *
 * @module mathAST/periodic-points/exact
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import {
	ZERO as RATIONAL_ZERO,
	ONE as RATIONAL_ONE,
	absBigInt,
	addRational,
	subRational,
	mulRational,
	divRational,
	ceilRational,
	negRational,
	isZero as isRationalZero,
	isNegative as isRationalNegative
} from '../normal/rational';
import { extractRational } from '../common/numeric';
import {
	number as numberNode,
	divide,
	multiply,
	add,
	subtract,
	opposite,
	piConstant
} from '../factory';

// =============================================================================
// Types
// =============================================================================

/** Un point ou une période exacts : c + q·π, c et q rationnels. */
export interface PiAffine {
	readonly c: Rational;
	readonly q: Rational;
}

// =============================================================================
// Rationnels
// =============================================================================

function gcdBig(a: bigint, b: bigint): bigint {
	let [x, y] = [a < 0n ? -a : a, b < 0n ? -b : b];
	while (y !== 0n) [x, y] = [y, x % y];
	return x;
}

/** Le PPCM de deux entiers positifs. */
export function lcmBig(a: bigint, b: bigint): bigint {
	return (a / gcdBig(a, b)) * b;
}

/** La fraction irréductible (dénominateur gardé positif par `normal/rational`). */
export function reduceRational(r: Rational): Rational {
	const g = gcdBig(r.n, r.d);
	return g === 0n ? r : { n: r.n / g, d: r.d / g };
}

/** Deux rationnels égaux (pas forcément irréductibles). */
export function sameRational(a: Rational, b: Rational): boolean {
	return subRational(a, b).n === 0n;
}

/** `a/b` est un entier (b ≠ 0). */
export function isIntegerRatio(a: Rational, b: Rational): boolean {
	const ratio = divRational(a, b);
	return ratio.n % ratio.d === 0n;
}

// =============================================================================
// Lecture
// =============================================================================

/**
 * Le nombre de périodes `p·π` à retirer de `q·π` pour l'amener dans
 * ]−p/2 ; p/2] (au plus près de 0, le positif à égalité).
 */
export function turnsToCentre(q: Rational, p: Rational): bigint {
	return ceilRational(subRational(divRational(q, p), { n: 1n, d: 2n }));
}

/**
 * La base a un décalage sans π (c ≠ 0) et une des bases de même décalage
 * s'écrit sans π modulo la période (`−2 + kπ` pour `π − 2 + kπ`). Sa famille
 * s'écrit alors « en u, puis décalée » : la valeur sans π est la base, les
 * autres de part et d'autre d'elle (`−3 − π/4 ; −3 ; π/4 − 3`), comme la
 * réponse sans décalage (`−π/4 ; 0 ; π/4`). ADR 0047, amendement du 2026-11-29.
 */
export function hasPiFreeSibling(base: PiAffine, all: readonly PiAffine[], p: Rational): boolean {
	if (isRationalZero(base.c)) return false;
	return all.some((other) => sameRational(other.c, base.c) && isIntegerRatio(other.q, p));
}

/** `c + q·π` lu sur un nœud (`π/4`, `1 + π/2`, `−3π/2`) ; `null` sinon. */
export function piAffineParts(node: MathNode): PiAffine | null {
	switch (node.type) {
		case 'constant':
			return node.constant === 'pi' ? { c: RATIONAL_ZERO, q: RATIONAL_ONE } : null;
		case 'number': {
			const value = extractRational(node);
			return value && { c: value, q: RATIONAL_ZERO };
		}
		case 'delimiter':
			return piAffineParts(node.content);
		case 'opposite': {
			const inner = piAffineParts(node.operand);
			return inner && { c: negRational(inner.c), q: negRational(inner.q) };
		}
		case 'addition':
		case 'subtraction': {
			const left = piAffineParts(node.left);
			const right = piAffineParts(node.right);
			if (left === null || right === null) return null;
			const combine = node.type === 'addition' ? addRational : subRational;
			return { c: combine(left.c, right.c), q: combine(left.q, right.q) };
		}
		case 'multiplication': {
			const left = piAffineParts(node.left);
			const right = piAffineParts(node.right);
			if (left === null || right === null) return null;
			// Un des deux facteurs est un rationnel pur (pas de π² ici)
			if (!isRationalZero(left.q) && !isRationalZero(right.q)) return null;
			const [scale, other] = isRationalZero(left.q) ? [left.c, right] : [right.c, left];
			return { c: mulRational(scale, other.c), q: mulRational(scale, other.q) };
		}
		case 'division': {
			const top = piAffineParts(node.numerator);
			const bottom = piAffineParts(node.denominator);
			if (top === null || bottom === null) return null;
			if (!isRationalZero(bottom.q) || isRationalZero(bottom.c)) return null;
			return { c: divRational(top.c, bottom.c), q: divRational(top.q, bottom.c) };
		}
		default:
			return null;
	}
}

/** q·π lu sur une période : un multiple rationnel STRICTEMENT POSITIF de π ; `null` sinon. */
export function piPeriodParts(node: MathNode): Rational | null {
	const parts = piAffineParts(node);
	if (parts === null || !isRationalZero(parts.c)) return null;
	if (isRationalZero(parts.q) || isRationalNegative(parts.q)) return null;
	return parts.q;
}

// =============================================================================
// Écriture
// =============================================================================

/** Nœud d'un rationnel : `3`, `opposite(3)`, `1/3` (inline), `opposite(1/3)`. */
export function rationalNode(r: Rational): MathNode {
	const negative = isRationalNegative(r);
	const n = absBigInt(r.n);
	const body: MathNode =
		r.d === 1n
			? numberNode(n.toString())
			: divide(numberNode(n.toString()), numberNode(r.d.toString()), 'inline');
	return negative ? opposite(body) : body;
}

/** q·π exact : `π`, `π/4`, `3π/2`, `−π/4`. */
export function piMultipleNode(q: Rational): MathNode {
	const negative = isRationalNegative(q);
	const n = negative ? -q.n : q.n;
	const pi = piConstant();
	const top: MathNode = n === 1n ? pi : multiply(numberNode(n.toString()), pi, 'implicit');
	const body: MathNode = q.d === 1n ? top : divide(top, numberNode(q.d.toString()), 'inline');
	return negative ? opposite(body) : body;
}

/**
 * c + q·π écrit comme le solveur écrit ses solutions, le terme positif
 * d'abord : `π/4`, `1 + π/2`, `1 − π/2`, `π/2 − 1`, `−1 − π/2`, `0`.
 * Jamais `1 + −π/2`.
 */
export function piAffineNode(c: Rational, q: Rational): MathNode {
	const reduced = reduceRational(q);
	if (isRationalZero(reduced)) return rationalNode(c);
	if (isRationalZero(c)) return piMultipleNode(reduced);
	const piNegative = isRationalNegative(reduced);
	const piAbs = piMultipleNode(piNegative ? negRational(reduced) : reduced);
	if (!isRationalNegative(c)) {
		return piNegative ? subtract(rationalNode(c), piAbs) : add(rationalNode(c), piAbs);
	}
	// c < 0 : π/2 − 1 ; les deux négatifs : −1 − π/2
	return piNegative
		? subtract(rationalNode(c), piAbs)
		: subtract(piAbs, rationalNode(negRational(c)));
}
