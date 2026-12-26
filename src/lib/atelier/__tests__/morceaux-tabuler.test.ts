/**
 * Tabuler une fonction par morceaux (chantier `morceaux-etude`, PR 1, phase 0
 * validée par David le 2026-11-29, journal `docs/wip/morceaux-etude-progress.md`).
 *
 * Avant : `.tabuler f` refusait (« f est définie par morceaux : .tabuler ne
 * l'étudie pas encore… », Q3 de `fonctions-par-morceaux`), alors que la grille
 * calcule chaque image dans le bon morceau.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';

// =============================================================================
// Aides
// =============================================================================

const A = 0;
const B = 1;

const PIECEWISE = 'x pour x < 0, x^2 sinon';

function session(...functions: Array<[name: string, definition: string]>) {
	const atelier = new Atelier();
	for (const [name, definition] of functions) {
		const created = atelier.create({ kind: 'function', name, definition }, 'text');
		if (!created.ok) throw new Error(`${name} refusée : ${created.message}`);
	}
	return { atelier, engine: new WebReplEngine() };
}

function outputOf(result: CalcResult): string {
	if (result.kind === 'commande') return result.output;
	if (result.kind === 'refus') return `refus : ${result.message}`;
	return result.kind;
}

function shown(atelier: Atelier, column: number, row: number): string {
	const v = atelier.cellValue(column, row);
	if (v.kind === 'number') return v.shown;
	if (v.kind === 'error') return 'erreur';
	return v.kind;
}

function columnOf(atelier: Atelier, column: number, rows: number): string[] {
	return Array.from({ length: rows }, (_, i) => shown(atelier, column, i + 1));
}

// =============================================================================
// Cas normal
// =============================================================================

describe('.tabuler une fonction par morceaux', () => {
	it('chaque image vient du bon morceau', () => {
		const s = session(['f', PIECEWISE]);

		const out = outputOf(runInput(s, '.tabuler f de -2 à 2 pas 1'));

		expect(out).toBe('Tableau de f écrit dans la grille, colonnes A et B (5 lignes).');
		expect(columnOf(s.atelier, A, 5)).toEqual(['-2', '-1', '0', '1', '2']);
		expect(columnOf(s.atelier, B, 5)).toEqual(['-2', '-1', '0', '1', '4']);
	});

	it('sans bornes : les valeurs par défaut', () => {
		const s = session(['f', PIECEWISE]);

		const out = outputOf(runInput(s, '.tabuler f'));

		expect(out).toMatch(/^Tableau de f écrit dans la grille/);
	});

	it('une fonction qui en cite une se tabule aussi', () => {
		const s = session(['f', PIECEWISE], ['g', 'f(x) + 1']);

		const out = outputOf(runInput(s, '.tabuler g de -1 à 2 pas 1'));

		expect(out).toMatch(/^Tableau de g écrit dans la grille/);
		expect(columnOf(s.atelier, B, 4)).toEqual(['0', '1', '2', '5']);
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('ensemble et morceau en un point', () => {
	it('un morceau en un point : sa valeur à ce point', () => {
		const s = session(['f', 'sin(x)/x pour x ≠ 0, 1 pour x = 0']);

		runInput(s, '.tabuler f de -1 à 1 pas 1');

		expect(shown(s.atelier, B, 2)).toBe('1');
	});

	it('hors de l’ensemble : la case refuse, comme une autre fonction, le tableau est écrit', () => {
		const s = session(['f', 'x pour x < 0, 1 pour x = 0']);

		const out = outputOf(runInput(s, '.tabuler f de -1 à 1 pas 1'));

		expect(out).toMatch(/^Tableau de f écrit dans la grille/);
		expect(columnOf(s.atelier, B, 3)).toEqual(['-1', '1', 'erreur']);
	});
});

// =============================================================================
// Cas d'erreur
// =============================================================================

describe('le reste refuse toujours', () => {
	it.each(['.dériver f(x)', '.variations f', '.résoudre f(x) \\neq 4'])('%s', (line) => {
		const s = session(['f', PIECEWISE]);

		expect(outputOf(runInput(s, line))).toMatch(/^refus : f est définie par morceaux/);
	});

	it('en attente (k pas défini) : refusée comme toute fonction en attente, rien d’écrit', () => {
		const s = session(['f', 'x pour x < k, x^2 sinon']);

		expect(outputOf(runInput(s, '.tabuler f de -1 à 1 pas 1'))).toMatch(
			/^refus : Le résultat dépend de k/
		);
		expect(s.atelier.cell(A, 1)).toBe('');
	});
});
