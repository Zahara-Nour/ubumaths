/**
 * Code en ligne dans une cellule de tableau, au PDF (écarts V367 et V368)
 *
 * La cellule échappait les accents graves : ils s'imprimaient autour du code.
 */
import { describe, it, expect } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst, processTableCellContent } from '../typst-generator';

describe('code en ligne dans une cellule (PDF)', () => {
	it.each([
		['`x`', '`x`'],
		['`nb_termes` vaut 3', '`nb_termes` vaut 3'],
		['**réponse `x`** et `y`', '#strong[réponse `x`] et `y`'],
		['**réponse `x**2`**', '#strong[réponse `x**2`]'],
		['`L[0]` puis $x$', '`L[0]` puis $x$'],
		['`#a` et #b', '`#a` et \\#b'],
		['`$x$`', '`$x$`'],
		['`~x~`', '`~x~`'],
		['`[a]{.orange}`', '`[a]{.orange}`']
	])('%s', (source, attendu) => {
		expect(processTableCellContent(source)).toBe(attendu);
	});

	it('code dans un passage coloré', () => {
		const rendu = processTableCellContent('[voir `a_b`]{.orange}');
		expect(rendu).toContain('voir `a_b`');
		expect(rendu).not.toContain('\\`');
	});

	it('accent grave jamais refermé : affiché tel quel', () => {
		expect(processTableCellContent('un ` seul')).toBe('un \\` seul');
	});

	it('accents graves dans des formules : les formules restent des formules', () => {
		const rendu = processTableCellContent('$x$ ` $y$');
		expect(rendu).toBe('$x$ \\` $y$');
	});

	it('tableau entier : en-tête et cellule, tilde littéral compris', () => {
		const typst = generateTypst(
			parseMarkdown('| `en_tete` |\n| --- |\n| **a `b_c`** |\n| `a~b` |'),
			{ includeSetup: false }
		);
		expect(typst).toContain('[*`en_tete`*]');
		expect(typst).toContain('[#strong[a `b_c`]]');
		expect(typst).toContain('[`a~b`]');
	});
});
