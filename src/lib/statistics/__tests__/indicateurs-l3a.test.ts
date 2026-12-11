/**
 * Mode et quartiles des deux moitiés (lois-post-bac, L3a ; phase 0 du lot 3 § 1, D8).
 */

import { describe, expect, it } from 'vitest';
import { summarizeTable } from '../describe';
import { halvesQuartiles, modeOf, variationCoefficient } from '../more-indicators';

// =============================================================================
// Fonctions
// =============================================================================

/** Les lignes fusionnées d'une série (valeurs, effectifs facultatifs). */
function rowsOf(values: number[], counts?: number[]) {
	const table = summarizeTable(values, counts ?? values.map(() => 1));
	if (table === null || !table.ok) throw new Error('série invalide');
	return table.value.rows;
}

// =============================================================================
// Tests
// =============================================================================

describe('modeOf', () => {
	it('une valeur qui revient le plus', () => {
		expect(modeOf(rowsOf([12, 15, 9, 15, 20, 15, 9]))).toEqual({ values: [15], count: 3 });
	});

	it('des ex aequo, dans l’ordre croissant', () => {
		expect(modeOf(rowsOf([15, 9, 15, 9, 20]))).toEqual({ values: [9, 15], count: 2 });
	});

	it('toutes différentes : effectif 1', () => {
		expect(modeOf(rowsOf([3, 1, 2]))).toEqual({ values: [1, 2, 3], count: 1 });
	});

	it('avec des effectifs : la valeur de plus grand effectif', () => {
		expect(modeOf(rowsOf([1, 2, 3], [5, 8, 4]))).toEqual({ values: [2], count: 8 });
	});
});

describe('halvesQuartiles', () => {
	// n = 7, médiane (15) exclue : moitiés 9 9 12 et 15 15 20
	it('n impair : la médiane exclue des deux moitiés', () => {
		expect(halvesQuartiles(rowsOf([12, 15, 9, 15, 20, 15, 9]))).toEqual({ q1: 9, q3: 15 });
	});

	// 1 2 3 4 5 6 7 8 9 10 11 : moitiés 1…5 (Q1 = 3) et 7…11 (Q3 = 9) ;
	// programme : Q1 = 3 (rang 3), Q3 = 9 (rang 9)
	it('n impair, moitiés de longueur impaire', () => {
		const values = Array.from({ length: 11 }, (_, i) => i + 1);
		expect(halvesQuartiles(rowsOf(values))).toEqual({ q1: 3, q3: 9 });
	});

	// 1…8 : moitiés 1 2 3 4 (Q1 = 2,5) et 5 6 7 8 (Q3 = 6,5)
	it('n pair : moyenne des deux valeurs du milieu de chaque moitié', () => {
		const values = Array.from({ length: 8 }, (_, i) => i + 1);
		expect(halvesQuartiles(rowsOf(values))).toEqual({ q1: 2.5, q3: 6.5 });
	});

	// Moitiés 3 6 6 7 9 et 12 14 16 16 20
	it('n impair, une moitié de 5 valeurs', () => {
		const values = [3, 6, 6, 7, 9, 11, 12, 14, 16, 16, 20];
		const halves = halvesQuartiles(rowsOf(values));
		expect(halves).toEqual({ q1: 6, q3: 16 });
	});

	it('avec des effectifs : les rangs comptés sans déplier la série', () => {
		// 1 (×3), 2 (×1), 3 (×4) : 1 1 1 2 3 3 3 3 → moitiés 1 1 1 2 et 3 3 3 3
		expect(halvesQuartiles(rowsOf([1, 2, 3], [3, 1, 4]))).toEqual({ q1: 1, q3: 3 });
		// Un million d'individus : pas de tableau d'un million de cases
		expect(halvesQuartiles(rowsOf([0, 10], [500_000, 500_001]))).toEqual({ q1: 0, q3: 10 });
	});

	it('une seule valeur : pas de moitiés', () => {
		expect(halvesQuartiles(rowsOf([4]))).toBeNull();
	});

	it('deux valeurs : chaque moitié en a une', () => {
		expect(halvesQuartiles(rowsOf([4, 9]))).toEqual({ q1: 4, q3: 9 });
	});
});

describe('variationCoefficient', () => {
	it('σ / moyenne, en pourcentage', () => {
		expect(variationCoefficient(2, 8, 10)).toBeCloseTo(25, 12);
		// Une série toute petite mais de moyenne vraiment positive
		expect(variationCoefficient(1e-12, 4e-12, 5e-12)).toBeCloseTo(25, 9);
	});

	it('moyenne nulle ou négative : pas de coefficient (Q-L3-2)', () => {
		expect(variationCoefficient(2, 0, 5)).toBeNull();
		expect(variationCoefficient(2, -3, 5)).toBeNull();
		// Moyenne nulle à l'arrondi flottant près (revue de L3a)
		expect(variationCoefficient(0.2, 1.85e-17, 0.3)).toBeNull();
	});
});
