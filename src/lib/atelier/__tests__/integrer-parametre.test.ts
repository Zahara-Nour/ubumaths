/** V271 (David, 2026-12-26) : les étapes de `.intégrer` avec un paramètre, comme la ligne. */
import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput } from '#lib/conduite/line.ts';

const line = (input: string) =>
	runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, input);

describe('V271 : .intégrer avec un paramètre', () => {
	it('.intégrer a x de 0 à 2 : la dernière étape donne 2a, comme la ligne', () => {
		const result = line('.intégrer a x de 0 à 2');
		if (result.kind !== 'commande') throw new Error(`reçu ${result.kind}`);
		expect(result.latex?.replace(/\s/g, '')).toBe('2a');
		const last = result.steps?.at(-1);
		expect(last?.rule).toBe('simplify-bounds-result');
		expect(last?.expressionLatex?.replace(/\s/g, '')).toContain('&=2a');
	});

	it('.intégrer 1/x^{0,4} de -1 à 1 : refusée', () => {
		const result = line('.intégrer 1/x^{0,4} de -1 à 1');
		if (result.kind !== 'refus') throw new Error(`reçu ${result.kind}`);
		expect(result.message).toContain("n'est pas définie sur [-1 ; 1]");
	});
});

describe('V419 : la racine cinquième d’un cube négatif est calculée', () => {
	it.each([
		['.intégrer 1/x^(2/5) de -1 à 1', '\\dfrac{10}{3}'],
		['.intégrer x^(2/5) de -1 à 1', '\\dfrac{10}{7}']
	])('%s → %s', (input, expected) => {
		const result = line(input);
		if (result.kind !== 'commande') throw new Error(`reçu ${result.kind}`);
		expect(result.latex?.replace(/\s/g, '')).toBe(expected);
	});
});
