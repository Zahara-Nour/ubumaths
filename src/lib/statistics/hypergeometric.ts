/**
 * Statistiques — loi hypergéométrique H(N ; K ; n), en valeurs EXACTES
 * (chantier lois-post-bac, PR L4a ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1)
 *
 * n tirages sans remise parmi N individus dont K succès (Q-L4-2 (a)) ; X compte
 * les succès. P(X = k) = C(K, k) · C(N − K, n − k) / C(N, n) : tout se calcule
 * en entiers (BigInt) sur le dénominateur commun C(N, n), comme la binomiale.
 * Valeurs possibles : de max(0, n − (N − K)) à min(n, K).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/hypergeometric
 */

import { Fraction } from './fraction';
import type { RandomVariableLaw } from './random-variable';

// =============================================================================
// Types
// =============================================================================

export interface HypergeometricDistribution {
	/** Taille de la population */
	readonly population: number;
	/** Nombre de succès dans la population */
	readonly successes: number;
	/** Nombre de tirages */
	readonly draws: number;
	/** Plus petite et plus grande valeur possibles */
	readonly lowest: number;
	readonly highest: number;
	/** Numérateurs de P(X = k), k de `lowest` à `highest`, sur le dénominateur commun */
	readonly numerators: readonly bigint[];
	/** C(N, n) */
	readonly denominator: bigint;
}

// =============================================================================
// Constantes
// =============================================================================

/** N au plus, comme n pour la binomiale exacte (`BINOMIAL_MAX_N`) */
export const HYPERGEOMETRIC_MAX_POPULATION = 1000;

// =============================================================================
// Fonctions
// =============================================================================

/** C(n, k) en entiers, 0 hors de 0 ⩽ k ⩽ n */
function binomialCoefficient(n: number, k: number): bigint {
	if (k < 0 || k > n) return 0n;
	const smaller = Math.min(k, n - k);
	let value = 1n;
	// Chaque produit partiel est un C(n − smaller + i, i) : la division tombe juste
	for (let i = 1; i <= smaller; i++) {
		value = (value * BigInt(n - smaller + i)) / BigInt(i);
	}
	return value;
}

/**
 * Les paramètres sont-ils valides ? `null` si oui, sinon la raison (phrase de la
 * phase 0, § 1).
 */
export function hypergeometricParameterError(
	population: number,
	successes: number,
	draws: number
): string | null {
	const integers = [population, successes, draws].every((value) => Number.isInteger(value));
	// N = 0 remplit K ⩽ N et n ⩽ N : la phrase de la phase 0 ne dirait pas pourquoi (revue L4b-H)
	if (integers && population === 0 && successes === 0 && draws === 0) {
		return 'H(N ; K ; n) : N, le nombre d’individus, vaut au moins 1.';
	}
	if (
		!integers ||
		population < 1 ||
		successes < 0 ||
		draws < 0 ||
		successes > population ||
		draws > population
	) {
		return 'H(N ; K ; n) : N, K, n entiers, K ⩽ N et n ⩽ N.';
	}
	if (population > HYPERGEOMETRIC_MAX_POPULATION) {
		return `H(N ; K ; n) : N au plus ${HYPERGEOMETRIC_MAX_POPULATION}.`;
	}
	return null;
}

/** La loi H(N ; K ; n), exacte. Paramètres vérifiés avant (`hypergeometricParameterError`). */
export function hypergeometricDistribution(
	population: number,
	successes: number,
	draws: number
): HypergeometricDistribution {
	const failures = population - successes;
	const lowest = Math.max(0, draws - failures);
	const highest = Math.min(draws, successes);
	const numerators: bigint[] = [];
	// C(K, k) et C(N − K, n − k) mis à jour de proche en proche :
	// C(K, k + 1) = C(K, k) · (K − k)/(k + 1) ; C(M, j − 1) = C(M, j) · j/(M − j + 1)
	let fromSuccesses = binomialCoefficient(successes, lowest);
	let fromFailures = binomialCoefficient(failures, draws - lowest);
	for (let k = lowest; k <= highest; k++) {
		numerators.push(fromSuccesses * fromFailures);
		const j = draws - k;
		fromSuccesses = (fromSuccesses * BigInt(successes - k)) / BigInt(k + 1);
		fromFailures = j === 0 ? 0n : (fromFailures * BigInt(j)) / BigInt(failures - j + 1);
	}
	return {
		population,
		successes,
		draws,
		lowest,
		highest,
		numerators,
		denominator: binomialCoefficient(population, draws)
	};
}

/** P(X = k) exacte ; 0 hors des valeurs possibles */
export function hypergeometricMass(law: HypergeometricDistribution, k: number): Fraction {
	if (!Number.isInteger(k) || k < law.lowest || k > law.highest) return Fraction.ZERO;
	return new Fraction(law.numerators[k - law.lowest], law.denominator);
}

/** Les valeurs possibles et leurs probabilités, exactes (pour les lois finies) */
export function hypergeometricTable(law: HypergeometricDistribution): {
	values: Fraction[];
	probabilities: Fraction[];
} {
	return {
		values: law.numerators.map((_, i) => new Fraction(BigInt(law.lowest + i))),
		probabilities: law.numerators.map((value) => new Fraction(value, law.denominator))
	};
}

/**
 * E(X) = nK/N, V(X) = n (K/N)(1 − K/N)(N − n)/(N − 1) (V = 0 pour N = 1), σ :
 * la forme du module (`formatLawIndicators`)
 */
export function hypergeometricMoments(law: HypergeometricDistribution): RandomVariableLaw {
	const { population, successes, draws } = law;
	const share = new Fraction(BigInt(successes), BigInt(population));
	const expectation = new Fraction(BigInt(draws)).mul(share);
	const variance =
		population === 1
			? Fraction.ZERO
			: expectation
					.mul(Fraction.ONE.sub(share))
					.mul(new Fraction(BigInt(population - draws), BigInt(population - 1)));
	return {
		expectation,
		variance,
		deviation: Math.sqrt(variance.toNumber()),
		exactDeviation: variance.sqrt()
	};
}

/** num/den en flottant, même quand les deux dépassent les flottants (C(N, n) géant) */
function ratio(num: bigint, den: bigint): number {
	const shift = BigInt(Math.max(0, den.toString(2).length - 1000));
	return Number(num >> shift) / Number(den >> shift);
}

/**
 * P(X ⩽ x) et P(X > x) en flottants (k non entier : P(X ⩽ ⌊x⌋)), chaque queue
 * sommée à part : pas de 1 − (presque 1) qui perdrait les petites (L4b-H,
 * approximation et quantiles)
 */
export function hypergeometricTails(
	law: HypergeometricDistribution
): (x: number) => { lower: number; upper: number } {
	const below: bigint[] = [];
	let sum = 0n;
	for (const value of law.numerators) {
		sum += value;
		below.push(sum);
	}
	return (x) => {
		const k = Math.floor(x);
		if (k < law.lowest) return { lower: 0, upper: 1 };
		if (k >= law.highest) return { lower: 1, upper: 0 };
		const lower = below[k - law.lowest];
		return {
			lower: ratio(lower, law.denominator),
			upper: ratio(law.denominator - lower, law.denominator)
		};
	};
}
