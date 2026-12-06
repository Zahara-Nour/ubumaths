/**
 * Les encadrements [lo ; hi] et leurs opérations : chaque borne est arrondie VERS L'EXTÉRIEUR
 * (lo vers le bas, hi vers le haut), si bien que la valeur exacte reste toujours dedans.
 *
 * @module mathAST/eval/enclosure/arithmetic
 */

import {
	add,
	compare,
	fromFixed,
	magnitude,
	multiply,
	negate,
	ONE,
	quotient,
	rounded,
	signOf,
	ZERO,
	type Binary
} from './binary';

// =============================================================================
// Types
// =============================================================================

/** [lo ; hi], qui contient la valeur exacte. */
export interface Enclosure {
	readonly lo: Binary;
	readonly hi: Binary;
}

/** Le calcul en cours : `p` bits de mantisse, et l'heure limite (`Date.now()`). */
export interface Context {
	readonly p: number;
	readonly deadline: number;
}

/** Pourquoi un encadrement ne tranche pas : une valeur, ou une partie entière. */
export type UndecidedReason = 'value' | 'integer';

// =============================================================================
// Erreurs
// =============================================================================

/**
 * L'encadrement est trop large pour trancher (un argument de part et d'autre d'un bord du
 * domaine, d'un pôle, d'un entier pour une partie entière) : à refaire avec plus de bits.
 */
export class Undecided extends Error {
	constructor(readonly reason: UndecidedReason = 'value') {
		super('encadrement indécis');
	}
}

/** Le temps donné au calcul est écoulé. */
export class OutOfTime extends Error {}

// =============================================================================
// Fonctions
// =============================================================================

/** Lève `OutOfTime` si l'heure limite est passée. */
export function checkTime(ctx: Context): void {
	if (Date.now() > ctx.deadline) throw new OutOfTime();
}

export function point(x: Binary): Enclosure {
	return { lo: x, hi: x };
}

export const ZERO_ENCLOSURE: Enclosure = point(ZERO);
export const ONE_ENCLOSURE: Enclosure = point(ONE);

/** Un encadrement réduit à un seul nombre (la valeur exacte est connue). */
export function isPoint(a: Enclosure): boolean {
	return compare(a.lo, a.hi) === 0;
}

export function fromFraction(n: bigint, d: bigint, ctx: Context): Enclosure {
	const num: Binary = { m: n, e: 0 };
	const den: Binary = { m: d, e: 0 };
	return { lo: quotient(num, den, 'down', ctx.p), hi: quotient(num, den, 'up', ctx.p) };
}

/** S × 2^-w à `error` unités près (virgule fixe), bornes ramenées à `p` bits. */
export function fromFixedWithError(
	value: bigint,
	error: bigint,
	w: number,
	ctx: Context
): Enclosure {
	return {
		lo: rounded(fromFixed(value - error, w), 'down', ctx.p),
		hi: rounded(fromFixed(value + error, w), 'up', ctx.p)
	};
}

export function sum(a: Enclosure, b: Enclosure, ctx: Context): Enclosure {
	return { lo: add(a.lo, b.lo, 'down', ctx.p), hi: add(a.hi, b.hi, 'up', ctx.p) };
}

export function opposite(a: Enclosure): Enclosure {
	return { lo: negate(a.hi), hi: negate(a.lo) };
}

export function difference(a: Enclosure, b: Enclosure, ctx: Context): Enclosure {
	return sum(a, opposite(b), ctx);
}

export function product(a: Enclosure, b: Enclosure, ctx: Context): Enclosure {
	const pairs: [Binary, Binary][] = [
		[a.lo, b.lo],
		[a.lo, b.hi],
		[a.hi, b.lo],
		[a.hi, b.hi]
	];
	const downs = pairs.map(([x, y]) => multiply(x, y, 'down', ctx.p));
	const ups = pairs.map(([x, y]) => multiply(x, y, 'up', ctx.p));
	return { lo: minimum(downs), hi: maximum(ups) };
}

export function minimum(values: readonly Binary[]): Binary {
	return values.reduce((min, x) => (compare(x, min) < 0 ? x : min));
}

