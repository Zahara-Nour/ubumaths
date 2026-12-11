/**
 * Statistiques — loi de Fisher F(d₁ ; d₂) (chantier lois-post-bac, PR L4a ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1)
 *
 * d₁ > 0, d₂ > 0 réels (comme Student, Q-L1-2). F = (d₂/d₁) · T, où T est la
 * cote x/(1 − x) d'une loi Bêta(d₁/2 ; d₂/2) : P(F ⩽ x) = I_u(d₁/2, d₂/2) avec
 * u = d₁x/(d₁x + d₂), écrit par la cote d₁x/d₂ pour ne pas déborder quand x est
 * grand (`beta.ts`).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/fisher
 */

import { betaOddsDensity, betaOddsQuantile, betaOddsTails } from './beta';
import { betaRegularized } from './special-functions';
import { betweenTails, type Tail, type TailPair } from './tails';

// =============================================================================
// Constantes
// =============================================================================

/** d₁ et d₂ au plus (phase 0, § 1) */
export const FISHER_MAX_DF = 1_000_000;

// =============================================================================
// Fonctions
// =============================================================================

/** Densité en x : infinie en 0 pour d₁ < 2, 1 pour d₁ = 2, 0 pour d₁ > 2 ; 0 sous 0 */
export function fisherDensity(d1: number, d2: number, x: number): number {
	if (x < 0) return 0;
	const scale = d1 / d2;
	return betaOddsDensity(d1 / 2, d2 / 2, scale * x) * scale;
}

/** P(F ⩽ x) et P(F > x) */
export function fisherTails(d1: number, d2: number, x: number): TailPair {
	const odds = (d1 / d2) * x;
	if (Number.isFinite(odds) || x === Infinity) return betaOddsTails(d1 / 2, d2 / 2, odds);
	// La cote déborde (d₁ ≫ d₂, x immense) : son inverse r = (d₂/d₁)/x reste un flottant,
	// u = 1/(1 + r), 1 − u = r/(1 + r) (revue L4a : F(10⁶ ; 10⁻³) en 10³⁰⁰)
	const inverse = d2 / d1 / x;
	return betaRegularized(1 / (1 + inverse), inverse / (1 + inverse), d1 / 2, d2 / 2);
}

/** P(low ⩽ F ⩽ high) ; `null` : pas de borne de ce côté */
export function fisherProbability(
	d1: number,
	d2: number,
	low: number | null,
	high: number | null
): number {
	const from = low === null ? 0 : Math.max(low, 0);
	if (high !== null && high <= from) return 0;
	if (high === null) return fisherTails(d1, d2, from).upper;
	if (from === 0) return fisherTails(d1, d2, high).lower;
	return betweenTails(fisherTails(d1, d2, from), fisherTails(d1, d2, high));
}

/** x tel que P(F ⩽ x) = p (`lower`) ou P(F > x) = p (`upper`) */
export function fisherQuantile(d1: number, d2: number, tail: Tail, p: number): number {
	// Départ : la médiane de F est proche de 1 ; la cote vaut alors d₁/d₂
	return (d2 / d1) * betaOddsQuantile(d1 / 2, d2 / 2, tail, p, d1 / d2);
}
