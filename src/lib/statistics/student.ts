/**
 * Statistiques — loi de Student T(ν) (chantier lois-post-bac, PR L1a ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 1 à 3)
 *
 * ν réel > 0 (Q-L1-2 : le test de Student à deux échantillons du lot 2 donne des
 * degrés de liberté non entiers), jusqu'à `STUDENT_MAX_DF`. Pour t > 0,
 * P(T > t) = ½ I_x(ν/2, ½) avec x = ν/(ν + t²) (bêta incomplète), 1 − x écrit
 * t²/(ν + t²) pour ne rien perdre quand ν est grand.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/student
 */

import { normalQuantile } from './density';
import { betaRegularized, logGamma, stirlingError } from './special-functions';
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
export const STUDENT_MAX_DF = 1_000_000;

/** Sous ce x = ν/(ν + t²), la queue se calcule par son premier terme (`farTail`) */
const FAR_TAIL_X = 1e-280;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Densité en t : Γ((ν + 1)/2) / (√(νπ) Γ(ν/2)) · (1 + t²/ν)^(−(ν + 1)/2).
 * Le rapport des Γ, écrit avec a = ν/2 par les erreurs de Stirling
 * (δ(a + ½) − δ(a) + a ln(1 + 1/(2a)) − ½), garde sa précision pour ν = 10⁶.
 * Quand t² déborde (|t| > ~10¹⁵⁴), ln(1 + t²/ν) s'écrit 2 ln|t| − ln ν.
 */
export function studentDensity(nu: number, t: number): number {
	const a = nu / 2;
	const logRatio = stirlingError(a + 0.5) - stirlingError(a) + a * Math.log1p(1 / (2 * a)) - 0.5;
	const scaledSquare = (t * t) / nu;
	const logBase = Number.isFinite(scaledSquare)
		? Math.log1p(scaledSquare)
		: 2 * Math.log(Math.abs(t)) - Math.log(nu);
	return Math.exp(logRatio - ((nu + 1) / 2) * logBase) / Math.sqrt(2 * Math.PI);
}

/**
 * P(T > |t|) quand x = ν/(ν + t²) sous-déborde (|t| au-delà de ~10¹⁴⁰) : premier
 * terme de I_x(a, ½) = xᵃ/(a B(a, ½)) · (1 + O(x)), écrit en logarithmes
 * (ln x = ln ν − 2 ln|t|) ; le terme suivant est de l'ordre de x < 10⁻²⁸⁰.
 */
function farTail(nu: number, t: number): number {
	const a = nu / 2;
	const logX = Math.log(nu) - 2 * Math.log(Math.abs(t));
	const logBeta = logGamma(a) + logGamma(0.5) - logGamma(a + 0.5);
	return 0.5 * Math.exp(a * logX - Math.log(a) - logBeta);
}

/** P(T ⩽ t) et P(T > t) */
export function studentTails(nu: number, t: number): TailPair {
	if (t === 0) return { lower: 0.5, upper: 0.5 };
	if (t === Infinity) return { lower: 1, upper: 0 };
	if (t === -Infinity) return { lower: 0, upper: 1 };
	const square = t * t;
	const x = nu / (nu + square);
	// Queue au-delà de |t|
	const beyond =
		Number.isFinite(square) && x > FAR_TAIL_X
			? 0.5 * betaRegularized(x, square / (nu + square), nu / 2, 0.5).lower
			: farTail(nu, t);
	return t > 0 ? { lower: 1 - beyond, upper: beyond } : { lower: beyond, upper: 1 - beyond };
}

/** P(low ⩽ T ⩽ high) ; `null` : pas de borne de ce côté */
export function studentProbability(nu: number, low: number | null, high: number | null): number {
	if (low === null && high === null) return 1;
	if (high === null) return studentTails(nu, low!).upper;
	if (low === null) return studentTails(nu, high).lower;
	if (high <= low) return 0;
	return betweenTails(studentTails(nu, low), studentTails(nu, high));
}

/** t tel que P(T ⩽ t) = p (`lower`) ou P(T > t) = p (`upper`) */
export function studentQuantile(nu: number, tail: Tail, p: number): number {
	checkProbability(p);
	if (p === 0.5) return 0;
	// Départ : quantile normal corrigé (premier terme de Cornish-Fisher)
	const z = tail === 'lower' ? normalQuantile(p) : -normalQuantile(p);
	const guess = z + (z * z * z + z) / (4 * nu);
	const law = {
		tails: (t: number) => studentTails(nu, t),
		density: (t: number) => studentDensity(nu, t),
		low: -Infinity,
		high: Infinity,
		guess: Number.isFinite(guess) ? guess : z
	};
	return continuousQuantile(law, tail, p);
}
