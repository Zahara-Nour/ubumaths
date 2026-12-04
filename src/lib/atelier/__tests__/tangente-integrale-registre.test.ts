/**
 * PR C10b-3 du chantier `registre-reference` : `.tangente` et `.intégrer` tapés
 * dans l'Atelier (noms français, virgule décimale), par la porte du registre
 * (`executeTyped`) avec le contexte de calcul d'un Atelier — ce que voit
 * l'élève, et ce que la vue Graphe reçoit (Q-C10b-1 (a)).
 *
 * Décisions de David du 2026-12-04 (Q-C10b3-1 à 3 (a)).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { calculationContextOf } from '../engine';
import { runInput, type CalcResult } from '../calcul';

// =============================================================================
// Outils
// =============================================================================

/** La ligne par la porte, avec une fonction f de l'Atelier. */
function typed(line: string): ReplExecutionResult {
	const atelier = new Atelier();
	atelier.create({ kind: 'function', name: 'f', definition: 'x^2-4x+1' });
	return new WebReplEngine().executeTyped(line, calculationContextOf(atelier.memory));
}

/** La ligne tapée dans l'Atelier (noms français). */
function shown(line: string): CalcResult {
	return runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
}

// =============================================================================
// Tangente
// =============================================================================

describe('.tangente dans l’Atelier', () => {
	it('.tangente f en 1 : f de l’Atelier, y = -2x', () => {
		const result = typed('.tangente f en 1');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('y = -2 x');
		expect(result.points?.[0].slope?.value).toBe(-2);
	});

	// La carte montre la réponse du registre en LaTeX, comme `.intégrer`
	it('.tangente x^2-4x+1 en 1 : la carte dit y = -2x', () => {
		const outcome = shown('.tangente x^2-4x+1 en 1');
		expect(outcome.kind).toBe('commande');
		if (outcome.kind !== 'commande') return;
		expect(outcome.output).toBe('Tangente en 1 : y = -2x');
		expect(outcome.latex).toBe('y = -2 x');
	});

	it('tangente verticale : la carte dit x = 0', () => {
		const outcome = shown('.tangente sqrt(x) en 0');
		expect(outcome.kind).toBe('commande');
		if (outcome.kind !== 'commande') return;
		expect(outcome.latex).toBe('x = 0');
	});

	it('virgule décimale : partie entière en 0,5 → y ≈ 0', () => {
		const result = typed('.tangente floor(x) en 0,5');
		expect(result.success).toBe(true);
		expect(result.approached).toBe(true);
		expect(result.answer).toBe('y \\approx 0');
	});

	it('un angle : le refus, dans l’Atelier aussi', () => {
		const outcome = shown('.tangente abs(x-2) en 2');
		expect(outcome).toEqual({
			kind: 'refus',
			message: 'Pas de tangente en 2 : la courbe fait un angle (pente -1 à gauche, 1 à droite).'
		});
	});
});

// =============================================================================
// Intégrale
// =============================================================================

describe('.intégrer dans l’Atelier', () => {
	it('.intégrer tapé : la carte montre ≈ 0,7468', () => {
		const outcome = shown('.intégrer e^(-x^2) de 0 à 1');
		expect(outcome.kind).toBe('commande');
		if (outcome.kind !== 'commande') return;
		expect(outcome.latex).toBe('\\approx 0{,}7468');
	});

	it('e^(-x²) de 0 à 1 : ≈ 0,7468 (la même réponse que le dessin)', () => {
		const result = typed('.integrate e^(-x^2) de 0 à 1');
		expect(result.success).toBe(true);
		expect(result.answer).toBe('\\approx 0{,}7468');
		expect(result.integral).toMatchObject({ exact: false, text: '0,7468' });
	});

	it('f de 0 à 1 : -2/3 exacte, rangée', () => {
		const result = typed('.integrate f de 0 à 1');
		expect(result.success).toBe(true);
		expect(result.integral).toMatchObject({ exact: true, latex: '-\\dfrac{2}{3}' });
	});
});
