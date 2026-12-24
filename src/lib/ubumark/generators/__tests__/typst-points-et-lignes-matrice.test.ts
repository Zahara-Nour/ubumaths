/**
 * Formules cassées au PDF, relevées dans deux annales du bac (V364, V365).
 *
 * V364 : `\times\cdots` collés s'imprimaient « timesdots.c » (nom Typst sans espace).
 * V365 : le `;` entre deux lignes d'un `array` était pris pour celui d'un intervalle
 * dès que chaque ligne contenait des crochets, et tout sortait sur une seule ligne.
 */

import { describe, it, expect } from 'vitest';
import { convertLatexToTypstMath } from '../typst-generator';

describe('points de suspension collés à une commande (V364)', () => {
	it.each([
		['1\\times2\\times\\cdots\\times n', '1 times 2 times dots.c times n'],
		['a\\times\\vdots', 'a times dots.v'],
		['a\\times\\ddots', 'a times dots.down'],
		['a\\cdots b', 'a dots.c b'],
		['\\cdots(x)', 'dots.c (x)']
	])('%s', (latex, attendu) => {
		expect(convertLatexToTypstMath(latex).replace(/\s+/g, ' ')).toBe(attendu);
	});
});

describe("lignes d'une matrice qui contiennent des crochets (V365)", () => {
	it('système de deux lignes à crochets : un « ; » de ligne, aucun « semi »', () => {
		const out = convertLatexToTypstMath(
			'\\left\\{\\begin{array}{l} u=\\left[\\ln(x)\\right]^n \\\\ v=\\left[x+1\\right]^2 \\end{array}\\right.'
		);
		expect(out).not.toContain('semi');
		expect(out.match(/;/g)).toHaveLength(1);
	});

	it.each(['matrix', 'pmatrix', 'bmatrix', 'vmatrix', 'Vmatrix'])('%s : même règle', (env) => {
		const out = convertLatexToTypstMath(`\\begin{${env}} [a] \\\\ [b] \\\\ [c] \\end{${env}}`);
		expect(out).not.toContain('semi');
		expect(out.match(/;/g)).toHaveLength(2);
	});

	it('un intervalle dans une ligne garde son point-virgule, sans couper la ligne', () => {
		const out = convertLatexToTypstMath(
			'\\begin{array}{l} x\\in[0;1] \\\\ y\\in]2;3[ \\end{array}'
		);
		expect(out.match(/semi/g)).toHaveLength(2);
		expect(out.match(/;/g)).toHaveLength(1);
	});

	it('une matrice entre deux crochets garde ses lignes', () => {
		const out = convertLatexToTypstMath(']\\begin{matrix} 1 \\\\ 2 \\end{matrix}[');
		expect(out).not.toContain('semi');
		expect(out.match(/;/g)).toHaveLength(1);
	});
});
