/**
 * Les fonctions de la calculatrice sur des encadrements : exp, ln, racines, trigonométrie et
 * réciproques, fonctions hyperboliques.
 *
 * Méthode : chaque fonction se calcule en un POINT (un nombre binaire exact) par une série en
 * virgule fixe, à w = p + 64 bits, avec une borne de son erreur (chaque division tronquée coûte
 * moins d'une unité) ; l'argument est d'abord ramené près de 0 (exp : divisé par 2^s puis
 * élevé au carré s fois ; ln : x = y × 2^k ; trigonométrie : moins le multiple de π/2 le plus
 * proche, avec un π aussi long qu'il le faut ; arctan : trois divisions par deux de l'angle).
 * Sur un encadrement, une fonction croissante se prend aux deux bornes ; sin et cos, au bout
 * bas, élargis de la largeur de l'encadrement (leur pente ne dépasse pas 1).
 *
 * Hors du domaine (ln d'un négatif, arcsin(2)) : `null`, le calcul exact refuse déjà avec sa
 * phrase. Un encadrement de part et d'autre d'un bord du domaine ou d'un pôle : `Undecided`.
 *
 * @module mathAST/eval/enclosure/functions
 */

import {
	bitLength,
	compare,
	divide,
	floorOf,
	fromFixed,
	integerRoot,
	magnitude,
	negate,
	ONE,
	OutOfRange,
	rounded,
	signOf,
	toFixed,
	toFraction,
	ZERO,
	type Binary
} from './binary';
import {
	checkTime,
	clamped,
	containsZero,
	difference,
	fromFixedWithError,
	fromFraction,
	increasing,
	isPoint,
	maximum,
	ONE_ENCLOSURE,
	opposite,
	point,
	product,
	ratio,
	reciprocal,
	square,
	sum,
	Undecided,
	width,
	ZERO_ENCLOSURE,
	type Context,
	type Enclosure
} from './arithmetic';
import { ln2Fixed, piFixed } from './constants';

// =============================================================================
// Constantes
// =============================================================================

/** Les bits de garde des séries, au-delà de la précision demandée. */
const GUARD = 64;

/** |x| ⩾ 2^64 : e^x sort des exposants représentables. */
const MAX_EXP_MAGNITUDE = 64;

/** Un argument de sin, cos plus grand que 2^20000 n'est pas réduit (π de 20 000 bits). */
const MAX_TRIG_MAGNITUDE = 20000;

/** Les divisions par deux de l'angle avant la série d'arctan. */
const ATAN_HALVINGS = 3;

/** Au-delà, une racine n-ième n'est pas encadrée. */
export const MAX_ROOT_INDEX = 64;

const HALF: Binary = { m: 1n, e: -1 };
const MINUS_ONE: Binary = { m: -1n, e: 0 };

// =============================================================================
// Fonctions
// =============================================================================

/** Les bornes ramenées à la précision du contexte, vers l'extérieur. */
function roundedTo(a: Enclosure, ctx: Context): Enclosure {
	return { lo: rounded(a.lo, 'down', ctx.p), hi: rounded(a.hi, 'up', ctx.p) };
}

function halved(a: Enclosure, ctx: Context): Enclosure {
	return product(a, point(HALF), ctx);
}

function absolute(x: bigint): bigint {
	return x < 0n ? -x : x;
}

/**
 * a × b × 2^-w, tronqué VERS 0 (moins d'une unité d'erreur). Un décalage `>>` arrondit vers −∞ :
 * un terme de série négatif restait à −1 et la série ne finissait jamais.
 */
function scaledProduct(a: bigint, b: bigint, w: number): bigint {
	const value = a * b;
	return value < 0n ? -(-value >> BigInt(w)) : value >> BigInt(w);
}

/** π, encadré. */
export function piEnclosure(ctx: Context): Enclosure {
	const w = ctx.p + GUARD;
	const pi = piFixed(w);
	return fromFixedWithError(pi.value, pi.error, w, ctx);
}

