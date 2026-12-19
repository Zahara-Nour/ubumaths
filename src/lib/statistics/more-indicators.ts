/**
 * Indicateurs de plus pour `.stats` : mode, quartiles des deux moitiés,
 * coefficient de variation
 * =====================================================================
 *
 * Chantier `lois-post-bac`, L3a (phase 0 du lot 3 § 1 ; D8, tranché par David le
 * 2026-12-06). Ils lisent les lignes FUSIONNÉES d'un tableau d'effectifs
 * (`summarizeTable`) : une série écrite avec des effectifs n'est jamais dépliée
 * (un million d'individus = deux lignes).
 *
 * ⚠️ Les quartiles du programme (`describe.ts`) restent CEUX de l'Atelier. La
 * méthode des deux moitiés n'est écrite qu'à côté, pour comparer avec certaines
 * calculatrices (TI « 1-Var Stats », Casio réglé sur « Std ») : Q1 = médiane de la
 * moitié basse, Q3 = médiane de la moitié haute, la médiane exclue quand n est
 * impair.
 *
 * @module statistics/more-indicators
 */

import type { FrequencyRow } from './describe';

// =============================================================================
// Types
// =============================================================================

/** Les valeurs de plus grand effectif, dans l'ordre croissant, et cet effectif */
export interface Mode {
	readonly values: readonly number[];
	readonly count: number;
}

export interface HalvesQuartiles {
	readonly q1: number;
	readonly q3: number;
}

// =============================================================================
// Fonctions
// =============================================================================

/** Le mode : toutes les valeurs ex aequo (lignes déjà triées par valeur). */
export function modeOf(rows: readonly FrequencyRow[]): Mode {
	const count = Math.max(...rows.map((row) => row.count));
	return { values: rows.filter((row) => row.count === count).map((row) => row.value), count };
}

/** La valeur de rang `rank` (compté à partir de 1) de la série triée. */
function valueAtRank(rows: readonly FrequencyRow[], rank: number): number {
	const row = rows.find((candidate) => candidate.cumulativeCount >= rank);
	return (row ?? rows[rows.length - 1]).value;
}

/** La médiane des rangs `first` à `last` (compris) de la série triée. */
function medianOfRanks(rows: readonly FrequencyRow[], first: number, last: number): number {
	const size = last - first + 1;
	const middle = first + Math.floor((size - 1) / 2);
	if (size % 2 === 1) return valueAtRank(rows, middle);
	return (valueAtRank(rows, middle) + valueAtRank(rows, middle + 1)) / 2;
}

/**
 * Q1 et Q3 par la méthode des deux moitiés ; null pour un effectif total de 1
 * (aucune moitié) ou un effectif qui n'est pas entier (aucun rang).
 */
export function halvesQuartiles(rows: readonly FrequencyRow[]): HalvesQuartiles | null {
	const total = rows.length === 0 ? 0 : rows[rows.length - 1].cumulativeCount;
	if (!Number.isSafeInteger(total) || total < 2) return null;
	const half = Math.floor(total / 2);
	return {
		q1: medianOfRanks(rows, 1, half),
		q3: medianOfRanks(rows, total - half + 1, total)
	};
}

/**
 * Le coefficient de variation σ / moyenne, en pourcentage ; null quand la moyenne
 * n'est pas strictement positive (Q-L3-2 : il n'a pas de sens). `magnitude` = la
 * plus grande valeur absolue de la série : une moyenne négligeable devant elle est
 * nulle à l'arrondi flottant près (0,1 ; 0,2 ; −0,3 donne 1,85 × 10⁻¹⁷, « Moyenne = 0 »
 * à l'écran, et un coefficient de 10¹⁸ %, revue de L3a).
 */
export function variationCoefficient(
	deviation: number,
	mean: number,
	magnitude: number
): number | null {
	if (!(mean > 1e-9 * magnitude)) return null;
	return (100 * deviation) / mean;
}
