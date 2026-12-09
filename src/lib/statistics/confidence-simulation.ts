/**
 * Statistiques — cent intervalles de confiance tirés au hasard
 * (chantier lois-post-bac, PR L2h ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md` § 6)
 *
 * On connaît la vraie valeur (p, ou μ = E(X)) ; on tire `count` échantillons de
 * taille n, on construit pour chacun l'intervalle de `.confiance` (mêmes
 * formules : `confidence.ts`), et on regarde s'il contient la vraie valeur :
 *
 * - proportion : f ± z √(f(1 − f)/n), bornes ramenées dans [0 ; 1] ;
 * - moyenne : x̄ ± t s/√n, t quantile de T(n − 1) (σ inconnu, comme
 *   `.confiance μ ; L`).
 *
 * La valeur critique se calcule une fois pour toutes les tirages. Un
 * échantillon de moyenne sans dispersion (s = 0, une loi discrète qui tombe
 * toujours sur la même valeur) donne un intervalle réduit à un point.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/confidence-simulation
 */

import { twoSidedNormal } from './confidence';
import { sampleSummary } from './sample';
import { studentQuantile } from './student';
import type { RandomSource } from '../utils/random';

// =============================================================================
// Types
// =============================================================================

/** Un intervalle tiré, et s'il contient la vraie valeur */
export interface DrawnInterval {
	readonly low: number;
	readonly high: number;
	/** f ou x̄ de l'échantillon */
	readonly estimate: number;
	readonly contains: boolean;
}

export interface DrawnIntervals {
	readonly intervals: readonly DrawnInterval[];
	/** Le nombre d'intervalles qui contiennent la vraie valeur */
	readonly hits: number;
	/** z (proportion) ou t (moyenne) */
	readonly critical: number;
	/** n − 1 pour Student ; null pour z */
	readonly df: number | null;
}

// =============================================================================
// Constantes
// =============================================================================

/** Bornes de calcul (phase 0 § 6) : le tirage reste instantané */
export const DRAWN_INTERVALS_LIMITS = {
	/** Nombre d'intervalles */
	minCount: 10,
	maxCount: 1_000,
	/** Taille des échantillons */
	maxSize: 1_000
} as const;

// =============================================================================
// Fonctions
// =============================================================================

function checkLevel(level: number): void {
	if (!(level > 0 && level < 1)) throw new RangeError(`niveau hors de ]0 ; 1[ : ${level}`);
}

function checkCount(count: number): void {
	const { minCount, maxCount } = DRAWN_INTERVALS_LIMITS;
	if (!Number.isInteger(count) || count < minCount || count > maxCount) {
		throw new RangeError(
			`nombre d'intervalles entre ${minCount} et ${maxCount} attendu : ${count}`
		);
	}
}

function checkSize(size: number, minimum: number): void {
	if (!Number.isInteger(size) || size < minimum || size > DRAWN_INTERVALS_LIMITS.maxSize) {
		throw new RangeError(`taille d'échantillon entre ${minimum} et 1000 attendue : ${size}`);
	}
}

/** La vraie valeur dans [low ; high], avec la tolérance d'un arrondi flottant */
function containsValue(low: number, high: number, value: number): boolean {
	const slack = 1e-12 * Math.max(1, Math.abs(value));
	return low - slack <= value && value <= high + slack;
}

/**
 * `count` intervalles de confiance de p, chacun d'un échantillon de n tirages
 * de Bernoulli de paramètre p (un tirage du hasard par épreuve).
 */
export function drawProportionIntervals(
	p: number,
	size: number,
	count: number,
	level: number,
	random: RandomSource
): DrawnIntervals {
	if (!(p >= 0 && p <= 1)) throw new RangeError(`p dans [0 ; 1] attendu : ${p}`);
	checkSize(size, 1);
	checkCount(count);
	checkLevel(level);
	const critical = twoSidedNormal(level);
	const intervals: DrawnInterval[] = [];
	let hits = 0;
	for (let i = 0; i < count; i++) {
		let successes = 0;
		for (let k = 0; k < size; k++) if (random() < p) successes++;
		const f = successes / size;
		const margin = critical * Math.sqrt((f * (1 - f)) / size);
		const low = Math.max(0, f - margin);
		const high = Math.min(1, f + margin);
		const contains = containsValue(low, high, p);
		if (contains) hits++;
		intervals.push({ low, high, estimate: f, contains });
	}
	return { intervals, hits, critical, df: null };
}

/**
 * `count` intervalles de confiance de μ (Student, σ inconnu), chacun d'un
 * échantillon de n tirages de la loi `draw`, de moyenne `mu`.
 */
export function drawMeanIntervals(
	draw: (random: RandomSource) => number,
	mu: number,
	size: number,
	count: number,
	level: number,
	random: RandomSource
): DrawnIntervals {
	if (!Number.isFinite(mu)) throw new RangeError(`μ fini attendu : ${mu}`);
	checkSize(size, 2);
	checkCount(count);
	checkLevel(level);
	const df = size - 1;
	const critical = studentQuantile(df, 'upper', (1 - level) / 2);
	const intervals: DrawnInterval[] = [];
	const sample: number[] = Array.from({ length: size }, () => 0);
	let hits = 0;
	for (let i = 0; i < count; i++) {
		for (let k = 0; k < size; k++) sample[k] = draw(random);
		const { mean, deviation } = sampleSummary(sample);
		const margin = critical * (deviation / Math.sqrt(size));
		const low = mean - margin;
		const high = mean + margin;
		const contains = containsValue(low, high, mu);
		if (contains) hits++;
		intervals.push({ low, high, estimate: mean, contains });
	}
	return { intervals, hits, critical, df };
}
