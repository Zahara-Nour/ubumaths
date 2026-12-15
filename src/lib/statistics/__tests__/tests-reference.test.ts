/**
 * Tests d'hypothèse et intervalles de confiance face aux valeurs de référence
 * (mpmath à 50 chiffres, contre-vérifiées par SciPy)
 * (chantier lois-post-bac, PR L2a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`).
 *
 * Référence : `tests/fixtures/lois/tests-reference.json`, produit par
 * `scripts/lois/valeurs-tests.py`. Écart relatif toléré : 1e-10, p-valeurs
 * minuscules comprises.
 */
import { describe, it, expect } from 'vitest';
import REFERENCE from '../../../../tests/fixtures/lois/tests-reference.json';
import {
	criticalValue,
	goodnessOfFitTest,
	independenceTest,
	meanZTest,
	proportionTest,
	studentTest,
	twoProportionsTest,
	twoSampleStudentTest,
	type Alternative,
	type NullLaw
} from '../hypothesis-tests';
import { meanInterval, proportionInterval } from '../confidence';
import { pairedDifferences, sampleSummary } from '../sample';
import type { Outcome } from '../outcome';

// =============================================================================
// Constantes
// =============================================================================

const TOLERANCE = 1e-10;

// =============================================================================
// Fonctions
// =============================================================================

function expectClose(actual: number, expected: number, where: string): void {
	const gap = expected === 0 ? Math.abs(actual) : Math.abs(actual - expected) / Math.abs(expected);
	expect(gap, `${where} : ${actual} au lieu de ${expected}`).toBeLessThan(TOLERANCE);
}

function valueOf<T>(outcome: Outcome<T>): T {
	if (!outcome.ok) throw new Error(outcome.message);
	return outcome.value;
}

function alternative(value: string): Alternative {
	if (value === 'two-sided' || value === 'greater' || value === 'less') return value;
	throw new Error(`alternative inconnue : ${value}`);
}

// =============================================================================
// Tests
// =============================================================================

describe('échantillon : n, x̄, s (division par n − 1)', () => {
	it('suit la référence, valeurs proches de 10⁹ comprises', () => {
		for (const ref of REFERENCE.samples) {
			const sample = sampleSummary(ref.values);
			expect(sample.count).toBe(ref.count);
			expectClose(sample.mean, ref.mean, `x̄ de ${ref.values.slice(0, 2)}`);
			expectClose(sample.deviation, ref.deviation, `s de ${ref.values.slice(0, 2)}`);
		}
	});
});

describe('une proportion', () => {
	it('statistique z, p-valeur et p-valeur exacte binomiale', () => {
		for (const ref of REFERENCE.proportion) {
			const where = `${ref.successes} sur ${ref.trials}, p₀ = ${ref.p0}, ${ref.alternative}`;
			const result = proportionTest(
				ref.successes,
				ref.trials,
				ref.p0,
				alternative(ref.alternative)
			);
			expectClose(result.statistic, ref.statistic, `${where}, z`);
			expectClose(result.pValue, ref.pValue, `${where}, p`);
			expectClose(result.exactPValue!, ref.exactPValue, `${where}, p exacte`);
			expectClose(result.standardError!, ref.standardError, `${where}, erreur-type`);
		}
	});
});

describe('deux proportions', () => {
	it('statistique z à proportion commune et p-valeur', () => {
		for (const ref of REFERENCE.twoProportions) {
			const where = `${ref.first} et ${ref.second}, ${ref.alternative}`;
			const result = valueOf(
				twoProportionsTest(
					{ successes: ref.first[0], trials: ref.first[1] },
					{ successes: ref.second[0], trials: ref.second[1] },
					alternative(ref.alternative)
				)
			);
			expectClose(result.statistic, ref.statistic, `${where}, z`);
			expectClose(result.pValue, ref.pValue, `${where}, p`);
			expectClose(result.pooledFrequency, ref.pooled, `${where}, f`);
		}
	});
});

describe('une moyenne, σ connu', () => {
	it('statistique z et p-valeur', () => {
		for (const ref of REFERENCE.meanZ) {
			const where = `x̄ = ${ref.mean}, μ₀ = ${ref.mu0}, ${ref.alternative}`;
			const result = meanZTest(
				{ count: ref.count, mean: ref.mean },
				ref.sigma,
				ref.mu0,
				alternative(ref.alternative)
			);
			expectClose(result.statistic, ref.statistic, `${where}, z`);
			expectClose(result.pValue, ref.pValue, `${where}, p`);
		}
	});
});

