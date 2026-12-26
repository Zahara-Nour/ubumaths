/**
 * Le bouton « Variations » d'une carte dit ce que dit `.variations` tapé
 * (PR C10b-3, chantier `registre-reference`, retouche R1).
 *
 * ⚠️ Le bouton dessinait le tableau de `variationsRendering` sans regarder la
 * réponse du registre : quand l'étude exacte manque des extremums (sin(x²)) ou
 * que la dérivée ne se calcule pas (√|x − 2|), la commande répond en extremums
 * APPROCHÉS, et le bouton montrait un tableau faux ou rien.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, runAction } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

function session(): CalcSession {
	return { atelier: new Atelier(), engine: new WebReplEngine() };
}

describe('le bouton « Variations » répond comme la commande', () => {
	it('sin(x²) sur [-3 ; 3] : extremums approchés, sans tableau', () => {
		const s = session();
		runInput(s, 'f(x) = sin(x^2) sur [-3 ; 3]');
		const typed = runInput(s, '.variations f');
		const clicked = runAction(s, 'variations', 'f');

		expect(typed.kind).toBe('commande');
		if (typed.kind !== 'commande') return;
		expect(typed.latex).toContain('approch');
		expect(clicked.ok).toBe(true);
		if (!clicked.ok) return;
		expect(clicked.latex).toBe(typed.latex);
		expect(clicked.table).toBeUndefined();
	});

	it('|x − 2| sur [0 ; 5] : l’étude exacte et son tableau (V194)', () => {
		const s = session();
		runInput(s, 'f(x) = |x - 2| sur [0 ; 5]');
		const typed = runInput(s, '.variations f');
		const clicked = runAction(s, 'variations', 'f');

		expect(typed.kind).toBe('commande');
		if (typed.kind !== 'commande') return;
		expect(clicked.ok).toBe(true);
		if (!clicked.ok) return;
		expect(clicked.latex).toBe(typed.latex);
		expect(clicked.latex).not.toContain('approch');
		expect(clicked.table).toEqual(typed.table);
		expect(clicked.table).toBeDefined();
	});

	it('√|x − 2| sur [0 ; 5] : le repli approché, sans tableau', () => {
		const s = session();
		runInput(s, 'f(x) = sqrt(abs(x - 2)) sur [0 ; 5]');
		const typed = runInput(s, '.variations f');
		const clicked = runAction(s, 'variations', 'f');

		expect(typed.kind).toBe('commande');
		if (typed.kind !== 'commande') return;
		expect(clicked.ok).toBe(true);
		if (!clicked.ok) return;
		expect(clicked.latex).toBe(typed.latex);
		expect(clicked.table).toBeUndefined();
	});

	it('x² − 3x + 2 : le tableau, comme avant', () => {
		const s = session();
		runInput(s, 'f(x) = x^2 - 3x + 2');
		const clicked = runAction(s, 'variations', 'f');

		expect(clicked.ok).toBe(true);
		if (!clicked.ok) return;
		expect(clicked.table).toBeDefined();
	});
});
