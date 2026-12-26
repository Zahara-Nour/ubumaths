/**
 * Les lois dans Calculs (K12a du chantier calculatrice) : `binomiale` et
 * `géométrique` passent pour de vrai (la conduite retient la loi), `P(X ⩽ 4)`
 * tapé ensuite répond à 7 chiffres significatifs (Q-K12-1 (a)).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import { createNameMemory } from '../names';
import type { Preset } from '../presets';

// Constantes

const engine = createCalculsEngine();

// Fonctions

function calculator(preset: Preset = 'lycee') {
	const memory = createNameMemory();
	return (latex: string): CalculsOutcome =>
		runCalculsLine(latex, { engine, preset, memory, angleUnit: 'rad', ans: null });
}

function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'answer') return outcome.text ?? outcome.exact ?? outcome.approx ?? '';
	if (outcome.kind === 'refusal') return outcome.message;
	return outcome.kind;
}

describe('les lois dans Calculs (K12a)', () => {
	it('binomiale, puis ses questions, à 7 chiffres', () => {
		const line = calculator();
		expect(shown(line('binomiale X 10 0{,}3'))).toBe(
			'X suit B(10 ; 0,3)\nE(X) = 3\nV(X) = 2,1\nσ(X) ≈ 1,449138'
		);
		expect(shown(line('P(X\\le4)'))).toBe('P(X ⩽ 4) ≈ 0,8497317');
		expect(shown(line('P(X=10)'))).toBe('P(X = 10) = 5,9049 × 10⁻⁶');
		expect(shown(line('P(X\\le4);E(X)'))).toBe('P(X ⩽ 4) ≈ 0,8497317\nE(X) = 3');
	});

	it('l’intervalle : sa probabilité aussi à 7 chiffres (revue)', () => {
		const shownLines = shown(calculator()('binomiale X 10 0{,}3 intervalle 0{,}95'));
		expect(shownLines).toContain('I = [0 ; 6] : P(X ∈ I) ≈ 0,9894079 ⩾ 0,95');
	});

	it('une question sans Probabilités : pas de conseil d’une commande refusée (revue)', () => {
		const memory = createNameMemory();
		const outcome = runCalculsLine('P(X\\le4)', {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null,
			apps: ['calculs']
		});
		expect(shown(outcome)).toBe('Les lois de probabilité ne sont pas dans cette calculatrice.');
	});

	it('géométrique', () => {
		const line = calculator();
		expect(shown(line('géométrique Y 0{,}2'))).toBe(
			'Y suit G(0,2)\nE(Y) = 5\nV(Y) = 20\nσ(Y) ≈ 4,472136'
		);
		expect(shown(line('P(Y\\le3)'))).toBe('P(Y ⩽ 3) = 0,488');
	});

	it('une question sans loi : la phrase de la calculatrice, sans les lois qu’elle n’a pas', () => {
		expect(shown(calculator()('P(X\\le4)'))).toBe(
			'X n’a pas de loi : définis-la d’abord, par exemple binomiale X 10 0,3.'
		);
		expect(shown(calculator('college')('P(X\\le4)'))).toBe(
			'Les lois de probabilité ne sont pas dans cette calculatrice.'
		);
	});

	it('n! et k parmi n, exacts (décision 19)', () => {
		const line = calculator();
		expect(shown(line('10!'))).toBe('3628800');
		expect(shown(line('\\binom{10}{3}'))).toBe('120');
		expect(shown(line('3 parmi 10'))).toBe('120');
	});

	it('C(10 ; 3) : la combinaison s’écrit 3 parmi 10 (au lieu de « Les points… »)', () => {
		expect(shown(calculator()('C(10;3)'))).toBe('Pour une combinaison, écris 3 parmi 10.');
		expect(shown(calculator('college')('C(10;3)'))).toBe(
			'Les points ne sont pas dans cette calculatrice.'
		);
	});

	it('collège : pas de lois (décision 11)', () => {
		expect(shown(calculator('college')('binomiale X 10 0{,}3'))).toMatch(
			/n’est pas dans cette calculatrice/
		);
	});
});
