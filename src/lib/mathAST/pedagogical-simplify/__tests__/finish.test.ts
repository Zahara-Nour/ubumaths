/**
 * Le calcul du moteur pédagogique, fini sous condition (`finish.ts`, écarts
 * V80, V81, V82, V84, L65 ; David, 2026-11-29). Entrées PARSÉES.
 */
import { describe, it, expect } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { generatePedagogicalSimplifySteps } from '../pipeline';
import { finishedUnderCondition } from '../finish';

function engine(latex: string) {
	return generatePedagogicalSimplifySteps(parseLatex(latex), {
		intent: 'auto',
		schoolLevel: 'lycee'
	});
}

describe('finir sous condition ce que tidy a gardé', () => {
	it.each([
		['\\ln(6x)-\\ln(2x)', '\\ln\\left( 3 \\right)'],
		['\\ln(2x)-\\ln(2x)', '0'],
		['\\ln x+\\ln y-\\ln(xy)', '0'],
		['\\ln(xy)-\\ln y', '\\ln\\left( x \\right)']
	])('%s → %s', (input, expected) => {
		expect(toLatex(finishedUnderCondition(engine(input)).result)).toBe(expected);
	});

	it('ln(6x) − ln(2x) : les parenthèses, l’annulation, puis ln 6 − ln 2 = ln(6/2)', () => {
		const rules = finishedUnderCondition(engine('\\ln(6x)-\\ln(2x)')).steps.map((s) => s.rule);
		expect(rules.slice(-4)).toEqual([
			'expand-remove-parentheses',
			'tidy-collect-like-terms',
			'ln-quotient-combine',
			'tidy-terms'
		]);
	});

	it('rien à annuler : le calcul tel quel', () => {
		const full = engine('2\\ln(xy)-\\ln(xy)');
		expect(finishedUnderCondition(full)).toBe(full);
	});

	it('ln 2 − ln 3 ne devient pas ln(2/3) : une fraction n’est pas plus simple', () => {
		const result = finishedUnderCondition(engine('\\ln(2x)-\\ln(3x)')).result;
		expect(toLatex(result)).not.toContain('dfrac');
	});
});
