/**
 * Mots découpés dans le Typst d'une fiche
 * =======================================
 *
 * `pnpm fiche:verifier` signale un nom sorti lettre par lettre (`a i r e`), mais pas
 * les chiffres d'un nombre surligné (`\overline{abcd}`), séparés exprès (écart L271).
 */

import { describe, expect, it } from 'vitest';
import { convertLatexToTypstMath } from '#lib/ubumark/generators/typst-generator.ts';
import { motsDecoupes } from '../fiches/mots-decoupes';

describe('motsDecoupes', () => {
	it('signale un mot découpé, une seule fois', () => {
		expect(motsDecoupes('$a i r e = 3$ puis $a i r e = 4$')).toEqual(['a i r e']);
	});

	it.each([
		['\\overline{abcd}', 'overline(a b c d)'],
		['\\overline{abba}', 'overline(a b b a)']
	])('laisse passer le nombre surligné %s', (latex, attendu) => {
		const typst = convertLatexToTypstMath(latex);
		expect(typst).toBe(attendu);
		expect(motsDecoupes(`le nombre $${typst}$ est`)).toEqual([]);
	});

	it('signale encore un mot découpé à côté d’un nombre surligné', () => {
		expect(motsDecoupes('$overline(a b c d) = a i r e$')).toEqual(['a i r e']);
	});
});
