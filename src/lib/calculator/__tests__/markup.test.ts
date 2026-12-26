/**
 * La formule affichée par la calculatrice : une virgule décimale tapée au clavier
 * (`0,5`) s'affiche comme `0{,}5`, sans espace après elle (essais de David, 2026-12-06).
 */

import { describe, expect, it } from 'vitest';
import { answerText, calculatorMarkup, withMinusSigns } from '../markup';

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

describe('calculatorMarkup — les chiffres groupés (V354)', () => {
	it.each([
		['250000', '250\\,000'],
		['1000000/4', '1\\,000\\,000/4'],
		['0{,}1171875', '0{,}117\\,187\\,5'],
		['12345,678901', '12\\,345{,}678\\,901'],
		['\\frac{123456}{7}', '\\frac{123\\,456}{7}'],
		['-1048576', '-1\\,048\\,576']
	])('%s s’affiche comme %s', (source, grouped) => {
		const html = calculatorMarkup(source);
		expect(html).not.toBeNull();
		expect(html).toBe(calculatorMarkup(grouped));
	});

	it('quatre chiffres restent collés, de chaque côté de la virgule', () => {
		expect(calculatorMarkup('1234{,}5678')).not.toBe(calculatorMarkup('1\\,234{,}567\\,8'));
	});

	it('un indice et un exposant ne sont pas groupés', () => {
		expect(calculatorMarkup('u_{12345}')).not.toBe(calculatorMarkup('u_{12\\,345}'));
		expect(calculatorMarkup('x^{12345}')).not.toBe(calculatorMarkup('x^{12\\,345}'));
	});

	it('un nombre déjà tapé avec ses espaces garde son écriture', () => {
		expect(calculatorMarkup('1\\,000\\,000/4')).toBe(calculatorMarkup('1000000/4'));
	});
});

describe('answerText — une réponse en texte (V354)', () => {
	it('groupe les chiffres et écrit le signe moins', () => {
		expect(answerText('P(X = 3) = 0,1171875')).toBe('P(X = 3) = 0,117\u202f187\u202f5');
		expect(answerText('f(0) = -250000')).toBe('f(0) = −250\u202f000');
	});

	it('quatre chiffres restent collés', () => {
		expect(answerText('E(X) = 1234,5678')).toBe('E(X) = 1234,5678');
	});
});
