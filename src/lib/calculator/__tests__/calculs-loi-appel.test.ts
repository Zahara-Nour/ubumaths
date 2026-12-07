/**
 * Outil 118 (David, 2026-12-07) : dans la calculatrice, `binomiale(10 ; 0,5 ; 3)`
 * donne P(X = 3) et `binomialecumul(10 ; 0,5 ; 3)` P(X ⩽ 3), sans déclarer X ; de
 * même `géométrique(0,2 ; 3)`, `géométriquecumul(0,2 ; 3)`. La réponse est le
 * nombre seul, comme tout calcul (Q118-1), et l'appel se met dans un calcul (Q118-4).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import type { AppId } from '../presets';
import { createNameMemory, type NameMemory } from '../names';

const engine = createCalculsEngine();

function run(
	latex: string,
	options: { apps?: readonly AppId[]; memory?: NameMemory; ans?: string | null } = {}
): CalculsOutcome {
	return runCalculsLine(latex, {
		engine,
		preset: 'lycee',
		memory: options.memory ?? createNameMemory(),
		angleUnit: 'rad',
		ans: options.ans ?? null,
		...(options.apps !== undefined && { apps: options.apps })
	});
}

/** Ce que l'écran montre : `exact = approchée`, un seul des deux, ou le refus */
function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'refusal') return `REFUS ${outcome.message}`;
	if (outcome.kind !== 'answer') return outcome.kind.toUpperCase();
	const { exact, relation, approx, text } = outcome;
	if (text !== undefined) return text;
	return [exact, exact !== undefined && approx !== undefined ? relation : undefined, approx]
		.filter((part) => part !== undefined)
		.join(' ');
}

describe('binomiale(n ; p ; k) dans la calculatrice', () => {
	it.each([
		['binomiale\\left(10;0{,}5;3\\right)', '0{,}1171875'],
		['\\text{binomialecumul}\\left(10;0{,}5;3\\right)', '0{,}171875'],
		['binomialecumul(10;0{,}3;3)', '0{,}6496107184'],
		['géométrique\\left(0{,}2;3\\right)', '0{,}128'],
		['\\text{géométriquecumul}\\left(0{,}2;3\\right)', '0{,}488']
	])('%s → %s : le nombre seul (Q118-1)', (latex, expected) => {
		expect(shown(run(latex))).toBe(expected);
	});

	it('p = 1/3 : la valeur exacte et l’approchée, comme un calcul', () => {
		expect(shown(run('binomiale\\left(10;\\frac{1}{3};3\\right)'))).toMatch(
			/^\\dfrac\{5120\}\{19683\} \S+ 0\{,\}2601/
		);
	});

	it('la même valeur que P(X = 3) après X ~ B(10 ; 0,5)', () => {
		const memory = createNameMemory();
		run('X\\sim B\\left(10;0{,}5\\right)', { memory });
		expect(shown(run('P\\left(X=3\\right)', { memory }))).toBe('P(X = 3) = 0,1171875');
		expect(shown(run('binomiale\\left(10;0{,}5;3\\right)', { memory }))).toBe('0{,}1171875');
	});

	it('dans un calcul : 1 − P(X ⩽ 3) (Q118-4)', () => {
		expect(shown(run('1-\\text{binomialecumul}\\left(10;0{,}5;3\\right)'))).toBe('0{,}828125');
	});

	it('la réponse va dans Ans', () => {
		const outcome = run('binomiale\\left(10;0{,}5;3\\right)');
		expect(outcome.kind === 'answer' ? outcome.ans : null).toBe('0{,}1171875');
	});

	it('k impossible : 0, comme P(X = 11) (Q118-2)', () => {
		expect(shown(run('binomiale\\left(10;0{,}5;11\\right)'))).toBe('0');
		expect(shown(run('binomialecumul\\left(10;0{,}5;11\\right)'))).toBe('1');
	});

	it('une valeur minuscule, écrite m × 10^e, se relit (revue)', () => {
		expect(shown(run('binomiale\\left(1000;0{,}5;3\\right)'))).toMatch(/1\{,\}55\d*.*10\^\{-293\}/);
	});

	it('p faux : le refus de la loi', () => {
		expect(shown(run('binomiale\\left(10;1{,}5;3\\right)'))).toBe(
			'REFUS B(n ; p) : p est un nombre entre 0 et 1'
		);
	});

	it('sans Probabilités : le refus des lois', () => {
		expect(shown(run('2\\times binomiale\\left(10;0{,}5;3\\right)', { apps: ['resoudre'] }))).toBe(
			'REFUS Les lois de probabilité ne sont pas dans cette calculatrice.'
		);
	});
});
