/**
 * Réduction de l'indice d'un radical (écart V137).
 *
 * Si radicande = ∏ pᵢ^eᵢ et g = pgcd(e₁, …, indice) > 1, alors
 * ⁿ√radicande = ⁿᐟᵍ√(∏ pᵢ^(eᵢ/g)) : ⁴√4 = √2, ⁶√8 = √2, ⁴√9 = √3, ⁶√4 = ∛2.
 *
 * Sans cette réduction, la forme normale de `4^{1/4}` gardait le radical
 * `⁴√4`, que rien ne réunissait à `√2` : `areEquivalent('2^{1/2}', '4^{1/4}')`
 * rendait `false` et la réponse d'élève de même valeur était comptée fausse.
 */

import { describe, it, expect } from 'vitest';
import { reduceRadicalIndex } from '../radical';
import { areEquivalent } from '../../equivalence';
import { parseLatex } from '../../parser';

const eq = (a: string, b: string) => areEquivalent(parseLatex(a), parseLatex(b));

describe('reduceRadicalIndex', () => {
	it.each([
		[4n, 4n, 2n, 2n], // ⁴√4 = √2
		[8n, 6n, 2n, 2n], // ⁶√8 = √2
		[9n, 4n, 3n, 2n], // ⁴√9 = √3
		[4n, 6n, 2n, 3n], // ⁶√4 = ∛2
		[36n, 4n, 6n, 2n], // ⁴√36 = √6
		[16n, 12n, 2n, 3n] // ¹²√16 = ∛2
	])('ⁿ√%s (n = %s) devient %s^(1/%s)', (radicand, index, newRadicand, newIndex) => {
		expect(reduceRadicalIndex(radicand, index)).toEqual({
			radicand: newRadicand,
			index: newIndex
		});
	});

	it.each([
		[8n, 4n], // ⁴√8 : pgcd(3, 4) = 1
		[4n, 3n], // ∛4 : pgcd(2, 3) = 1
		[2n, 2n], // √2
		[12n, 4n] // ⁴√12 = ⁴√(2²·3) : pgcd(2, 1, 4) = 1
	])('ⁿ√%s (n = %s) reste tel quel', (radicand, index) => {
		expect(reduceRadicalIndex(radicand, index)).toEqual({ radicand, index });
	});
});

describe('équivalence : même valeur écrite avec un autre indice (V137)', () => {
	it.each([
		['2^{\\frac{1}{2}}', '4^{\\frac{1}{4}}'],
		['\\sqrt{2}', '4^{\\frac{1}{4}}'],
		['3^{\\frac{1}{2}}', '9^{\\frac{1}{4}}'],
		['2^{\\frac{1}{2}}', '8^{\\frac{1}{6}}'],
		['\\sqrt[3]{2}', '4^{\\frac{1}{6}}'],
		['\\sqrt{2}', '\\sqrt[4]{4}'],
		['\\sqrt{3}', '\\sqrt[4]{9}'],
		['5\\sqrt{2}', '5\\sqrt[6]{8}'],
		['3\\sqrt{2}', '3\\cdot4^{\\frac{1}{4}}'],
		['2\\sqrt{2}', '4^{\\frac{3}{4}}'],
		['\\sqrt{2}', '\\sqrt[4]{2}\\cdot\\sqrt[4]{2}']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['\\sqrt{2}', '\\sqrt[4]{8}'],
		['\\sqrt{2}', '\\sqrt[3]{4}'],
		['\\sqrt[3]{2}', '4^{\\frac{1}{4}}'],
		['3\\sqrt{2}', '2\\cdot4^{\\frac{1}{4}}']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
	});
});
