/**
 * La formule affichée par la calculatrice : une virgule décimale tapée au clavier
 * (`0,5`) s'affiche comme `0{,}5`, sans espace après elle (essais de David, 2026-12-06).
 */

import { describe, expect, it } from 'vitest';
import { calculatorMarkup } from '../markup';

describe('calculatorMarkup — la virgule décimale', () => {
	it('0,5u(n)+3 s’affiche comme 0{,}5u(n)+3', () => {
		expect(calculatorMarkup('0,5u(n)+3')).toBe(calculatorMarkup('0{,}5u(n)+3'));
	});

	it('une virgule hors d’un nombre reste telle quelle', () => {
		expect(calculatorMarkup('(a,b)')).not.toBe(calculatorMarkup('(a{,}b)'));
	});
});