// ---------------------------------------------------------------------------
// Exponentielle et logarithme
// ---------------------------------------------------------------------------

/** e^x en un point. */
function expAt(x: Binary, ctx: Context): Enclosure {
	if (x.m === 0n) return ONE_ENCLOSURE;
	const mag = magnitude(x);
	if (mag > MAX_EXP_MAGNITUDE) throw new OutOfRange();
	// r = x / 2^s, |r| < 2^-10 ; e^x = (e^r)^(2^s), chaque carré double l'erreur relative
	const s = Math.max(0, mag + 10);
	const w = ctx.p + s + GUARD;
	const r = toFixed({ m: x.m, e: x.e - s }, w, 'down');
	const one = 1n << BigInt(w);
	let term = one;
	let total = one;
	let steps = 0;
	for (let k = 1n; term !== 0n; k += 1n) {
		term = scaledProduct(term, r, w) / k;
		total += term;
		steps += 1;
		if (steps % 64 === 0) checkTime(ctx);
	}
	const inner: Context = { p: w, deadline: ctx.deadline };
	let result = fromFixedWithError(total, BigInt(2 * steps + 8), w, inner);
	for (let i = 0; i < s; i += 1) {
		result = square(result, inner);
		if (i % 16 === 15) checkTime(ctx);
	}
	return roundedTo(result, ctx);
}

export function exp(a: Enclosure, ctx: Context): Enclosure {
	return increasing(a, (x) => expAt(x, ctx));
}

/** ln x en un point x > 0. */
function lnAt(x: Binary, ctx: Context): Enclosure {
	// x = y × 2^k, y dans [3/4 ; 3/2[ : t = (y − 1)/(y + 1) dans ]−1/7 ; 1/5[
	let k = magnitude(x) - 1;
	if (compare({ m: x.m, e: x.e - k }, { m: 3n, e: -1 }) >= 0) k += 1;
	const w = ctx.p + GUARD + bitLength(BigInt(Math.abs(k)));
	const y = toFixed({ m: x.m, e: x.e - k }, w, 'down');
	const one = 1n << BigInt(w);
	const t = ((y - one) << BigInt(w)) / (y + one);
	const t2 = scaledProduct(t, t, w);
	let term = t;
	let total = 0n;
	let steps = 0n;
	for (let j = 0n; term !== 0n; j += 1n) {
		total += term / (2n * j + 1n);
		term = scaledProduct(term, t2, w);
		steps += 1n;
		if (steps % 64n === 0n) checkTime(ctx);
	}
	// ln y = 2 artanh(t) ; l'erreur de t (2 unités) compte pour 2 / (1 − t²) < 2,1
	let value = 2n * total;
	let error = 2n * (2n * steps + 4n) + 8n;
	if (k !== 0) {
		const ln2 = ln2Fixed(w);
		value += BigInt(k) * ln2.value;
		error += BigInt(Math.abs(k)) * ln2.error;
	}
	return fromFixedWithError(value, error, w, ctx);
}

/** ln, `null` hors du domaine. */
export function ln(a: Enclosure, ctx: Context): Enclosure | null {
	if (signOf(a.lo) > 0) return increasing(a, (x) => lnAt(x, ctx));
	if (signOf(a.hi) <= 0) return null;
	throw new Undecided();
}

/** log_b(a) = ln a / ln b, `null` hors du domaine (b ⩽ 0, b = 1). */
export function logBase(a: Enclosure, base: Enclosure, ctx: Context): Enclosure | null {
	const top = ln(a, ctx);
	const bottom = ln(base, ctx);
	if (top === null || bottom === null) return null;
	return ratio(top, bottom, ctx);
}

/** x^y = e^(y ln x), x > 0 ; 0^y = 0 pour y > 0. */
export function generalPower(base: Enclosure, exponent: Enclosure, ctx: Context): Enclosure | null {
	if (isPoint(base) && signOf(base.lo) === 0) {
		if (signOf(exponent.lo) > 0) return ZERO_ENCLOSURE;
		if (signOf(exponent.hi) <= 0) return null;
		throw new Undecided();
	}
	const logarithm = ln(base, ctx);
	return logarithm === null ? null : exp(product(exponent, logarithm, ctx), ctx);
}

