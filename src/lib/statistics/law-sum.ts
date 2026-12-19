/**
 * Statistiques — loi de la somme de deux variables aléatoires finies et
 * indépendantes (chantier lois-post-bac, PR L1e ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 5) : P(S = s) = Σ P(X = x)·P(Y = y)
 * sur les paires x + y = s, en fractions EXACTES.
 *
 * Chaque loi est mise sur un dénominateur commun (b^n pour B(n ; a/b)) : une
 * multiplication d'entiers par paire, une seule réduction par valeur de S —
 * B(500 ; 0,3) + B(499 ; 0,5) reste instantané.
 *
 * ⚠️ Aucun import `#lib` : voir `statistics/describe`.
 *
 * @module statistics/law-sum
 */

import { Fraction } from './fraction';

// =============================================================================
// Types
// =============================================================================

/** Une loi finie : valeurs distinctes, probabilités exactes (même longueur) */
export interface FiniteLaw {
	readonly values: readonly Fraction[];
	readonly probabilities: readonly Fraction[];
}

/** La loi de S, valeurs croissantes, ou le nombre de valeurs qu'elle aurait (trop) */
export type FiniteSumOutcome =
	{ readonly ok: true; readonly law: FiniteLaw } | { readonly ok: false; readonly count: number };

// =============================================================================
// Fonctions
// =============================================================================

function gcd(a: bigint, b: bigint): bigint {
	let x = a < 0n ? -a : a;
	let y = b < 0n ? -b : b;
	while (y !== 0n) [x, y] = [y, x % y];
	return x;
}

/** Les numérateurs d'une loi sur le plus petit dénominateur commun */
function onCommonDenominator(probabilities: readonly Fraction[]): {
	numerators: bigint[];
	denominator: bigint;
} {
	let denominator = 1n;
	for (const p of probabilities) denominator = (denominator / gcd(denominator, p.den)) * p.den;
	return { numerators: probabilities.map((p) => p.num * (denominator / p.den)), denominator };
}

/** Toutes les valeurs entières ? (le cas des dés et des lois binomiales : un tableau suffit) */
function integers(values: readonly Fraction[]): boolean {
	return values.every((v) => v.den === 1n && Number.isSafeInteger(Number(v.num)));
}

/**
 * La loi de X + Y, X et Y indépendantes ; les valeurs de probabilité nulle
 * sont retirées. Au-delà de `maxValues` valeurs, rien n'est calculé.
 */
export function finiteLawSum(x: FiniteLaw, y: FiniteLaw, maxValues: number): FiniteSumOutcome {
	const left = onCommonDenominator(x.probabilities);
	const right = onCommonDenominator(y.probabilities);
	const denominator = left.denominator * right.denominator;
	const kept = (law: FiniteLaw, numerators: bigint[]) =>
		law.values.map((value, i) => ({ value, num: numerators[i] })).filter(({ num }) => num !== 0n);
	const xs = kept(x, left.numerators);
	const ys = kept(y, right.numerators);

	const sums = new Map<string, { value: Fraction; num: bigint }>();
	if (integers(xs.map((e) => e.value)) && integers(ys.map((e) => e.value))) {
		// Valeurs entières : un tableau indexé par s − (min x + min y), compté avant de calculer
		const a = xs.map((e) => Number(e.value.num));
		const b = ys.map((e) => Number(e.value.num));
		const low = Math.min(...a) + Math.min(...b);
		const reached = new Set<number>();
		for (const u of a) for (const v of b) reached.add(u + v);
		if (reached.size > maxValues) return { ok: false, count: reached.size };
		const width = Math.max(...a) + Math.max(...b) - low + 1;
		const totals = new Array<bigint>(width).fill(0n);
		for (const [i, u] of a.entries()) {
			for (const [j, v] of b.entries()) totals[u + v - low] += xs[i].num * ys[j].num;
		}
		const values: Fraction[] = [];
		const probabilities: Fraction[] = [];
		totals.forEach((num, k) => {
			if (num === 0n) return;
			values.push(new Fraction(BigInt(low + k)));
			probabilities.push(new Fraction(num, denominator));
		});
		return { ok: true, law: { values, probabilities } };
	}
	// Valeurs décimales (loi donnée par un tableau, douze valeurs au plus) : par paires
	for (const u of xs) {
		for (const v of ys) {
			const value = u.value.add(v.value);
			const key = value.toString();
			const entry = sums.get(key);
			if (entry === undefined) sums.set(key, { value, num: u.num * v.num });
			else entry.num += u.num * v.num;
		}
	}
	if (sums.size > maxValues) return { ok: false, count: sums.size };
	const sorted = [...sums.values()].sort((p, q) =>
		p.value.greaterThan(q.value) ? 1 : q.value.greaterThan(p.value) ? -1 : 0
	);
	return {
		ok: true,
		law: {
			values: sorted.map((e) => e.value),
			probabilities: sorted.map((e) => new Fraction(e.num, denominator))
		}
	};
}
