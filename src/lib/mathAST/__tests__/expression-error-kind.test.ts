import { describe, expect, it } from 'vitest';
import { guessExpressionErrorKind } from '../expression-error-kind';

describe('guessExpressionErrorKind — terme oublié', () => {
	it('un terme de la somme de premier niveau manque', () => {
		expect(guessExpressionErrorKind('64+9x^2', '64+48x+9x^2')).toEqual({ kind: 'term-missing' });
		expect(guessExpressionErrorKind('6x', '6x+22')).toEqual({ kind: 'term-missing' });
		expect(guessExpressionErrorKind('7x', '7x+4')).toEqual({ kind: 'term-missing' });
	});

	it('ordre des termes de l’élève différent', () => {
		expect(guessExpressionErrorKind('9x^2+64', '64+48x+9x^2')).toEqual({ kind: 'term-missing' });
		expect(guessExpressionErrorKind('9x^2+48x', '64+48x+9x^2')).toEqual({ kind: 'term-missing' });
	});

	it('réponse sans lettre : seul reste le terme constant', () => {
		expect(guessExpressionErrorKind('4', '7x+4')).toEqual({ kind: 'term-missing' });
	});

	it('attendu x + 1, réponse x : terme oublié, sans ambiguïté', () => {
		expect(guessExpressionErrorKind('x', 'x+1')).toEqual({ kind: 'term-missing' });
	});

	it('limite : terme oublié dans un terme soustrait', () => {
		expect(guessExpressionErrorKind('3x^2+5', '3x^2-2x+5')).toEqual({ kind: 'term-missing' });
	});
});

describe('guessExpressionErrorKind — signe d’un seul terme', () => {
	it('un seul terme de la somme de premier niveau change de signe', () => {
		expect(guessExpressionErrorKind('64-48x+9x^2', '64+48x+9x^2')).toEqual({ kind: 'term-sign' });
		expect(guessExpressionErrorKind('-2(x-5)^2-18', '-2(x-5)^2+18')).toEqual({
			kind: 'term-sign'
		});
	});

	it('attendu x + 2, réponse x − 2 : signe d’un terme, pas signe dans une parenthèse', () => {
		expect(guessExpressionErrorKind('x-2', 'x+2')).toEqual({ kind: 'term-sign' });
	});

	it('ordre des termes de l’élève différent', () => {
		expect(guessExpressionErrorKind('9x^2-48x+64', '64+48x+9x^2')).toEqual({ kind: 'term-sign' });
	});

	it('limite : parenthèses autour de toute la réponse attendue', () => {
		expect(guessExpressionErrorKind('x-2', '(x+2)')).toEqual({ kind: 'term-sign' });
	});

	it('limite : le premier terme change de signe', () => {
		expect(guessExpressionErrorKind('-3x+5', '3x+5')).toEqual({ kind: 'term-sign' });
	});
});

describe('guessExpressionErrorKind — tout de signe opposé', () => {
	it('réponse = − attendu', () => {
		expect(guessExpressionErrorKind('48x^2', '-48x^2')).toEqual({ kind: 'opposite' });
		expect(guessExpressionErrorKind('-2x', '2x')).toEqual({ kind: 'opposite' });
	});

	it('attendu à deux termes, les deux signes changés : opposé seul', () => {
		expect(guessExpressionErrorKind('-x-2', 'x+2')).toEqual({ kind: 'opposite' });
	});

	it('ordre des termes de l’élève différent', () => {
		expect(guessExpressionErrorKind('-2-x', 'x+2')).toEqual({ kind: 'opposite' });
	});

	it('limite : facteur −1 écrit en tête, et quotient au dénominateur retourné', () => {
		expect(guessExpressionErrorKind('-3(x+4)(x-1)', '3(x+4)(x-1)')).toEqual({ kind: 'opposite' });
		expect(guessExpressionErrorKind('\\frac{fb}{f-b}', '\\frac{fb}{b-f}')).toEqual({
			kind: 'opposite'
		});
	});
});

