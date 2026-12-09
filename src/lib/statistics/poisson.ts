/**
 * Statistiques — loi de Poisson P(λ) (chantier lois-post-bac, PR L1a ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 1 à 3)
 *
 * Flottants : e^(−λ) λᵏ / k! est irrationnel, comme l'exponentielle ; arrondi
 * une seule fois à l'affichage. P(X ⩽ k) = Q(k + 1, λ) et P(X > k) =
 * P(k + 1, λ) (gamma incomplète régularisée) : les queues lointaines gardent
 * leur précision relative, λ jusqu'à `POISSON_MAX_LAMBDA`.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/poisson
 */

import { gammaRegularized, poissonDensityRaw } from './special-functions';
import { betweenTails, discreteQuantile, type Tail, type TailPair } from './tails';
import { normalQuantile } from './density';

// =============================================================================
// Constantes
// =============================================================================

/** λ au plus (phase 0, § 1) */
export const POISSON_MAX_LAMBDA = 1_000_000;

// =============================================================================
// Fonctions
// =============================================================================

/** P(X = k) ; 0 pour un k négatif ou non entier */
export function poissonMass(lambda: number, k: number): number {
	if (!Number.isInteger(k) || k < 0) return 0;
	return poissonDensityRaw(k, lambda);
}

/** P(X ⩽ k) et P(X > k) ; k non entier : P(X ⩽ ⌊k⌋) */
export function poissonTails(lambda: number, k: number): TailPair {
	if (k < 0) return { lower: 0, upper: 1 };
	const pair = gammaRegularized(Math.floor(k) + 1, lambda);
	return { lower: pair.upper, upper: pair.lower };
}

/**
 * P(kLow ⩽ X ⩽ kHigh), bornes incluses ; `null` : pas de borne de ce côté.
 * Bornes non entières : ramenées aux entiers qu'elles encadrent (⌈kLow⌉, ⌊kHigh⌋).
 */
export function poissonProbability(
	lambda: number,
	kLow: number | null,
	kHigh: number | null
): number {
	const from = kLow === null ? 0 : Math.max(Math.ceil(kLow), 0);
	if (kHigh !== null) kHigh = Math.floor(kHigh);
	if (kHigh !== null && kHigh < from) return 0;
	if (kHigh === null) return from === 0 ? 1 : poissonTails(lambda, from - 1).upper;
	if (from === 0) return poissonTails(lambda, kHigh).lower;
	return betweenTails(poissonTails(lambda, from - 1), poissonTails(lambda, kHigh));
}

/** Le plus petit k tel que P(X ⩽ k) ⩾ p (`lower`) ou P(X > k) ⩽ p (`upper`) */
export function poissonQuantile(lambda: number, tail: Tail, p: number): number {
	// Départ : l'approximation normale, tronquée à 0
	const z = !(p > 0 && p < 1) ? 0 : tail === 'lower' ? normalQuantile(p) : -normalQuantile(p);
	const guess = Math.max(0, lambda + z * Math.sqrt(lambda));
	return discreteQuantile((k) => poissonTails(lambda, k), tail, p, guess, 0, Infinity);
}
