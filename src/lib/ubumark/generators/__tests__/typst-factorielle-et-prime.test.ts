/**
 * Formules justes à l'écran, fausses au PDF, relevées dans des annales du bac (V370, V371).
 *
 * V371 : `4!=24` s'imprimait « 4 ≠ 24 », car Typst lit `!=` comme « différent de ».
 * V370 : `\vec{u}\,'` s'imprimait avec une grosse apostrophe posée sur la ligne : après
 * l'espace fine, elle n'avait plus de base à laquelle s'accrocher.
 */

import { describe, it, expect } from 'vitest';
import { parseMarkdown } from '../../index';
import { convertLatexToTypstMath, generateTypst } from '../typst-generator';

const convertir = (latex: string) => convertLatexToTypstMath(latex).replace(/\s+/g, ' ');

describe('factorielle suivie d’un égal (V371)', () => {
	it.each([
		['4!=24', '4! =24'],
		['4! = 24', '4! = 24'],
		['n\\times(n-1)!=n!', 'n times (n-1)! =n!'],
		['k!=k\\times(k-1)!', 'k! =k times (k-1)!']
	])('%s', (latex, attendu) => {
		expect(convertir(latex)).toBe(attendu);
	});

	it.each(['x\\neq 2', 'x\\ne 2', 'x\\not= 2'])('%s reste « différent de »', (latex) => {
		expect(convertir(latex)).toBe('x!= 2');
	});

	it('écriture maison ~x!=2~ : reste « différent de »', () => {
		const typst = generateTypst(parseMarkdown('Pour tout ~x!=2~.'));
		expect(typst).toMatch(/x\s*!=\s*2/);
	});

	it('n!\\neq 2 : la factorielle, puis « différent de »', () => {
		expect(convertir('n!\\neq 2')).toBe('n!!= 2');
	});
});

describe('apostrophe après une espace (V370)', () => {
	it.each([
		["\\vec{u}\\,'", 'arrow(u) thin ""\''],
		["\\vec{u}\\,'\\,(0\\,;\\,1)", 'arrow(u) thin ""\' thin (0 thin ; thin 1)'],
		["\\overrightarrow{AB}\\,'=2", 'arrow(A B) thin ""\'=2'],
		["\\vec{u}\\,''", 'arrow(u) thin ""\'\''],
		["\\vec{u}_1\\,'", 'arrow(u)_1 thin ""\'']
	])('%s', (latex, attendu) => {
		expect(convertir(latex)).toBe(attendu);
	});

	it.each([
		["f'(x)", "f'(x)"],
		["\\vec{u}'=2", "arrow(u)'=2"]
	])('%s ne bouge pas', (latex, attendu) => {
		expect(convertir(latex)).toBe(attendu);
	});
});