describe('guessExpressionErrorKind — signe dans une parenthèse', () => {
	it('un terme d’une somme imbriquée change de signe', () => {
		expect(guessExpressionErrorKind('3(x+4)^2', '3(x-4)^2')).toEqual({
			kind: 'parenthesis-sign'
		});
		expect(guessExpressionErrorKind('-2(x+5)^2+18', '-2(x-5)^2+18')).toEqual({
			kind: 'parenthesis-sign'
		});
	});

	it('ordre des termes de l’élève différent', () => {
		expect(guessExpressionErrorKind('3(4+x)^2', '3(x-4)^2')).toEqual({ kind: 'parenthesis-sign' });
	});

	it('somme sous une racine, dans une fonction, au dénominateur', () => {
		expect(guessExpressionErrorKind('\\sqrt{x-1}', '\\sqrt{x+1}')).toEqual({
			kind: 'parenthesis-sign'
		});
		expect(guessExpressionErrorKind('\\ln(x-1)', '\\ln(x+1)')).toEqual({
			kind: 'parenthesis-sign'
		});
		expect(guessExpressionErrorKind('\\frac{2}{x+1}', '\\frac{2}{x-1}')).toEqual({
			kind: 'parenthesis-sign'
		});
	});

	it('plusieurs lettres', () => {
		expect(guessExpressionErrorKind('\\frac{fb}{b+f}', '\\frac{fb}{b-f}')).toEqual({
			kind: 'parenthesis-sign'
		});
	});
});

describe('guessExpressionErrorKind — nombre en facteur', () => {
	it('réponse = k × attendu, k ≠ 0, 1, −1', () => {
		expect(guessExpressionErrorKind('(x+4)(x-1)', '3(x+4)(x-1)')).toEqual({
			kind: 'numeric-factor'
		});
		expect(guessExpressionErrorKind('-2e^{5x}', '-10e^{5x}')).toEqual({ kind: 'numeric-factor' });
		expect(guessExpressionErrorKind('x+2', '2x+4')).toEqual({ kind: 'numeric-factor' });
	});

	it('ordre des facteurs de l’élève différent', () => {
		expect(guessExpressionErrorKind('(x-1)(x+4)', '3(x+4)(x-1)')).toEqual({
			kind: 'numeric-factor'
		});
	});

	it('limite : facteur négatif autre que −1', () => {
		expect(guessExpressionErrorKind('-x-2', '2x+4')).toEqual({ kind: 'numeric-factor' });
	});

	it('plusieurs lettres', () => {
		expect(guessExpressionErrorKind('\\frac{2fb}{b-f}', '\\frac{fb}{b-f}')).toEqual({
			kind: 'numeric-factor'
		});
	});

	it('facteur simple seulement : un entier ou son inverse (décision du 2026-12-13)', () => {
		// Coefficient faux d'un monôme : une erreur de calcul, pas un facteur oublié
		expect(guessExpressionErrorKind('5x', '6x')).toBeNull();
		expect(guessExpressionErrorKind('3x^3', '4x^3')).toBeNull();
		expect(guessExpressionErrorKind('\\pi x', 'x')).toBeNull();
		// Très grand rapport : « entier » n'y veut plus rien dire à la tolérance près
		expect(guessExpressionErrorKind('1000000000.4x', 'x')).toBeNull();
		// Entier sans plafond de métier, inverse d'entier, signe libre
		expect(guessExpressionErrorKind('60x', '5x')).toEqual({ kind: 'numeric-factor' });
		expect(guessExpressionErrorKind('\\frac{3}{y^3}', '\\frac{27}{y^3}')).toEqual({
			kind: 'numeric-factor'
		});
		expect(guessExpressionErrorKind('2(6-2x)', '-4(6-2x)')).toEqual({ kind: 'numeric-factor' });
	});
});

