/**
 * Lois de Fisher, gamma, bêta et hypergéométrique face aux valeurs de
 * référence (chantier lois-post-bac, PR L4a ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1).
 *
 * Référence : `tests/fixtures/lois/scipy-reference.json` (clés `fisher`,
 * `gamma`, `beta`, `hypergeometric`), produit par
 * `scripts/lois/valeurs-de-reference.py fisher gamma beta hypergeometric`
 * (mpmath à 50 chiffres ; l'hypergéométrique en fractions exactes de Python).
 * Écart relatif toléré : 1e-10, queues comprises.
 */
import { describe, it, expect } from 'vitest';
import REFERENCE from '../../../../tests/fixtures/lois/scipy-reference.json';
import { fisherDensity, fisherProbability, fisherQuantile, fisherTails } from '../fisher';
import { gammaDensity, gammaProbability, gammaQuantile, gammaTails } from '../gamma';
import { betaDensity, betaProbability, betaQuantile, betaTails } from '../beta';
import {
	hypergeometricDistribution,
	hypergeometricMass,
	hypergeometricMoments,
	hypergeometricParameterError,
	hypergeometricTable
} from '../hypergeometric';
import { chiSquaredTails } from '../chi-squared';
import { exponentialQuantile } from '../density';
import { Fraction } from '../fraction';
import type { Tail } from '../tails';

// =============================================================================
// Types
// =============================================================================

interface ContinuousPoint {
	x: number;
	density: number | null;
	lower: number | null;
	upper: number | null;
}

interface ContinuousQuantile {
	tail: Tail;
	p: number;
	x: number;
}

interface ExactValue {
	num: string;
	den: string;
}

/** Une loi à densité, telle que les tests la lisent */
interface DensityLaw {
	density: (x: number) => number;
	tails: (x: number) => { lower: number; upper: number };
	quantile: (tail: Tail, p: number) => number;
}

// =============================================================================
// Constantes
// =============================================================================

const TOLERANCE = 1e-10;

// =============================================================================
// Fonctions
// =============================================================================

/** Écart relatif ⩽ 1e-10 ; une référence absente (sous-dépassement) n'est pas comparée */
function expectClose(actual: number, expected: number | null, label: string): void {
	if (expected === null) return;
	const gap = Math.abs(actual - expected) / Math.abs(expected);
	expect(gap, `${label} : ${actual} au lieu de ${expected}`).toBeLessThan(TOLERANCE);
}

/** Les points et les quantiles d'une loi à densité, face à la référence */
function checkDensityLaw(
	name: string,
	law: DensityLaw,
	points: readonly ContinuousPoint[],
	quantiles: readonly ContinuousQuantile[]
): void {
	it(`${name} : densité, P(X ⩽ x), P(X > x)`, () => {
		for (const point of points) {
			const tails = law.tails(point.x);
			expectClose(law.density(point.x), point.density, `f(${point.x})`);
			expectClose(tails.lower, point.lower, `P(X ⩽ ${point.x})`);
			expectClose(tails.upper, point.upper, `P(X > ${point.x})`);
		}
	});
	it(`${name} : quantiles`, () => {
		for (const q of quantiles) {
			expectClose(law.quantile(q.tail, q.p), q.x, `${q.tail} ${q.p}`);
		}
	});
}

function fractionOf(value: ExactValue): Fraction {
	return new Fraction(BigInt(value.num), BigInt(value.den));
}

// =============================================================================
// Tests
// =============================================================================

describe('loi de Fisher F(d₁ ; d₂)', () => {
	for (const law of REFERENCE.fisher) {
		const { d1, d2 } = law;
		checkDensityLaw(
			`F(${d1} ; ${d2})`,
			{
				density: (x) => fisherDensity(d1, d2, x),
				tails: (x) => fisherTails(d1, d2, x),
				quantile: (tail, p) => fisherQuantile(d1, d2, tail, p)
			},
			law.points as ContinuousPoint[],
			law.quantiles as ContinuousQuantile[]
		);
	}

	it('phase 0 : F(3 ; 20), P(F > 3,1) ≈ 0,050 et quantile 95 % ≈ 3,098', () => {
		expect(fisherTails(3, 20, 3.1).upper).toBeCloseTo(0.05, 3);
		expect(fisherQuantile(3, 20, 'lower', 0.95)).toBeCloseTo(3.098, 3);
	});

	it('densité en 0 : infinie pour d₁ < 2, 1 pour d₁ = 2, 0 au-delà ; rien sous 0', () => {
		expect(fisherDensity(1, 5, 0)).toBe(Infinity);
		expect(fisherDensity(2, 5, 0)).toBe(1);
		expect(fisherDensity(3, 5, 0)).toBe(0);
		expect(fisherDensity(3, 5, -1)).toBe(0);
		expect(fisherTails(3, 5, -1)).toEqual({ lower: 0, upper: 1 });
	});

	it('x immense : la cote ne déborde pas', () => {
		expect(fisherTails(3, 20, 1e308)).toEqual({ lower: 1, upper: 0 });
		expect(fisherDensity(3, 20, Infinity)).toBe(0);
	});

	it('P(a ⩽ F ⩽ b) : bornes absentes, encadrement, rien entre les bornes', () => {
		expect(fisherProbability(3, 20, null, null)).toBe(1);
		const inside = fisherTails(3, 20, 2).lower - fisherTails(3, 20, 0.5).lower;
		expectClose(fisherProbability(3, 20, 0.5, 2), inside, 'P(0,5 ⩽ F ⩽ 2)');
		expect(fisherProbability(3, 20, 2, 1)).toBe(0);
	});
});

