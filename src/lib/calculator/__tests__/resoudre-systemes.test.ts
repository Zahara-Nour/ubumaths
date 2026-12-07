/**
 * Résoudre, les systèmes 2 × 2 (K9b du chantier calculatrice, décision 20 ;
 * phase 0 validée par David le 2026-12-06, § « K9b — phase 0 » du journal).
 *
 * Le registre résout ; la calculatrice lit les deux équations (« et » ou « ; »,
 * Q-K9b-1), refuse avant ce qu'elle n'a pas (intervalle, trois équations, deux
 * inconnues sans deuxième équation), écrit la ligne de l'application (bouton
 * « + une équation », Q-K9b-2) et l'approchée du couple (décision 14).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import { createNameMemory } from '../names';
import { requestOf, solveLineOf } from '../resoudre';

// Constantes

const engine = createCalculsEngine();

// Fonctions

function calculator() {
	const memory = createNameMemory();
	return (latex: string): CalculsOutcome =>
		runCalculsLine(latex, { engine, preset: 'lycee', memory, angleUnit: 'rad', ans: null });
}

const solve = (equations: string) => `\\text{résoudre }${equations}`;

function answer(outcome: CalculsOutcome) {
	if (outcome.kind !== 'answer') throw new Error(`pas une réponse : ${JSON.stringify(outcome)}`);
	return outcome;
}

function refusal(outcome: CalculsOutcome): string {
	if (outcome.kind !== 'refusal') throw new Error(`pas un refus : ${JSON.stringify(outcome)}`);
	return outcome.message;
}

describe('un système dans Calculs (K9b-N1, Q-K9b-1)', () => {
	it('« et » entre les deux équations', () => {
		const shown = answer(calculator()(solve('2x+y=5\\text{ et }x-y=1')));
		expect(shown.exact).toBe('S = \\left\\{ \\left( 2 \\,;\\, 1 \\right) \\right\\}');
		// Des entiers : rien de plus
		expect(shown.approx).toBeUndefined();
	});

	it('« et » tel que le champ l’écrit (sans blancs)', () => {
		expect(answer(calculator()(solve('2x+y=5\\text{et}x-y=1'))).exact).toContain('2');
	});

	it('« ; » entre les deux équations', () => {
		const shown = answer(calculator()(solve('2x+y=5;x-y=1')));
		expect(shown.exact).toContain('\\left( 2 \\,;\\, 1 \\right)');
	});

	it('la solution non décimale : l’approchée du couple dessous (K9b-N2)', () => {
		const shown = answer(calculator()(solve('x+2y=1\\text{ et }2x-y=5')));
		// x = 11/5, y = −3/5 : décimaux, « = »
		expect(shown.relation).toBe('=');
		expect(shown.approx).toBe('\\left\\{ \\left( 2{,}2 \\,;\\, -0{,}6 \\right) \\right\\}');
		const thirds = answer(calculator()(solve('x+y=2\\text{ et }x-2y=3')));
		// x = 7/3, y = −1/3
		expect(thirds.relation).toBe('≈');
		expect(thirds.approx).toBe(
			'\\left\\{ \\left( 2{,}333333 \\,;\\, -0{,}3333333 \\right) \\right\\}'
		);
	});

	it('d’autres lettres que x et y : l’approchée du couple aussi (K9b-N2, N4)', () => {
		const shown = answer(calculator()(solve('a+b=3\\text{ et }a-b=0')));
		expect(shown.exact).toContain('\\text{Couples }');
		expect(shown.relation).toBe('=');
		expect(shown.approx).toBe('\\left\\{ \\left( 1{,}5 \\,;\\, 1{,}5 \\right) \\right\\}');
	});

	it('x et z : un système 2 × 2 comme un autre', () => {
		expect(answer(calculator()(solve('x+z=1\\text{ et }x-z=0'))).exact).toContain('\\dfrac{1}{2}');
	});

	it('un nom de la calculatrice garde sa valeur (K9b-N4)', () => {
		const line = calculator();
		line('a=5');
		const shown = answer(line(solve('ax+y=1\\text{ et }x-y=2')));
		// 5x + y = 1, x − y = 2 : x = 1/2, y = −3/2
		expect(shown.exact).toContain('\\dfrac{1}{2}');
	});
});

describe('refus de la calculatrice (K9b-E2, E4, E5)', () => {
	it('une seule équation à deux inconnues : ajouter la deuxième', () => {
		expect(refusal(calculator()(solve('x+y=1')))).toBe(
			'Deux inconnues : ajoute une deuxième équation (… et x − y = 1).'
		);
	});

	it('trois équations', () => {
		expect(refusal(calculator()(solve('x=1\\text{ et }y=2\\text{ et }x+y=3')))).toBe(
			'Cette calculatrice résout les systèmes de deux équations à deux inconnues.'
		);
	});

	it('trois inconnues', () => {
		expect(refusal(calculator()(solve('x+y+z=1\\text{ et }x-y=2')))).toBe(
			'Cette calculatrice résout les systèmes de deux équations à deux inconnues.'
		);
	});

	it('un paramètre sans valeur à côté de x et y', () => {
		expect(refusal(calculator()(solve('ax+y=1\\text{ et }x-y=2')))).toBe(
			'« a » n’a pas de valeur : définis d’abord a (a = 5).'
		);
	});

	it('une inéquation dans le système (K9b-E3)', () => {
		expect(refusal(calculator()(solve('x+y<3\\text{ et }x-y=1')))).toBe(
			'Les systèmes d’inéquations ne sont pas dans cette calculatrice.'
		);
	});

	it('un intervalle avec un système', () => {
		expect(refusal(calculator()(solve('x+y=1\\text{ et }x-y=0\\text{ dans }[0;1]')))).toBe(
			'Pas d’intervalle pour un système.'
		);
	});

	it('une équation du système sans signe', () => {
		expect(refusal(calculator()(solve('x+y\\text{ et }x-y=0')))).toBe(
			'Il manque le signe = (ou <, >, ≤, ≥) : résoudre x² = 4.'
		);
	});

	it('l’inconnue nommée après « ; » : une seule équation, comme avant K9b', () => {
		expect(answer(calculator()(solve('x^2=4;x'))).exact).toContain('-2');
		expect(answer(calculator()(solve('t^2=4;t'))).exact).toContain('-2');
	});

	it('l’intervalle seul garde son « ; » (pas un système)', () => {
		expect(answer(calculator()(solve('\\cos(x)=0\\text{ dans }[0;2\\pi]'))).exact).toContain(
			'\\pi'
		);
	});
});

describe('la ligne de l’application, deux équations (Q-K9b-2)', () => {
	it('deux cases : « et » entre elles, sans les bornes', () => {
		expect(solveLineOf({ equation: '2x+y=5', second: 'x-y=1', from: '0', to: '1' })).toEqual({
			ok: true,
			latex: '\\text{résoudre }2x+y=5\\text{ et }x-y=1'
		});
	});

	it('la deuxième case vide : une équation, comme avant', () => {
		expect(solveLineOf({ equation: 'x^2=4', second: ' ', from: '', to: '' })).toEqual({
			ok: true,
			latex: '\\text{résoudre }x^2=4'
		});
	});

	it('la première case vide et la deuxième remplie : la phrase nomme la case (V234)', () => {
		expect(solveLineOf({ equation: '', second: 'x-y=1', from: '', to: '' })).toEqual({
			ok: false,
			message: 'Tape la première équation.'
		});
	});

	it('reprendre : les deux équations reviennent', () => {
		expect(requestOf('\\text{résoudre }2x+y=5\\text{ et }x-y=1')).toEqual({
			equation: '2x+y=5',
			second: 'x-y=1',
			from: '',
			to: ''
		});
	});
});