// ---------------------------------------------------------------------------
// Racines
// ---------------------------------------------------------------------------

/** ⁿ√x en un point x ⩾ 0 : la racine entière, en dessous et au-dessus. */
function rootAt(x: Binary, n: number, ctx: Context): Enclosure {
	if (x.m === 0n) return ZERO_ENCLOSURE;
	const w = ctx.p + GUARD - Math.floor(magnitude(x) / n);
	const lowRadicand = toFixed(x, n * w, 'down');
	const highRadicand = toFixed(x, n * w, 'up');
	const low = integerRoot(lowRadicand, n);
	let high = integerRoot(highRadicand, n);
	if (high ** BigInt(n) < highRadicand) high += 1n;
	return {
		lo: rounded(fromFixed(low, w), 'down', ctx.p),
		hi: rounded(fromFixed(high, w), 'up', ctx.p)
	};
}

/**
 * ⁿ√a ; indice impair : définie sur ℝ (ⁿ√−x = −ⁿ√x). Un indice au-delà de 64 : e^(ln(a)/n), pour
 * a > 0 (`e^{10^{-30}}`, que le calcul exact écrit en racine 10³⁰-ième). `null` hors du domaine.
 */
export function root(a: Enclosure, index: bigint, ctx: Context): Enclosure | null {
	if (index < 1n) return null;
	if (index === 1n) return a;
	const odd = index % 2n === 1n;
	if (index > BigInt(MAX_ROOT_INDEX)) {
		// Indice impair d'un négatif : ⁿ√−x = −ⁿ√x
		if (odd && signOf(a.hi) < 0) {
			const mirrored = root(opposite(a), index, ctx);
			return mirrored === null ? null : opposite(mirrored);
		}
		if (signOf(a.lo) <= 0) {
			if (isPoint(a) && signOf(a.lo) === 0) return ZERO_ENCLOSURE;
			if (odd || signOf(a.hi) > 0) throw new Undecided();
			return null;
		}
		const logarithm = ln(a, ctx);
		if (logarithm === null) return null;
		return exp(product(logarithm, fromFraction(1n, index, ctx), ctx), ctx);
	}
	const n = Number(index);
	const at = (x: Binary): Enclosure =>
		signOf(x) >= 0 ? rootAt(x, n, ctx) : opposite(rootAt(negate(x), n, ctx));
	if (odd || signOf(a.lo) >= 0) return increasing(a, at);
	if (signOf(a.hi) < 0) return null;
	throw new Undecided();
}

// ---------------------------------------------------------------------------
// Trigonométrie
// ---------------------------------------------------------------------------

