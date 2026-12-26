/**
 * Le signe lu sur la structure d'une grande somme (V163, chantier
 * `registre-reference`, 2026-12-01) : « positif » et « positif ou nul » se
 * relisaient l'un l'autre à chaque étage d'une somme, le temps doublait à
 * chaque terme. `(n+1)^100` développé (101 termes) ne rendait pas la main :
 * `.variations` de `1,5^n/n^100` gelait la page.
 */

import { describe, expect, it } from 'vitest';
import type { MathNode } from '../../types';
import { add, multiply, number, power, variable } from '../../factory';
import { cannotVanish } from '../sign';

// =============================================================================
// Décor
// =============================================================================

/** `n^k + n^(k-1) + … + n + last`, imbriquée à gauche comme le parseur. */
function longSum(terms: number, last: MathNode, letter = 'n'): MathNode {
	let sum: MathNode = power(variable(letter), number(String(terms - 1)));
	for (let exponent = terms - 2; exponent >= 1; exponent--) {
		sum = add(sum, power(variable(letter), number(String(exponent))));
	}
	return add(sum, last);
}

/** `n^(2k) + … + n^2 + last` : des carrés seulement. */
function evenSum(terms: number, last: MathNode): MathNode {
	let sum: MathNode = power(variable('n'), number(String(2 * (terms - 1))));
	for (let half = terms - 2; half >= 1; half--) {
		sum = add(sum, power(variable('n'), number(String(2 * half))));
	}
	return add(sum, last);
}

function timed<T>(run: () => T): { readonly value: T; readonly ms: number } {
	const start = performance.now();
	const value = run();
	return { value, ms: performance.now() - start };
}

// =============================================================================
// Tests
// =============================================================================

describe('V163 : le signe d’une grande somme se lit en un passage', () => {
	it('26 termes de signe inconnu : « pas prouvé », sans doubler à chaque terme', () => {
		// Avant : ~2^26 relectures, plus de 30 s
		const { value, ms } = timed(() => cannotVanish(longSum(26, number('1')), undefined));
		expect(value).toBe(false);
		expect(ms).toBeLessThan(500);
	});

	it('101 termes ((n+1)^100 développé) : rend la main', () => {
		const { value, ms } = timed(() => cannotVanish(longSum(101, number('1')), undefined));
		expect(value).toBe(false);
		expect(ms).toBeLessThan(500);
	});

	it('60 carrés et 1 : strictement positive, donc ne s’annule pas', () => {
		const { value, ms } = timed(() => cannotVanish(evenSum(60, number('1')), undefined));
		expect(value).toBe(true);
		expect(ms).toBeLessThan(500);
	});

	it('60 carrés sans constante : positive ou nulle, peut s’annuler', () => {
		const sum = evenSum(60, multiply(number('3'), power(variable('n'), number('2')), 'implicit'));
		expect(cannotVanish(sum, undefined)).toBe(false);
	});
});
