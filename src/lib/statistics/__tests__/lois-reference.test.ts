/**
 * Lois de Poisson, Student, khi-deux, binomiale au-delà de n = 1000 et
 * quantiles de toutes les lois à densité, face aux valeurs de référence
 * (mpmath à 50 chiffres, contre-vérifiées par SciPy)
 * (chantier lois-post-bac, PR L1a ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 2 et 3).
 *
 * Référence : `tests/fixtures/lois/scipy-reference.json`, produit par
 * `scripts/lois/valeurs-de-reference.py` (mpmath et SciPy dans un venv hors du
 * projet).
 * Écart relatif toléré : 1e-10, queues comprises (P(Y > 8) ≈ 6,2 × 10⁻¹⁶ juste
 * à 10 chiffres, pas « 0 »).
 */
import { describe, it, expect } from 'vitest';
import REFERENCE from '../../../../tests/fixtures/lois/scipy-reference.json';
import { poissonMass, poissonProbability, poissonQuantile, poissonTails } from '../poisson';
import { studentDensity, studentProbability, studentQuantile, studentTails } from '../student';
import {
	chiSquaredDensity,
	chiSquaredProbability,
	chiSquaredQuantile,
	chiSquaredTails
} from '../chi-squared';
import {
	binomialMassFloat,
	binomialProbabilityFloat,
	binomialQuantileFloat,
	binomialTailsFloat
} from '../binomial-float';
import { exponentialQuantile, normalQuantileOf } from '../density';
import { logGamma } from '../special-functions';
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

interface DiscretePoint {
	k: number;
	mass: number | null;
	lower: number | null;
	upper: number | null;
}

interface ContinuousQuantile {
	tail: Tail;
	p: number;
	x: number;
}