/** sin x et cos x en un point. */
function sinCosAt(x: Binary, ctx: Context): { sin: Enclosure; cos: Enclosure } {
	if (x.m === 0n) return { sin: ZERO_ENCLOSURE, cos: ONE_ENCLOSURE };
	const mag = magnitude(x);
	if (mag > MAX_TRIG_MAGNITUDE) throw new OutOfRange();
	const w = ctx.p + GUARD;
	// La réduction se fait avec `extra` bits de plus, ceux de la partie entière de x
	const extra = Math.max(0, mag) + 8;
	const wide = w + extra;
	const xFixed = toFixed(x, wide, 'down');
	const pi = piFixed(wide);
	const halfPi = pi.value >> 1n;
	const halfPiError = pi.error / 2n + 2n;
	// k = le multiple de π/2 le plus proche ; r = x − k π/2, |r| ⩽ π/4 (à peu près)
	const k = divide(2n * xFixed + halfPi, 2n * halfPi, 'down');
	const reducedWide = xFixed - k * halfPi;
	const reducedWideError = 1n + absolute(k) * halfPiError;
	const r = reducedWide >> BigInt(extra);
	const rError = (reducedWideError >> BigInt(extra)) + 2n;
	checkTime(ctx);
	const r2 = scaledProduct(r, r, w);
	const one = 1n << BigInt(w);
	const series = (first: bigint, offset: bigint): { value: bigint; steps: bigint } => {
		let term = first;
		let total = 0n;
		let steps = 0n;
		for (let j = 1n; term !== 0n; j += 1n) {
			total += term;
			term = -scaledProduct(term, r2, w) / ((2n * j - offset) * (2n * j + 1n - offset));
			steps += 1n;
			if (steps % 64n === 0n) checkTime(ctx);
		}
		return { value: total, steps };
	};
	const s = series(r, 0n);
	const c = series(one, 1n);
	// Erreur : les pas de la série, et celle de r (pente au plus 1), comptée large
	const sinR = fromFixedWithError(s.value, 2n * s.steps + 8n + 3n * rError, w, ctx);
	const cosR = fromFixedWithError(c.value, 2n * c.steps + 8n + 3n * rError, w, ctx);
	const quadrant = Number(((k % 4n) + 4n) % 4n);
	const bounded = (e: Enclosure) => clamped(e, MINUS_ONE, ONE);
	switch (quadrant) {
		case 0:
			return { sin: bounded(sinR), cos: bounded(cosR) };
		case 1:
			return { sin: bounded(cosR), cos: bounded(opposite(sinR)) };
		case 2:
			return { sin: bounded(opposite(sinR)), cos: bounded(opposite(cosR)) };
		default:
			return { sin: bounded(opposite(cosR)), cos: bounded(sinR) };
	}
}

/** sin ou cos d'un encadrement : au bout bas, élargi de la largeur (pente au plus 1). */
function sinOrCos(a: Enclosure, which: 'sin' | 'cos', ctx: Context): Enclosure {
	const atLow = sinCosAt(a.lo, ctx)[which];
	if (isPoint(a)) return atLow;
	const spread = width(a, ctx);
	return clamped(
		{
			lo: sum(atLow, { lo: negate(spread), hi: ZERO }, ctx).lo,
			hi: sum(atLow, { lo: ZERO, hi: spread }, ctx).hi
		},
		MINUS_ONE,
		ONE
	);
}

export function sin(a: Enclosure, ctx: Context): Enclosure {
	return sinOrCos(a, 'sin', ctx);
}

export function cos(a: Enclosure, ctx: Context): Enclosure {
	return sinOrCos(a, 'cos', ctx);
}

/** tan = sin / cos : un cosinus qui peut s'annuler (pôle) est indécis. */
export function tan(a: Enclosure, ctx: Context): Enclosure | null {
	return ratio(sin(a, ctx), cos(a, ctx), ctx);
}

/** arctan en un point. */
function atanAt(x: Binary, ctx: Context): Enclosure {
	if (x.m === 0n) return ZERO_ENCLOSURE;
	const negative = x.m < 0n;
	const size: Binary = { m: absolute(x.m), e: x.e };
	const w = ctx.p + GUARD + 8;
	const one = 1n << BigInt(w);
	// |x| > 1 : arctan x = π/2 − arctan(1/x)
	const flipped = compare(size, ONE) > 0;
	let u: bigint;
	if (flipped) {
		const shift = w - size.e;
		u = shift >= 0 ? (1n << BigInt(shift)) / size.m : 0n;
	} else {
		u = toFixed(size, w, 'down');
	}
	// arctan u = 2 arctan(u / (1 + √(1 + u²))), trois fois : u < 0,1
	for (let i = 0; i < ATAN_HALVINGS; i += 1) {
		const u2 = scaledProduct(u, u, w);
		const s = integerRoot((one + u2) << BigInt(w), 2);
		u = (u << BigInt(w)) / (one + s);
	}
	const u2 = scaledProduct(u, u, w);
	let term = u;
	let total = 0n;
	let steps = 0n;
	for (let j = 0n; term !== 0n; j += 1n) {
		const part = term / (2n * j + 1n);
		total += j % 2n === 0n ? part : -part;
		term = scaledProduct(term, u2, w);
		steps += 1n;
		if (steps % 64n === 0n) checkTime(ctx);
	}
	let value = total << BigInt(ATAN_HALVINGS);
	let error = (2n * steps + 8n + 4n * BigInt(ATAN_HALVINGS)) << BigInt(ATAN_HALVINGS);
	if (flipped) {
		const pi = piFixed(w);
		value = (pi.value >> 1n) - value;
		error += pi.error / 2n + 2n;
	}
	return fromFixedWithError(negative ? -value : value, error, w, ctx);
}

