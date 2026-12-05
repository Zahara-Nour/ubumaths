/**
 * `.integrate` avec une lettre posée (`a = 2`, avant C9b `.let a = 2`) : la lettre vaut sa valeur,
 * dans l'intégrande ET dans les bornes, comme pour `.solve` — la ligne rend ce
 * que rend la même ligne tapée avec le nombre (revue de la PR `.intégrer`,
 * chantier registre-reference). Avant : `.let a = -1` puis `1/x de 1 à a`
 * répondait ln|a|, alors que l'intégrale diverge.
 */

import { describe, expect, it } from 'vitest';
import { consoleSession } from '../../web/__tests__/console-session';

/** Réponse (`answer`) ou refus (`refus : message`), la valeur posée avant. */
function typedAfter(binding: string, line: string): string {
	const result = consoleSession(binding).runTyped(line);
	return result.success ? (result.answer ?? '') : `refus : ${result.error?.message ?? ''}`;
}

describe('.integrate : une lettre posée vaut sa valeur', () => {
	it.each([
		[
			'a = -1',
			'.integrate 1/x de 1 à a',
			"refus : L'intégrale diverge ou n'est pas définie sur [1 ; -1] : la primitive n'y est pas définie (x ≈ 0)"
		],
		[
			'a = 0',
			'.integrate 1/(x-a) de -1 à 1',
			"refus : L'intégrale diverge ou n'est pas définie sur [-1 ; 1] : la primitive n'y est pas définie (x ≈ 0)"
		],
		// Comme `.integrate e^(0 x)`, que l'intégrateur ne sait pas encore calculer
		['a = 0', '.integrate e^(a x)', 'refus : Je ne sais pas calculer cette intégrale'],
		['a = 2', '.integrate e^(a x) de 0 à 1', '\\dfrac{1}{2} \\exponentialE^2 - \\dfrac{1}{2}'],
		['a = 2', '.integrate 1/x de 1 à a', '\\ln\\left( 2 \\right)']
	])('%s puis %s', (binding, line, expected) => {
		expect(typedAfter(binding, line)).toBe(expected);
	});
});
