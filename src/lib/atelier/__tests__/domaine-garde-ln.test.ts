/**
 * Les logarithmes et le bouton « Simplifier pour … » (écarts V80, V81, V82,
 * V84, L62, L63, L65 ; comportements validés par David le 2026-11-29).
 *
 * Règle : quand le résultat change le domaine, la ligne garde l'écriture
 * tapée ; le bouton donne le résultat, et sa condition est le domaine de
 * l'écriture tapée.
 *
 * Mesuré avant : `ln(2x) − ln(2x)` laissait `ln x − ln x` sur la ligne,
 * `ln(6x) − ln(2x)` laissait `ln 6 + ln x − (ln x + ln 2)` sans bouton,
 * `ln x + ln y − ln(xy)` donnait un bouton « pour xy > 0 » vers
 * `ln x + ln y − (ln x + ln y)`, `ln(xy) − ln y` et `ln((x+y)z)` n'avaient
 * aucun bouton, `e^{ln(x²)}` avait un bouton sans étape.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';
import { type CalcSession } from '../calcul';

function run(input: string): CalcResult {
	const s: CalcSession = { atelier: new Atelier(), engine: new WebReplEngine() };
	return runInput(s, input);
}

function alternativeOf(input: string) {
	const result = run(input);
	return 'alternative' in result ? result.alternative : undefined;
}

function latexOf(input: string): string {
	const result = run(input);
	return 'latex' in result && result.latex ? result.latex : '';
}

const flat = (latex: string | undefined) => (latex ?? '').replace(/\s/g, '');

describe('la ligne garde l’écriture tapée quand le résultat change le domaine', () => {
	it.each([
		['.simplifier \\ln(2x)-\\ln(2x)', '\\ln\\left(2x\\right)-\\ln\\left(2x\\right)'],
		['.simplifier \\ln(6x)-\\ln(2x)', '\\ln\\left(6x\\right)-\\ln\\left(2x\\right)'],
		['.simplifier \\ln(xy)-\\ln y', '\\ln\\left(xy\\right)-\\ln\\left(y\\right)']
	])('%s → %s', (input, latex) => {
		expect(flat(latexOf(input))).toBe(flat(latex));
	});
});

describe('le bouton va jusqu’au bout, sous le domaine de l’écriture tapée', () => {
	it.each([
		// V81 : la condition est le domaine tapé, pas `xy > 0`
		['.simplifier \\ln x+\\ln y-\\ln(xy)', 'Simplifier pour x > 0 et y > 0', '0'],
		// V82 : inchangé
		['.simplifier \\ln(2x)-\\ln(2x)', 'Simplifier pour x > 0', '0'],
		// V84
		['.simplifier \\ln(6x)-\\ln(2x)', 'Simplifier pour x > 0', '\\ln\\left(3\\right)'],
		// L65
		['.simplifier \\ln(xy)-\\ln y', 'Simplifier pour x > 0 et y > 0', '\\ln\\left(x\\right)'],
		// L62 : comme `ln(xy)`, la condition où la réécriture vaut
		[
			'.simplifier \\ln((x+y)z)',
			'Simplifier pour x+y > 0 et z > 0',
			'\\ln\\left(x+y\\right)+\\ln\\left(z\\right)'
		],
		// L63 : inchangé
		['.simplifier e^{\\ln(x^2)}', 'Simplifier pour x ≠ 0', 'x^2']
	])('%s : « %s » → %s', (input, label, answer) => {
		const alternative = alternativeOf(input);
		expect(alternative?.label).toBe(label);
		expect(flat(alternative?.domain?.answer)).toBe(flat(answer));
	});

	it('V84 : les étapes montrent le chemin, ln 6 − ln 2 = ln(6/2)', () => {
		const steps = alternativeOf('.simplifier \\ln(6x)-\\ln(2x)')?.steps ?? [];
		const lines = steps.map((step) => flat(step.expressionLatex));
		expect(lines.some((line) => line.includes('\\ln\\left(6\\right)-\\ln\\left(2\\right)'))).toBe(
			true
		);
		expect(lines.some((line) => line.includes('\\dfrac{6}{2}'))).toBe(true);
		expect(flat(lines[lines.length - 1]).endsWith('=\\ln\\left(3\\right)\\end{aligned}')).toBe(
			true
		);
	});

	it('L63 : e^{ln(x²)} = x² en une étape, car e^{ln a} = a', () => {
		const steps = alternativeOf('.simplifier e^{\\ln(x^2)}')?.steps ?? [];
		expect(steps.map((step) => step.rule)).toEqual(['exp-ln']);
	});
});

describe('V80 : .factoriser ln(xy) − ln(xy)', () => {
	it('le refus reste sur la ligne', () => {
		const result = run('.factoriser \\ln(xy)-\\ln(xy)');
		const text =
			'output' in result && result.output
				? result.output
				: 'message' in result
					? result.message
					: '';
		expect(text).toContain('Je ne sais pas factoriser');
	});

	it('le bouton « pour xy > 0 » rend 0, sans étape en double', () => {
		const alternative = alternativeOf('.factoriser \\ln(xy)-\\ln(xy)');
		expect(alternative?.label).toBe('Simplifier pour xy > 0');
		expect(alternative?.domain?.answer).toBe('0');
		const lines = (alternative?.steps ?? []).map((step) => step.expressionLatex);
		expect(lines.length).toBeGreaterThan(0);
		expect(new Set(lines).size).toBe(lines.length);
	});
});

/** Le départ et l'arrivée d'une étape rendue (`\textcolor{blue}{…} & \\ = …`). */
function endsOf(expressionLatex: string | undefined): { from: string; to: string } {
	const [from, to] = (expressionLatex ?? '').split('\\\\');
	return { from: flat(from), to: flat(to) };
}

// Revue Opus du 2026-11-29 : deux règles d'une même passe partageaient la
// même image de départ
describe('jamais deux étapes qui partent de la même expression ou rendent la même', () => {
	it.each(['.factoriser \\ln(2x)-\\ln(2x)', '.simplifier \\ln(xy^3)-\\ln(y^3)'])('%s', (input) => {
		const steps = alternativeOf(input)?.steps ?? [];
		expect(steps.length).toBeGreaterThan(0);
		const ends = steps.map((step) => endsOf(step.expressionLatex));
		expect(new Set(ends.map((e) => e.from)).size).toBe(ends.length);
		expect(new Set(ends.map((e) => e.to)).size).toBe(ends.length);
	});
});

describe('revue Opus : rendu et écriture tapée', () => {
	it('L62 : ln-product n’écrit pas ln((x + y))', () => {
		const steps = alternativeOf('.simplifier \\ln((x+y)z)')?.steps ?? [];
		expect(steps.length).toBeGreaterThan(0);
		for (const step of steps) {
			// L'arrivée : le départ est l'écriture tapée, `ln((x+y)z)`
			expect(endsOf(step.expressionLatex).to).not.toContain('\\ln\\left(\\left(');
		}
	});

	it('la ligne ramenée à la saisie garde l’ordre tapé', () => {
		expect(flat(latexOf('.simplifier \\ln(6y)-\\ln(2y)+\\frac{x}{x}'))).toBe(
			flat('\\ln\\left( 6 y \\right) - \\ln\\left( 2 y \\right) + \\dfrac{x}{x}')
		);
	});
});
