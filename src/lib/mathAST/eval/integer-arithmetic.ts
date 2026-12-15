/**
 * Arithmétique des entiers naturels : division euclidienne et décomposition en
 * facteurs premiers (K6 du chantier calculatrice). Sur des `bigint`, sans
 * arrondi ; l'appelant borne les nombres (10¹² au plus : la décomposition
 * essaie les diviseurs jusqu'à la racine, un million au plus).
 *
 * @module mathAST/eval/integer-arithmetic
 */

// Types

export interface EuclideanDivision {
	readonly quotient: bigint;
	readonly remainder: bigint;
}

/** Un facteur premier et son exposant : 360 → (2, 3), (3, 2), (5, 1). */
export interface PrimePower {
	readonly prime: bigint;
	readonly exponent: number;
}

// Fonctions

/** `a = b × q + r`, 0 ≤ r < b. a ≥ 0 et b > 0 : à l'appelant de le garantir. */
export function euclideanDivision(a: bigint, b: bigint): EuclideanDivision {
	return { quotient: a / b, remainder: a % b };
}

/** Les facteurs premiers de n ≥ 1, du plus petit au plus grand ; 1 → aucun. */
export function primeFactorization(n: bigint): PrimePower[] {
	const factors: PrimePower[] = [];
	let remaining = n;
	for (let divisor = 2n; divisor * divisor <= remaining; divisor += divisor === 2n ? 1n : 2n) {
		let exponent = 0;
		while (remaining % divisor === 0n) {
			remaining /= divisor;
			exponent++;
		}
		if (exponent > 0) factors.push({ prime: divisor, exponent });
	}
	if (remaining > 1n) factors.push({ prime: remaining, exponent: 1 });
	return factors;
}