describe('guessExpressionErrorKind — exposant différent', () => {
	it('un exposant entier remplacé par un autre', () => {
		expect(guessExpressionErrorKind('-4x^6', '-4x^5')).toEqual({ kind: 'exponent' });
		expect(guessExpressionErrorKind('x^3+3', 'x^2+3')).toEqual({ kind: 'exponent' });
		expect(guessExpressionErrorKind('3(x-1)^4+2', '3(x-1)^2+2')).toEqual({ kind: 'exponent' });
	});

	it('exposant oublié (exposant 1)', () => {
		expect(guessExpressionErrorKind('\\frac{3}{x+4}', '\\frac{3}{(x+4)^2}')).toEqual({
			kind: 'exponent'
		});
	});

	it('exposant négatif dans l’attendu ou dans la réponse', () => {
		expect(guessExpressionErrorKind('5x^{-3}', '5x^{-2}')).toEqual({ kind: 'exponent' });
		expect(guessExpressionErrorKind('5x^{-2}', '5x^{3}')).toEqual({ kind: 'exponent' });
	});

	it('ordre des termes ou des facteurs de l’élève différent', () => {
		expect(guessExpressionErrorKind('3+x^3', 'x^2+3')).toEqual({ kind: 'exponent' });
		expect(guessExpressionErrorKind('x^6\\times(-4)', '-4x^5')).toEqual({ kind: 'exponent' });
	});

	it('un seul nœud puissance modifié à la fois', () => {
		expect(guessExpressionErrorKind('3x^3+2x^4', '3x^2+2x^3')).toBeNull();
	});

	it('hors famille : exposant non entier ou littéral, exposant implicite, racine', () => {
		expect(guessExpressionErrorKind('e^{3x}', 'e^{2x}')).toBeNull();
		expect(guessExpressionErrorKind('x^{3/2}', 'x^{1/2}')).toBeNull();
		expect(guessExpressionErrorKind('x^2', 'x')).toBeNull();
		expect(guessExpressionErrorKind('\\sqrt[3]{x}', '\\sqrt{x}')).toBeNull();
	});
});

describe('guessExpressionErrorKind — quotient renversé', () => {
	it('numérateur et dénominateur échangés', () => {
		expect(guessExpressionErrorKind('\\frac{b-f}{fb}', '\\frac{fb}{b-f}')).toEqual({
			kind: 'inverted-quotient'
		});
		expect(guessExpressionErrorKind('\\frac{x+3}{5x}', '\\frac{5x}{x+3}')).toEqual({
			kind: 'inverted-quotient'
		});
	});

	it('quotient dans un terme', () => {
		expect(guessExpressionErrorKind('\\frac{2}{x}+1', '\\frac{x}{2}+1')).toEqual({
			kind: 'inverted-quotient'
		});
	});

	it('division en ligne et symbole ÷', () => {
		expect(guessExpressionErrorKind('(x-1)/(3x)', '(3x)/(x-1)')).toEqual({
			kind: 'inverted-quotient'
		});
		expect(guessExpressionErrorKind('(x+1)\\div(x-2)', '(x-2)\\div(x+1)')).toEqual({
			kind: 'inverted-quotient'
		});
	});

	it('limite : fraction dans un exposant (racine écrite en puissance), hors famille', () => {
		expect(guessExpressionErrorKind('x^2', 'x^{\\frac{1}{2}}')).toBeNull();
		expect(guessExpressionErrorKind('x^{3}', 'x^{1/3}')).toBeNull();
	});

	it('ordre des termes de l’élève différent', () => {
		expect(guessExpressionErrorKind('1+\\frac{2}{x}', '\\frac{x}{2}+1')).toEqual({
			kind: 'inverted-quotient'
		});
	});

	it('hors famille : attendu sans quotient, puissance négative', () => {
		expect(guessExpressionErrorKind('\\frac{1}{2x}', '2x')).toBeNull();
		// 3x^{−1} = 3/x n'a pas de nœud quotient : x/3 n'est pas reconnu
		expect(guessExpressionErrorKind('\\frac{x}{3}', '3x^{-1}')).toBeNull();
		// Puissance négative dont le signe saute : c'est un exposant différent
		expect(guessExpressionErrorKind('x^2+1', 'x^{-2}+1')).toEqual({ kind: 'exponent' });
	});
});

