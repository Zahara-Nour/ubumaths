/**
 * Les limites du moteur pédagogique : ce qu'il fait d'une expression longue, et ce
 * qu'il dit quand il s'arrête (écarts L15, L25, L66, L72 du registre).
 */

import { afterEach, describe, expect, it, vi } from 'vitest';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import type { MathNode } from '../../types';
import { createStepFactory, rewrite } from '../pipeline';
import { engineUnderCondition } from '../under-condition';

afterEach(() => vi.restoreAllMocks());

const factored = (latex: string) =>
	toLatex(rewrite(parseLatex(latex), { toward: 'factored', schoolLevel: 'lycee' }).result);

const cleanest = (latex: string) =>
	toLatex(rewrite(parseLatex(latex), { toward: 'cleanest', schoolLevel: 'lycee' }).result);

describe('facteur commun : les grandes puissances (L25)', () => {
	it('sort x d’une somme de 30 termes k·x^k·eˣ·sin x', () => {
		const terms = Array.from({ length: 30 }, (_, i) => `${i + 1}x^{${i + 1}}e^x\\sin x`);
		const latex = factored(terms.join('+'));

		expect(latex.startsWith('x \\left( 30 x^{29}')).toBe(true);
	});

	it('sort x^{17} de x^{20} + x^{17}', () => {
		expect(factored('x^{20}+x^{17}')).toContain('x^{17}');
		expect(factored('x^{20}+x^{17}')).not.toContain('x^{20}');
	});

	it('garde telle quelle une puissance dont le coefficient serait immense', () => {
		const start = performance.now();
		const latex = factored('((3x)^{1000})^{1000}+x');

		expect(latex.length).toBeLessThan(100);
		expect(performance.now() - start).toBeLessThan(2000);
	});

	it('garde le même facteur commun sous 16', () => {
		expect(factored('6x^3+4x^2')).toBe('2 x^2 \\left( 3 x + 2 \\right)');
	});
});

describe('fractions simplifiées une à une (L72)', () => {
	it('simplifie les 9 fractions (x² − k²)/(x + k)', () => {
		const terms = Array.from({ length: 9 }, (_, i) => `\\frac{x^2-${(i + 1) ** 2}}{x+${i + 1}}`);

		expect(cleanest(terms.join('+'))).toBe('9 x - 45');
	});
});

describe('étapes d’un calcul qui rétrécit le domaine (L66)', () => {
	const input = parseLatex('\\ln(xy)');
	const end = parseLatex('\\ln x+\\ln y');
	const through = (...lines: MathNode[]) => {
		const makeStep = createStepFactory();
		const all = [input, ...lines];
		const steps = lines.map((line, i) => makeStep('ln-product', all[i], line, all[i], line));
		return engineUnderCondition(input, { result: end, steps });
	};

	it('garde les étapes qui valent pour x > 0 et y > 0', () => {
		expect(through(end)?.stepsValid).toBe(true);
	});

	it('refuse une étape qui demande plus que la condition annoncée', () => {
		// √(x − 1) demande x ⩾ 1 : la condition annoncée ne dit que x > 0 et y > 0
		const narrower = parseLatex('\\ln x+\\ln y+\\sqrt{x-1}-\\sqrt{x-1}');

		expect(through(narrower, end)?.stepsValid).toBe(false);
	});
});

describe('la boucle de règles dit qu’elle s’arrête à sa limite (L15)', () => {
	it('prévient en console, avec les dernières règles, sans l’expression', () => {
		const warn = vi.spyOn(console, 'warn').mockImplementation(() => {});
		rewrite(parseLatex('\\ln(abcd)'), {
			toward: 'reduced',
			schoolLevel: 'lycee',
			maxIterations: 1
		});

		expect(warn).toHaveBeenCalledTimes(1);
		expect(String(warn.mock.calls[0][0])).toMatch(/dernières règles : \S/);
		expect(String(warn.mock.calls[0][0])).not.toContain('abcd');
	});

	it('ne dit rien quand le calcul finit juste au dernier passage', () => {
		const warn = vi.spyOn(console, 'warn').mockImplementation(() => {});
		const one = { toward: 'reduced', schoolLevel: 'lycee', maxIterations: 1 } as const;
		const { steps } = rewrite(parseLatex('e^{\\ln 3}'), one);

		expect(steps.length).toBeGreaterThan(0);
		expect(warn).not.toHaveBeenCalled();
	});

	it('ne dit rien quand le calcul finit', () => {
		const warn = vi.spyOn(console, 'warn').mockImplementation(() => {});
		rewrite(parseLatex('ze^x+2e^x'), { toward: 'factored', schoolLevel: 'lycee' });

		expect(warn).not.toHaveBeenCalled();
	});
});