describe('loi gamma Γ(k ; λ), λ intensité', () => {
	for (const law of REFERENCE.gamma) {
		const { k, lambda } = law;
		checkDensityLaw(
			`Γ(${k} ; ${lambda})`,
			{
				density: (x) => gammaDensity(k, lambda, x),
				tails: (x) => gammaTails(k, lambda, x),
				quantile: (tail, p) => gammaQuantile(k, lambda, tail, p)
			},
			law.points as ContinuousPoint[],
			law.quantiles as ContinuousQuantile[]
		);
	}

	it('Γ(1 ; λ) est E(λ) : même queue, même quantile', () => {
		expectClose(gammaTails(1, 3, 0.4).upper, Math.exp(-1.2), 'P(G > 0,4)');
		expectClose(
			gammaQuantile(1, 3, 'lower', 0.95),
			exponentialQuantile(3, 'lower', 0.95),
			'quantile 95 %'
		);
	});

	it('Γ(ν/2 ; 1/2) est χ²(ν)', () => {
		expectClose(gammaTails(2.5, 0.5, 7).upper, chiSquaredTails(5, 7).upper, 'P(G > 7)');
	});

	it('densité en 0 : infinie pour k < 1, λ pour k = 1, 0 au-delà ; rien sous 0', () => {
		expect(gammaDensity(0.5, 3, 0)).toBe(Infinity);
		expect(gammaDensity(1, 3, 0)).toBe(3);
		expect(gammaDensity(2, 3, 0)).toBe(0);
		expect(gammaDensity(2, 3, -1)).toBe(0);
		expect(gammaProbability(2, 3, null, 0)).toBe(0);
	});
});

describe('loi bêta Bêta(a ; b)', () => {
	for (const law of REFERENCE.beta) {
		const { a, b } = law;
		checkDensityLaw(
			`Bêta(${a} ; ${b})`,
			{
				density: (x) => betaDensity(a, b, x),
				tails: (x) => betaTails(a, b, x),
				quantile: (tail, p) => betaQuantile(a, b, tail, p)
			},
			law.points as ContinuousPoint[],
			law.quantiles as ContinuousQuantile[]
		);
	}

	it('Bêta(1 ; 1) est la loi uniforme sur [0 ; 1]', () => {
		expectClose(betaTails(1, 1, 0.3).lower, 0.3, 'P(Y ⩽ 0,3)');
		expectClose(betaDensity(1, 1, 0.7), 1, 'f(0,7)');
		expectClose(betaQuantile(1, 1, 'upper', 0.25), 0.75, 'quantile');
	});

	it('densité aux bords : infinie sous 1, l’autre paramètre pour 1, 0 au-dessus', () => {
		expect(betaDensity(0.5, 2, 0)).toBe(Infinity);
		expect(betaDensity(1, 4, 0)).toBe(4);
		expect(betaDensity(2, 4, 0)).toBe(0);
		expect(betaDensity(2, 0.5, 1)).toBe(Infinity);
		expect(betaDensity(4, 1, 1)).toBe(4);
		expect(betaDensity(2, 5, 1.5)).toBe(0);
	});

	it('P(a ⩽ Y ⩽ b) : bornes ramenées dans [0 ; 1]', () => {
		expect(betaProbability(2, 5, null, null)).toBe(1);
		expect(betaProbability(2, 5, -3, 4)).toBe(1);
		expect(betaProbability(2, 5, 0.6, 0.2)).toBe(0);
		const inside = betaTails(2, 5, 0.5).lower - betaTails(2, 5, 0.1).lower;
		expectClose(betaProbability(2, 5, 0.1, 0.5), inside, 'P(0,1 ⩽ Y ⩽ 0,5)');
	});
});

