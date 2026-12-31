/**
 * ln(k·u) = ln k + ln u pour un nombre k > 0 en facteur (V447, phase 0 validée
 * par David le 2026-12-31) : entier, fraction, racine, facteur commun d'une somme.
 *
 * Avant, un facteur numérique restait dans le logarithme : la réponse juste
 * 2 ln(e+3) − 2 ln 4 était comptée fausse pour 2 ln((e+3)/4).
 */

import { describe, it, expect } from 'vitest';
import { normalize } from '../index';
import { parseLatex } from '../../parser';
import { areEquivalent } from '../../equivalence';
import type { AnswerAssumptions } from '../../assumptions';

const eq = (a: string, b: string, assumptions?: AnswerAssumptions) =>
	areEquivalent(parseLatex(a), parseLatex(b), assumptions ? { assumptions } : undefined);

describe('un facteur numérique positif sort du logarithme', () => {
	it.each([
		['2\\ln\\left(\\frac{e+3}{4}\\right)', '2\\ln(e+3)-2\\ln(4)'],
		['2\\ln\\left(\\frac{e+3}{4}\\right)', '2(\\ln(e+3)-\\ln 4)'],
		['2\\ln\\left(\\frac{e+3}{4}\\right)', '2\\ln(e+3)-4\\ln 2'],
		['\\ln\\left(\\frac{x}{4}\\right)', '\\ln x-\\ln 4'],
		['\\ln(2x)', '\\ln 2+\\ln x'],
		['\\ln\\left(\\frac{2x}{3}\\right)', '\\ln 2+\\ln x-\\ln 3'],
		['\\ln(2e)', '1+\\ln 2'],
		['\\ln\\left(\\frac{e}{2}\\right)', '1-\\ln 2'],
		['\\ln\\left(\\frac{2}{e}\\right)', '\\ln 2-1'],
		['\\ln(3e^{2})', '2+\\ln 3'],
		['\\ln(5e^{x})', 'x+\\ln 5'],
		['\\ln(2\\pi)', '\\ln 2+\\ln\\pi'],
		['\\ln(6xy)', '\\ln 6+\\ln x+\\ln y'],
		['\\ln\\left(\\frac{x+1}{2x}\\right)', '\\ln(x+1)-\\ln x-\\ln 2'],
		['\\ln\\left(\\frac{1}{2x}\\right)', '-\\ln 2-\\ln x']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['\\ln(\\sqrt{2})', '\\frac{1}{2}\\ln 2'],
		['\\ln(2\\sqrt{3})', '\\ln 2+\\frac{\\ln 3}{2}'],
		['\\ln(\\sqrt{6})', '\\frac{\\ln 2+\\ln 3}{2}'],
		['\\ln\\left(\\frac{\\sqrt{2}}{2}\\right)', '-\\frac{1}{2}\\ln 2'],
		['\\ln\\left(\\frac{1}{\\sqrt{3}}\\right)', '-\\frac{1}{2}\\ln 3'],
		['\\ln(\\sqrt[3]{5})', '\\frac{1}{3}\\ln 5'],
		['\\ln(x\\sqrt{2})', '\\ln x+\\frac{1}{2}\\ln 2']
	])('racine : %s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['\\ln(2x+2)', '\\ln 2+\\ln(x+1)'],
		['\\ln(2x+4)-\\ln 2', '\\ln(x+2)'],
		['\\ln(2e+6)', '\\ln 2+\\ln(e+3)'],
		['\\ln\\left(\\frac{x}{2}+\\frac{1}{3}\\right)', '\\ln(3x+2)-\\ln 6'],
		['\\ln(2x^{2}+4x+2)', '\\ln 2+2\\ln\\left|x+1\\right|'],
		['\\ln\\left((2x+2)^{2}\\right)', '2\\ln 2+2\\ln\\left|x+1\\right|']
	])('facteur commun d’une somme : %s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it.each([
		['\\log(2x)', '\\log 2+\\log x'],
		['\\log(100x)', '2+\\log x'],
		['\\log(\\sqrt{10})', '\\frac{1}{2}'],
		['\\log_{2}(8x)', '3+\\log_{2}(x)']
	])('log : %s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});
});

