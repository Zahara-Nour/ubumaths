/**
 * La loi de la somme S = X + Y face à R (chantier lois-post-bac, après L1e) :
 * deux lois finies par toutes les paires, et les quatre familles reconnues
 * (B + B de même p, P + P, N + N, χ² + χ²).
 *
 * Référence : `tests/fixtures/lois/somme-reference.json`, produit par
 * `scripts/lois/valeurs-somme.py` (R de base, convolution). Écart relatif
 * toléré : 1e-10. Les lois finies se comparent en logarithmes : R les calcule
 * ainsi pour garder les extrémités de B(500 ; 0,3) + B(499 ; 0,5) (10⁻⁴¹¹),
 * que notre code, en fractions exactes, garde aussi.
 */
import { describe, expect, it } from 'vitest';
import REFERENCE from '../../../../../tests/fixtures/lois/somme-reference.json';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { operandLines, resolveLawSum } from '#lib/ubumark/utils/law-sum.ts';
import type { LawData } from '#lib/ubumark/types/stat-chart.ts';
import { binomialMassFloat } from '#lib/statistics/binomial-float.ts';
import { chiSquaredDensity } from '#lib/statistics/chi-squared.ts';
import { normalDensity } from '#lib/statistics/density.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import { poissonMass } from '#lib/statistics/poisson.ts';

// =============================================================================
// Constantes
// =============================================================================

const TOLERANCE = 1e-10;
const SUM = { variable: 'S', left: 'X', right: 'Y' };

// =============================================================================
// Fonctions
// =============================================================================

/** La loi d'un opérande, lue comme le bloc la lit (`X = 1 ; 2 : 0,5 ; 0,5` compris) */
function lawOf(operand: string): LawData {
	const lines = operandLines(operand);
	if (lines === null) throw new Error(`« ${operand} » n’est pas une loi`);
	const law = parseStatChartContent('loi', lines.lines.join('\n')).spec?.law ?? null;
	if (law === null) throw new Error(`« ${operand} » illisible`);
	return law;
}

/** ln d'un entier positif, aussi grand soit-il (10⁵⁰⁰ dépasse les flottants) */
function lnBig(value: bigint): number {
	const shift = Math.max(0, value.toString(2).length - 60);
	return Math.log(Number(value >> BigInt(shift))) + shift * Math.LN2;
}

function lnFraction(value: Fraction): number {
	return lnBig(value.num) - lnBig(value.den);
}

function value(written: string): number {
	const parsed = Fraction.parse(written);
	if (parsed === null) throw new Error(`« ${written} » illisible`);
	return parsed.toNumber();
}

function expectClose(actual: number, expected: number, where: string): void {
	expect(
		Math.abs(actual - expected) / Math.abs(expected),
		`${where} : ${actual} au lieu de ${expected}`
	).toBeLessThan(TOLERANCE);
}

/** La masse ou la densité de la loi nommée de S, en `point`, par notre code */
function namedLawAt(law: string, point: number): number {
	const named = lawOf(`S ~ ${law}`);
	if (named.binomial !== null)
		return binomialMassFloat(named.binomial.n, value(named.binomial.p), point);
	if (named.poisson != null) return poissonMass(value(named.poisson.lambda), point);
	const density = named.density?.law;
	if (density?.family === 'normal') {
		return normalDensity(value(density.mu), Math.sqrt(value(density.variance)), point);
	}
	if (density?.family === 'chi-squared') return chiSquaredDensity(value(density.nu), point);
	throw new Error(`${law} : famille non prévue`);
}

// =============================================================================
// Tests
// =============================================================================

describe('somme de deux lois finies, face à R', () => {
	for (const reference of REFERENCE.finite) {
		it(`${reference.x} et ${reference.y}`, () => {
			const resolution = resolveLawSum(SUM, lawOf(reference.x), lawOf(reference.y));
			if (resolution.kind !== 'finite') throw new Error(`loi finie attendue : ${resolution.kind}`);
			const { values, probabilities } = resolution.law;

			// Les mêmes valeurs, dans le même ordre, exactes (0,1 + 0,2 = 0,2 + 0,1)
			expect(values.map((v) => v.toString())).toEqual(reference.values);
			probabilities.forEach((p, i) => {
				const gap = Math.abs(lnFraction(p) - reference.logProbabilities[i]);
				expect(gap, `P(S = ${reference.values[i]}) : ${p.toString()}`).toBeLessThan(TOLERANCE);
			});
		});
	}
});

describe('familles reconnues : la loi nommée est la convolution calculée par R', () => {
	for (const reference of REFERENCE.families) {
		it(`${reference.x} et ${reference.y} → ${reference.law}`, () => {
			const resolution = resolveLawSum(SUM, lawOf(reference.x), lawOf(reference.y));
			expect(resolution).toEqual({ kind: 'family', law: reference.law });
			reference.points.forEach((point, i) => {
				expectClose(namedLawAt(reference.law, point), reference.values[i], `en ${point}`);
			});
		});
	}
});
