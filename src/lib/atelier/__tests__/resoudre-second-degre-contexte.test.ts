/**
 * V189 (PR C10a du chantier `registre-reference`) : `f(x) = 3` et `f(x) = g(x)`
 * à la porte du registre, avec le contexte de calcul de l'Atelier — elles
 * échouaient sans message (les étapes du second degré relisaient `1+-3`).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { calculationContextOf } from '../engine';

describe('V189 — .résoudre avec des noms du contexte', () => {
	it.each([
		['.solve f(x)=3', 'S = \\left\\{ 2 - \\sqrt{6} \\,;\\, 2 + \\sqrt{6} \\right\\}'],
		['.solve f(x)=g(x)', 'S = \\left\\{ 0 \\,;\\, 6 \\right\\}']
	])('%s', (line, answer) => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: 'x^2-4x+1' });
		atelier.create({ kind: 'function', name: 'g', definition: '2x+1' });
		const result = new WebReplEngine().executeTyped(line, calculationContextOf(atelier.memory));
		expect(result.error?.message).toBeUndefined();
		expect(result.answer).toBe(answer);
	});
});
