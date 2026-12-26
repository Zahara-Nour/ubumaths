/**
 * Statistiques — loi gamma Γ(k ; λ) (chantier lois-post-bac, PR L4a ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1)
 *
 * Forme k > 0, **intensité** λ > 0 (Q-L4-2 (a)) : Γ(1 ; λ) est la loi
 * exponentielle E(λ) de l'Atelier, Γ(ν/2 ; 1/2) le khi-deux χ²(ν).
 * P(G ⩽ x) = P(k, λx) (gamma incomplète régularisée) ; densité
 * λᵏ x^(k − 1) e^(−λx) / Γ(k), écrite e^(−λx) (λx)ᵏ / Γ(k + 1) · k/x pour garder
 * la précision.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/gamma
 */

import { normalQuantile } from './density';
import { gammaRegularized, poissonDensityRaw } from './special-functions';
import {
	betweenTails,
	checkProbability,
	continuousQuantile,
	type Tail,
	type TailPair
} from './tails';

// =============================================================================
// Constantes
// =============================================================================

/** k et λ au plus (phase 0, § 1) */
export const GAMMA_MAX_PARAMETER = 1_000_000;

// =============================================================================
// Fonctions
// =============================================================================

/** Densité en x : infinie en 0 pour k < 1, λ pour k = 1, 0 pour k > 1 ; 0 sous 0 */
export function gammaDensity(k: number, lambda: number, x: number): number {
	if (x < 0) return 0;
	if (x === 0) return k < 1 ? Infinity : k === 1 ? lambda : 0;
	// λx au-delà des flottants : la densité y est nulle (sinon ∞ − ∞ = NaN dans la déviance)
	if (lambda * x === Infinity) return 0;
	return (poissonDensityRaw(k, lambda * x) * k) / x;
}

/** P(G ⩽ x) et P(G > x) */
export function gammaTails(k: number, lambda: number, x: number): TailPair {
	if (x <= 0) return { lower: 0, upper: 1 };
	return gammaRegularized(k, lambda * x);
}

/** P(low ⩽ G ⩽ high) ; `null` : pas de borne de ce côté */
export function gammaProbability(
	k: number,
	lambda: number,
	low: number | null,
	high: number | null
): number {
	const from = low === null ? 0 : Math.max(low, 0);
	if (high !== null && high <= from) return 0;
	if (high === null) return gammaTails(k, lambda, from).upper;
	if (from === 0) return gammaTails(k, lambda, high).lower;
	return betweenTails(gammaTails(k, lambda, from), gammaTails(k, lambda, high));
}

/**
 * x tel que P(G ⩽ x) = p (`lower`) ou P(G > x) = p (`upper`). La recherche se
 * fait sur y = λx, de loi Γ(k ; 1) : x = y/λ, un seul arrondi.
 */
export function gammaQuantile(k: number, lambda: number, tail: Tail, p: number): number {
	checkProbability(p);
	// Départ : Wilson-Hilferty, (Y/k)^(1/3) presque normale
	const z = tail === 'lower' ? normalQuantile(p) : -normalQuantile(p);
	const c = 1 / (9 * k);
	const cube = 1 - c + z * Math.sqrt(c);
	const guess = cube > 0 ? k * cube * cube * cube : k * 1e-3;
	const law = {
		tails: (y: number) => gammaTails(k, 1, y),
		density: (y: number) => gammaDensity(k, 1, y),
		low: 0,
		high: Infinity,
		guess: Number.isFinite(guess) && guess > 0 ? guess : k
	};
	return continuousQuantile(law, tail, p) / lambda;
}
