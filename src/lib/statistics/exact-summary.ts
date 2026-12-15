/**
 * Statistiques — les indicateurs d'une série, en valeurs exactes
 *
 * La calculatrice écrit « = » ou « ≈ » d'après la valeur pleine d'une grandeur
 * (`83/7` n'est pas 11,857142…) : `.stats` range, à côté de chaque indicateur
 * flottant de `describe`, sa fraction quand elle existe (registre-reference,
 * PR C8a bis, phase 0 validée par David le 2026-12-03).
 *
 * Mêmes règles que `describe` (médiane usuelle, quantiles du programme de 2de,
 * variance de population), calculées en fractions : aucun arrondi, aucune
 * tolérance. Une valeur seulement approchée (`sqrt(2)`) n'a pas de fraction ;
 * un indicateur qui en dépend non plus, celui qui tombe sur une valeur exacte
 * garde la sienne (la médiane de `√2 ; 1 : 1 ; 3` vaut 1).
 *
 * ⚠️ Aucun import `#lib` : voir `statistics/describe`.
 *
 * @module statistics/exact-summary
 */

import { Fraction } from './fraction';

// =============================================================================
// Types
// =============================================================================

/** Une valeur de la série : son flottant (qui trie et réunit), sa fraction s'il y en a une. */
export interface ExactEntry {
	readonly value: number;
	readonly exact: Fraction | null;
	readonly count: Fraction;
}

/** Une ligne du tableau, dans l'ordre et le regroupement de `describe` (`frequencyRows`). */
export interface ExactRow {
	readonly value: Fraction | null;
	readonly count: Fraction;
	readonly frequency: Fraction;
	readonly cumulativeCount: Fraction;
}

/** Les indicateurs de `Summary`, `null` quand la valeur exacte n'existe pas. */
export interface ExactSummary {
	readonly count: Fraction;
	readonly mean: Fraction | null;
	readonly median: Fraction | null;
	readonly q1: Fraction | null;
	readonly q3: Fraction | null;
	readonly iqr: Fraction | null;
	readonly d1: Fraction | null;
	readonly d9: Fraction | null;
	readonly min: Fraction | null;
	readonly max: Fraction | null;
	readonly range: Fraction | null;
	readonly variance: Fraction | null;
	readonly deviation: Fraction | null;
	readonly rows: readonly ExactRow[];
}

// =============================================================================
// Constantes
// =============================================================================

const HUNDRED = new Fraction(100n);
const TWO = new Fraction(2n);

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les indicateurs exacts d'une série à effectifs (effectifs exacts, ≥ 0).
 *
 * @returns `null` pour une série vide ou d'effectif total nul — `describe` la refuse.
 */
export function exactSummary(entries: readonly ExactEntry[]): ExactSummary | null {
	const rows = mergedRows(entries);
	const total = rows.reduce((sum, row) => sum.add(row.count), Fraction.ZERO);
	if (rows.length === 0 || !total.greaterThan(Fraction.ZERO)) return null;

	// Seules les valeurs d'effectif non nul font partie de la série (comme `describe`)
	const kept = rows.filter((row) => row.count.greaterThan(Fraction.ZERO));
	const allExact = kept.every((row) => row.value !== null);

	const mean = allExact ? weightedMean(kept, total) : null;
	const variance =
		mean === null
			? null
			: kept
					.reduce((sum, row) => {
						const gap = (row.value as Fraction).sub(mean);
						return sum.add(row.count.mul(gap).mul(gap));
					}, Fraction.ZERO)
					.div(total);

	const min = kept[0].value;
	const max = kept[kept.length - 1].value;
	const q1 = quantile(kept, total, 25);
	const q3 = quantile(kept, total, 75);

	let before = Fraction.ZERO;
	return {
		count: total,
		mean,
		median: median(kept, total),
		q1,
		q3,
		iqr: difference(q3, q1),
		d1: quantile(kept, total, 10),
		d9: quantile(kept, total, 90),
		min,
		max,
		range: difference(max, min),
		variance,
		deviation: variance === null ? null : variance.sqrt(),
		rows: rows.map((row) => {
			before = before.add(row.count);
			return {
				value: row.value,
				count: row.count,
				frequency: row.count.div(total),
				cumulativeCount: before
			};
		})
	};
}

/**
 * Triées par flottant, valeurs égales réunies — le tri et le regroupement de
 * `describe` (`mergedEntries`), pour que la ligne n de l'un soit la ligne n de
 * l'autre. Deux écritures du même flottant sans la même fraction : pas de fraction.
 */
function mergedRows(entries: readonly ExactEntry[]): { value: Fraction | null; count: Fraction }[] {
	const sorted = [...entries].sort((a, b) => a.value - b.value);
	const merged: { float: number; value: Fraction | null; count: Fraction }[] = [];
	for (const entry of sorted) {
		const last = merged[merged.length - 1];
		if (last !== undefined && last.float === entry.value) {
			const same = last.value !== null && entry.exact !== null && last.value.equals(entry.exact);
			merged[merged.length - 1] = {
				float: last.float,
				value: same ? last.value : null,
				count: last.count.add(entry.count)
			};
		} else {
			merged.push({ float: entry.value, value: entry.exact, count: entry.count });
		}
	}
	return merged.map(({ value, count }) => ({ value, count }));
}

function weightedMean(
	rows: readonly { value: Fraction | null; count: Fraction }[],
	total: Fraction
): Fraction {
	return rows
		.reduce((sum, row) => sum.add(row.count.mul(row.value as Fraction)), Fraction.ZERO)
		.div(total);
}

/** La plus petite valeur dont l'effectif cumulé atteint `percent` % (programme de 2de). */
function quantile(
	rows: readonly { value: Fraction | null; count: Fraction }[],
	total: Fraction,
	percent: number
): Fraction | null {
	const target = new Fraction(BigInt(percent)).mul(total).div(HUNDRED);
	let cumulative = Fraction.ZERO;
	for (const row of rows) {
		cumulative = cumulative.add(row.count);
		if (!target.greaterThan(cumulative)) return row.value;
	}
	return rows[rows.length - 1].value;
}

/** Moitié atteinte pile sur une valeur : la moyenne d'elle et de la suivante. */
function median(
	rows: readonly { value: Fraction | null; count: Fraction }[],
	total: Fraction
): Fraction | null {
	const half = total.div(TWO);
	let cumulative = Fraction.ZERO;
	for (let i = 0; i < rows.length; i++) {
		cumulative = cumulative.add(rows[i].count);
		if (half.greaterThan(cumulative)) continue;
		if (cumulative.equals(half) && i + 1 < rows.length) {
			const [low, high] = [rows[i].value, rows[i + 1].value];
			return low === null || high === null ? null : low.add(high).div(TWO);
		}
		return rows[i].value;
	}
	return rows[rows.length - 1].value;
}

function difference(high: Fraction | null, low: Fraction | null): Fraction | null {
	return high === null || low === null ? null : high.sub(low);
}
