/**
 * Une condition toujours vraie ne se dit pas (chantier `registre-reference`,
 * réponse 1 de David à la PR H-b, 2026-11-29) : `.dériver ln(sin(x)+2)` ne dit
 * plus « pour sin(x) + 2 > 0 », `.simplifier` ne propose plus de simplifier
 * « pour sin(x) + 2 ≠ 0 ». Les conditions sur un paramètre restent dites.
 */

import { describe, expect, it } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { runInput } from '#lib/atelier/calcul.ts';

// =============================================================================
// Fonctions
// =============================================================================

function run(line: string) {
	return new WebReplEngine().execute(line);
}

/** Ce que l'Atelier affiche pour la ligne : réponse et note. */
function atelier(line: string): { answer: string | undefined; note: string | undefined } {
	const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	if (result.kind !== 'calcul' && result.kind !== 'commande') {
		return { answer: undefined, note: undefined };
	}
	return { answer: result.latex, note: result.note };
}

// =============================================================================
// Tests
// =============================================================================

describe('.dériver tait la condition toujours vraie', () => {
	it.each([
		['.diff ln(sin(x)+2)', '\\dfrac{\\cos\\left( x \\right)}{\\sin\\left( x \\right) + 2}'],
		['.diff ln(2-cos(x))', '\\dfrac{\\sin\\left( x \\right)}{2 - \\cos\\left( x \\right)}'],
		['.diff ln(sin(a*x)+2)', '\\dfrac{a \\cos\\left( a x \\right)}{\\sin\\left( a x \\right) + 2}']
	])('%s', (line, answer) => {
		expect(run(line).answer).toBe(answer);
	});

	it('la borne touchée reste dite : sin(x) + 1 vaut 0', () => {
		expect(run('.diff ln(sin(x)+1)').answer).toContain(
			'\\text{pour }\\sin\\left( x \\right) + 1 > 0'
		);
	});

	it('une condition sur un paramètre reste dite', () => {
		expect(run('.diff ln(a*sin(x)+2)').answer).toContain('\\text{pour }');
		expect(run('.diff ln(sin(x)+a)').answer).toContain('\\text{pour }');
	});

	it('l’Atelier répond de même', () => {
		expect(atelier('.dériver ln(sin(x)+2)').answer).toBe(run('.diff ln(sin(x)+2)').answer);
	});
});

describe('.simplifier ne garde plus l’écriture pour une condition toujours vraie', () => {
	it.each([
		['.simplify (sin(x)+2)/(sin(x)+2)', '1'],
		['.simplify (cos(x)-3)/(cos(x)-3)', '1'],
		['.simplify ln(sin(x)+2)-ln(sin(x)+2)', '0'],
		['.simplify sqrt(1+cos(x))-sqrt(1+cos(x))', '0']
	])('%s → %s, sans note', (line, answer) => {
		const result = run(line);
		expect(result.answer).toBe(answer);
		expect(result.note).toBeUndefined();
		expect(result.underCondition).toBeUndefined();
	});

	it('la borne touchée garde l’écriture et la note', () => {
		const result = run('.simplify (sin(x)+1)/(sin(x)+1)');
		expect(result.underCondition?.answer).toBe('1');
		expect(result.note).toBe('On peut simplifier davantage pour sin(x)+1 ≠ 0.');
	});

	it('l’Atelier répond de même', () => {
		expect(atelier('.simplifier (sin(x)+2)/(sin(x)+2)')).toEqual({ answer: '1', note: undefined });
	});
});
