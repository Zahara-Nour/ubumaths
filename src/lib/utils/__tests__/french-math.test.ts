/**
 * Tests for French Number Formatting
 *
 * @module utils/french-math.test
 */

import { describe, it, expect } from 'vitest';
import { toFrenchDecimal, toLocaleDecimal, withDigitGrouping } from '../french-math';

describe('toFrenchDecimal', () => {
	describe('conversion basique point → virgule', () => {
		it('convertit le point en virgule pour les décimaux simples', () => {
			expect(toFrenchDecimal('3.14')).toBe('3{,}14');
		});

		it('laisse les entiers < 4 chiffres inchangés', () => {
			expect(toFrenchDecimal('42')).toBe('42');
			expect(toFrenchDecimal('123')).toBe('123');
		});

		it('gère les nombres négatifs', () => {
			expect(toFrenchDecimal('-3.14')).toBe('-3{,}14');
		});

		it('gère les nombres avec zéro initial', () => {
			expect(toFrenchDecimal('0.5')).toBe('0{,}5');
		});
	});

	// Règle du BIPM (E2, simplify-carte § 15) : à 4 chiffres on n'écrit pas l'espace,
	// dès 5 on l'écrit ; chaque côté de la virgule compte à part.
	describe('formatage avec espaces (≥ 5 chiffres)', () => {
		it('ajoute des espaces aux entiers ≥ 5 chiffres', () => {
			expect(toFrenchDecimal('30000')).toBe('30\\,000');
			expect(toFrenchDecimal('1234567')).toBe('1\\,234\\,567');
		});

		it("n'ajoute pas d'espaces aux entiers de 4 chiffres ou moins", () => {
			expect(toFrenchDecimal('123')).toBe('123');
			expect(toFrenchDecimal('1024')).toBe('1024');
			expect(toFrenchDecimal('2024')).toBe('2024');
		});

		it('ajoute des espaces à la partie décimale ≥ 5 chiffres', () => {
			expect(toFrenchDecimal('0.12345')).toBe('0{,}123\\,45');
			expect(toFrenchDecimal('3.14159265')).toBe('3{,}141\\,592\\,65');
		});

		it("n'ajoute pas d'espaces à la partie décimale de 4 chiffres ou moins", () => {
			expect(toFrenchDecimal('3.14')).toBe('3{,}14');
			expect(toFrenchDecimal('3.141')).toBe('3{,}141');
			expect(toFrenchDecimal('0.1234')).toBe('0{,}1234');
		});

		it('compte chaque côté de la virgule à part', () => {
			expect(toFrenchDecimal('1234.5678')).toBe('1234{,}5678');
			expect(toFrenchDecimal('1234567.89012345')).toBe('1\\,234\\,567{,}890\\,123\\,45');
		});

		it('formate partie entière ≥ 5 chiffres avec partie décimale courte', () => {
			expect(toFrenchDecimal('12345.6')).toBe('12\\,345{,}6');
			expect(toFrenchDecimal('1234.56')).toBe('1234{,}56');
		});

		it('formate partie décimale ≥ 5 chiffres avec partie entière courte', () => {
			expect(toFrenchDecimal('3.14159')).toBe('3{,}141\\,59');
		});
	});

	describe('option formatSpaces: false', () => {
		it("ne met pas d'espaces mais convertit la virgule", () => {
			expect(toFrenchDecimal('1234.56', { formatSpaces: false })).toBe('1234{,}56');
		});

		it('laisse les entiers inchangés même grands', () => {
			expect(toFrenchDecimal('1234567', { formatSpaces: false })).toBe('1234567');
		});
	});

	describe('préservation LaTeX', () => {
		it('ne modifie pas les commandes LaTeX', () => {
			expect(toFrenchDecimal('\\alpha')).toBe('\\alpha');
		});

		it('gère les fractions', () => {
			expect(toFrenchDecimal('\\frac{3.14}{2}')).toBe('\\frac{3{,}14}{2}');
		});

		it('gère les exposants', () => {
			expect(toFrenchDecimal('x^{3.14}')).toBe('x^{3{,}14}');
		});

		it('gère les racines', () => {
			expect(toFrenchDecimal('\\sqrt{3.14}')).toBe('\\sqrt{3{,}14}');
		});

		it('ne modifie pas les nombres dans les commandes comme frac123', () => {
			// Numbers immediately after command letters should not be modified
			expect(toFrenchDecimal('\\log10')).toBe('\\log10');
		});

		it('convertit les nombres après \\times', () => {
			expect(toFrenchDecimal('1.2\\times3.4')).toBe('1{,}2\\times3{,}4');
			expect(toFrenchDecimal('\\times3.14')).toBe('\\times3{,}14');
		});

		it('convertit les nombres après \\div', () => {
			expect(toFrenchDecimal('10.5\\div2.5')).toBe('10{,}5\\div2{,}5');
		});

		it('convertit les nombres après \\cdot', () => {
			expect(toFrenchDecimal('1.5\\cdot2.5')).toBe('1{,}5\\cdot2{,}5');
		});

		it('convertit les nombres après \\pm et \\mp', () => {
			expect(toFrenchDecimal('3.14\\pm0.01')).toBe('3{,}14\\pm0{,}01');
			expect(toFrenchDecimal('5\\mp2.5')).toBe('5\\mp2{,}5');
		});

		it('convertit les nombres après les opérateurs de comparaison', () => {
			expect(toFrenchDecimal('x\\leq3.5')).toBe('x\\leq3{,}5');
			expect(toFrenchDecimal('y\\geq1.2')).toBe('y\\geq1{,}2');
		});

		it('convertit les entiers ≥ 5 chiffres après les opérateurs', () => {
			expect(toFrenchDecimal('x\\times1234')).toBe('x\\times1234');
			expect(toFrenchDecimal('y\\div12345')).toBe('y\\div12\\,345');
		});

		it('préserve les expressions complexes', () => {
			expect(toFrenchDecimal('x = 3.14 + \\frac{12345.5}{2}')).toBe(
				'x = 3{,}14 + \\frac{12\\,345{,}5}{2}'
			);
		});
	});

	describe('cas limites', () => {
		it('gère les chaînes vides', () => {
			expect(toFrenchDecimal('')).toBe('');
		});

		it('gère les chaînes sans nombres', () => {
			expect(toFrenchDecimal('x + y')).toBe('x + y');
		});

		it('gère plusieurs nombres dans une expression', () => {
			expect(toFrenchDecimal('3.14 + 2.71')).toBe('3{,}14 + 2{,}71');
		});

		it('gère les nombres dans des accolades', () => {
			expect(toFrenchDecimal('{3.14}')).toBe('{3{,}14}');
		});

		it('gère les nombres après des opérateurs', () => {
			expect(toFrenchDecimal('x = 3.14')).toBe('x = 3{,}14');
			expect(toFrenchDecimal('y + 12345')).toBe('y + 12\\,345');
		});
	});

	// Constaté le 2026-09-25 (fiches de probabilités) : un décimal écrit avec la virgule
	// LaTeX, `0{,}0484`, s'affichait « 0,0 484 » (écran et PDF). La virgule coupait le
	// nombre en deux et « 0484 » était groupé comme un entier, depuis la droite.
	describe('virgule LaTeX {,} déjà présente', () => {
		it('groupe les décimales depuis la gauche, comme après un point', () => {
			expect(toFrenchDecimal('1-0{,}04841')).toBe('1-0{,}048\\,41');
			expect(toFrenchDecimal('0{,}56255')).toBe('0{,}562\\,55');
		});

		it('laisse intacte une partie décimale de 4 chiffres ou moins', () => {
			expect(toFrenchDecimal('0{,}105')).toBe('0{,}105');
			expect(toFrenchDecimal('0{,}0484')).toBe('0{,}0484');
		});

		it('rend le même résultat que la notation à point, et reste stable si réappliqué', () => {
			expect(toFrenchDecimal('0{,}04841')).toBe(toFrenchDecimal('0.04841'));
			const once = toFrenchDecimal('0.04841');
			expect(toFrenchDecimal(once)).toBe(once);
		});
	});

	// V345 (décision de David du 2026-12-21, docs/systeme/ecriture-des-nombres.md) :
	// en français, « ; » sépare ; une virgule NUE entre deux chiffres est décimale.
	// Laissée nue, LaTeX la traite en ponctuation (« 0, 05 ») et la partie décimale
	// était groupée comme un entier (« 0, 12 345 »).
	describe('virgule nue entre deux chiffres (français)', () => {
		it('devient la virgule LaTeX {,}', () => {
			expect(toFrenchDecimal('h(x)=-0,05x^2+1,8x+2')).toBe('h(x)=-0{,}05x^2+1{,}8x+2');
			expect(toFrenchDecimal('1,08^n')).toBe('1{,}08^n');
		});

		it('groupe les décimales depuis la gauche', () => {
			expect(toFrenchDecimal('0,12345')).toBe('0{,}123\\,45');
			expect(toFrenchDecimal('30723,13162')).toBe('30\\,723{,}131\\,62');
		});

		it('est stable si réappliqué', () => {
			const once = toFrenchDecimal('0,12345');
			expect(toFrenchDecimal(once)).toBe(once);
		});

		it('ne touche ni une virgule suivie d’une espace, ni l’espace fine, ni le point-virgule', () => {
			expect(toFrenchDecimal('f\\left( 1, 2 \\right)')).toBe('f\\left( 1, 2 \\right)');
			expect(toFrenchDecimal('3\\,500')).toBe('3\\,500');
			expect(toFrenchDecimal('[0;1]')).toBe('[0;1]');
			expect(toFrenchDecimal('\\{1;2;3\\}')).toBe('\\{1;2;3\\}');
		});

		it('ne touche pas une virgule entre lettres', () => {
			expect(toFrenchDecimal('f(x,y)+u_{n,k}')).toBe('f(x,y)+u_{n,k}');
		});

		it('laisse le texte \\text{…} tel quel', () => {
			expect(toFrenchDecimal('\\text{les nombres 2,3 et 4}+0,5')).toBe(
				'\\text{les nombres 2,3 et 4}+0{,}5'
			);
		});

		// Accepté (ADR 0059) : une liste écrite à la virgule s'affiche serrée ; on l'écrit au « ; ».
		it('rend serrée une liste écrite à la virgule', () => {
			expect(toFrenchDecimal('\\{1,2,3\\}')).toBe('\\{1{,}2{,}3\\}');
			expect(toFrenchDecimal('(1,6)')).toBe('(1{,}6)');
		});

		it('reste nue dans un document en anglais (1,000 = mille)', () => {
			expect(toLocaleDecimal('1,000', 'en')).toBe('1,000');
		});
	});
});

