/**
 * Le refus de `max(1,2)` dans le LaTeX d'une carte de l'atelier (V360), pendant
 * de `commaRefusal` pour le texte : une virgule entre deux chiffres est décimale,
 * « ; » sépare (ADR 0046).
 */

import { describe, expect, it } from 'vitest';
import { commaRefusalLatex } from '../decimal-comma';

describe('commaRefusalLatex', () => {
	it.each([
		[String.raw`\max\left(1{,}2\right)`, 'max(1 ; 2)'],
		[String.raw`\min(1{,}2)`, 'min(1 ; 2)'],
		[String.raw`3+\max(1{,}2{,}3)`, 'max(1 ; 2 ; 3)'],
		[String.raw`\operatorname{mod}\left(7{,}2\right)`, 'mod(7 ; 2)'],
		[String.raw`\max(x+1{,}2)`, 'max(x+1 ; 2)'],
		[String.raw`\max(5;\min(1{,}2))`, 'min(1 ; 2)']
	])('%s : la forme corrigée', (latex, fixed) => {
		expect(commaRefusalLatex(latex)).toBe(`Sépare les valeurs avec « ; » : ${fixed}`);
	});

	it('un argument qui ne s’écrit pas au clavier : le message sans la forme', () => {
		expect(commaRefusalLatex(String.raw`\max(\sqrt{2}+1{,}2)`)).toBe(
			'Sépare les valeurs de max avec « ; ».'
		);
	});

	it.each([
		String.raw`\max\left(1{,}5;2\right)`,
		String.raw`\max(a,b)`,
		String.raw`\max(x,1{,}2)`,
		String.raw`\max(\sqrt{2{,}25})`,
		String.raw`0{,}5+1`,
		String.raw`2\,h\,30\,\min`,
		String.raw`\left(1{,}5;2\right)`,
		''
	])('%s : rien à redire', (latex) => {
		expect(commaRefusalLatex(latex)).toBeNull();
	});
});
