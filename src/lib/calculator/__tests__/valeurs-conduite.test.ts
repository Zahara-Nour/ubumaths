/**
 * B2 du chantier calculatrice (`docs/archive/wip/calculatrice-progress.md`, § « B2 — question
 * avant d'écrire », Q-B2-1 (a), David le 2026-12-06) : les valeurs TAPÉES dans les
 * cases de Fonctions (k, a, b), de Tableau (bornes) et de Statistiques (grille)
 * passent par la conduite de l'Atelier, comme une ligne de Calculs. Les questions
 * que l'application écrit elle-même (`.tangent f(x) en a`, `.tabulate`, `.stats`)
 * restent au registre en direct, comme dans l'Atelier.
 */

import { describe, expect, it } from 'vitest';
import { createCalculsEngine, readValue, runCalculsLine } from '../calculs';
import { readParameter } from '../fonctions';
import { createNameMemory, type NameMemory } from '../names';
import { runStatistics, type StatRow } from '../statistiques';

// Constantes

const engine = createCalculsEngine();

// Functions

function memoryWith(...lines: string[]): NameMemory {
	const memory = createNameMemory();
	for (const line of lines) {
		runCalculsLine(line, { engine, memory, preset: 'lycee', angleUnit: 'rad', ans: null });
	}
	return memory;
}

function list(...values: string[]): StatRow[] {
	return values.map((value) => ({ value, count: '' }));
}

// Tests

describe('readValue : une valeur tapée, lue par la conduite', () => {
	it('nominal : un nombre, une fraction, une valeur gardée, la dérivée d’une fonction', () => {
		const memory = memoryWith('f\\left(x\\right)=x^2', 'k=2');
		expect(readValue('1/3', engine, memory, 'rad')).toMatchObject({
			kind: 'value',
			latex: '\\dfrac{1}{3}',
			text: '1/3'
		});
		expect(readValue('k', engine, memory, 'rad')).toMatchObject({ kind: 'value', latex: '2' });
		expect(readValue("f'(1)", engine, memory, 'rad')).toMatchObject({
			kind: 'value',
			latex: '2'
		});
	});

	it('limite : en degrés, cos(60) vaut 1/2', () => {
		expect(readValue('cos(60)', engine, createNameMemory(), 'deg')).toMatchObject({
			kind: 'value',
			latex: '\\dfrac{1}{2}'
		});
	});

	it('erreur : la phrase du calcul, sans « Erreur de calcul : »', () => {
		const memory = createNameMemory();
		expect(readValue('1/0', engine, memory, 'rad')).toEqual({
			kind: 'refused',
			message: 'Division par zéro'
		});
		expect(readValue('sqrt(-1)', engine, memory, 'rad')).toEqual({
			kind: 'refused',
			message: 'Le résultat n’est pas un nombre réel.'
		});
	});

	it('erreur : un point, une définition, une commande ne sont pas des valeurs', () => {
		const memory = memoryWith('f\\left(x\\right)=x^2');
		for (const text of ['(1;2)', 'A(1;2)', 'milieu(A, B)', 'f(x) = x', '.factor x^2-1', 'u_3']) {
			expect(readValue(text, engine, memory, 'rad'), text).toEqual({ kind: 'not-a-value' });
		}
	});

	it('rien n’est gardé : une définition tapée dans une case ne range rien', () => {
		const memory = memoryWith('f\\left(x\\right)=x^2');
		readValue('f(x) = x', engine, memory, 'rad');
		readValue('g(x) = 2x', engine, memory, 'rad');
		readValue('a = 3', engine, memory, 'rad');
		expect(memory.get('f')?.definition).toBe('x^2');
		expect(memory.get('g')).toBeUndefined();
		expect(memory.get('a')).toBeUndefined();
	});
});

describe('les cases de Fonctions et de Tableau (readParameter)', () => {
	const settings = { engine, memory: createNameMemory(), angleUnit: 'rad' as const };

	it('nominal : inchangé', () => {
		expect(readParameter('\\frac{1}{2}', 'a', settings)).toEqual({
			text: '(1/2)',
			latex: '\\dfrac{1}{2}',
			value: 0.5,
			approximate: false
		});
	});

	it('erreur : un point tapé dans une case n’est pas un nombre', () => {
		// Avant B2, le registre en direct : « Il manque « ) » »
		expect(readParameter('(1;2)', 'a', settings)).toEqual({ refused: 'a doit être un nombre.' });
	});

	it('erreur : une grandeur n’est pas un nombre', () => {
		expect(readParameter('3\\,km', 'k', settings)).toEqual({ refused: 'k doit être un nombre.' });
	});

	it('erreur : la phrase du calcul', () => {
		expect(readParameter('1/0', 'b', settings)).toEqual({ refused: 'Division par zéro' });
	});
});

describe('la grille de Statistiques', () => {
	it('erreur : une case qui ne se calcule pas est marquée', () => {
		expect(runStatistics(list('12', '1/0'), { engine, preset: 'lycee' })).toMatchObject({
			kind: 'refusal',
			row: 1,
			column: 'value'
		});
	});
});