describe('loi hypergéométrique H(N ; K ; n), exacte', () => {
	for (const law of REFERENCE.hypergeometric) {
		const { N, K, n } = law;
		it(`H(${N} ; ${K} ; ${n}) : valeurs possibles, P(X = k), E, V`, () => {
			const distribution = hypergeometricDistribution(N, K, n);
			expect([distribution.lowest, distribution.highest]).toEqual([law.lowest, law.highest]);
			for (const mass of law.masses) {
				expect(hypergeometricMass(distribution, mass.k).equals(fractionOf(mass))).toBe(true);
			}
			const total = hypergeometricTable(distribution).probabilities.reduce(
				(sum, p) => sum.add(p),
				Fraction.ZERO
			);
			expect(total.equals(Fraction.ONE)).toBe(true);
			const moments = hypergeometricMoments(distribution);
			expect(moments.expectation.equals(fractionOf(law.expectation))).toBe(true);
			expect(moments.variance.equals(fractionOf(law.variance))).toBe(true);
		});
	}

	it('phase 0 : H(32 ; 4 ; 5), P(X = 1) = 2 925/7 192, E = 5/8, V = 945/1 984', () => {
		const law = hypergeometricDistribution(32, 4, 5);
		expect(hypergeometricMass(law, 1).equals(new Fraction(2925n, 7192n))).toBe(true);
		const moments = hypergeometricMoments(law);
		expect(moments.expectation.equals(new Fraction(5n, 8n))).toBe(true);
		expect(moments.variance.equals(new Fraction(945n, 1984n))).toBe(true);
	});

	it('hors des valeurs possibles ou non entier : 0', () => {
		const law = hypergeometricDistribution(10, 8, 5);
		expect(hypergeometricMass(law, 2).equals(Fraction.ZERO)).toBe(true);
		expect(hypergeometricMass(law, 3.5).equals(Fraction.ZERO)).toBe(true);
		expect(hypergeometricMass(law, 6).equals(Fraction.ZERO)).toBe(true);
	});

	it('paramètres refusés avec la phrase de la phase 0', () => {
		const usage = 'H(N ; K ; n) : N, K, n entiers, K ⩽ N et n ⩽ N.';
		expect(hypergeometricParameterError(32, 4, 5)).toBeNull();
		expect(hypergeometricParameterError(32, 40, 5)).toBe(usage);
		expect(hypergeometricParameterError(32, 4, 33)).toBe(usage);
		expect(hypergeometricParameterError(32, 4.5, 5)).toBe(usage);
		expect(hypergeometricParameterError(0, 0, 0)).toBe(
			'H(N ; K ; n) : N, le nombre d’individus, vaut au moins 1.'
		);
		expect(hypergeometricParameterError(32, -1, 5)).toBe(usage);
		expect(hypergeometricParameterError(1001, 4, 5)).toBe('H(N ; K ; n) : N au plus 1000.');
	});
});

describe('hors des flottants : le bon bord, et rien qui déborde (revue L4a)', () => {
	// Valeurs vraies vérifiées par mpmath : P(Y > 1 − 10⁻⁴⁰⁰) = 0,635 pour Bêta(5·10⁵ ; 5·10⁻⁴),
	// P(F > 10⁻³⁰⁰) = 0,2945 pour F(10⁻³ ; 10⁶)
	it('médiane hors des flottants : 1 ou 0 pour la bêta, +∞ ou 0 pour Fisher', () => {
		expect(betaQuantile(5e5, 5e-4, 'lower', 0.5)).toBe(1);
		expect(betaQuantile(5e-4, 5e5, 'upper', 0.5)).toBe(0);
		expect(betaQuantile(5e-4, 5e5, 'upper', 0.4)).toBe(0);
		expect(fisherQuantile(1e-3, 1e6, 'upper', 0.5)).toBe(0);
		expect(fisherQuantile(1e6, 1e-3, 'lower', 0.5)).toBe(Infinity);
	});

	it('quantiles dans l’ordre même au bord : 2,5 % ⩽ 50 %', () => {
		const low = fisherQuantile(1e6, 1e-3, 'lower', 0.025);
		expect(low).toBeLessThanOrEqual(fisherQuantile(1e6, 1e-3, 'lower', 0.5));
	});

	it('Fisher : la cote (d₁/d₂)·x qui déborde ne rend pas 1', () => {
		expectClose(fisherTails(1e6, 1e-3, 1e300).lower, 0.2945361952594788, 'P(F ⩽ 10³⁰⁰)');
	});

	it('gamma : λx qui déborde, densité 0 et non NaN', () => {
		expect(gammaDensity(2, 10, 1e308)).toBe(0);
		expect(gammaDensity(2, 10, Infinity)).toBe(0);
	});
});

describe('quantiles : probabilité hors de ]0 ; 1[ refusée', () => {
	it.each([0, 1, -0.1, 1.5, Number.NaN])('p = %s', (p) => {
		expect(() => fisherQuantile(3, 20, 'lower', p)).toThrow(RangeError);
		expect(() => gammaQuantile(2, 3, 'upper', p)).toThrow(RangeError);
		expect(() => betaQuantile(2, 5, 'lower', p)).toThrow(RangeError);
	});
});
