/**
 * Outil 117 (David, 2026-12-07) : dans la calculatrice, `X ~ B(10 ; 0,5)` pose la
 * loi comme `binomiale X 10 0,5`. Seules les lois de la calculatrice : binomiale
 * et géométrique (application Probabilités).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import type { AppId } from '../presets';
import { createNameMemory } from '../names';

const engine = createCalculsEngine();

function run(latex: string, apps?: readonly AppId[]): CalculsOutcome {
	return runCalculsLine(latex, {
		engine,
		preset: 'lycee',
		memory: createNameMemory(),
		angleUnit: 'rad',
		ans: null,
		...(apps !== undefined && { apps })
	});
}

/** Ce que l'écran montre : le texte de la réponse, ou le refus */
function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'refusal') return `REFUS ${outcome.message}`;
	if (outcome.kind === 'answer' && outcome.text !== undefined) return outcome.text;
	return outcome.kind;
}

const BINOMIAL = shown(run('\\text{binomiale}\\,X\\,10\\,0{,}5'));

describe('X ~ B(10 ; 0,5) dans la calculatrice', () => {
	it('la commande elle-même : la référence', () => {
		expect(BINOMIAL).toContain('X suit B(10 ; 0,5)');
	});

	it.each([
		'X\\sim B\\left(10;0{,}5\\right)',
		'X\\sim\\text{binomiale}\\left(10;0{,}5\\right)',
		'X\\text{ suit }B\\left(10;0{,}5\\right)'
	])('%s : comme binomiale X 10 0,5', (latex) => {
		expect(shown(run(latex))).toBe(BINOMIAL);
	});

	it('p en fraction : X ~ B(10 ; 1/3), comme binomiale X 10 1/3 (revue)', () => {
		expect(shown(run('X\\sim B\\left(10;\\frac{1}{3}\\right)'))).toBe(
			shown(run('\\text{binomiale}\\,X\\,10\\,\\frac{1}{3}'))
		);
		expect(shown(run('X\\sim B\\left(10;\\frac{1}{3}\\right)'))).toContain('X suit B(10 ; 1/3)');
	});

	it('« ~ » collé (sans \\sim) : la loi aussi (revue)', () => {
		expect(shown(run('X~B(10;0{,}5)'))).toBe(BINOMIAL);
	});

	it('X ~ G(0,2) : comme géométrique X 0,2', () => {
		expect(shown(run('X\\sim G\\left(0{,}2\\right)'))).toBe(
			shown(run('\\text{géométrique}\\,X\\,0{,}2'))
		);
	});

	it('X ~ N(0 ; 1) : la loi normale n’est pas dans la calculatrice', () => {
		expect(shown(run('X\\sim N\\left(0;1\\right)'))).toBe(
			'REFUS Cette calculatrice a les lois binomiale et géométrique : X ~ B(10 ; 0,5) ou X ~ G(0,2).'
		);
	});

	it('sans Probabilités : le refus des lois', () => {
		expect(shown(run('X\\sim B\\left(10;0{,}5\\right)', ['resoudre']))).toBe(
			'REFUS Les lois de probabilité ne sont pas dans cette calculatrice.'
		);
	});

	it('X = B(10 ; 0,5) : « = » donne une valeur', () => {
		expect(shown(run('X=B\\left(10;0{,}5\\right)'))).toBe(
			'REFUS Écris X ~ B(10 ; 0,5) : « = » donne une valeur à X.'
		);
	});

	it('X ~ B(10) : l’écriture de la loi', () => {
		expect(shown(run('X\\sim B\\left(10\\right)'))).toBe(
			'REFUS Écris la loi ainsi : B(n ; p), par exemple X ~ B(10 ; 0,5)'
		);
	});
});
