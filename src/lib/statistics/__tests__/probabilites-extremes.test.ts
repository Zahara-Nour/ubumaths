/**
 * Probabilités loin du centre (chantier lois-post-bac, PR L1b ; phase 0 § 3,
 * Q-L1-4) : l'écriture (`probability-text`) et le calcul d'un événement et de
 * son contraire par leurs queues (`law-events`).
 */

import { describe, it, expect } from 'vitest';
import {
	exactExtremeProbabilityText,
	floatProbabilityText,
	smallProbabilityText
} from '../probability-text';
import { eventProbability, type TailLaw } from '../law-events';
import { normalCdf } from '../density';
import { poissonTails } from '../poisson';
import { lawQuantities } from '#lib/mathAST/cli/core/law-commands.ts';

const STANDARD_NORMAL: TailLaw = {
	tails: (x) => ({ lower: normalCdf(x), upper: normalCdf(-x) }),
	support: { low: -Infinity, high: Infinity },
	discrete: false
};
const POISSON_3: TailLaw = {
	tails: (k) => poissonTails(3, k),
	support: { low: 0, high: Infinity },
	discrete: true
};

const both = { possible: true, complementPossible: true };

describe('écrire une probabilité', () => {
	it('deux chiffres significatifs sous l’arrondi, scientifique sous 10⁻⁴', () => {
		expect(smallProbabilityText(0.00042, 'fr')).toBe('0,00042');
		expect(smallProbabilityText(6.22096057e-16, 'fr')).toBe('6,2 × 10⁻¹⁶');
		expect(smallProbabilityText(4.2e-5, 'en')).toBe('4.2 × 10⁻⁵');
	});

	it('≈ 0,975 ; ≈ 1 (contraire) ; < 10⁻³⁰⁰ ; = 0 et = 1 hors du support', () => {
		const text = (value: number, complement: number, flags = both) =>
			floatProbabilityText({ value, complement, ...flags }, 3, 'fr');
		expect(text(0.975, 0.025)).toBe('≈ 0,975');
		expect(text(1, 6.2e-16)).toBe('≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)');
		expect(text(0, 1)).toBe('< 10⁻³⁰⁰');
		expect(text(1, 0)).toBe('≈ 1 (l’événement contraire a une probabilité < 10⁻³⁰⁰)');
		expect(text(0, 1, { possible: false, complementPossible: true })).toBe('= 0');
		expect(text(1, 0, { possible: true, complementPossible: false })).toBe('= 1');
		// 0,9996 s'arrondirait à 1,000
		expect(text(0.9996, 0.0004)).toBe('≈ 1 (l’événement contraire a une probabilité ≈ 0,00040)');
	});

	it('une fraction exacte, même hors des flottants', () => {
		expect(exactExtremeProbabilityText(1n, 2n ** 1000n, 3, 'fr')).toBe('≈ 9,3 × 10⁻³⁰²');
		expect(exactExtremeProbabilityText(1n, 2n ** 2000n, 3, 'fr')).toBe('≈ 8,7 × 10⁻⁶⁰³');
		expect(exactExtremeProbabilityText(2n ** 1000n - 1n, 2n ** 1000n, 3, 'fr')).toBe(
			'≈ 1 (l’événement contraire a une probabilité ≈ 9,3 × 10⁻³⁰²)'
		);
		// L'arrondi ordinaire convient : rien à dire
		expect(exactExtremeProbabilityText(1n, 2n, 3, 'fr')).toBeNull();
		expect(exactExtremeProbabilityText(0n, 2n, 3, 'fr')).toBeNull();
		expect(exactExtremeProbabilityText(3n, 2000n, 3, 'fr')).toBeNull();
	});
});

describe('un événement et son contraire, chacun par ses queues', () => {
	it('N(0 ; 1) : P(Y ⩽ 8) et son contraire 6,2 × 10⁻¹⁶ (pas 1 − 1 = 0)', () => {
		const p = eventProbability(STANDARD_NORMAL, { low: null, high: 8 });
		expect(p.value).toBeCloseTo(1, 14);
		expect(p.complement / 6.22096057427178e-16).toBeCloseTo(1, 10);
	});

	it('deux bornes : le contraire, les deux queues', () => {
		const p = eventProbability(STANDARD_NORMAL, { low: -1.96, high: 1.96 });
		expect(p.value).toBeCloseTo(0.9500042097035593, 12);
		expect(p.complement).toBeCloseTo(0.04999579029644087, 12);
	});

	it('loi discrète : bornes entières incluses ; hors du support', () => {
		const p = eventProbability(POISSON_3, { low: 2, high: 2 });
		expect(p.value).toBeCloseTo(0.224041807655387743, 13);
		expect(p.value + p.complement).toBeCloseTo(1, 14);
		const outside = eventProbability(POISSON_3, { low: null, high: -1 });
		expect(outside).toMatchObject({ value: 0, possible: false });
		// P(X ⩾ 0) : tout le support, le contraire est impossible
		expect(eventProbability(POISSON_3, { low: 0, high: null })).toMatchObject({
			value: 1,
			complementPossible: false
		});
	});

	it('P(A | B) et son contraire P(B \\ A) / P(B)', () => {
		const p = eventProbability(POISSON_3, {
			low: 6,
			high: null,
			condition: { low: 3, high: null }
		});
		const above = (k: number) => poissonTails(3, k).upper;
		expect(p.value).toBeCloseTo(above(5) / above(2), 13);
		expect(p.complement).toBeCloseTo(1 - above(5) / above(2), 13);
	});

	it('valeur absolue contraire (P(|X| > a)) : les deux échangées', () => {
		const p = eventProbability(STANDARD_NORMAL, { low: -8, high: 8, complement: true });
		expect(p.value / (2 * 6.22096057427178e-16)).toBeCloseTo(1, 10);
		expect(p.complement).toBeCloseTo(1, 14);
	});
});

describe('les grandeurs rangées lisent l’écriture scientifique', () => {
	it('P(Y > 8) ≈ 6,2 × 10⁻¹⁶ → 6,2e-16 ; ≈ 1 (…) → 1', () => {
		const [far, near] = lawQuantities([
			'P(Y > 8) ≈ 6,2 × 10⁻¹⁶',
			'P(Y ⩽ 8) ≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶)'
		]);
		expect(far).toMatchObject({ id: 'probability1', value: 6.2e-16, exact: false });
		expect(near).toMatchObject({ id: 'probability2', value: 1, text: '1' });
	});
});
