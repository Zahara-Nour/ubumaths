/**
 * Statistiques — loi binomiale en flottants, au-delà de `BINOMIAL_MAX_N`
 * (chantier lois-post-bac, PR L1a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 3)
 *
 * Jusqu'à n = 1000, la loi binomiale reste EXACTE en fractions (`binomial.ts`) ;
 * au-delà et jusqu'à `BINOMIAL_FLOAT_MAX_N`, les probabilités sont approchées,
 * sans perte de précision relative : P(X = k) par le point-selle de Loader,
 * P(X ⩽ k) = I_(1−p)(n − k, k + 1) (bêta incomplète régularisée).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/binomial-float
 */

import { normalQuantile } from './density';
import { betaRegularized, binomialDensityRaw } from './special-functions';
import { betweenTails, discreteQuantile, type Tail, type TailPair } from './tails';

// =============================================================================
// Constantes
// =============================================================================

/** n au plus (phase 0, § 3) */
export const BINOMIAL_FLOAT_MAX_N = 1_000_000;

// =============================================================================
// Fonctions
// =============================================================================

/** P(X = k) pour X ~ B(n ; p) ; 0 hors de {0, …, n} */
export function binomialMassFloat(n: number, p: number, k: number): number {
	if (!Number.isInteger(k) || k < 0 || k > n) return 0;
	return binomialDensityRaw(k, n, p, 1 - p);
}

/** P(X ⩽ k) et P(X > k) ; k non entier : P(X ⩽ ⌊k⌋) */
export function binomialTailsFloat(n: number, p: number, k: number): TailPair {
	if (k < 0) return { lower: 0, upper: 1 };
	if (k >= n) return { lower: 1, upper: 0 };
	const whole = Math.floor(k);
	return betaRegularized(1 - p, p, n - whole, whole + 1);
}

/**
 * P(kLow ⩽ X ⩽ kHigh), bornes incluses ; `null` : pas de borne de ce côté.
 * Bornes non entières : ramenées aux entiers qu'elles encadrent (⌈kLow⌉, ⌊kHigh⌋).
 */
export function binomialProbabilityFloat(
	n: number,
	p: number,
	kLow: number | null,
	kHigh: number | null
): number {
	const from = kLow === null ? 0 : Math.max(Math.ceil(kLow), 0);
	const to = kHigh === null ? n : Math.min(Math.floor(kHigh), n);
	if (to < from) return 0;
	if (from === 0) return binomialTailsFloat(n, p, to).lower;
	if (to === n) return binomialTailsFloat(n, p, from - 1).upper;
	return betweenTails(binomialTailsFloat(n, p, from - 1), binomialTailsFloat(n, p, to));
}

/** Le plus petit k tel que P(X ⩽ k) ⩾ p (`lower`) ou P(X > k) ⩽ p (`upper`) */
export function binomialQuantileFloat(
	n: number,
	p: number,
	tail: Tail,
	probability: number
): number {
	const z = !(probability > 0 && probability < 1)
		? 0
		: tail === 'lower'
			? normalQuantile(probability)
			: -normalQuantile(probability);
	const guess = n * p + z * Math.sqrt(n * p * (1 - p));
	return discreteQuantile((k) => binomialTailsFloat(n, p, k), tail, probability, guess, 0, n);
}
