/**
 * Ce que dit l'étape qui range une somme sans lettre (V87, textes validés par David,
 * 2026-12-25) : pas de « puissances décroissantes de x » quand il n'y a pas de x.
 */

import { describe, expect, it } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import { lookupExplanation } from '../descriptions-fr';
import { rewrite } from '../pipeline';

const steps = (latex: string) => {
	const { result, steps } = rewrite(parseLatex(latex), {
		toward: 'cleanest',
		schoolLevel: 'lycee'
	});
	return {
		result: toLatex(result),
		steps: steps.map((step) => ({
			rule: step.rule,
			description: step.description,
			explanation: lookupExplanation('lycee', step)
		}))
	};
};

describe('ranger une somme', () => {
	it('de nombres : « On range les nombres »', () => {
		expect(steps('\\sqrt2-\\sqrt3-1')).toEqual({
			result: '\\sqrt{2} - 1 - \\sqrt{3}',
			steps: [
				{
					rule: 'tidy-sort-numbers',
					description: 'On range les nombres',
					explanation:
						'Dans une somme de nombres, on écrit les termes positifs d’abord, et l’entier avant les racines.'
				}
			]
		});
	});

	it('de nombres, l’entier en tête : l’explication parle d’une somme', () => {
		expect(steps('\\sqrt2+1')).toEqual({
			result: '1 + \\sqrt{2}',
			steps: [
				{
					rule: 'tidy-number-first',
					description: 'On écrit le nombre en tête',
					explanation: 'Dans une somme de nombres, on écrit l’entier d’abord : 1 + √2.'
				}
			]
		});
	});

	it('avec une lettre : toujours par degré décroissant', () => {
		expect(steps('1+x+x^2').steps.map((step) => step.rule)).toEqual(['tidy-sort-terms']);
	});
});
