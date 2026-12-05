/**
 * `.résoudre` sur les écritures des SUITES (1re / Tle) : une inconnue indicée
 * (`u_n`, `x_1`, `u_{n+1}`) et l'inconnue en exposant (`2^n = 1024`).
 *
 * Mesuré sur main (2026-10-08) : toutes ces saisies répondaient « Type
 * d'equation non supporte: unknown » ou un refus — la variable était devinée
 * sur l'arbre où l'indice est réécrit en nom (`u_n`), mais le solveur recevait
 * l'arbre brut, où `u_n` est un INDICE de base `u`. Et `aⁿ = b` n'était résolu
 * que pour a = e.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

/** Le rendu LaTeX de la réponse, sans espaces (`u_{n + 1}` → `u_{n+1}`). */
function answer(result: CalcResult): string {
	if (result.kind !== 'commande') {
		throw new Error(`attendu une réponse, reçu ${JSON.stringify(result)}`);
	}
	return (result.latex ?? '').replace(/\s+/g, '');
}

function solve(input: string): CalcResult {
	return runInput(session(), `.résoudre ${input}`);
}

describe('une inconnue indicée est une inconnue ordinaire', () => {
	it.each([
		['u_n+1=3', 'S=\\left\\{2\\right\\}'],
		['2u_n-5=7', 'S=\\left\\{6\\right\\}'],
		['x_1+2=5', 'S=\\left\\{3\\right\\}'],
		['0.5u_n+3=1', 'S=\\left\\{-4\\right\\}'],
		['u_{n+1}=3', 'S=\\left\\{3\\right\\}']
	])('%s → %s', (input, expected) => {
		expect(answer(solve(input))).toBe(expected);
	});

	it('u_n^2=4 → u_n = −2 ou 2', () => {
		expect(answer(solve('u_n^2=4'))).toBe('S=\\left\\{-2\\,;\\,2\\right\\}');
	});

	it('u_n>3 → S = ]3 ; +∞[', () => {
		expect(answer(solve('u_n>3'))).toContain(']3;+\\infty[');
	});

	// Comportement correct à garder : deux lettres, il faut préciser
	it.each(['u_0*1.5^n=10', 'x_1+x_2=3'])('%s reste un refus « plusieurs lettres »', (input) => {
		const result = solve(input);
		expect(result.kind).toBe('refus');
		expect(result.kind === 'refus' && result.message).toMatch(/Plusieurs lettres/);
	});
});

describe('l’inconnue en exposant : aⁿ = b', () => {
	it.each([
		['2^n=1024', 'S=\\left\\{10\\right\\}'],
		['3*2^n=96', 'S=\\left\\{5\\right\\}'],
		// Le décimal tapé reste décimal dans le ln ; la valeur approchée au bouton ≈
		// (décision de David, 2026-10-09 — voir `seuils-ecriture.test.ts`)
		['1.5^n=10', 'S=\\left\\{\\dfrac{\\ln\\left(10\\right)}{\\ln\\left(1{,}5\\right)}\\right\\}'],
		['2^{n+1}=32', 'S=\\left\\{4\\right\\}'],
		['e^n=5', 'S=\\left\\{\\ln\\left(5\\right)\\right\\}']
	])('%s → %s', (input, expected) => {
		expect(answer(solve(input))).toBe(expected);
	});

	it('2^n>1000 → n > ln 1000 / ln 2', () => {
		expect(answer(solve('2^n>1000'))).toBe(
			'n>\\dfrac{\\ln\\left(1000\\right)}{\\ln\\left(2\\right)}\\approx9{,}97'
		);
	});

	// Base < 1 : la fonction décroît, le sens de l'inégalité change
	it('0.8^n<0.1 → n > ln 0,1 / ln 0,8', () => {
		expect(answer(solve('0.8^n<0.1'))).toBe(
			'n>\\dfrac{\\ln\\left(0{,}1\\right)}{\\ln\\left(0{,}8\\right)}\\approx10{,}32'
		);
	});

	it('0.5^n<=0.25 → S = [2 ; +∞[ (exposant exact, sens changé)', () => {
		expect(answer(solve('0.5^n<=0.25'))).toBe('S=[2;+\\infty[');
	});

	it('2^n=-3 → pas de solution', () => {
		expect(answer(solve('2^n=-3'))).toBe('S=\\emptyset');
	});
});

describe('ce que le moteur ne sait pas résoudre : un refus en français', () => {
	// Mesuré (revue, 2026-10-09) : texte brut « Equation inconnue … Type
	// d'equation non supporte: unknown », de genre `commande`
	// Le message de l'atelier pour un paramètre (revue de 0d3d9beea)
	it.each([['u_0*q^n=10 pour n', 'q et u_0']])(
		'%s → le résultat dépend de %s',
		(input, letters) => {
			const result = solve(input);
			expect(result).toMatchObject({
				kind: 'refus',
				message: `Le résultat dépend de ${letters} : donne-leur une valeur (q = 2) pour l'étudier.`
			});
		}
	);

	// Depuis le lot 1 « réciproque » (2026-10-13) : 0,5ⁿ = 1/u₀ se résout,
	// avec la condition sous laquelle la solution existe
	// `u_0` s'écrit u₀, plus `\\mathit{u_0}` (noms indicés, 2026-10-19)
	it('u_0*0.5^n=1 pour n → n = ln(1/u₀)/ln(0,5), si u₀ > 0', () => {
		expect(answer(solve('u_0*0.5^n=1 pour n'))).toBe(
			'S=\\left\\{\\dfrac{\\ln\\left(\\dfrac{1}{u_0}\\right)}{\\ln\\left(0{,}5\\right)}\\right\\}\\quad\\text{si}u_0>0'
		);
	});

	it('le coefficient numérique, lui, se résout : 2*0.5^n=1 → n = 1', () => {
		expect(answer(solve('2*0.5^n=1'))).toBe('S=\\left\\{1\\right\\}');
	});

	// Sans intervalle, le refus dit d'en donner un (PR C10b-1, Q-C10b-2 (a))
	it('sans paramètre : le refus demande un intervalle', () => {
		expect(solve('x^5+x+1=0')).toMatchObject({
			kind: 'refus',
			message:
				'Je ne sais pas la résoudre exactement : donne un intervalle pour des valeurs approchées, comme .résoudre x^5+x+1=0 dans [-10 ; 10].'
		});
	});
});
