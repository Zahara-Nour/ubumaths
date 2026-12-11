/**
 * Statistiques — loi du khi-deux χ²(ν) (chantier lois-post-bac, PR L1a ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 1 à 3)
 *
 * ν réel > 0, jusqu'à `CHI_SQUARED_MAX_DF`. P(K ⩽ x) = P(ν/2, x/2) (gamma
 * incomplète régularisée) ; densité x^(ν/2 − 1) e^(−x/2) / (2^(ν/2) Γ(ν/2)),
 * écrite e^(−x/2) (x/2)^(ν/2) / Γ(ν/2 + 1) · ν/(2x) pour garder la précision.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/chi-squared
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

/** ν au plus (phase 0, § 1) */
export const CHI_SQUARED_MAX_DF = 1_000_000;

// =============================================================================
// Fonctions
// =============================================================================

/** Densité en x : infinie en 0 pour ν < 2, 1/2 pour ν = 2, 0 pour ν > 2 ; 0 sous 0 */
export function chiSquaredDensity(nu: number, x: number): number {
	if (x < 0) return 0;
	if (x === 0) return nu < 2 ? Infinity : nu === 2 ? 0.5 : 0;
	return (poissonDensityRaw(nu / 2, x / 2) * nu) / (2 * x);
}

/** P(K ⩽ x) et P(K > x) */
export function chiSquaredTails(nu: number, x: number): TailPair {
	if (x <= 0) return { lower: 0, upper: 1 };
	return gammaRegularized(nu / 2, x / 2);
}

/** P(low ⩽ K ⩽ high) ; `null` : pas de borne de ce côté */
export function chiSquaredProbability(nu: number, low: number | null, high: number | null): number {
	const from = low === null ? 0 : Math.max(low, 0);
	if (high !== null && high <= from) return 0;
	if (high === null) return chiSquaredTails(nu, from).upper;
	if (from === 0) return chiSquaredTails(nu, high).lower;
	return betweenTails(chiSquaredTails(nu, from), chiSquaredTails(nu, high));
}

/** x tel que P(K ⩽ x) = p (`lower`) ou P(K > x) = p (`upper`) */
export function chiSquaredQuantile(nu: number, tail: Tail, p: number): number {
	checkProbability(p);
	// Départ : Wilson-Hilferty, (K/ν)^(1/3) presque normale ; ramené dans le support
	const z = tail === 'lower' ? normalQuantile(p) : -normalQuantile(p);
	const c = 2 / (9 * nu);
	const cube = 1 - c + z * Math.sqrt(c);
	const guess = cube > 0 ? nu * cube * cube * cube : nu * 1e-3;
	const law = {
		tails: (x: number) => chiSquaredTails(nu, x),
		density: (x: number) => chiSquaredDensity(nu, x),
		low: 0,
		high: Infinity,
		guess: Number.isFinite(guess) && guess > 0 ? guess : nu
	};
	return continuousQuantile(law, tail, p);
}
