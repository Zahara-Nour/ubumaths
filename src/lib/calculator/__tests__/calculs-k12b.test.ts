/**
 * La loi donnée par un tableau dans Calculs (K12b du chantier calculatrice) :
 * `loi X 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3` passe pour de vrai (la conduite retient
 * la loi), E, V, σ à 7 chiffres significatifs (Q-K12-1 (a)).
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, runCalculsLine, type CalculsOutcome } from '../calculs';
import { createNameMemory } from '../names';
import type { AppId } from '../presets';

// Constantes

const engine = createCalculsEngine();

// Fonctions

function calculator(apps?: readonly AppId[]) {
	const memory = createNameMemory();
	return (latex: string): CalculsOutcome =>
		runCalculsLine(latex, {
			engine,
			preset: 'lycee',
			memory,
			angleUnit: 'rad',
			ans: null,
			...(apps !== undefined && { apps })
		});
}

function shown(outcome: CalculsOutcome): string {
	if (outcome.kind === 'answer') return outcome.text ?? outcome.exact ?? outcome.approx ?? '';
	if (outcome.kind === 'refusal') return outcome.message;
	return outcome.kind;
}

describe('la loi d’un tableau dans Calculs (K12b)', () => {
	it('E, V, σ exactes quand elles le sont, puis E(X) tapé seul', () => {
		const line = calculator();
		expect(shown(line('loi X 1;2;3:0{,}2;0{,}5;0{,}3'))).toBe(
			'X prend les valeurs 1 ; 2 ; 3 avec les probabilités 0,2 ; 0,5 ; 0,3\nE(X) = 21/10 = 2,1\nV(X) = 49/100 = 0,49\nσ(X) = 7/10 = 0,7'
		);
		expect(shown(line('E(X)'))).toBe('E(X) = 21/10 = 2,1');
	});

	it('des fractions : les valeurs à 7 chiffres', () => {
		expect(shown(calculator()('loi X 0;1:\\frac{1}{3};\\frac{2}{3}'))).toBe(
			'X prend les valeurs 0 ; 1 avec les probabilités 1/3 ; 2/3\nE(X) = 2/3 ≈ 0,6666667\nV(X) = 2/9 ≈ 0,2222222\nσ(X) ≈ 0,4714045'
		);
	});

	it('somme ≠ 1 : la phrase du registre, mot pour mot', () => {
		expect(shown(calculator()('loi X 1;2;3:0{,}2;0{,}5;0{,}4'))).toBe(
			'La somme des probabilités fait 11/10, pas 1.'
		);
	});

	it('P(X ⩽ 2) : la loi d’un tableau ne le calcule pas, et le dit', () => {
		const line = calculator();
		line('loi X 1;2;3:0{,}2;0{,}5;0{,}3');
		expect(shown(line('P(X\\le2)'))).toBe(
			'La loi de X est donnée par un tableau : additionne les probabilités des valeurs voulues'
		);
	});

	it('sans Probabilités, la commande est refusée', () => {
		const outcome = calculator(['calculs'])('loi X 1;2:0{,}5;0{,}5');
		expect(outcome.kind).toBe('refusal');
	});
});
