/**
 * L120 (registre des écarts) : `normalize(√(4ab))` rendait 2·√a·√b.
 *
 * √a·√b n'existe pas pour a = b = −1, alors que √(ab) vaut 1 : deux lettres de
 * signe inconnu restent ENSEMBLE sous la racine, que le coefficient sorte ou
 * non (√(ab) seule n'était déjà pas découpée).
 */

import { describe, it, expect } from 'vitest';
import { normalize } from '../normalize';
import { normalFormsEquivalent } from '../hash';
import { parseLatex } from '../../parser';

function hashOf(latex: string): string {
	return normalize(parseLatex(latex)).hash;
}

describe('L120 — la racine d’un produit de lettres n’est pas découpée', () => {
	it.each(['\\sqrt{4ab}', '\\sqrt{8ab}', '\\sqrt{12abc}', '\\sqrt{4\\pi ab}'])(
		'%s : ni √a ni √b seules',
		(latex) => {
			const hash = hashOf(latex);
			expect(hash).not.toContain('V(a)^1/2');
			expect(hash).not.toContain('V(b)^1/2');
		}
	);

	it.each([
		['\\sqrt{4ab}', '2\\sqrt{ab}'],
		['\\sqrt{8ab}', '2\\sqrt{2}\\sqrt{ab}'],
		['\\sqrt{4\\pi ab}', '2\\sqrt{\\pi}\\sqrt{ab}']
	])('%s ≡ %s', (left, right) => {
		expect(normalFormsEquivalent(normalize(parseLatex(left)), normalize(parseLatex(right)))).toBe(
			true
		);
	});

	it('√(4x³y) = 2|x|√(xy) : x sort avec sa valeur absolue, xy ⩾ 0 ne dit pas x ⩾ 0', () => {
		expect(
			normalFormsEquivalent(
				normalize(parseLatex('\\sqrt{4x^3y}')),
				normalize(parseLatex('2\\left|x\\right|\\sqrt{xy}'))
			)
		).toBe(true);
	});

	it('une lettre seule sort toujours : √(9a) = 3√a', () => {
		expect(hashOf('\\sqrt{9a}')).toBe(hashOf('3\\sqrt{a}'));
	});
});
