/**
 * `cbrt(u)` et `root(u, n)` ont la forme de `ⁿ√u` aussi devant le décideur.
 *
 * ## Le trou, mesuré sur `main` le 2026-12-14
 *
 * `denormalize` (donc `canonicalForm`) et le solveur (Cardan) écrivent une
 * racine cubique en nœud nommé `cbrt`, alors que les parseurs écrivent
 * `\sqrt[3]{…}`. `normalize` les lisait pareil, mais les réécritures propres au
 * décideur (`equivalenceForm`, dont la distribution d'une racine n-ième sur un
 * produit de puissances, `rules/nth-root-power.ts`) ne reconnaissaient que la
 * seconde écriture. D'où :
 *
 * | paire | verdict avant |
 * | --- | --- |
 * | `cbrt(x²) ≡ x^{2/3}` | faux |
 * | `cbrt(x²) ≡ ∛(x²)` | faux |
 * | `areEquivalent(∛x·∛x, canonicalForm(∛x·∛x))` | faux |
 *
 * Aucune réponse d'élève ne passe par ce nœud (relevé du 2026-12-14) : le trou
 * ne touchait que les comparaisons internes à une forme rendue par le moteur.
 */

import { describe, it, expect } from 'vitest';
import { areEquivalent } from '../../equivalence';
import { parseLatex } from '../../parser';
import { func, number, superscript, variable, add } from '../../factory';
import { canonicalForm } from '../canonical-form';
import type { MathNode } from '../../types';

const x = variable('x');
const cbrt = (u: MathNode) => func('cbrt', [u]);
const root = (u: MathNode, n: number) => func('root', [u, number(String(n))]);

describe('une racine nommée (cbrt, root) se compare comme ⁿ√', () => {
	it.each<[string, MathNode, string]>([
		['cbrt(x²) ≡ x^{2/3}', cbrt(superscript(x, number('2'))), 'x^{\\frac23}'],
		['cbrt(x²) ≡ ∛(x²)', cbrt(superscript(x, number('2'))), '\\sqrt[3]{x^2}'],
		['cbrt(x²) ≡ ∛x·∛x', cbrt(superscript(x, number('2'))), '\\sqrt[3]{x}\\sqrt[3]{x}'],
		['cbrt(x³) ≡ x', cbrt(superscript(x, number('3'))), 'x'],
		[
			'cbrt((x+1)²) ≡ (x+1)^{2/3}',
			cbrt(superscript(add(x, number('1')), number('2'))),
			'(x+1)^{\\frac23}'
		],
		['root(x³, 4) ≡ x^{3/4}', root(superscript(x, number('3')), 4), 'x^{\\frac34}'],
		['cbrt(x) ≡ x^{1/3}', cbrt(x), 'x^{\\frac13}']
	])('%s', (_, named, written) => {
		expect(areEquivalent(named, parseLatex(written))).toBe(true);
		expect(areEquivalent(parseLatex(written), named)).toBe(true);
	});

	it('une forme rendue par canonicalForm reste équivalente à son entrée', () => {
		for (const tex of ['\\sqrt[3]{x}\\sqrt[3]{x}', '\\sqrt[3]{x}^2', '\\sqrt[3]{x^2}']) {
			const input = parseLatex(tex);
			expect(areEquivalent(input, canonicalForm(input))).toBe(true);
		}
	});

	it('une racine nommée imbriquée (ln, exposant, relation) est lue aussi', () => {
		expect(areEquivalent(func('ln', [cbrt(x)]), parseLatex('\\frac{\\ln(x)}{3}'))).toBe(true);
		expect(
			areEquivalent(superscript(cbrt(superscript(x, number('2'))), number('3')), parseLatex('x^2'))
		).toBe(true);
		expect(areEquivalent(func('ln', [cbrt(x)]), parseLatex('\\ln(x)'))).toBe(false);
	});

	it('les faux restent faux', () => {
		const cbrtX2 = cbrt(superscript(x, number('2')));
		expect(areEquivalent(cbrtX2, parseLatex('x^{\\frac32}'))).toBe(false);
		expect(areEquivalent(cbrtX2, parseLatex('\\sqrt{x^2}'))).toBe(false);
		expect(areEquivalent(root(superscript(x, number('3')), 4), parseLatex('x^{\\frac43}'))).toBe(
			false
		);
		// Racine paire : la convention |x| est gardée (⁴√(x⁴) = |x|, pas x)
		expect(areEquivalent(root(superscript(x, number('4')), 4), parseLatex('x'))).toBe(false);
		expect(areEquivalent(root(superscript(x, number('4')), 4), parseLatex('|x|'))).toBe(true);
	});
});
