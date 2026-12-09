/**
 * Indicateurs du lot 3 face à R (chantier lois-post-bac, après L3a) : mode,
 * quartiles des deux moitiés, coefficient de variation, covariance, droite des
 * moindres carrés.
 *
 * Référence : `tests/fixtures/lois/indicateurs-reference.json`, produit par
 * `scripts/lois/valeurs-indicateurs.py` (R de base). Écart relatif toléré : 1e-10 ;
 * une référence nulle à l'arrondi près (|valeur| < 1e-12 : `lm` rend 3 × 10⁻¹⁶
 * pour une ordonnée à l'origine vraiment nulle) se compare en absolu.
 */
import { describe, expect, it } from 'vitest';
import REFERENCE from '../../../../tests/fixtures/lois/indicateurs-reference.json';
import { bivariateFit, readExactValue, toSafeNumber } from '../bivariate';
import { summarizeTable } from '../describe';
import { fitAffine } from '../fit';
import type { Fraction } from '../fraction';
import { halvesQuartiles, modeOf, variationCoefficient } from '../more-indicators';

// =============================================================================
// Constantes
// =============================================================================

const TOLERANCE = 1e-10;
const NEGLIGIBLE = 1e-12;

// =============================================================================
// Fonctions
// =============================================================================

function expectClose(actual: number, expected: number, where: string): void {
	const gap =
		Math.abs(expected) < NEGLIGIBLE
			? Math.abs(actual - expected)
			: Math.abs(actual - expected) / Math.abs(expected);
	expect(gap, `${where} : ${actual} au lieu de ${expected}`).toBeLessThan(
		Math.abs(expected) < NEGLIGIBLE ? NEGLIGIBLE : TOLERANCE
	);
}

function exact(text: string): Fraction {
	const value = readExactValue(text);
	if (value === null) throw new Error(`« ${text} » illisible`);
	return value;
}

/** Le texte de l'auteur en flottant, comme le lit `.linreg` (virgule décimale) */
function float(text: string): number {
	return toSafeNumber(exact(text));
}

// =============================================================================
// Tests
// =============================================================================

describe('indicateurs d’une série, face à R', () => {
	for (const serie of REFERENCE.series) {
		const name = `${serie.values.slice(0, 6).join(' ')}${serie.values.length > 6 ? '…' : ''} (${
			serie.counts ? `effectifs ${serie.counts.join(' ')}` : `n = ${serie.values.length}`
		})`;

		it(name, () => {
			const table = summarizeTable(serie.values, serie.counts ?? serie.values.map(() => 1));
			if (table === null || !table.ok) throw new Error('série invalide');
			const { rows, summary } = table.value;

			const mode = modeOf(rows);
			expect(mode.values).toEqual(serie.mode);
			expect(mode.count).toBe(serie.modeCount);

			const halves = halvesQuartiles(rows);
			if (halves === null) throw new Error('pas de moitiés');
			// Des valeurs de la série ou la demi-somme de deux : le même flottant
			// qu'en R, à l'égalité (un écart relatif de 1e-10 tolérerait 0,1 autour de 10⁹)
			expect(halves).toEqual(serie.halves);

			// Même raison : la moyenne au flottant près, pas à 1e-10. Sauf avec des
			// effectifs : R additionne la série dépliée (un million de valeurs le
			// trompe de 4 × 10⁻¹² ; la vraie moyenne, 5 + 5/1 000 001, est la nôtre)
			if (serie.counts) {
				expectClose(summary.mean, serie.mean, 'moyenne');
			} else {
				expect(
					Math.abs(summary.mean - serie.mean),
					`moyenne : ${summary.mean} au lieu de ${serie.mean}`
				).toBeLessThanOrEqual(4 * Number.EPSILON * Math.max(...serie.values.map(Math.abs)));
			}
			expectClose(summary.deviation, serie.deviation, 'σ');
			const coefficient = variationCoefficient(
				summary.deviation,
				summary.mean,
				Math.max(Math.abs(summary.min), Math.abs(summary.max))
			);
			if (serie.variationCoefficient === null) {
				expect(coefficient).toBeNull();
			} else {
				if (coefficient === null) throw new Error('coefficient de variation absent');
				expectClose(coefficient, serie.variationCoefficient, 'coefficient de variation');
			}
		});
	}
});

describe('ajustement de deux séries, face à R', () => {
	for (const pair of REFERENCE.pairs) {
		const name = `x = ${pair.x.join(' ; ')}`;

		it(`${name} : calcul exact (.ajustement)`, () => {
			const fit = bivariateFit(pair.x.map(exact), pair.y.map(exact));
			if (fit === null) throw new Error('pas de droite');
			expectClose(toSafeNumber(fit.slope), pair.slope, 'pente');
			expectClose(toSafeNumber(fit.intercept), pair.intercept, 'ordonnée à l’origine');
			expectClose(toSafeNumber(fit.covariance), pair.covariance, 'covariance');
			if (fit.correlation === null) throw new Error('pas de r');
			expectClose(fit.correlation.value, pair.correlation, 'r');
			expectClose(fit.correlation.value ** 2, pair.r2, 'r²');
		});

		it(`${name} : calcul flottant (atelier, .linreg)`, () => {
			const fit = fitAffine(pair.x.map(float), pair.y.map(float));
			if (!fit.ok) throw new Error(fit.message);
			expectClose(fit.slope, pair.slope, 'pente');
			expectClose(fit.intercept, pair.intercept, 'ordonnée à l’origine');
			expectClose(fit.r2, pair.r2, 'R²');
		});
	}
});