describe('guessExpressionErrorKind — croisements exposant et quotient', () => {
	it('coefficient en fraction : un quotient de deux nombres n’est pas renversé, le facteur reste lu', () => {
		// Reconnus avant les familles 6 et 7 : elles ne doivent pas les faire taire
		expect(guessExpressionErrorKind('2x', '\\frac{1}{2}x')).toEqual({ kind: 'numeric-factor' });
		expect(guessExpressionErrorKind('3x^3', '\\frac{1}{3}x^3')).toEqual({ kind: 'numeric-factor' });
		// Ni facteur simple (16/9) ni quotient renversé : rien, comme avant
		expect(guessExpressionErrorKind('\\frac{4}{3}x', '\\frac{3}{4}x')).toBeNull();
	});

	it('puissance d’un nombre : pas un exposant de l’expression, le facteur reste lu', () => {
		expect(guessExpressionErrorKind('16x', '2^3x')).toEqual({ kind: 'numeric-factor' });
		expect(guessExpressionErrorKind('10^{4}x', '10^{3}x')).toEqual({ kind: 'numeric-factor' });
	});

	it('limite : exposant de la réponse au-delà de 9, rien', () => {
		expect(guessExpressionErrorKind('x^{13}', 'x^{12}')).toBeNull();
		expect(guessExpressionErrorKind('x', 'x^{12}')).toEqual({ kind: 'exponent' });
	});

	it('exposant de signe changé : exposant seul', () => {
		expect(guessExpressionErrorKind('x^{-2}', 'x^2')).toEqual({ kind: 'exponent' });
	});

	it('quotient 1/x renversé en x : quotient renversé seul', () => {
		expect(guessExpressionErrorKind('x', '\\frac{1}{x}')).toEqual({ kind: 'inverted-quotient' });
	});

	it('exposant oublié sous un coefficient', () => {
		expect(guessExpressionErrorKind('2x', '2x^2')).toEqual({ kind: 'exponent' });
	});

	it('1/x² écrit x² : exposant ET quotient renversé → le quotient l’emporte (décision du 2026-12-13)', () => {
		const inverted = { kind: 'inverted-quotient' };
		expect(guessExpressionErrorKind('x^2', '\\frac{1}{x^2}')).toEqual(inverted);
		expect(guessExpressionErrorKind('(x+1)^2', '\\frac{1}{(x+1)^2}')).toEqual(inverted);
		expect(guessExpressionErrorKind('-x^3', '-\\frac{1}{x^3}')).toEqual(inverted);
		expect(guessExpressionErrorKind('x^2+x^2', 'x^2+\\frac{1}{x^2}')).toEqual(inverted);
	});

	it('l’exception ne vaut que pour ces deux familles : une troisième → rien', () => {
		// 2/x² écrit 2x² serait pareil ; avec un facteur simple en plus, on ne devine pas
		expect(guessExpressionErrorKind('2x', '\\frac{1}{2}x')).toEqual({ kind: 'numeric-factor' });
		expect(guessExpressionErrorKind('64-48x+9x^2', '64+48x+9x^2')).toEqual({ kind: 'term-sign' });
	});

	it('x² écrit 1/x² : exposant seul (l’attendu n’a pas de quotient)', () => {
		expect(guessExpressionErrorKind('\\frac{1}{x^2}', 'x^2')).toEqual({ kind: 'exponent' });
	});

	it('exposant d’une parenthèse', () => {
		expect(guessExpressionErrorKind('(x-1)^3', '(x-1)^2')).toEqual({ kind: 'exponent' });
	});
});

describe('guessExpressionErrorKind — deux familles vraies à la fois : rien', () => {
	it('terme oublié ET nombre en facteur', () => {
		// x = (x + x) − x, et x = (1/2)(x + x)
		expect(guessExpressionErrorKind('x', 'x+x')).toBeNull();
	});

	it('terme oublié, facteur 2/5 qui n’est pas simple : terme oublié seul', () => {
		expect(guessExpressionErrorKind('2x', '2x+3x')).toEqual({ kind: 'term-missing' });
	});

	it('signe d’un terme ET nombre en facteur', () => {
		// x − 2x = −x = (−1/3)(x + 2x)
		expect(guessExpressionErrorKind('x-2x', 'x+2x')).toBeNull();
	});

	it('signe dans un exposant : le rapport e^{−2} est constant mais pas simple', () => {
		expect(guessExpressionErrorKind('3e^{2x-1}', '3e^{2x+1}')).toEqual({
			kind: 'parenthesis-sign'
		});
	});

	it('signe d’un terme ET signe dans une parenthèse', () => {
		// x + (1 − x) = −x + (1 + x) = 1
		expect(guessExpressionErrorKind('x+(1-x)', 'x+(1+x)')).toBeNull();
	});
});