describe('Student', () => {
	it('un échantillon, p-valeur ~ 10⁻¹⁵ comprise (juste, pas « 1 − l’autre queue »)', () => {
		for (const ref of REFERENCE.student) {
			const where = `μ₀ = ${ref.mu0}, ${ref.alternative}`;
			const result = valueOf(
				studentTest(sampleSummary(ref.values), ref.mu0, alternative(ref.alternative))
			);
			expectClose(result.statistic, ref.statistic, `${where}, t`);
			expect(result.law).toEqual({ kind: 'student', df: ref.df });
			expectClose(result.pValue, ref.pValue, `${where}, p`);
			expectClose(result.standardError!, ref.standardError, `${where}, erreur-type`);
		}
		expect(Math.min(...REFERENCE.student.map((ref) => ref.pValue))).toBeLessThan(1e-14);
	});

	it('apparié : Student à un échantillon sur les différences', () => {
		for (const ref of REFERENCE.paired) {
			const differences = pairedDifferences(ref.first, ref.second);
			const result = valueOf(
				studentTest(sampleSummary(differences), 0, alternative(ref.alternative))
			);
			expectClose(result.statistic, ref.statistic, `apparié ${ref.alternative}, t`);
			expectClose(result.pValue, ref.pValue, `apparié ${ref.alternative}, p`);
		}
	});

	it('deux échantillons, Welch et variance commune', () => {
		for (const ref of REFERENCE.twoSample) {
			const where = `${ref.equalVariances ? 'variance commune' : 'Welch'}, ${ref.alternative}`;
			const result = valueOf(
				twoSampleStudentTest(
					sampleSummary(ref.first),
					sampleSummary(ref.second),
					alternative(ref.alternative),
					ref.equalVariances
				)
			);
			expectClose(result.statistic, ref.statistic, `${where}, t`);
			expect(result.law.kind).toBe('student');
			if (result.law.kind === 'student') expectClose(result.law.df, ref.df, `${where}, ν`);
			expectClose(result.pValue, ref.pValue, `${where}, p`);
			expectClose(result.standardError!, ref.standardError, `${where}, erreur-type`);
		}
	});
});

describe('khi-deux', () => {
	it('adéquation : attendus, statistique, p-valeur', () => {
		for (const ref of REFERENCE.goodnessOfFit) {
			const where = `adéquation ${ref.observed}`;
			const result = valueOf(goodnessOfFitTest(ref.observed, ref.probabilities));
			result.expected[0].forEach((value, j) =>
				expectClose(value, ref.expected[j], `${where}, attendu ${j}`)
			);
			expectClose(result.statistic, ref.statistic, `${where}, χ²`);
			expect(result.law).toEqual({ kind: 'chi-squared', df: ref.df });
			expectClose(result.pValue, ref.pValue, `${where}, p`);
		}
	});

	it('indépendance : attendus, statistique, p-valeur', () => {
		for (const ref of REFERENCE.independence) {
			const where = `indépendance ${JSON.stringify(ref.table)}`;
			const result = valueOf(independenceTest(ref.table));
			result.expected.forEach((row, i) =>
				row.forEach((value, j) => expectClose(value, ref.expected[i][j], `${where}, attendu`))
			);
			expectClose(result.statistic, ref.statistic, `${where}, χ²`);
			expect(result.law).toEqual({ kind: 'chi-squared', df: ref.df });
			expectClose(result.pValue, ref.pValue, `${where}, p`);
		}
	});
});

describe('valeurs critiques', () => {
	it('loi normale, Student (ν non entier compris), khi-deux', () => {
		for (const ref of REFERENCE.critical) {
			const law: NullLaw =
				ref.law === 'normal'
					? { kind: 'normal' }
					: ref.law === 'student'
						? { kind: 'student', df: ref.df! }
						: { kind: 'chi-squared', df: ref.df! };
			expectClose(
				criticalValue(law, alternative(ref.alternative), ref.alpha),
				ref.value,
				`${ref.law} ${ref.df ?? ''}, ${ref.alternative}, α = ${ref.alpha}`
			);
		}
	});
});

describe('intervalles de confiance', () => {
	it("d'une proportion, bornes ramenées dans [0 ; 1]", () => {
		for (const ref of REFERENCE.intervals.proportion) {
			const where = `${ref.successes} sur ${ref.trials}, ${ref.level}`;
			const result = proportionInterval(ref.successes, ref.trials, ref.level);
			expectClose(result.low, ref.low, `${where}, borne basse`);
			expectClose(result.high, ref.high, `${where}, borne haute`);
			expectClose(result.critical, ref.critical, `${where}, z`);
			expectClose(result.standardError, ref.standardError, `${where}, erreur-type`);
		}
	});

	it("d'une moyenne, σ inconnu (Student)", () => {
		for (const ref of REFERENCE.intervals.mean) {
			const where = `moyenne, ${ref.level}`;
			const result = valueOf(meanInterval(sampleSummary(ref.values), ref.level));
			expectClose(result.low, ref.low, `${where}, borne basse`);
			expectClose(result.high, ref.high, `${where}, borne haute`);
			expectClose(result.critical, ref.critical, `${where}, t`);
		}
	});
});