export function atan(a: Enclosure, ctx: Context): Enclosure {
	return increasing(a, (x) => atanAt(x, ctx));
}

/** a dans [−1 ; 1] : `null` tout entier dehors, indécis à cheval sur un bord. */
function withinUnit(a: Enclosure): boolean {
	if (compare(a.hi, MINUS_ONE) < 0 || compare(a.lo, ONE) > 0) return false;
	if (compare(a.lo, MINUS_ONE) < 0 || compare(a.hi, ONE) > 0) throw new Undecided();
	return true;
}

/** arcsin en un point de [−1 ; 1] : arctan(x / √(1 − x²)), ±π/2 aux bords. */
function asinAt(x: Binary, ctx: Context): Enclosure {
	const halfPi = halved(piEnclosure(ctx), ctx);
	if (compare(x, ONE) === 0) return halfPi;
	if (compare(x, MINUS_ONE) === 0) return opposite(halfPi);
	const value = point(x);
	const complement = root(difference(ONE_ENCLOSURE, square(value, ctx), ctx), 2n, ctx);
	if (complement === null) throw new Undecided();
	const tangent = ratio(value, complement, ctx);
	if (tangent === null) throw new Undecided();
	return atan(tangent, ctx);
}

export function asin(a: Enclosure, ctx: Context): Enclosure | null {
	if (!withinUnit(a)) return null;
	return increasing(a, (x) => asinAt(x, ctx));
}

/** arccos = π/2 − arcsin. */
export function acos(a: Enclosure, ctx: Context): Enclosure | null {
	const angle = asin(a, ctx);
	if (angle === null) return null;
	return difference(halved(piEnclosure(ctx), ctx), angle, ctx);
}

// ---------------------------------------------------------------------------
// Fonctions hyperboliques
// ---------------------------------------------------------------------------

/** (e^x − e^−x)/2 ou (e^x + e^−x)/2 en un point. */
function hyperbolicAt(x: Binary, which: 'sinh' | 'cosh', ctx: Context): Enclosure {
	const growing = expAt(x, ctx);
	const shrinking = reciprocal(growing, ctx);
	if (shrinking === null) throw new Undecided();
	const combined =
		which === 'sinh' ? difference(growing, shrinking, ctx) : sum(growing, shrinking, ctx);
	return halved(combined, ctx);
}

export function sinh(a: Enclosure, ctx: Context): Enclosure {
	return increasing(a, (x) => hyperbolicAt(x, 'sinh', ctx));
}

/** cosh, paire : minimum 1 en 0. */
export function cosh(a: Enclosure, ctx: Context): Enclosure {
	const at = (x: Binary) => hyperbolicAt(x, 'cosh', ctx);
	if (isPoint(a)) return at(a.lo);
	if (containsZero(a)) return { lo: ONE, hi: maximum([at(a.lo).hi, at(a.hi).hi]) };
	if (signOf(a.lo) > 0) return increasing(a, at);
	return { lo: at(a.hi).lo, hi: at(a.lo).hi };
}

