/**
 * Le sondage numérique des asymptotes (descendu de `grapheur/analysis.ts`,
 * PR C10b-4) : une courbe qui SE CONFOND avec une droite sur un voisinage de
 * ±∞ n'a pas cette droite pour asymptote (V195), et une vraie asymptote dont
 * l'écart passe sous la précision des flottants (tanh, e^x) reste vue.
 */

import { describe, it, expect } from 'vitest';
import {
	differsFromPolynomial,
	numericHorizontalAsymptotes,
	numericObliqueAsymptotes
} from '../asymptotes-numeric';

/** Un évaluateur qui rend `null` hors des réels. */
function evaluatorOf(f: (x: number) => number): (x: number) => number | null {
	return (x) => {
		const y = f(x);
		return Number.isFinite(y) ? y : null;
	};
}

describe('V195 : se confondre n’est pas s’approcher', () => {
	it('|x − 2| : pas d’oblique y = x − 2 en +∞', () => {
		expect(numericObliqueAsymptotes(evaluatorOf((x) => Math.abs(x - 2)))).toEqual([]);
	});

	it('|x − 5| : pas d’oblique non plus', () => {
		expect(numericObliqueAsymptotes(evaluatorOf((x) => Math.abs(x - 5)))).toEqual([]);
	});

	it('un morceau affine (x² − 1 avant 2, 5 − x après) : pas d’oblique', () => {
		const piecewise = evaluatorOf((x) => (x < 2 ? x * x - 1 : 5 - x));
		expect(numericObliqueAsymptotes(piecewise)).toEqual([]);
	});

	it('|x − 2| se confond avec x − 2 en +∞', () => {
		expect(
			differsFromPolynomial(
				evaluatorOf((x) => Math.abs(x - 2)),
				[-2, 1],
				1
			)
		).toBe(false);
	});
});

describe('les vraies asymptotes restent vues', () => {
	it('tanh : y = 1 en +∞, y = −1 en −∞', () => {
		const found = numericHorizontalAsymptotes(evaluatorOf(Math.tanh));
		expect(found.map((a) => [a.y, a.direction])).toEqual([
			[1, 'right'],
			[-1, 'left']
		]);
	});

	it('e^x : y = 0 en −∞', () => {
		const found = numericHorizontalAsymptotes(evaluatorOf(Math.exp));
		expect(found).toEqual([{ y: 0, direction: 'left' }]);
	});

	it('x + 1/x : oblique y = x des deux côtés', () => {
		const found = numericObliqueAsymptotes(evaluatorOf((x) => x + 1 / x));
		expect(found).toHaveLength(1);
		expect(found[0].direction).toBe('both');
		expect(found[0].m).toBeCloseTo(1, 6);
	});
});
