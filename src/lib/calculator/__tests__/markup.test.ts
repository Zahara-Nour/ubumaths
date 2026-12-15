/**
 * La formule affichée par la calculatrice : une virgule décimale tapée au clavier
 * (`0,5`) s'affiche comme `0{,}5`, sans espace après elle (essais de David, 2026-12-06).
 */

import { describe, expect, it } from 'vitest';
import { calculatorMarkup, withMinusSigns } from '../markup';

describe('calculatorMarkup — la virgule décimale', () => {
	it('0,5u(n)+3 s’affiche comme 0{,}5u(n)+3', () => {
		expect(calculatorMarkup('0,5u(n)+3')).toBe(calculatorMarkup('0{,}5u(n)+3'));
	});

	it('une virgule hors d’un nombre reste telle quelle', () => {
		expect(calculatorMarkup('(a,b)')).not.toBe(calculatorMarkup('(a{,}b)'));
	});
});

describe('withMinusSigns — le signe moins des réponses en texte (V237)', () => {
	it('« f(0) = -3 » s’affiche avec le vrai signe moins', () => {
		expect(withMinusSigns('f(0) = -3')).toBe('f(0) = −3');
	});

	it('les valeurs d’une loi et un argument négatif', () => {
		expect(withMinusSigns('X prend les valeurs -2 ; 3 avec les probabilités 0,5 ; 0,5')).toBe(
			'X prend les valeurs −2 ; 3 avec les probabilités 0,5 ; 0,5'
		);
		expect(withMinusSigns('f(-5) = 22')).toBe('f(−5) = 22');
		expect(withMinusSigns('Tableau de f, de -5 à 5 pas 1')).toBe('Tableau de f, de −5 à 5 pas 1');
	});

	it('une soustraction : « x - 3 », « 2-x », « x-2 »', () => {
		expect(withMinusSigns('x - 3')).toBe('x − 3');
		expect(withMinusSigns('2-x')).toBe('2−x');
		expect(withMinusSigns('x-2')).toBe('x−2');
	});

	it('un trait d’union entre deux mots reste', () => {
		expect(withMinusSigns('peut-être, pas-à-pas')).toBe('peut-être, pas-à-pas');
	});
});