/** tanh = (e^{2x} − 1)/(e^{2x} + 1), croissante. */
export function tanh(a: Enclosure, ctx: Context): Enclosure {
	return increasing(a, (x) => {
		const growing = expAt({ m: x.m, e: x.e + 1 }, ctx);
		const value = ratio(
			difference(growing, ONE_ENCLOSURE, ctx),
			sum(growing, ONE_ENCLOSURE, ctx),
			ctx
		);
		if (value === null) throw new Undecided();
		return clamped(value, MINUS_ONE, ONE);
	});
}

/** argsh x = ln(x + √(x² + 1)) pour x ⩾ 0, impaire. */
export function asinh(a: Enclosure, ctx: Context): Enclosure {
	const positive = (x: Binary): Enclosure => {
		const value = point(x);
		const radical = root(sum(square(value, ctx), ONE_ENCLOSURE, ctx), 2n, ctx);
		const logarithm = radical === null ? null : ln(sum(value, radical, ctx), ctx);
		if (logarithm === null) throw new Undecided();
		return logarithm;
	};
	return increasing(a, (x) => (signOf(x) >= 0 ? positive(x) : opposite(positive(negate(x)))));
}

/** argch x = ln(x + √(x² − 1)), x ⩾ 1. */
export function acosh(a: Enclosure, ctx: Context): Enclosure | null {
	if (compare(a.hi, ONE) < 0) return null;
	if (compare(a.lo, ONE) < 0) throw new Undecided();
	return increasing(a, (x) => {
		const value = point(x);
		const radical = root(difference(square(value, ctx), ONE_ENCLOSURE, ctx), 2n, ctx);
		const logarithm = radical === null ? null : ln(sum(value, radical, ctx), ctx);
		if (logarithm === null) throw new Undecided();
		return logarithm;
	});
}

/** argth x = ln((1 + x)/(1 − x))/2, |x| < 1. */
export function atanh(a: Enclosure, ctx: Context): Enclosure | null {
	if (compare(a.hi, MINUS_ONE) <= 0 || compare(a.lo, ONE) >= 0) return null;
	if (compare(a.lo, MINUS_ONE) <= 0 || compare(a.hi, ONE) >= 0) throw new Undecided();
	return increasing(a, (x) => {
		const value = point(x);
		const quotientValue = ratio(
			sum(ONE_ENCLOSURE, value, ctx),
			difference(ONE_ENCLOSURE, value, ctx),
			ctx
		);
		const logarithm = quotientValue === null ? null : ln(quotientValue, ctx);
		if (logarithm === null) throw new Undecided();
		return halved(logarithm, ctx);
	});
}

// ---------------------------------------------------------------------------
// Valeur absolue, signe, parties entières
// ---------------------------------------------------------------------------

export function abs(a: Enclosure): Enclosure {
	if (signOf(a.lo) >= 0) return a;
	if (signOf(a.hi) <= 0) return opposite(a);
	const top = maximum([negate(a.lo), a.hi]);
	return { lo: ZERO, hi: top };
}

/** Le signe, s'il est sûr. */
export function sign(a: Enclosure): Enclosure {
	if (signOf(a.lo) > 0) return ONE_ENCLOSURE;
	if (signOf(a.hi) < 0) return point(MINUS_ONE);
	if (isPoint(a)) return ZERO_ENCLOSURE;
	throw new Undecided();
}

/** ⌊x⌋ (floor), ⌈x⌉ (ceil) ou l'entier le plus proche (round, la moitié loin de zéro, V225), si l'entier est sûr. */
export function integerPart(a: Enclosure, kind: 'floor' | 'ceil' | 'round'): Enclosure {
	const at = (x: Binary): bigint => {
		if (kind === 'floor') return floorOf(x);
		if (kind === 'ceil') return -floorOf(negate(x));
		// V225 : la moitié loin de zéro, comme `normalize` (`round(-2,5)` = −3)
		const { n, d } = toFraction(x);
		return n < 0n ? -divide(-2n * n + d, 2n * d, 'down') : divide(2n * n + d, 2n * d, 'down');
	};
	const low = at(a.lo);
	const high = at(a.hi);
	if (low !== high) throw new Undecided('integer');
	return point({ m: low, e: 0 });
}
