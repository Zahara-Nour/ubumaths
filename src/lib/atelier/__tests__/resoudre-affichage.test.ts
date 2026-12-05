/**
 * `.résoudre` dans Calcul : la réponse en écriture mathématique (LaTeX),
 * MÊME quand `solveSteps` ne sait pas faire (degré ≥ 3, transcendantes,
 * trigonométriques). Avant (2026-10-08), la ligne montrait le texte du
 * terminal : « x = 0 ou x = {1/2}sqrt(2) ou x = -{1/2}sqrt(2) ».
 *
 * Forme : celle de `solveSteps` — une solution `x = …`, plusieurs
 * `S = \left\{ … \,;\, … \right\}` rangées dans l'ordre croissant.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runAction, runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

function run(input: string): CalcResult {
	return runInput(session(), input);
}

function latexOf(input: string): string | undefined {
	const outcome = run(input);
	expect(outcome).toMatchObject({ kind: 'commande' });
	return outcome.kind === 'commande' ? outcome.latex : undefined;
}

/** Aucune trace de l'écriture maison du terminal. */
function expectNoCustomNotation(latex: string | undefined): void {
	expect(latex).toBeDefined();
	expect(latex).not.toMatch(/\{\d+\/\d+\}|sqrt\(|root\(|cbrt\(|:\/|\bln\(/);
}

describe('.résoudre sans étapes : les solutions en LaTeX', () => {
	it.each([
		[
			'.résoudre 2x^3=x',
			'S = \\left\\{ -\\dfrac{\\sqrt{2}}{2} \\,;\\, 0 \\,;\\, \\dfrac{\\sqrt{2}}{2} \\right\\}'
		],
		['.résoudre x^3=8', 'S = \\left\\{ 2 \\right\\}'],
		['.résoudre x^4=2', 'S = \\left\\{ -\\sqrt[4]{2} \\,;\\, \\sqrt[4]{2} \\right\\}'],
		// Une solution en ln : sa valeur approchée (décision de David, 2026-10-09)
		['.résoudre e^x=2', 'S = \\left\\{ \\ln\\left( 2 \\right) \\right\\}'],
		['.résoudre sqrt(x)=1/2', 'S = \\left\\{ \\dfrac{1}{4} \\right\\}']
	])('%s → %s', (input, latex) => {
		const shown = latexOf(input);
		expect(shown).toBe(latex);
		expectNoCustomNotation(shown);
	});
});

describe('.résoudre : ensembles particuliers', () => {
	it.each([
		['.résoudre x=x', 'S = \\mathbb{R}'],
		['.résoudre 0x=5', 'S = \\emptyset'],
		['.résoudre 1/x=0', 'S = \\emptyset']
	])('%s → %s', (input, latex) => {
		expect(latexOf(input)).toBe(latex);
	});
});

describe('.résoudre trigonométrique : la famille périodique entière', () => {
	it.each([
		[
			'.résoudre sin(x)=1/2',
			'S = \\left\\{ \\dfrac{\\pi}{6} + 2k\\pi \\,;\\, \\dfrac{5 \\pi}{6} + 2k\\pi ,\\; k \\in \\mathbb{Z} \\right\\}'
		],
		[
			'.résoudre tan(x)=1',
			'S = \\left\\{ \\dfrac{\\pi}{4} + k\\pi ,\\; k \\in \\mathbb{Z} \\right\\}'
		],
		[
			'.résoudre sin(x)cos(x)=0',
			'S = \\left\\{ \\dfrac{k\\pi}{2} ,\\; k \\in \\mathbb{Z} \\right\\}'
		],
		[
			'.résoudre sin(3x)=1',
			'S = \\left\\{ \\dfrac{\\pi}{6} + \\dfrac{2k\\pi}{3} ,\\; k \\in \\mathbb{Z} \\right\\}'
		]
	])('%s → %s', (input, latex) => {
		expect(latexOf(input)).toBe(latex);
	});
});

describe('.résoudre : ce qui n’est pas sûr reste du texte', () => {
	// Plus « Type d'equation non supporte: unknown » brut (revue, 2026-10-09)
	it('échec du solveur : un refus en français, sans LaTeX', () => {
		const outcome = run('.résoudre x^5+x+1=0');
		expect(outcome).not.toHaveProperty('latex');
		// Sans intervalle, le refus dit d'en donner un (PR C10b-1, Q-C10b-2 (a))
		expect(outcome).toMatchObject({
			kind: 'refus',
			message:
				'Je ne sais pas la résoudre exactement : donne un intervalle pour des valeurs approchées, comme .résoudre x^5+x+1=0 dans [-10 ; 10].'
		});
	});

	// Ce test gardait le symptôme : la période calculée en flottant (2π/0,333…)
	// était refusée, et le texte rendait « x = 0 ou x = 3π » sans période. Elle
	// est désormais exacte (2026-10-09, voir trig-expo-proba.test.ts).
	it('sin(x/3) = 0 : la période exacte, la famille entière', () => {
		expect(latexOf('.résoudre sin(x/3)=0')).toBe(
			'S = \\left\\{ 3k\\pi ,\\; k \\in \\mathbb{Z} \\right\\}'
		);
	});
});

describe('.résoudre : non-régressions (étapes pédagogiques)', () => {
	it.each([
		['.résoudre 2x=3', 'S = \\left\\{ \\dfrac{3}{2} \\right\\}'],
		['.résoudre x^2=4', 'S = \\left\\{ -2 \\,;\\, 2 \\right\\}'],
		['.résoudre x^2=-1', 'S = \\emptyset'],
		['.résoudre 2x+1<7', 'S = ]-\\infty ; 3[']
	])('%s → %s', (input, latex) => {
		expect(latexOf(input)).toBe(latex);
	});
});

describe('Bouton « Résoudre » : même réponse que la commande', () => {
	it('f(x) = 2x^3 - x', () => {
		const s = session();
		runInput(s, 'f(x) = 2x^3-x');
		const outcome = runAction(s, 'solve', 'f');
		expect(outcome).toMatchObject({
			ok: true,
			latex:
				'S = \\left\\{ -\\dfrac{\\sqrt{2}}{2} \\,;\\, 0 \\,;\\, \\dfrac{\\sqrt{2}}{2} \\right\\}'
		});
	});
});

describe('Le reste des commandes : jamais l’écriture maison quand un LaTeX est rendu', () => {
	it.each([
		'.simplifier sqrt(8)+x/2',
		'.factoriser x^3-x',
		'.dériver sqrt(x)/3',
		'.dériver sec(3x)',
		'.intégrer x^2/3',
		'.taylor sin(x) 5'
	])('%s', (input) => {
		expectNoCustomNotation(latexOf(input));
	});
});