// Couleurs des corrections (`\textcolor{#FF5722}{…}`) : les chiffres d'un code couleur
// ne sont pas un nombre. Groupés (`#FF5\,722`, `#2\,196F3`), la couleur devenait invalide.
describe('toFrenchDecimal — codes couleur', () => {
	it.each([
		['\\textcolor{#FF5722}{3}', '\\textcolor{#FF5722}{3}'],
		['3 \\textcolor{#2196F3}{\\times 9}', '3 \\textcolor{#2196F3}{\\times 9}'],
		['\\color{#4CAF50} 12', '\\color{#4CAF50} 12'],
		['\\textcolor{#FF5722}{80000} + 12345.5', '\\textcolor{#FF5722}{80\\,000} + 12\\,345{,}5']
	])('%s', (input, expected) => {
		expect(toFrenchDecimal(input)).toBe(expected);
	});
});

// Réglage de modèle « Espaces dès 4 chiffres » (E2, option C) : l'affichage suit le juge
describe('toLocaleDecimal — espaces dès 4 chiffres', () => {
	it.each([
		['7900', '7\\,900'],
		['123', '123'],
		['0.1234', '0{,}123\\,4'],
		['30000', '30\\,000'],
		['0{,}0484', '0{,}048\\,4']
	])('%s → %s', (input, expected) => {
		expect(toLocaleDecimal(input, 'fr', { minDigits: 4 })).toBe(expected);
	});
});

// Groupement seul, sans changer le séparateur décimal (fiches figées : la langue
// s'applique au rendu)
describe('withDigitGrouping', () => {
	it.each([
		['7900', 4, '7\\,900'],
		['7900', 5, '7900'],
		['3.14159', 4, '3.141\\,59'],
		['0{,}1234', 4, '0{,}123\\,4'],
		['7\\,900', 4, '7\\,900'],
		['\\textcolor{#FF5722}{1234}', 4, '\\textcolor{#FF5722}{1\\,234}']
	])('%s (seuil %i) → %s', (input, minDigits, expected) => {
		expect(withDigitGrouping(input, minDigits)).toBe(expected);
	});
});