export function maximum(values: readonly Binary[]): Binary {
	return values.reduce((max, x) => (compare(x, max) > 0 ? x : max));
}

export function containsZero(a: Enclosure): boolean {
	return signOf(a.lo) <= 0 && signOf(a.hi) >= 0;
}

/** 1/b, si b ne contient pas 0 ; `null` sinon. */
export function reciprocal(b: Enclosure, ctx: Context): Enclosure | null {
	if (containsZero(b)) return null;
	return { lo: quotient(ONE, b.hi, 'down', ctx.p), hi: quotient(ONE, b.lo, 'up', ctx.p) };
}

/** a/b ; un dénominateur qui contient 0 sans y être réduit est indécis. */
export function ratio(a: Enclosure, b: Enclosure, ctx: Context): Enclosure | null {
	const inverse = reciprocal(b, ctx);
	if (inverse !== null) return product(a, inverse, ctx);
	if (isPoint(b)) return null;
	throw new Undecided();
}

/** a^k par exponentiation rapide (k ⩾ 0). */
export function power(a: Enclosure, k: bigint, ctx: Context): Enclosure {
	let result = ONE_ENCLOSURE;
	let base = a;
	for (let rest = k; rest > 0n; rest >>= 1n) {
		if (rest & 1n) result = product(result, base, ctx);
		if (rest > 1n) base = square(base, ctx);
		checkTime(ctx);
	}
	return result;
}

/**
 * a = mantisse × 10^exposant, la mantisse entre 1/2 et 20 environ (a sans 0, PR 2 de
 * `ecarts-mathast-refus-valeurs`) : écrire `√2^{40000000}` en notation scientifique sans passer
 * par sa fraction exacte (20 millions de bits, puis 10^6020599 : 660 ms). 10^|exposant| s'encadre
 * par exponentiation rapide, à la précision du contexte.
 */
export function decimalScaled(
	a: Enclosure,
	ctx: Context
): { readonly mantissa: Enclosure; readonly exponent: number } {
	const exponent = Math.floor((magnitude(a.lo) - 1) * Math.log10(2));
	const scale = power(point({ m: 10n, e: 0 }), BigInt(Math.abs(exponent)), ctx);
	const mantissa = exponent >= 0 ? ratio(a, scale, ctx) : product(a, scale, ctx);
	// 10^k ne contient jamais 0 : `ratio` ne rend pas `null`
	if (mantissa === null) throw new Undecided();
	return { mantissa, exponent };
}

/** a², jamais négatif (le produit de deux bornes de signes contraires le serait). */
export function square(a: Enclosure, ctx: Context): Enclosure {
	const raw = product(a, a, ctx);
	return containsZero(a) ? { lo: ZERO, hi: raw.hi } : raw;
}

/** La largeur hi − lo, arrondie vers le haut. */
export function width(a: Enclosure, ctx: Context): Binary {
	return add(a.hi, negate(a.lo), 'up', ctx.p);
}

/** L'entier exact d'un encadrement réduit à un point entier, ou `null`. */
export function integerOf(a: Enclosure): bigint | null {
	if (!isPoint(a)) return null;
	const { m, e } = a.lo;
	if (e >= 0) return e > 64 ? null : m << BigInt(e);
	const unit = 1n << BigInt(-e);
	return m % unit === 0n ? m / unit : null;
}

/** Les bornes ramenées dans [min ; max] (sin, cos dans [−1 ; 1]). */
export function clamped(a: Enclosure, min: Binary, max: Binary): Enclosure {
	return {
		lo: compare(a.lo, min) < 0 ? min : a.lo,
		hi: compare(a.hi, max) > 0 ? max : a.hi
	};
}

/** f croissante : f([lo ; hi]) = [f(lo).lo ; f(hi).hi]. */
export function increasing(a: Enclosure, f: (x: Binary) => Enclosure): Enclosure {
	if (isPoint(a)) return f(a.lo);
	return { lo: f(a.lo).lo, hi: f(a.hi).hi };
}
