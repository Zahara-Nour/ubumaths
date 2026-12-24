/**
 * Déroulé du tri à bulles (outil n° 127) : chaque comparaison, chaque échange, les barres rangées.
 */
import { describe, expect, it } from 'vitest';
import { sortSteps, sortStateAt } from '#lib/ubumark/utils/tri-moteur.ts';

const totals = (values: number[]) => {
	const steps = sortSteps(values);
	return { comparisons: steps.length, swaps: steps.filter((s) => s.swapped).length };
};
const valuesAt = (values: number[], done: number) =>
	sortStateAt(values, sortSteps(values), done).order.map((id) => values[id]);

describe('tri à bulles', () => {
	it('exemple de la phase 0 : 10 comparaisons, 7 échanges', () => {
		expect(totals([5, 2, 4, 1, 3])).toEqual({ comparisons: 10, swaps: 7 });
	});

	it('premier passage : 5 va au bout, et lui seul est rangé', () => {
		const values = [5, 2, 4, 1, 3];
		expect(valuesAt(values, 0)).toEqual([5, 2, 4, 1, 3]);
		expect(valuesAt(values, 1)).toEqual([2, 5, 4, 1, 3]);
		expect(valuesAt(values, 4)).toEqual([2, 4, 1, 3, 5]);
		expect(sortStateAt(values, sortSteps(values), 3).sortedCount).toBe(0);
		expect(sortStateAt(values, sortSteps(values), 4).sortedCount).toBe(1);
	});

	it('déjà triée : un seul passage, aucun échange, tout est rangé', () => {
		const values = [1, 2, 3, 4, 5];
		expect(totals(values)).toEqual({ comparisons: 4, swaps: 0 });
		expect(sortStateAt(values, sortSteps(values), 4).sortedCount).toBe(5);
	});

	it('ordre inverse : n(n − 1)/2 comparaisons et autant d’échanges', () => {
		expect(totals([12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1])).toEqual({ comparisons: 66, swaps: 66 });
	});

	it('deux nombres égaux ne s’échangent pas : ils gardent leur ordre', () => {
		const values = [3, 3, 1];
		const steps = sortSteps(values);
		expect(steps[0].swapped).toBe(false);
		expect(sortStateAt(values, steps, steps.length).order).toEqual([2, 0, 1]);
	});

	it('finit toujours trié, toutes les barres rangées', () => {
		for (const values of [
			[2, 1],
			[1, 1],
			[7, 7, 7],
			[9, 1, 8, 2, 7, 3],
			[100, 1, 50, 50, 2]
		]) {
			const steps = sortSteps(values);
			expect(valuesAt(values, steps.length)).toEqual([...values].sort((a, b) => a - b));
			expect(sortStateAt(values, steps, steps.length).sortedCount).toBe(values.length);
		}
	});
});
