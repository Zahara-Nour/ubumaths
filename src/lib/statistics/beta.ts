/**
 * Statistiques — loi bêta Bêta(a ; b) (chantier lois-post-bac, PR L4a ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1)
 *
 * a > 0, b > 0, support [0 ; 1]. P(Y ⩽ x) = I_x(a, b) (bêta incomplète
 * régularisée) ; densité x^(a − 1) (1 − x)^(b − 1) / B(a, b), écrite
 * C(a + b, a) xᵃ (1 − x)ᵇ · ab / ((a + b) x (1 − x)) (`binomialDensityRaw`)
 * pour garder la précision. Bêta(1 ; 1) est la loi uniforme sur [0 ; 1].
 *
 * Le quantile se cherche sur la cote t = x/(1 − x), dans [0 ; +∞[ : la
 * recherche y passe en logarithme (`continuousQuantile`) et atteint les queues
 * extrêmes (x ≈ 10⁻³⁰⁰ pour a petit) en quelques pas.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/beta
 */

import { betaRegularized, binomialDensityRaw } from './special-functions';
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

/** a et b au plus (phase 0, § 1) */
export const BETA_MAX_PARAMETER = 1_000_000;

// =============================================================================
// Fonctions
// =============================================================================

/** Densité au bord : infinie sous 1, `other` pour 1 (Bêta(1 ; b) en 0 vaut b), 0 au-dessus */
function edgeDensity(exponent: number, other: number): number {
	return exponent < 1 ? Infinity : exponent === 1 ? other : 0;
}

/** Densité en x, y = 1 − x donné à part (précis près de 1) */
function densityOf(a: number, b: number, x: number, y: number): number {
	return (binomialDensityRaw(a, a + b, x, y) * a * b) / ((a + b) * x * y);
}

/** Densité en x : 0 hors de [0 ; 1], infinie au bord quand a < 1 (en 0) ou b < 1 (en 1) */
export function betaDensity(a: number, b: number, x: number): number {
	if (x < 0 || x > 1) return 0;
	if (x === 0) return edgeDensity(a, b);
	if (x === 1) return edgeDensity(b, a);
	return densityOf(a, b, x, 1 - x);
}

/** P(Y ⩽ x) et P(Y > x) */
export function betaTails(a: number, b: number, x: number): TailPair {
	if (x <= 0) return { lower: 0, upper: 1 };
	if (x >= 1) return { lower: 1, upper: 0 };
	return betaRegularized(x, 1 - x, a, b);
}

/** P(low ⩽ Y ⩽ high) ; `null` : pas de borne de ce côté */
export function betaProbability(
	a: number,
	b: number,
	low: number | null,
	high: number | null
): number {
	const from = low === null ? 0 : Math.max(low, 0);
	const to = high === null ? 1 : Math.min(high, 1);
	if (to <= from) return 0;
	if (to === 1) return betaTails(a, b, from).upper;
	if (from === 0) return betaTails(a, b, to).lower;
	return betweenTails(betaTails(a, b, from), betaTails(a, b, to));
}

/**
 * Sur la cote t = x/(1 − x) ∈ [0 ; +∞] : P(T ⩽ t) et P(T > t). La loi de
 * Fisher en est une mise à l'échelle (`fisher.ts`).
 */
export function betaOddsTails(a: number, b: number, t: number): TailPair {
	if (t <= 0) return { lower: 0, upper: 1 };
	if (t === Infinity) return { lower: 1, upper: 0 };
	return betaRegularized(t / (1 + t), 1 / (1 + t), a, b);
}

/** Densité de la cote en t : f(x) · dx/dt, avec dx/dt = (1 − x)² */
export function betaOddsDensity(a: number, b: number, t: number): number {
	if (t < 0 || t === Infinity) return 0;
	if (t === 0) return edgeDensity(a, b);
	const y = 1 / (1 + t);
	return densityOf(a, b, t / (1 + t), y) * y * y;
}

/** t tel que P(T ⩽ t) = p (`lower`) ou P(T > t) = p (`upper`), T la cote */
export function betaOddsQuantile(
	a: number,
	b: number,
	tail: Tail,
	p: number,
	guess: number
): number {
	checkProbability(p);
	const law = {
		tails: (t: number) => betaOddsTails(a, b, t),
		density: (t: number) => betaOddsDensity(a, b, t),
		low: 0,
		high: Infinity,
		guess
	};
	return continuousQuantile(law, tail, p);
}

/** x tel que P(Y ⩽ x) = p (`lower`) ou P(Y > x) = p (`upper`) */
export function betaQuantile(a: number, b: number, tail: Tail, p: number): number {
	// Départ : la cote de la moyenne a/(a + b)
	const t = betaOddsQuantile(a, b, tail, p, a / b);
	return t === Infinity ? 1 : t / (1 + t);
}
