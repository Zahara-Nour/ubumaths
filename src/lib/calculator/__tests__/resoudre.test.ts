/**
 * Résoudre (K9a du chantier calculatrice, décision 20, phase 0 validée par David
 * le 2026-12-06) : la commande `résoudre` dans Calculs, et ce que l'application
 * Résoudre lui envoie (l'équation, l'intervalle facultatif).
 *
 * La réponse vient du registre (D1) ; la calculatrice refuse avant ce qu'elle
 * n'a pas (paramètres, degrés ; les systèmes : resoudre-systemes.test.ts), lit « sur » comme « dans », cherche
 * entre −10 et 10 quand il n'y a pas de solution exacte (Q-K9-2), et écrit
 * l'approchée des solutions sous l'exacte (Q-K9-4, décision 14).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import { createNameMemory } from '../names';
import type { Preset } from '../presets';
import { requestOf, solveLineOf, SEARCH_NOTE } from '../resoudre';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';

// Constantes

const engine = createCalculsEngine();

// Fonctions

function calculator(preset: Preset = 'lycee', angleUnit: AngleUnit = 'rad') {
	const memory = createNameMemory();
	return (latex: string): CalculsOutcome =>
		runCalculsLine(latex, { engine, preset, memory, angleUnit, ans: null });
}

const solve = (equation: string) => `\\text{résoudre }${equation}`;

function answer(outcome: CalculsOutcome) {
	if (outcome.kind !== 'answer') throw new Error(`pas une réponse : ${JSON.stringify(outcome)}`);
	return outcome;
}

function refusal(outcome: CalculsOutcome): string {
	if (outcome.kind !== 'refusal') throw new Error(`pas un refus : ${JSON.stringify(outcome)}`);
	return outcome.message;
}

describe('résoudre dans Calculs (K9-N1, K9-N2)', () => {
	it('acceptée au lycée : la réponse du registre', () => {
		const line = calculator();
		expect(answer(line(solve('x^2=4'))).exact).toBe('S = \\left\\{ -2 \\,;\\, 2 \\right\\}');
		expect(answer(line(solve('\\left|x-3\\right|<2'))).exact).toBe('S = ]1 ; 5[');
	});

	it('l’approchée sous des solutions exactes non décimales (Q-K9-4)', () => {
		const shown = answer(calculator()(solve('x^2-4x+1=3')));
		expect(shown.exact).toBe('S = \\left\\{ 2 - \\sqrt{6} \\,;\\, 2 + \\sqrt{6} \\right\\}');
		expect(shown.relation).toBe('≈');
		expect(shown.approx).toBe('\\left\\{ -0{,}4494897 \\,;\\, 4{,}449490 \\right\\}');
	});

	it('une solution décimale : « = » ; des entiers : rien de plus', () => {
		const half = answer(calculator()(solve('2x=1')));
		expect(half.relation).toBe('=');
		expect(half.approx).toBe('\\left\\{ 0{,}5 \\right\\}');
		expect(answer(calculator()(solve('x^2=4'))).approx).toBeUndefined();
	});

	it('déjà approchée par le registre (S ≈) : pas de seconde ligne', () => {
		const shown = answer(calculator()(solve('x^3-3x+1=0')));
		expect(shown.exact).toMatch(/^S \\approx/);
		expect(shown.approx).toBeUndefined();
	});

	it('une inéquation : l’exacte seule (Q-K9-4)', () => {
		const shown = answer(calculator()(solve('x^2-4x+1>0')));
		expect(shown.approx).toBeUndefined();
	});

	it('« sur » se lit comme « dans »', () => {
		const shown = answer(calculator()(solve('\\cos(x)=\\frac{1}{2}\\text{ sur }[0;2\\pi]')));
		expect(shown.exact).toBe(
			'S = \\left\\{ \\dfrac{\\pi}{3} \\,;\\, \\dfrac{5 \\pi}{3} \\right\\}'
		);
	});

	it('les noms de la calculatrice servent (K9-N5)', () => {
		const line = calculator();
		line('a=5');
		expect(answer(line(solve('x^2=a'))).exact).toBe(
			'S = \\left\\{ -\\sqrt{5} \\,;\\, \\sqrt{5} \\right\\}'
		);
		line('g(x)=x^2-4x+1');
		line('h(x)=2x+1');
		expect(answer(line(solve('g(x)=h(x)'))).exact).toBe('S = \\left\\{ 0 \\,;\\, 6 \\right\\}');
	});
});

describe('sans solution exacte : entre −10 et 10 (K9-L1, Q-K9-2)', () => {
	it('les valeurs approchées, et la phrase', () => {
		const shown = answer(calculator()(solve('x\\cdot e^{x}=1')));
		expect(shown.exact).toBe('S \\approx \\left\\{ 0{,}5671 \\right\\}');
		expect(shown.note).toBe(SEARCH_NOTE);
	});

	it('un intervalle donné : pas de phrase', () => {
		const shown = answer(calculator()(solve('x\\cdot e^{x}=1\\text{ dans }[0;1]')));
		expect(shown.note).toBeUndefined();
	});
});

describe('degrés : refus des équations trigonométriques (K9-N3)', () => {
	it('cos en DEG → passer en RAD', () => {
		expect(refusal(calculator('lycee', 'deg')(solve('\\cos(x)=\\frac{1}{2}')))).toBe(
			'Résoudre travaille en radians : passe en RAD.'
		);
	});

	it('sans trigonométrie, DEG ne change rien', () => {
		expect(answer(calculator('lycee', 'deg')(solve('x^2=4'))).exact).toBe(
			'S = \\left\\{ -2 \\,;\\, 2 \\right\\}'
		);
	});
});

describe('refus (K9-E1 à E4, K9-L3)', () => {
	it('pas de signe', () => {
		const missing = 'Il manque le signe = (ou <, >, ≤, ≥) : résoudre x² = 4.';
		expect(refusal(calculator()(solve('x^2')))).toBe(missing);
		expect(refusal(calculator()(solve('2+2')))).toBe(missing);
	});

	it('deux signes', () => {
		expect(refusal(calculator()(solve('x=1=2')))).toBe('Un seul signe = ou < par ligne.');
		expect(refusal(calculator()(solve('1<x<3')))).toBe('Un seul signe = ou < par ligne.');
	});

	it('deux inconnues sans deuxième équation (K9b-E5)', () => {
		expect(refusal(calculator()(solve('x+y=1')))).toBe(
			'Deux inconnues : ajoute une deuxième équation (… et x − y = 1).'
		);
	});

	it('un paramètre sans valeur', () => {
		expect(refusal(calculator()(solve('x^2=a')))).toBe(
			'« a » n’a pas de valeur : définis d’abord a (a = 5).'
		);
	});

	it('une autre lettre seule reste l’inconnue', () => {
		expect(answer(calculator()(solve('t^2=9'))).exact).toBe(
			'S = \\left\\{ -3 \\,;\\, 3 \\right\\}'
		);
	});

	it('trop de solutions dans l’intervalle', () => {
		expect(refusal(calculator()(solve('\\cos(x)=\\frac{1}{2}\\text{ dans }[0;1000]')))).toBe(
			'Trop de solutions dans cet intervalle : prends-le plus petit.'
		);
	});

	it('collège : toujours refusée', () => {
		expect(refusal(calculator('college', 'deg')(solve('x^2=4')))).toMatch(
			/« résoudre » n’est pas dans cette calculatrice/
		);
	});
});

describe('la ligne envoyée par l’application Résoudre (Q-K9-3)', () => {
	it('sans bornes : l’équation seule', () => {
		expect(solveLineOf({ equation: 'x^2=4', from: '', to: '' })).toEqual({
			ok: true,
			latex: '\\text{résoudre }x^2=4'
		});
	});

	it('deux bornes : [de ; à], bornes comprises', () => {
		expect(solveLineOf({ equation: '\\cos(x)=0', from: '0', to: '2\\pi' })).toEqual({
			ok: true,
			latex: '\\text{résoudre }\\cos(x)=0\\text{ dans }[0;2\\pi]'
		});
	});

	it('une seule borne : la phrase', () => {
		expect(solveLineOf({ equation: 'x^2=4', from: '0', to: '' })).toEqual({
			ok: false,
			message: 'Donne les deux bornes, ou aucune.'
		});
	});

	it('rien à résoudre', () => {
		expect(solveLineOf({ equation: '  ', from: '', to: '' })).toEqual({
			ok: false,
			message: 'Tape une équation ou une inéquation.'
		});
	});
});

describe('reprendre une résolution (requestOf, l’inverse de solveLineOf)', () => {
	it('l’équation et ses bornes reviennent', () => {
		const request = { equation: '\\cos(x)=\\frac{1}{2}', from: '0', to: '2\\pi' };
		const line = solveLineOf(request);
		expect(line.ok && requestOf(line.latex)).toEqual(request);
		expect(requestOf('\\text{résoudre }x^2=4')).toEqual({ equation: 'x^2=4', from: '', to: '' });
	});

	it('une ligne qui ne vient pas de Résoudre : rien', () => {
		expect(requestOf('2+3')).toBeNull();
	});
});

describe('suites de la revue de K9a', () => {
	it('la recherche entre −10 et 10 ne trouve rien : la phrase le dit', () => {
		expect(refusal(calculator()(solve('x\\cdot e^{x}=-1')))).toBe(
			'Je n’ai trouvé aucune solution entre −10 et 10 ; donne un intervalle pour chercher ailleurs.'
		);
	});

	it('un très grand intervalle trigonométrique : trop de solutions', () => {
		expect(refusal(calculator()(solve('\\cos(x)=\\frac{1}{2}\\text{ dans }[0;100000]')))).toBe(
			'Trop de solutions dans cet intervalle : prends-le plus petit.'
		);
	});

	it('une fonction non définie', () => {
		expect(refusal(calculator()(solve('f(x)=0')))).toBe(
			'« f » n’est pas définie : définis-la d’abord, comme f(x) = 2x + 3.'
		);
		// x(x + 1) reste un produit
		expect(answer(calculator()(solve('x(x+1)=0'))).exact).toBe(
			'S = \\left\\{ -1 \\,;\\, 0 \\right\\}'
		);
	});

	it('reprendre : une borne avec crochets ou point-virgule', () => {
		const request = { equation: 'x^2=2', from: '\\sqrt[3]{2}', to: '3' };
		const line = solveLineOf(request);
		expect(line.ok && requestOf(line.latex)).toEqual(request);
	});
});
