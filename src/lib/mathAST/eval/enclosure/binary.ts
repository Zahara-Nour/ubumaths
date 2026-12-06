/**
 * Les nombres binaires m × 2^e de l'encadrement, et leurs opérations arrondies dans une
 * direction donnée (vers le bas pour une borne basse, vers le haut pour une borne haute), à
 * `p` bits de mantisse au plus.
 *
 * Les calculs de séries se font en VIRGULE FIXE : un entier X qui vaut X × 2^-w (`toFixed`,
 * `fromFixed`).
 *
 * @module mathAST/eval/enclosure/binary
 */

// =============================================================================
// Types
// =============================================================================

/** Le nombre binaire m × 2^e. */
export interface Binary {
	readonly m: bigint;
	readonly e: number;
}

export type Direction = 'down' | 'up';

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, l'exposant binaire ne tient plus dans un entier sûr : pas d'encadrement. */
const MAX_BINARY_EXPONENT = 2 ** 50;

export const ZERO: Binary = { m: 0n, e: 0 };
export const ONE: Binary = { m: 1n, e: 0 };

// =============================================================================
// Erreurs
// =============================================================================

/** Hors des exposants représentables : l'encadrement abandonne. */
export class OutOfRange extends Error {}

// =============================================================================
// Fonctions
// =============================================================================

export function bitLength(x: bigint): number {
	return x === 0n ? 0 : (x < 0n ? -x : x).toString(2).length;
}

/** ⌊x / 2^s⌋ ou ⌈x / 2^s⌉ (s ⩾ 0). */
export function shiftRight(x: bigint, s: number, direction: Direction): bigint {
	const shift = BigInt(s);
	return direction === 'down' ? x >> shift : -(-x >> shift);
}

/** ⌊a / b⌋ ou ⌈a / b⌉, b ≠ 0. */
export function divide(a: bigint, b: bigint, direction: Direction): bigint {
	const q = a / b;
	if (q * b === a) return q;
	const negative = a < 0n !== b < 0n;
	// La division de BigInt tronque vers 0
	if (direction === 'down') return negative ? q - 1n : q;
	return negative ? q : q + 1n;
}

/** Ramené à `p` bits au plus, arrondi dans la direction donnée. */
export function rounded(x: Binary, direction: Direction, p: number): Binary {
	if (!Number.isSafeInteger(x.e) || Math.abs(x.e) > MAX_BINARY_EXPONENT) throw new OutOfRange();
	const extra = bitLength(x.m) - p;
	return extra <= 0 ? x : { m: shiftRight(x.m, extra, direction), e: x.e + extra };
}

/** La même valeur, mantisse étendue à `p` bits (exacte). */
function widened(x: Binary, p: number): Binary {
	const missing = p - bitLength(x.m);
	return x.m === 0n || missing <= 0 ? x : { m: x.m << BigInt(missing), e: x.e - missing };
}

export function negate(x: Binary): Binary {
	return { m: -x.m, e: x.e };
}

export function add(a: Binary, b: Binary, direction: Direction, p: number): Binary {
	if (a.m === 0n) return rounded(b, direction, p);
	if (b.m === 0n) return rounded(a, direction, p);
	// Chaque terme d'abord ramené à p bits dans la même direction (toujours rigoureux) : un
	// terme plus long (`floor(2^{1000})`, mantisse de 1 001 bits) faussait la branche « loin »
	const x = widened(rounded(a, direction, p), p);
	const y = widened(rounded(b, direction, p), p);
	const [big, small] = x.e >= y.e ? [x, y] : [y, x];
	const gap = big.e - small.e;
	if (gap <= 2 * p) {
		return rounded({ m: (big.m << BigInt(gap)) + small.m, e: small.e }, direction, p);
	}
	// |small| < 2^(small.e + p) < 2^big.e : moins d'une unité de la dernière position de big —
	// la somme est entre big − 1 et big + 1 unité (sans décaler de millions de bits)
	const toward = direction === 'down' ? (small.m < 0n ? -1n : 0n) : small.m > 0n ? 1n : 0n;
	return rounded({ m: big.m + toward, e: big.e }, direction, p);
}

export function multiply(a: Binary, b: Binary, direction: Direction, p: number): Binary {
	return rounded({ m: a.m * b.m, e: a.e + b.e }, direction, p);
}

export function quotient(a: Binary, b: Binary, direction: Direction, p: number): Binary {
	const top = widened(a, p);
	const shift = 2 * p;
	return rounded(
		{ m: divide(top.m << BigInt(shift), b.m, direction), e: top.e - b.e - shift },
		direction,
		p
	);
}

/** −1, 0 ou 1. */
export function signOf(x: Binary): number {
	return x.m === 0n ? 0 : x.m < 0n ? -1 : 1;
}

/** −1, 0, 1 : a par rapport à b. */
export function compare(a: Binary, b: Binary): number {
	const sa = signOf(a);
	const sb = signOf(b);
	if (sa !== sb) return sa < sb ? -1 : 1;
	if (sa === 0) return 0;
	// Même signe : les magnitudes par leur bit de tête, puis exactement
	const topA = bitLength(a.m) + a.e;
	const topB = bitLength(b.m) + b.e;
	if (topA !== topB) return (topA > topB ? 1 : -1) * sa;
	const e = Math.min(a.e, b.e);
	const ma = a.m << BigInt(a.e - e);
	const mb = b.m << BigInt(b.e - e);
	return ma === mb ? 0 : ma > mb ? 1 : -1;
}

/** Le k tel que 2^(k−1) ⩽ |x| < 2^k (x ≠ 0). */
export function magnitude(x: Binary): number {
	return bitLength(x.m) + x.e;
}

/** ⌊x × 2^w⌋ ou ⌈x × 2^w⌉ : x en virgule fixe à w bits. */
export function toFixed(x: Binary, w: number, direction: Direction): bigint {
	const shift = x.e + w;
	if (shift >= 0) return x.m << BigInt(shift);
	return shiftRight(x.m, -shift, direction);
}

/** X × 2^-w, exactement. */
export function fromFixed(x: bigint, w: number): Binary {
	return { m: x, e: -w };
}

/** La fraction exacte d'un nombre binaire. */
export function toFraction(x: Binary): { readonly n: bigint; readonly d: bigint } {
	return x.e >= 0 ? { n: x.m << BigInt(x.e), d: 1n } : { n: x.m, d: 1n << BigInt(-x.e) };
}

/** La partie entière ⌊x⌋. */
export function floorOf(x: Binary): bigint {
	return x.e >= 0 ? x.m << BigInt(x.e) : x.m >> BigInt(-x.e);
}

/** ⌊N^(1/n)⌋, N ⩾ 0, par la méthode de Newton en entiers. */
export function integerRoot(value: bigint, n: number): bigint {
	if (value < 2n) return value;
	const k = BigInt(n);
	// Départ au-dessus de la racine : 2^⌈bits / n⌉
	let x = 1n << BigInt(Math.ceil(bitLength(value) / n));
	for (;;) {
		const next = ((k - 1n) * x + value / x ** (k - 1n)) / k;
		if (next >= x) break;
		x = next;
	}
	while (x ** k > value) x -= 1n;
	while ((x + 1n) ** k <= value) x += 1n;
	return x;
}
