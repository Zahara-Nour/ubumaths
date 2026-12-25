/**
 * Équivalences du lot d'écarts `mathast-equivalence` (décision de David du 2026-12-25) :
 * V281 (décalage entier d'un exposant littéral), L168 (exposant constant à calculer),
 * V199 (racine n-ième au dénominateur, n ≥ 3).
 */

import { describe, it, expect } from 'vitest';
import { parsePratt } from '../../parser/latex/parser-pratt';
import { parseCustom } from '../../parser/custom';
import { areEquivalent } from '../../equivalence';
import { toLatex } from '../../latex-generator';
import { denormalize } from '../denormalize';
import { normalize } from '../normalize';
import { specVerdicts } from '#lib/questions/__tests__/spec-verdicts.helper.ts';

const eq = (a: string, b: string) => areEquivalent(parsePratt(a), parsePratt(b));

describe('V281 : a^{u+k} = a^u·a^k pour k entier, base variable', () => {
	it.each([
		['q^{k-1}-q^k', 'q^{k-1}(1-q)'],
		['q^{k-1}\\times q', 'q^k'],
		['q\\cdot q^n', 'q^{n+1}'],
		['\\frac{q^k}{q}', 'q^{k-1}'],
		['\\frac{q^{n+1}}{q^n}', 'q'],
		['x^{n+1}-x^n', 'x^n(x-1)'],
		['x^{n+3}', 'x^3x^n'],
		['x^{2n+1}', 'x\\cdot x^{2n}'],
		['(1-p)^{k-1}-(1-p)^k', 'p(1-p)^{k-1}'],
		['(2q)^{n+1}', '2q(2q)^n'],
		['\\sqrt{2}^{n+1}', '\\sqrt{2}\\times\\sqrt{2}^{n}'],
		['x^{y+1}', 'x^{1+y}']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['q^{k-1}-q^k', 'q^k(1-q)'],
		['q^{k-1}-q^k', 'q^{-1}'],
		['q^{k-1}', 'q^k'],
		['q^{k+1}', 'q^k+q'],
		['q^{k+1}', '2q^k'],
		// ADR 0012 : toujours faux sans hypothèse
		['x^a x^b', 'x^{a+b}'],
		['(x^2)^n', 'x^{2n}'],
		['x^{n+\\frac12}', 'x^n\\sqrt{x}'],
		['(-2)^{2n}', '4^n']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
	});

	it('une base nulle ne fait pas tomber la comparaison', () => {
		expect(eq('0^{n-1}', '0^{n-1}')).toBe(true);
		expect(eq('(x-x)^{n-1}', '(x-x)^{n-1}')).toBe(true);
		expect(eq('0^{n-1}', '1')).toBe(false);
	});

	it('un décalage démesuré reste comparable à lui-même, sans délai', () => {
		expect(eq('x^{n+100000}', 'x^{100000+n}')).toBe(true);
		expect(eq('(x+y+1)^{n+500}', '(x+y+1)^{500+n}')).toBe(true);
	});

	it("l'écriture affichée garde l'exposant de l'élève", () => {
		const written = (latex: string) => toLatex(denormalize(normalize(parsePratt(latex))));
		expect(written('x^{n+1}')).toMatch(/^x\^\{\s*(n\s*\+\s*1|1\s*\+\s*n)\s*\}$/);
		expect(written('\\frac{1}{\\sqrt[3]{2}}')).toMatch(/^\\d?frac\{1\}/);
	});
});

describe('L168 : un exposant constant est calculé', () => {
	it.each([
		['2^{3!}', '64'],
		['2^{3!}', '2^6'],
		['2^{2+1}', '8'],
		['2^{\\binom{4}{2}}', '64'],
		['x^{3!}', 'x^6'],
		['x^{2+1}', 'x^3'],
		['x^{1-3}', '\\frac{1}{x^2}'],
		['(-2)^{2+1}', '-8'],
		['x^{n-n+2}', 'x^2']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['2^{3!}', '32'],
		['2^{3!}', '8!'],
		['x^{2+1}', 'x^2']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
	});

	it('un exposant géant ne fige pas la comparaison', () => {
		const start = performance.now();
		expect(eq('2^{20!}', '3^{20!}')).toBe(false);
		expect(eq('x^{20!}', 'x^{20!}')).toBe(true);
		expect(performance.now() - start).toBeLessThan(2000);
	});
});

