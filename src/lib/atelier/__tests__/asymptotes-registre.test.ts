/**
 * PR C10b-4 du chantier `registre-reference` : `.asymptotes` tapée dans
 * l'Atelier — la carte montre la réponse du registre en LaTeX, comme
 * `.tangente` ; une fonction de l'Atelier se lit par son nom.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { calculationContextOf } from '../engine';
import { runInput } from '#lib/conduite/line.ts';

describe('.asymptotes dans l’Atelier', () => {
	it('la carte montre la réponse en LaTeX', () => {
		const outcome = runInput(
			{ atelier: new Atelier(), engine: new WebReplEngine() },
			'.asymptotes (2x+1)/(x-1)'
		);
		expect(outcome.kind).toBe('commande');
		if (outcome.kind !== 'commande') return;
		expect(outcome.output).toBe(
			'Asymptote verticale : x = 1. Asymptote horizontale : y = 2 en -∞ et en +∞.'
		);
		expect(outcome.latex).toContain('\\text{Asymptote verticale : } x = 1');
	});

	it('f de l’Atelier : lue par son nom, asymptotes rangées', () => {
		const atelier = new Atelier();
		atelier.create({ kind: 'function', name: 'f', definition: '(x^2+3x)/(x-2)' });
		const result = new WebReplEngine().executeTyped(
			'.asymptotes f',
			calculationContextOf(atelier.memory)
		);
		expect(result.success).toBe(true);
		expect(result.asymptotes?.map((a) => a.latex)).toEqual(['x = 2', 'y = x + 5']);
	});
});

describe('V212 — asymptotes exactes, sans repli approché', () => {
	const outputOf = (input: string): string => {
		const outcome = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, input);
		return outcome.kind === 'commande' ? (outcome.output ?? '') : '';
	};

	it.each([
		[
			'.asymptotes xe^{1/x}-x',
			'Asymptote verticale : x = 0 (à droite). Asymptote horizontale : y = 1 en -∞ et en +∞.'
		],
		[
			'.asymptotes 2x-1+\\frac{\\ln(x)}{x}',
			'Asymptote verticale : x = 0 (à droite). Asymptote oblique : y = 2x - 1 en +∞.'
		],
		[
			'.asymptotes \\frac{1}{1+e^{-x}}',
			'Asymptote horizontale : y = 0 en -∞. Asymptote horizontale : y = 1 en +∞.'
		],
		[
			'.asymptotes \\ln(1+e^x)',
			'Asymptote horizontale : y = 0 en -∞. Asymptote oblique : y = x en +∞.'
		],
		['.asymptotes |x-2|', 'Aucune asymptote.']
	])('%s', (input, expected) => {
		expect(outputOf(input)).toBe(expected);
	});

	it('arctan : ±π/2, plus de valeur approchée', () => {
		const output = outputOf('.asymptotes \\arctan(x)');
		expect(output).not.toContain('≈');
		expect(output).toContain('π');
	});
});