describe('valeur absolue : le facteur sort aussi', () => {
	it.each([
		['\\ln\\left|2x\\right|', '\\ln 2+\\ln\\left|x\\right|'],
		['\\ln\\left|2x+2\\right|', '\\ln 2+\\ln\\left|x+1\\right|'],
		['\\ln\\left|\\frac{x}{2}\\right|', '\\ln\\left|x\\right|-\\ln 2'],
		['\\ln\\left(2\\left|x\\right|\\right)', '\\ln\\left|2x\\right|'],
		['\\ln\\left|-2x\\right|', '\\ln 2+\\ln\\left|x\\right|'],
		['\\ln\\left((2x+2)^{2}\\right)', '2\\ln\\left|2x+2\\right|'],
		['\\ln(4x^{2}+8x+4)', '2\\ln\\left|2x+2\\right|'],
		['\\ln\\left(x^{2}+x+\\frac{1}{4}\\right)', '2\\ln\\left|x+\\frac{1}{2}\\right|'],
		['\\log\\left((2x-6)^{2}\\right)', '2\\log\\left|2x-6\\right|']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it('ln|2x| n’est pas ln 2 + ln x, ni ln|x| + 2', () => {
		expect(eq('\\ln\\left|2x\\right|', '\\ln 2+\\ln x')).toBe(false);
		expect(eq('\\ln\\left|2x\\right|', '\\ln\\left|x\\right|+2')).toBe(false);
	});
});

// Revue de la PR : découpé dans un exposant, ½ ln(2x) donnait √2·x^{1/2}, que rien
// ne reliait à √(2x) ; ces paires étaient égales avant V447.
describe('dans un exposant, le logarithme n’est pas découpé', () => {
	it.each([
		['e^{\\frac{1}{2}\\ln(2x)}', '\\sqrt{2x}'],
		['e^{-\\frac{1}{2}\\ln(2x)}', '\\frac{1}{\\sqrt{2x}}'],
		['e^{\\frac{1}{2}\\ln(2x+2)}', '\\sqrt{2x+2}'],
		['e^{\\frac{3}{2}\\ln(2x+2)}', '(2x+2)\\sqrt{2x+2}'],
		['e^{\\ln(\\sqrt{2x})+x}', '\\sqrt{2x}e^{x}'],
		['e^{2\\ln\\left(2\\left|x\\right|\\right)}', '\\left(2\\left|x\\right|\\right)^{2}'],
		['e^{3\\ln(6\\sqrt{x+1})}', '(6\\sqrt{x+1})^{3}'],
		['e^{\\ln(2x)+x}', '2xe^{x}'],
		['e^{x+\\ln(\\ln(2x))}', '(\\ln 2+\\ln x)e^{x}'],
		['\\ln(e^{x+\\ln(2x)})', 'x+\\ln 2+\\ln x']
	])('%s ≡ %s', (a, b) => {
		expect(eq(a, b)).toBe(true);
	});

	it('(2x+2)^{y+1/2} ≡ √(2x+2)·(2x+2)^y pour x > 0', () => {
		expect(eq('(2x+2)^{y+\\frac{1}{2}}', '\\sqrt{2x+2}(2x+2)^{y}', { x: 'positive' })).toBe(true);
	});
});

describe('signes et puissances paires', () => {
	it('ln(−2x) = ln 2 + ln(−x), jamais ln 2 + ln x', () => {
		expect(eq('\\ln(-2x)', '\\ln 2+\\ln(-x)')).toBe(true);
		expect(eq('\\ln(-2x)', '\\ln 2+\\ln x')).toBe(false);
	});

	it('ln(3x²) = ln 3 + 2 ln|x|, et 2 ln x seulement si x > 0', () => {
		expect(eq('\\ln(3x^{2})', '\\ln 3+2\\ln\\left|x\\right|')).toBe(true);
		expect(eq('\\ln(3x^{2})', '\\ln 3+2\\ln x')).toBe(false);
	});

	it('ln d’un nombre négatif reste écrit', () => {
		expect(eq('\\ln(-2)', '\\ln 2')).toBe(false);
		expect(eq('\\ln(-2)', '\\ln(-2)')).toBe(true);
	});
});

describe('restent différents', () => {
	it.each([
		['\\ln(x+2)', '\\ln x+\\ln 2'],
		['\\ln(2x)', '2\\ln x'],
		['\\ln(2x)', '\\ln 2\\times\\ln x'],
		['\\ln\\left(\\frac{e+3}{4}\\right)', '\\ln(e+3)+\\ln 4'],
		['\\ln\\left(\\frac{x}{4}\\right)', '\\frac{\\ln x}{\\ln 4}'],
		['\\ln(\\sqrt{2})', '\\sqrt{\\ln 2}'],
		['\\ln(2x+2)', '\\ln(2x)+\\ln 2'],
		['\\ln(2x+1)', '\\ln 2+\\ln(x+1)']
	])('%s ≢ %s', (a, b) => {
		expect(eq(a, b)).toBe(false);
	});
});

describe('l’affichage garde le facteur dans le logarithme', () => {
	it.each(['\\ln(2x)', '\\ln(2x+2)', '\\ln(2e)', '\\log(100x)'])('%s', (latex) => {
		expect(normalize(parseLatex(latex)).numerator).toHaveLength(1);
	});
});

describe('la normalisation se termine', () => {
	it('entier au-delà de la limite de factorisation, seul ou en facteur', () => {
		const big = '1000000000000000000000000000057';
		for (const latex of [`\\ln(${big})`, `\\ln(${big}x)`, `\\ln(-${big}x)`]) {
			expect(eq(latex, latex)).toBe(true);
		}
	});
});