describe('guessExpressionErrorKind — rien quand ce n’est pas une erreur reconnue', () => {
	it('réponse juste', () => {
		expect(guessExpressionErrorKind('x+2', 'x+2')).toBeNull();
		expect(guessExpressionErrorKind('2+x', 'x+2')).toBeNull();
	});

	it('bonne valeur, mauvaise forme', () => {
		expect(guessExpressionErrorKind('6x^2+4x+3x+2', '6x^2+7x+2')).toBeNull();
		expect(guessExpressionErrorKind('(2x+1)(3x+2)', '6x^2+7x+2')).toBeNull();
	});

	it('réponse sans aucun rapport', () => {
		expect(guessExpressionErrorKind('x^3+1', '2x+3')).toBeNull();
		expect(guessExpressionErrorKind('5x+3', '2x+3')).toBeNull();
	});

	it('attendu sans lettre : rôle de guessErrorKind', () => {
		expect(guessExpressionErrorKind('-12', '12')).toBeNull();
		expect(guessExpressionErrorKind('-2\\pi', '2\\pi')).toBeNull();
		expect(guessExpressionErrorKind('e', '2e')).toBeNull();
	});

	it('attendu qui vaut 0', () => {
		expect(guessExpressionErrorKind('x', 'x-x')).toBeNull();
	});

	it('équation, inégalité', () => {
		expect(guessExpressionErrorKind('y=2x+6', 'y=-2x+6')).toBeNull();
		expect(guessExpressionErrorKind('2x+6', 'y=-2x+6')).toBeNull();
		expect(guessExpressionErrorKind('x\\le-3', 'x\\le3')).toBeNull();
		expect(guessExpressionErrorKind('x>3', 'x+3')).toBeNull();
	});

	it('ensemble, intervalle, vecteur, unité, pourcentage', () => {
		expect(guessExpressionErrorKind('\\mathbb{R}\\setminus\\{3;5\\}', 'x+3')).toBeNull();
		expect(guessExpressionErrorKind(']1;x]', ']1;2x]')).toBeNull();
		expect(
			guessExpressionErrorKind(
				'\\begin{pmatrix}x\\\\2\\end{pmatrix}',
				'\\begin{pmatrix}2x\\\\2\\end{pmatrix}'
			)
		).toBeNull();
		expect(guessExpressionErrorKind('16x\\text{ cm}^2', '8x\\text{ cm}^2')).toBeNull();
		expect(guessExpressionErrorKind('2x\\%', 'x\\%')).toBeNull();
	});

	it('nombres complexes : i n’est pas une lettre', () => {
		expect(guessExpressionErrorKind('-2ix', '2ix')).toBeNull();
	});

	it('illisible, vide, trop long', () => {
		expect(guessExpressionErrorKind('\\frac{1}{', 'x+1')).toBeNull();
		expect(guessExpressionErrorKind('x+1', '\\frac{1}{')).toBeNull();
		expect(guessExpressionErrorKind('', 'x+1')).toBeNull();
		expect(guessExpressionErrorKind('   ', 'x+1')).toBeNull();
		const long = `${'x+'.repeat(150)}1`;
		expect(guessExpressionErrorKind(long, 'x+1')).toBeNull();
		expect(guessExpressionErrorKind('x', long)).toBeNull();
	});

	it('saisie arbitraire : ne lève jamais', () => {
		const inputs = ['\\\\', '^^^', '\\frac{}{}', 'x^{x^{x^{x^{x}}}}', '(((x', '+-+-', '{}', '0^0'];
		for (const input of inputs) {
			expect(() => guessExpressionErrorKind(input, 'x+1')).not.toThrow();
			expect(() => guessExpressionErrorKind('x+1', input)).not.toThrow();
		}
	});
});

describe('guessExpressionErrorKind — domaines de définition', () => {
	it('logarithme : terme oublié, points hors domaine ignorés', () => {
		expect(guessExpressionErrorKind('\\ln(x)', '\\ln(x)+1')).toEqual({ kind: 'term-missing' });
	});

	it('division par zéro possible : ne lève pas, ne conclut pas à tort', () => {
		expect(guessExpressionErrorKind('\\frac{1}{x}', '\\frac{1}{x}+x')).toEqual({
			kind: 'term-missing'
		});
		expect(guessExpressionErrorKind('\\frac{1}{x-x}', 'x+1')).toBeNull();
	});

	it('réponse définie nulle part', () => {
		expect(guessExpressionErrorKind('\\ln(-x^2-1)', '\\ln(x^2+1)')).toBeNull();
	});

	it("valeur absolue oubliée : pas l'opposé (les points couvrent les deux côtés de 4)", () => {
		expect(guessExpressionErrorKind('x-4', '\\lvert x-4\\rvert')).toBeNull();
		expect(guessExpressionErrorKind('4-x', '\\lvert x-4\\rvert')).toBeNull();
	});

	it('attendu en degrés (« ° » nu) : un nombre à unité, pas une expression', () => {
		expect(guessExpressionErrorKind('35°', '30°')).toBeNull();
		expect(guessExpressionErrorKind('-45°', '45°')).toBeNull();
	});
});
