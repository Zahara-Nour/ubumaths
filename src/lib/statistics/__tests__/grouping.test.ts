/**
 * Regrouper une liste brute en classes (chantier lois-post-bac, PR L3b ;
 * phase 0 du lot 3 § 3). Effectifs comptés à la main.
 */

import { describe, it, expect } from 'vitest';
import { defaultClassWidth, groupIntoClasses, type GroupedClasses } from '../grouping';

// =============================================================================
// Helpers
// =============================================================================

/** 40 tailles de 151 à 188 cm (le cas nominal de la phase 0) */
const TAILLES = [
	151, 152, 155, 156, 158, 159, 160, 160, 161, 162, 163, 164, 165, 165, 166, 167, 168, 168, 169,
	170, 170, 171, 172, 173, 174, 175, 175, 176, 177, 178, 179, 180, 181, 182, 183, 184, 185, 186,
	187, 188
];

function grouped(values: readonly number[], ...args: Parameters<typeof groupIntoClasses>[1][]) {
	const outcome = groupIntoClasses(values, args[0]);
	if (!outcome.ok) throw new Error(outcome.message);
	return outcome.value;
}

function bounds(result: GroupedClasses): number[] {
	return [result.classes[0].lower, ...result.classes.map((c) => c.upper)];
}

function refusal(values: readonly number[], spec: Parameters<typeof groupIntoClasses>[1]): string {
	const outcome = groupIntoClasses(values, spec);
	expect(outcome.ok).toBe(false);
	return outcome.ok ? '' : outcome.message;
}

// =============================================================================
// Cas nominal
// =============================================================================

describe('des classes de largeur fixe', () => {
	it('40 tailles de 151 à 188, pas 5 : de 150 à 190', () => {
		const result = grouped(TAILLES, { kind: 'step', width: 5 });
		expect(bounds(result)).toEqual([150, 155, 160, 165, 170, 175, 180, 185, 190]);
		expect(result.classes.map((c) => c.count)).toEqual([2, 4, 6, 7, 6, 6, 5, 4]);
		expect(result.total).toBe(40);
		expect(result.equalWidths).toBe(true);
		expect(result.lastClosed).toBe(false);
	});

	it('un début écrit : `de 148`', () => {
		const result = grouped(TAILLES, { kind: 'step', width: 10, start: 148 });
		expect(bounds(result)).toEqual([148, 158, 168, 178, 188]);
		// 188 tombe sur la dernière borne : dernière classe fermée
		expect(result.lastClosed).toBe(true);
		expect(result.classes.map((c) => c.count)).toEqual([4, 12, 13, 11]);
	});

	it('un pas décimal sans bruit : 0,1 × 3 = 0,3', () => {
		const result = grouped([0.3, 0.35, 0.5], { kind: 'step', width: 0.1 });
		expect(bounds(result)).toEqual([0.3, 0.4, 0.5]);
		expect(result.classes.map((c) => c.count)).toEqual([2, 1]);
	});

	it('des valeurs négatives : le multiple au-dessous du minimum', () => {
		const result = grouped([-7, -2, 3], { kind: 'step', width: 5 });
		expect(bounds(result)).toEqual([-10, -5, 0, 5]);
	});
});

describe('des bornes écrites (classes inégales)', () => {
	it('0 ; 5 ; 10 ; 20 : effectifs, largeurs différentes', () => {
		const result = grouped([1, 4, 5, 7, 12, 19], { kind: 'bounds', bounds: [0, 5, 10, 20] });
		expect(result.classes.map((c) => c.count)).toEqual([2, 2, 2]);
		expect(result.equalWidths).toBe(false);
	});
});

// =============================================================================
// Limites
// =============================================================================

describe('les valeurs sur une borne', () => {
	it('vont dans la classe qui commence là', () => {
		const result = grouped([0, 5, 5, 9], { kind: 'bounds', bounds: [0, 5, 10] });
		expect(result.classes.map((c) => c.count)).toEqual([1, 3]);
	});

	it('le maximum sur la dernière borne : dans la dernière classe, fermée', () => {
		const result = grouped([0, 5, 10], { kind: 'bounds', bounds: [0, 5, 10] });
		expect(result.classes.map((c) => c.count)).toEqual([1, 2]);
		expect(result.lastClosed).toBe(true);
	});

	it('pas 5 sur des valeurs de 0 à 10 : deux classes, la seconde fermée', () => {
		const result = grouped([0, 3, 10], { kind: 'step', width: 5 });
		expect(bounds(result)).toEqual([0, 5, 10]);
		expect(result.lastClosed).toBe(true);
	});

	it('des valeurs toutes égales : une classe', () => {
		const result = grouped([15, 15], { kind: 'step', width: 1 });
		expect(bounds(result)).toEqual([15, 16]);
	});
});

describe('plus de 50 classes : refus', () => {
	it('« prends un pas plus grand »', () => {
		expect(refusal([0, 1000], { kind: 'step', width: 10 })).toBe(
			'Cela ferait 100 classes : prends un pas plus grand (50 classes au plus).'
		);
	});

	it('50 classes passent', () => {
		expect(grouped([0, 500], { kind: 'step', width: 10 }).classes).toHaveLength(50);
	});
});

// =============================================================================
// Erreurs
// =============================================================================

describe('les refus', () => {
	it('pas nul ou négatif', () => {
		expect(refusal([1, 2], { kind: 'step', width: 0 })).toBe(
			'Le pas doit être un nombre strictement positif (reçu : 0).'
		);
		expect(refusal([1, 2], { kind: 'step', width: -2 })).toContain('(reçu : -2)');
	});

	it('bornes non croissantes', () => {
		expect(refusal([1, 2], { kind: 'bounds', bounds: [0, 10, 5] })).toBe(
			'Les bornes doivent aller en croissant : 10 puis 5.'
		);
	});

	it('valeurs hors des bornes écrites (le message de la phase 0)', () => {
		expect(refusal([2, 5, 25, 31, 12], { kind: 'bounds', bounds: [5, 10, 20] })).toBe(
			'3 valeurs sont hors des classes : 2, 25, 31.'
		);
	});

	it('un début au-dessus du minimum', () => {
		expect(refusal([3, 12], { kind: 'step', width: 5, start: 5 })).toBe(
			'1 valeur est hors des classes : 3.'
		);
	});

	it('une seule borne', () => {
		expect(refusal([1], { kind: 'bounds', bounds: [0] })).toBe(
			'Il faut au moins deux bornes pour une classe.'
		);
	});
});

// =============================================================================
// Largeur de départ (la carte)
// =============================================================================

describe('la largeur de départ : ronde, au plus 12 classes', () => {
	it('151 à 188 : 5 (8 classes)', () => {
		expect(defaultClassWidth(TAILLES)).toBe(5);
	});

	it('des notes de 3 à 19,5 : 2 (9 classes)', () => {
		expect(defaultClassWidth([3, 8, 12, 19.5])).toBe(2);
	});

	it('des fréquences de 0,12 à 0,87 : 0,1', () => {
		expect(defaultClassWidth([0.12, 0.5, 0.87])).toBe(0.1);
	});

	it('des valeurs toutes égales : 1', () => {
		expect(defaultClassWidth([7, 7, 7])).toBe(1);
	});

	it('une étendue infinie (−1e308 et 1e308) : 1, sans boucle sans fin (revue)', () => {
		expect(defaultClassWidth([0, 1e308, -1e308])).toBe(1);
	});
});