describe('exposant entre parenthèses sur une lettre : dérivée n-ième, pas une puissance', () => {
	it.each([
		['y^{(3)}', 'y^3'],
		['y^{(2)}', 'y^2'],
		['y^{(1)}', 'y'],
		['y^{(3)}+y^{(2)}', 'y^3+y^2'],
		['y^{(n+1)}', 'y\\,y^{(n)}'],
		['f^{(3)}(x)', 'f^3(x)'],
		['f^{(1)}(x)', 'f(x)'],
		['f^{(n+1)}(x)', 'f\\cdot f^{(n)}(x)']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
	});

	it('le juge aussi', () => {
		expect(specVerdicts('$?$', 'y^{(3)}', ['y^3'])['y^3'].status).toBe('incorrect');
		expect(specVerdicts('$?$', 'y^{(n+1)}', ['y y^{(n)}'])['y y^{(n)}'].status).toBe('incorrect');
	});

	it('syntaxe maison : q^(k-1) reste une puissance', () => {
		const same = (a: string, b: string) => areEquivalent(parseCustom(a), parseCustom(b));
		expect(same('q^(k-1)-q^k', 'q^(k-1)*(1-q)')).toBe(true);
		expect(same('2^(2+1)', '8')).toBe(true);
	});
});

describe('coût borné : une base à beaucoup de termes ne se développe pas', () => {
	it.each([
		['(a+b+c+d+f+g)^{n+20}', '(a+b+c+d+f+g)^{20+n}', true],
		['((x+y)^{n+20}+1)^{m+20}', '((x+y)^{n+20}+1)^{20+m}', true],
		['(x+y+z)^{5!}', '1', false],
		['(\\sqrt2+\\sqrt3+\\sqrt5+\\sqrt7)^{5!}', '1', false]
	])('%s / %s', (a, b, expected) => {
		const start = performance.now();
		expect(eq(a, b)).toBe(expected);
		expect(performance.now() - start).toBeLessThan(1500);
	});
});

describe('V199 : racine n-ième au dénominateur (n ≥ 3)', () => {
	it.each([
		['\\sqrt[3]{\\frac12}', '\\frac{1}{\\sqrt[3]{2}}'],
		['\\sqrt[3]{\\frac12}', '2^{-\\frac13}'],
		['\\frac{1}{\\sqrt[3]{2}}', '\\frac{\\sqrt[3]{4}}{2}'],
		['(\\frac12)^{\\frac43}', '2^{-\\frac43}'],
		['5^{-\\frac13}', '\\frac{\\sqrt[3]{25}}{5}'],
		['\\sqrt[4]{\\frac15}', '\\frac{1}{\\sqrt[4]{5}}'],
		['\\frac{1}{\\sqrt[3]{4}}', '\\frac{\\sqrt[3]{2}}{2}'],
		['\\sqrt[3]{\\frac23}', '\\frac{\\sqrt[3]{2}}{\\sqrt[3]{3}}'],
		['\\frac{x}{\\sqrt[3]{2}}', '\\frac{x\\sqrt[3]{4}}{2}'],
		['1+\\frac{1}{\\sqrt[3]{2}}', '1+\\frac{\\sqrt[3]{4}}{2}'],
		['\\frac{1}{x\\sqrt[3]{2}}', '\\frac{\\sqrt[3]{4}}{2x}'],
		['\\frac{3}{\\sqrt[4]{8}}', '\\frac{3\\sqrt[4]{2}}{2}'],
		// Dénominateur à plusieurs monômes portant la même racine
		['\\frac{\\sqrt[3]{4}x}{\\sqrt[3]{4}(1-q)}', '\\frac{x}{1-q}']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['\\frac{1}{\\sqrt[3]{2}}', '\\frac{\\sqrt[3]{2}}{2}'],
		['\\frac{1}{\\sqrt[3]{2}}', '\\sqrt[3]{2}'],
		['\\sqrt[4]{\\frac15}', '\\frac{1}{\\sqrt[3]{5}}']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
	});
});

describe('verdict du juge : bonne valeur, pas la forme demandée', () => {
	it('modèle tcomp-7 : q^{k-1} − q^k pour q^{k-1}(1 − q)', () => {
		const verdicts = specVerdicts('$P(X=k)=?$', 'q^{k-1}(1-q)', [
			'q^{k-1}-q^k',
			'(1-q)q^{k-1}',
			'q^k(1-q)',
			'1-q'
		]);
		expect(verdicts['q^{k-1}-q^k'].status).toBe('bad_form');
		expect(verdicts['(1-q)q^{k-1}'].status).toBe('correct');
		expect(verdicts['q^k(1-q)'].status).toBe('incorrect');
		expect(verdicts['1-q'].status).toBe('incorrect');
	});

	it('∛4/2 pour 1/∛2, 2^{3!} pour 64', () => {
		const answer = '\\frac{\\sqrt[3]{4}}{2}';
		expect(specVerdicts('$?$', '\\frac{1}{\\sqrt[3]{2}}', [answer])[answer].status).toBe(
			'bad_form'
		);
		expect(specVerdicts('$?$', '64', ['2^{3!}'])['2^{3!}'].status).toBe('bad_form');
	});
});