interface DiscreteQuantile {
	tail: Tail;
	p: number;
	k: number;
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

// =============================================================================
// Tests
// =============================================================================

describe('logGamma : ln Γ(x) sans table', () => {
	it.each([
		[1, 0],
		[2, 0],
		[0.5, 0.5 * Math.log(Math.PI)],
		[10, Math.log(362880)],
		[171, 706.5730622457874]
	])('ln Γ(%s) = %s', (x, expected) => {
		if (expected === 0) expect(Math.abs(logGamma(x))).toBeLessThan(1e-15);
		else expectClose(logGamma(x), expected, `ln Γ(${x})`);
	});
});

describe('loi de Poisson P(λ)', () => {
	for (const law of REFERENCE.poisson) {
		const lambda = law.lambda;
		it(`P(${lambda}) : P(X = k), P(X ⩽ k), P(X > k)`, () => {
			for (const point of law.points as DiscretePoint[]) {
				const tails = poissonTails(lambda, point.k);
				expectClose(poissonMass(lambda, point.k), point.mass, `P(X = ${point.k})`);
				expectClose(tails.lower, point.lower, `P(X ⩽ ${point.k})`);
				expectClose(tails.upper, point.upper, `P(X > ${point.k})`);
			}
		});
		it(`P(${lambda}) : quantiles`, () => {
			for (const q of law.quantiles as DiscreteQuantile[]) {
				expect(poissonQuantile(lambda, q.tail, q.p), `${q.tail} ${q.p}`).toBe(q.k);
			}
		});
	}

	it('P(X = 2) ≈ 0,224 pour P(3) ; k négatif ou non entier : 0', () => {
		expect(poissonMass(3, 2)).toBeCloseTo((Math.exp(-3) * 9) / 2, 15);
		expect(poissonMass(3, -1)).toBe(0);
		expect(poissonMass(3, 2.5)).toBe(0);
	});

	it('P(a ⩽ X ⩽ b) : bornes absentes, encadrement, rien entre les bornes', () => {
		expect(poissonProbability(3, null, null)).toBe(1);
		expectClose(poissonProbability(3, null, 2), poissonTails(3, 2).lower, 'P(X ⩽ 2)');
		expectClose(poissonProbability(3, 3, null), poissonTails(3, 2).upper, 'P(X ⩾ 3)');
		const between = poissonMass(3, 2) + poissonMass(3, 3) + poissonMass(3, 4);
		expectClose(poissonProbability(3, 2, 4), between, 'P(2 ⩽ X ⩽ 4)');
		expect(poissonProbability(3, 5, 4)).toBe(0);
	});

	it('quantile de la phase 0 : X ~ P(4), P(X ⩽ k) ⩾ 0,95 pour k = 8', () => {
		expect(poissonQuantile(4, 'lower', 0.95)).toBe(8);
		expect(poissonTails(4, 7).lower).toBeLessThan(0.95);
		expect(poissonTails(4, 8).lower).toBeGreaterThanOrEqual(0.95);
	});
});

describe('loi binomiale au-delà de n = 1000 (flottants)', () => {
	for (const law of REFERENCE.binomial) {
		const { n, p } = law;
		it(`B(${n} ; ${p}) : P(X = k), P(X ⩽ k), P(X > k)`, () => {
			for (const point of law.points as DiscretePoint[]) {
				const tails = binomialTailsFloat(n, p, point.k);
				expectClose(binomialMassFloat(n, p, point.k), point.mass, `P(X = ${point.k})`);
				expectClose(tails.lower, point.lower, `P(X ⩽ ${point.k})`);
				expectClose(tails.upper, point.upper, `P(X > ${point.k})`);
			}
		});
		it(`B(${n} ; ${p}) : quantiles`, () => {
			for (const q of law.quantiles as DiscreteQuantile[]) {
				expect(binomialQuantileFloat(n, p, q.tail, q.p), `${q.tail} ${q.p}`).toBe(q.k);
			}
		});
	}

	it('bornes du support : P(X ⩽ n) = 1, P(X ⩽ −1) = 0', () => {
		expect(binomialTailsFloat(1500, 0.3, 1500)).toEqual({ lower: 1, upper: 0 });
		expect(binomialTailsFloat(1500, 0.3, -1)).toEqual({ lower: 0, upper: 1 });
		expect(binomialProbabilityFloat(1500, 0.3, null, null)).toBe(1);
	});
});

describe('loi de Student T(ν)', () => {
	for (const law of REFERENCE.student) {
		const nu = law.nu;
		it(`T(${nu}) : densité, P(T ⩽ t), P(T > t)`, () => {
			for (const point of law.points as ContinuousPoint[]) {
				const tails = studentTails(nu, point.x);
				expectClose(studentDensity(nu, point.x), point.density, `f(${point.x})`);
				expectClose(tails.lower, point.lower, `P(T ⩽ ${point.x})`);
				expectClose(tails.upper, point.upper, `P(T > ${point.x})`);
			}
		});
		it(`T(${nu}) : quantiles`, () => {
			for (const q of law.quantiles as ContinuousQuantile[]) {
				expectClose(studentQuantile(nu, q.tail, q.p), q.x, `${q.tail} ${q.p}`);
			}
		});
	}

	it('P(T ⩽ 0) = 1/2 ; quantile 1/2 = 0 ; P(−2 ⩽ T ⩽ 2) symétrique', () => {
		expect(studentTails(10, 0)).toEqual({ lower: 0.5, upper: 0.5 });
		expect(studentQuantile(10, 'lower', 0.5)).toBe(0);
		const inside = studentProbability(10, -2, 2);
		expectClose(inside, 1 - 2 * studentTails(10, 2).upper, 'P(−2 ⩽ T ⩽ 2)');
	});
});

describe('loi du khi-deux χ²(ν)', () => {
	for (const law of REFERENCE.chiSquared) {
		const nu = law.nu;
		it(`χ²(${nu}) : densité, P(K ⩽ x), P(K > x)`, () => {
			for (const point of law.points as ContinuousPoint[]) {
				const tails = chiSquaredTails(nu, point.x);
				expectClose(chiSquaredDensity(nu, point.x), point.density, `f(${point.x})`);
				expectClose(tails.lower, point.lower, `P(K ⩽ ${point.x})`);
				expectClose(tails.upper, point.upper, `P(K > ${point.x})`);
			}
		});
		it(`χ²(${nu}) : quantiles`, () => {
			for (const q of law.quantiles as ContinuousQuantile[]) {
				expectClose(chiSquaredQuantile(nu, q.tail, q.p), q.x, `${q.tail} ${q.p}`);
			}
		});
	}

	it('densité en 0 : infinie pour ν < 2, 1/2 pour ν = 2, 0 au-delà ; rien sous 0', () => {
		expect(chiSquaredDensity(1, 0)).toBe(Infinity);
		expect(chiSquaredDensity(2, 0)).toBe(0.5);
		expect(chiSquaredDensity(3, 0)).toBe(0);
		expect(chiSquaredDensity(3, -1)).toBe(0);
		expect(chiSquaredTails(3, -1)).toEqual({ lower: 0, upper: 1 });
		expect(chiSquaredProbability(3, null, 0)).toBe(0);
	});
});

describe('quantiles des lois normale et exponentielle', () => {
	for (const law of REFERENCE.normal) {
		it(`N(${law.mu} ; ${law.sigma}²)`, () => {
			for (const q of law.quantiles as ContinuousQuantile[]) {
				expectClose(normalQuantileOf(law.mu, law.sigma, q.tail, q.p), q.x, `${q.tail} ${q.p}`);
			}
		});
	}
	for (const law of REFERENCE.exponential) {
		it(`E(${law.lambda})`, () => {
			for (const q of law.quantiles as ContinuousQuantile[]) {
				expectClose(exponentialQuantile(law.lambda, q.tail, q.p), q.x, `${q.tail} ${q.p}`);
			}
		});
	}

	it('table du lycée : u = 1,960 pour 95 % bilatéral, 1,645 unilatéral', () => {
		expect(normalQuantileOf(0, 1, 'upper', 0.025)).toBeCloseTo(1.959963984540054, 12);
		expect(normalQuantileOf(0, 1, 'upper', 0.05)).toBeCloseTo(1.6448536269514722, 12);
	});
});

describe('quantiles : probabilité hors de ]0 ; 1[ refusée', () => {
	it.each([0, 1, -0.1, 1.5, Number.NaN])('p = %s', (p) => {
		expect(() => studentQuantile(5, 'lower', p)).toThrow(RangeError);
		expect(() => chiSquaredQuantile(5, 'upper', p)).toThrow(RangeError);
		expect(() => poissonQuantile(3, 'lower', p)).toThrow(RangeError);
		expect(() => binomialQuantileFloat(2000, 0.3, 'lower', p)).toThrow(RangeError);
		expect(() => normalQuantileOf(0, 1, 'lower', p)).toThrow(RangeError);
		expect(() => exponentialQuantile(2, 'upper', p)).toThrow(RangeError);
	});
});
