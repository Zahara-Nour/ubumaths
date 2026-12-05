/**
 * Un nom lié comme FONCTION se lit comme une fonction, quel qu'il soit
 *
 * Défaut mesuré le 2026-10-13 : le moteur lisait chaque saisie sans ses noms de
 * fonctions. Seuls les noms par défaut du parseur (f, g, h, u, v, w, F, G, H)
 * étaient des fonctions : `.def k(x) = x+1` puis `k(0)` restait `k(0)`. Depuis
 * C9b, les lignes s'enchaînent par la mémoire des objets (`consoleSession`).
 */

import { describe, it, expect } from 'vitest';
import { consoleSession } from './console-session';

function after(lines: readonly string[], input: string): string {
	return consoleSession(...lines).run(input).output;
}

describe('les noms de fonctions liées', () => {
	it.each([
		[['k(x) = x+1'], 'k(0)', '1'],
		[['q(x) = 2x'], 'q(3)', '6'],
		[['k(x) = x+1'], 'k\\left(0\\right)', '1'],
		[['k(x) = x^2'], 'k(2)+k(3)', '13']
	])('%j puis %s donne %s', (lines, input, expected) => {
		expect(after(lines, input)).toBe(expected);
	});

	// Revue : le corps d'une définition
	it('une fonction définie à partir d’une autre', () => {
		expect(after(['k(x) = x+1', 'm(x) = k(x)+1'], 'm(1)')).toBe('3');
	});

	it('les noms par défaut restent des fonctions à côté des noms liés', () => {
		expect(after(['k(x) = x+1', 'f(x) = 2x'], 'f(k(1))')).toBe('4');
	});

	it('une lettre qui n’est pas une fonction reste un produit', () => {
		expect(after(['k(x) = x+1', 'a = 3'], 'a(2)')).toBe('6');
	});
});
