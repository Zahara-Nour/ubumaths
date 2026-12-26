/**
 * `.résoudre ÉQ1 et ÉQ2` dans l'Atelier (K9b du chantier `calculatrice`) : le
 * solveur des systèmes est au registre, l'Atelier montre sa réponse, sans
 * étapes, et ses refus tels quels.
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '../atelier.svelte';
import { runInput } from '#lib/conduite/line.ts';

function shown(line: string) {
	return runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, `.résoudre ${line}`);
}

describe('.résoudre d’un système dans l’Atelier', () => {
	it('2x + y = 5 et x − y = 1 → S = {(2 ; 1)}', () => {
		const result = shown('2x + y = 5 et x - y = 1');
		expect(result.kind).toBe('commande');
		if (result.kind !== 'commande') return;
		expect(result.latex).toBe('S = \\left\\{ \\left( 2 \\,;\\, 1 \\right) \\right\\}');
		expect(result.steps).toBeUndefined();
	});

	it('d’autres lettres que x et y', () => {
		const result = shown('a + b = 3 et a - b = 1');
		expect(result.kind).toBe('commande');
		if (result.kind !== 'commande') return;
		expect(result.latex).toContain('\\text{Couples }');
	});

	it('un refus du registre, tel quel', () => {
		const result = shown('x + y = 5 et xy = 6');
		expect(result.kind).toBe('refus');
		if (result.kind !== 'refus') return;
		expect(result.message).toBe('Je ne résous que les systèmes du premier degré (sans x², ni xy).');
	});
});
