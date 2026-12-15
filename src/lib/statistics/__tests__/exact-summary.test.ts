/**
 * `exactSummary` (PR C8a bis) : les mêmes indicateurs que `describe`, en fractions.
 *
 * Garde d'accord : sur des séries tirées au sort (graine fixe), chaque fraction
 * vaut le flottant de `describe` — même quartile choisi, même ligne du tableau.
 */

import { describe, it, expect } from 'vitest';
import { summarizeTable } from '../describe';
import { exactSummary } from '../exact-summary';
import { Fraction } from '../fraction';

/** Générateur de nombres reproductible (LCG). */
function seeded(seed: number): () => number {
	let state = seed;
	return () => {
		state = (state * 1103515245 + 12345) % 2147483648;
		return state / 2147483648;
	};
}

const IDS = [
	'count',
	'mean',
	'median',
	'q1',
	'q3',
	'iqr',
	'd1',
	'd9',
	'min',
	'max',
	'range',
	'variance',
	'deviation'
] as const;

describe('exactSummary suit describe', () => {
	it.each([1, 2, 3, 4, 5, 6, 7, 8])('série tirée au sort n° %i', (seed) => {
		const random = seeded(seed);
		const size = 1 + Math.floor(random() * 12);
		// Valeurs à une décimale, parfois répétées ; effectifs de 0 à 5, parfois décimaux
		const written = Array.from({ length: size }, () => (Math.floor(random() * 40) / 10).toString());
		const countsWritten = Array.from({ length: size }, () =>
			random() < 0.2 ? '2.5' : String(Math.floor(random() * 6))
		);
		countsWritten[0] = '1';
		const values = written.map(Number);
		const counts = countsWritten.map(Number);
		const table = summarizeTable(values, counts);
		if (table === null || !table.ok) throw new Error('série refusée');
		const exact = exactSummary(
			values.map((value, index) => ({
				value,
				exact: Fraction.parse(written[index]),
				count: Fraction.parse(countsWritten[index]) as Fraction
			}))
		);
		if (exact === null) throw new Error('pas de résumé exact');
		for (const id of IDS) {
			const fraction = exact[id];
			if (id === 'deviation' && fraction === null) continue;
			expect(fraction?.toNumber(), id).toBeCloseTo(table.value.summary[id], 12);
		}
		expect(exact.rows).toHaveLength(table.value.rows.length);
		exact.rows.forEach((row, index) => {
			const float = table.value.rows[index];
			expect(row.value?.toNumber()).toBe(float.value);
			expect(row.count.toNumber()).toBe(float.count);
			expect(row.frequency.toNumber()).toBeCloseTo(float.frequency, 12);
			expect(row.cumulativeCount.toNumber()).toBe(float.cumulativeCount);
		});
	});

	it('effectif total nul : rien', () => {
		expect(exactSummary([{ value: 1, exact: Fraction.ONE, count: Fraction.ZERO }])).toBeNull();
	});

	it('une valeur approchée : les indicateurs qui en dépendent n’ont pas de fraction', () => {
		const exact = exactSummary([
			{ value: Math.SQRT2, exact: null, count: Fraction.ONE },
			{ value: 1, exact: Fraction.ONE, count: new Fraction(3n) }
		]);
		expect(exact?.mean).toBeNull();
		expect(exact?.median?.toString()).toBe('1');
		expect(exact?.max).toBeNull();
		expect(exact?.rows.map((row) => row.frequency.toString())).toEqual(['3/4', '1/4']);
	});

	it('médiane entre une valeur exacte et une approchée : rien', () => {
		const exact = exactSummary([
			{ value: 1, exact: Fraction.ONE, count: Fraction.ONE },
			{ value: Math.SQRT2, exact: null, count: Fraction.ONE }
		]);
		expect(exact?.median).toBeNull();
		expect(exact?.q1?.toString()).toBe('1');
	});
});
