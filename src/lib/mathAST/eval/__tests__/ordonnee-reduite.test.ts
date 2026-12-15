/**
 * L'ordonnée exacte d'un extremum s'affiche réduite (chantier
 * registre-reference, PR C10b-2, décision « ordonnée réduite ») : le calcul
 * exact réduit les puissances de racines n-ièmes (exposant p/q) et les
 * fonctions trigonométriques d'une fonction trigonométrique réciproque.
 */

import { describe, it, expect } from 'vitest';
import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
import { toLatex } from '../../latex-generator';
import { evaluate } from '../evaluate';
import { exactValueToShow } from '../exact-value';
import { WebReplEngine } from '../../cli/web/web-repl-engine';

/** L'écriture affichée d'une saisie custom : calculée par `evaluate`, la saisie en source. */
function shown(input: string): string {
	const source = parseCustom(input);
	const result = evaluate(source, { mode: 'exact' });
	if (result.status !== 'value') throw new Error(`non calculable : ${input}`);
	return toLatex(exactValueToShow(result.node, { source }));
}

describe('puissance d’une racine n-ième, exposant p/q', () => {
	it('écrit ∛2⁴ = 2∛2', () => {
		expect(shown('sqrt[3](2)^4')).toBe('2 \\sqrt[3]{2}');
	});

	it('écrit ∜5⁵ = 5∜5', () => {
		expect(shown('sqrt[4](5)^5')).toBe('5 \\sqrt[4]{5}');
	});

	it('écrit 3^{7/3} = 9∛3', () => {
		expect(shown('3^(7/3)')).toBe('9 \\sqrt[3]{3}');
	});

	it('écrit ∛2² = ∛4, comme ∛2 × ∛2', () => {
		expect(shown('sqrt[3](2)^2')).toBe('\\sqrt[3]{4}');
	});

	it('écrit 2^{-4/3} sans exposant fractionnaire', () => {
		expect(shown('sqrt[3](2)^(-4)')).toBe('\\dfrac{1}{2 \\sqrt[3]{2}}');
	});

	it('rationalise ∜(1/5) comme √(1/5) : ∜125/5', () => {
		expect(shown('sqrt[4](1/5)')).toBe('\\dfrac{\\sqrt[4]{125}}{5}');
	});

	it('réunit les termes en ∜(1/5)', () => {
		expect(shown('1+sqrt[4](1/5)-sqrt[4](1/5)^5')).toBe('\\dfrac{4 \\sqrt[4]{125}}{25} + 1');
	});

	it('garde √5³ = 5√5 (déjà fait)', () => {
		expect(shown('sqrt(5)^3')).toBe('5 \\sqrt{5}');
	});

	it('ne touche pas une base négative sous une racine paire', () => {
		const result = evaluate(parseCustom('(-2)^(5/4)'), { mode: 'exact' });
		expect(result.status === 'value' && toLatex(result.node).includes('\\sqrt[4]{2}')).toBe(false);
	});
});

describe('fonction trigonométrique d’une réciproque', () => {
	it('écrit sin(arccos(−1/5)) = 2√6/5', () => {
		expect(shown('sin(arccos(-1/5))')).toBe('\\dfrac{2 \\sqrt{6}}{5}');
	});

	it('écrit cos(arcsin(1/3)) = 2√2/3', () => {
		expect(shown('cos(arcsin(1/3))')).toBe('\\dfrac{2 \\sqrt{2}}{3}');
	});

	it('écrit sin(−arccos(−1/5)) = −2√6/5', () => {
		expect(shown('sin(-arccos(-1/5))')).toBe('-\\dfrac{2 \\sqrt{6}}{5}');
	});

	it('réduit un décalage de 2π : sin(−2π − arccos(−1/5))', () => {
		expect(shown('sin(-2π-arccos(-1/5))')).toBe('-\\dfrac{2 \\sqrt{6}}{5}');
	});

	it('écrit tan(arccos(1/3)) = 2√2', () => {
		expect(shown('tan(arccos(1/3))')).toBe('2 \\sqrt{2}');
	});

	it('écrit tan(arcsin(3/5)) = 3/4', () => {
		expect(shown('tan(arcsin(3/5))')).toBe('\\dfrac{3}{4}');
	});

	it('écrit cos(arctan(2)) = √5/5', () => {
		expect(shown('cos(arctan(2))')).toBe('\\dfrac{\\sqrt{5}}{5}');
	});

	it('écrit sin(arctan(3)) = 3√10/10', () => {
		expect(shown('sin(arctan(3))')).toBe('\\dfrac{3 \\sqrt{10}}{10}');
	});

	it('écrit sin(arcsin(1/3)) = 1/3 et cos(arccos(2/7)) = 2/7', () => {
		expect(shown('sin(arcsin(1/3))')).toBe('\\dfrac{1}{3}');
		expect(shown('cos(arccos(2/7))')).toBe('\\dfrac{2}{7}');
	});

	it('écrit cos(π + arcsin(1/3)) = −2√2/3', () => {
		expect(shown('cos(π+arcsin(1/3))')).toBe('-\\dfrac{2 \\sqrt{2}}{3}');
	});

	it('ne réduit pas hors du domaine : cos(arccos(2))', () => {
		expect(shown('cos(arccos(2))')).toContain('\\arccos');
	});

	it('ne réduit pas tan(arccos(0))... ni tan(arcsin(1)), non définis', () => {
		const result = evaluate(parseCustom('tan(arcsin(1))'), { mode: 'exact' });
		expect(result.status === 'value' && !toLatex(result.node).includes('\\tan')).toBe(false);
	});
});

describe('réponse du registre (calculatrice, Calcul de l’Atelier)', () => {
	it('répond 2∛2 à ∛2⁴ et 2√6/5 à sin(arccos(−1/5))', () => {
		const engine = new WebReplEngine();
		expect(engine.executeTyped('sqrt[3](2)^4').answer).toBe('2 \\sqrt[3]{2}');
		expect(engine.executeTyped('sin(arccos(-1/5))').answer).toBe('\\dfrac{2 \\sqrt{6}}{5}');
		expect(engine.executeTyped('sin(-2π-arccos(-1/5))').answer).toBe('-\\dfrac{2 \\sqrt{6}}{5}');
		expect(engine.executeTyped('1+sqrt[4](1/5)-sqrt[4](1/5)^5').answer).toBe(
			'\\dfrac{4 \\sqrt[4]{125}}{25} + 1'
		);
	});
});
