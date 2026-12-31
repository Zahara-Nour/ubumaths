import { describe, expect, it } from 'vitest';
import {
	autresEcritures,
	enUnPoint,
	lirePart,
	parleDeForme,
	positionSomme
} from '../lib/autres-ecritures';

const ecrire = (latex: string) => autresEcritures(latex).map((e) => `${e.genre} : ${e.latex}`);

describe('autresEcritures', () => {
	it('donne le décimal exact d’une fraction, jamais un arrondi', () => {
		expect(ecrire('\\frac{1}{2}')).toEqual(['décimal : 0{,}5']);
		expect(ecrire('-\\dfrac{ 21 }{ 8 }')).toEqual(['décimal : -2{,}625']);
		expect(ecrire('\\frac{-1}{2}')).toEqual(['décimal : -0{,}5']);
		expect(ecrire('-\\frac{-1}{2}')).toEqual(['décimal : 0{,}5']);
		expect(ecrire('\\frac{1}{3}')).toEqual([]);
		expect(ecrire('\\frac{6}{2}')).toEqual([]);
	});

	it('sépare une fraction, développe, change l’ordre, sépare un ln', () => {
		expect(ecrire('\\dfrac{ \\mathrm{e}^{ 4 }-\\mathrm{e} }{ 3 }')).toEqual([
			'fraction séparée : \\frac{ \\mathrm{e}^{ 4 }}{3}-\\frac{\\mathrm{e} }{3}'
		]);
		expect(ecrire('12\\left(\\mathrm{e}-1\\right)')).toEqual(['développé : 12\\mathrm{e}-12']);
		expect(ecrire('8-2\\ln(3)')).toEqual(['ordre des termes : -2\\ln(3)+8']);
		expect(ecrire('2\\ln\\left(\\frac{7}{4}\\right)')).toEqual(['ln séparé : 2\\ln(7)-2\\ln(4)']);
	});

	it('ne touche ni un entier, ni une expression sans valeur exacte', () => {
		expect(ecrire('14')).toEqual([]);
		expect(ecrire('x+1')).toEqual([]);
	});
});

describe('positionSomme', () => {
	it('ignore le signe de tête et ce qui est entre accolades', () => {
		expect(positionSomme('-3')).toBe(-1);
		expect(positionSomme('e^{ -2 }+1')).toBe(8);
	});
});

describe('parleDeForme', () => {
	it('reconnaît un énoncé qui impose une forme', () => {
		expect(parleDeForme('Donne le résultat en fraction irréductible.')).toBe(true);
		expect(parleDeForme('Calcule la limite.', null)).toBe(false);
	});
});

describe('ce que la sonde ne doit pas casser', () => {
	it('laisse deux logarithmes additionnés et une somme de trois termes', () => {
		const deux = ecrire('\\ln(\\frac{3}{2})+\\ln(\\frac{5}{4})');
		expect(deux.some((e) => e.startsWith('ln séparé'))).toBe(false);
		expect(ecrire('3(\\mathrm{e}+1+\\pi)')).toEqual([]);
	});

	it('remplace les variables sans toucher aux commandes ni au nombre e', () => {
		expect(enUnPoint('-6\\mathrm{e}^{x}+\\ln x', '2')).toBe('-6\\mathrm{e}^{(2)}+\\ln (2)');
	});

	it('refuse une part mal écrite', () => {
		expect(lirePart('2/4')).toEqual({ part: 2, parts: 4 });
		for (const texte of ['1', '0/4', '5/4', 'a/b']) expect(lirePart(texte)).toBeNull();
	});
});
