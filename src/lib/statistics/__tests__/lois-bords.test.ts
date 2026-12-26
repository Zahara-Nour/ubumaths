/**
 * Lois en flottants : les bords que le fichier de référence ne couvre pas
 * (revue de la PR L1a, chantier lois-post-bac). Valeurs attendues calculées
 * par mpmath à 50 chiffres.
 *
 * - paramètres et points minuscules (χ² à x ≈ 10⁻³¹⁰, sous-normal) ;
 * - quantiles hors des flottants : 0 ou ±∞ (la valeur arrondie au flottant
 *   le plus proche), jamais une valeur fausse sans signal ;
 * - quantile `lower` pour p proche de 1 (calculé par l'autre queue) ;
 * - densité de Student quand t² déborde ;
 * - bornes non entières des lois discrètes.
 */
import { describe, it, expect } from 'vitest';
import { chiSquaredDensity, chiSquaredQuantile, chiSquaredTails } from '../chi-squared';
import { studentDensity, studentQuantile } from '../student';
import { poissonProbability, poissonTails } from '../poisson';
import { binomialProbabilityFloat, binomialTailsFloat } from '../binomial-float';

// =============================================================================
// Constantes
// =============================================================================

const TOLERANCE = 1e-10;

// =============================================================================
// Fonctions
// =============================================================================

function expectClose(actual: number, expected: number, label: string): void {
	const gap = Math.abs(actual - expected) / Math.abs(expected);
	expect(gap, `${label} : ${actual} au lieu de ${expected}`).toBeLessThan(TOLERANCE);
}

describe('χ² en un point minuscule (sous-normal)', () => {
	it('P(K ⩽ 10⁻³¹⁰) pour ν = 1 : ≈ 7,98 × 10⁻¹⁵⁶, pas 0', () => {
		expectClose(chiSquaredTails(1, 1e-310).lower, 7.978845608028654e-156, 'P(K ⩽ 1e-310)');
	});
	it('densité en 10⁻³¹⁰ pour ν = 1', () => {
		expectClose(chiSquaredDensity(1, 1e-310), 3.989422804014327e154, 'densité en 1e-310');
	});
	it('quantile sous-normal représentable : P(K ⩽ x) = 10⁻¹⁵⁵ pour ν = 1', () => {
		// x ≈ 1,57 × 10⁻³¹⁰ : sous-normal, ~ 44 bits significatifs
		const x = chiSquaredQuantile(1, 'lower', 1e-155);
		expect(Math.abs(x - 1.5707963267949e-310) / 1.5707963267949e-310).toBeLessThan(1e-9);
	});
});

describe('quantiles hors des flottants', () => {
	it('χ²(1), P(K ⩽ x) = 10⁻²⁰⁰ : x ≈ 1,6 × 10⁻⁴⁰⁰, arrondi à 0', () => {
		expect(chiSquaredQuantile(1, 'lower', 1e-200)).toBe(0);
		expect(chiSquaredQuantile(1, 'lower', 1e-300)).toBe(0);
	});
	it('χ²(0,5), P(K ⩽ x) = 10⁻¹⁰⁰ : x ≈ 1,3 × 10⁻⁴⁰⁰, arrondi à 0', () => {
		expect(chiSquaredQuantile(0.5, 'lower', 1e-100)).toBe(0);
	});
	it('T(0,5), P(T > t) = 10⁻²⁰⁰ : t ≈ 10³⁹⁹, arrondi à +∞ (et −∞ de l’autre côté)', () => {
		expect(studentQuantile(0.5, 'upper', 1e-200)).toBe(Infinity);
		expect(studentQuantile(0.5, 'lower', 1e-200)).toBe(-Infinity);
	});
});

describe('quantile lower pour p proche de 1', () => {
	const q = 2 ** -40;
	it('T(5) : P(T ⩽ t) = 1 − 2⁻⁴⁰', () => {
		expectClose(studentQuantile(5, 'lower', 1 - q), 401.5031580874538, 'T(5) lower');
		expectClose(studentQuantile(5, 'upper', q), 401.5031580874538, 'T(5) upper');
	});
	it('χ²(4) : P(K ⩽ x) = 1 − 2⁻⁴⁰', () => {
		expectClose(chiSquaredQuantile(4, 'lower', 1 - q), 62.39556976007281, 'χ²(4) lower');
		expectClose(chiSquaredQuantile(4, 'upper', q), 62.39556976007281, 'χ²(4) upper');
	});
});

describe('densité de Student quand t² déborde', () => {
	it('T(0,5) en t = 10²⁰⁰ : ≈ 1,6 × 10⁻³⁰¹, pas 0', () => {
		expectClose(studentDensity(0.5, 1e200), 1.6035048770711145e-301, 'densité en 1e200');
	});
});

describe('bornes non entières des lois discrètes', () => {
	it('Poisson : P(X ⩽ 2,5) = P(X ⩽ 2), P(X ⩾ 2,5) = P(X ⩾ 3)', () => {
		expect(poissonTails(3, 2.5)).toEqual(poissonTails(3, 2));
		expect(poissonProbability(3, 2.5, null)).toBe(poissonProbability(3, 3, null));
		expect(poissonProbability(3, 0.5, 2.5)).toBe(poissonProbability(3, 1, 2));
	});
	it('binomiale : P(X ⩽ 2,5) = P(X ⩽ 2), P(X ⩾ 2,5) = P(X ⩾ 3)', () => {
		expect(binomialTailsFloat(2000, 0.001, 2.5)).toEqual(binomialTailsFloat(2000, 0.001, 2));
		expect(binomialProbabilityFloat(2000, 0.001, 2.5, null)).toBe(
			binomialProbabilityFloat(2000, 0.001, 3, null)
		);
		expect(binomialProbabilityFloat(2000, 0.001, 0.5, 2.5)).toBe(
			binomialProbabilityFloat(2000, 0.001, 1, 2)
		);
	});
});
