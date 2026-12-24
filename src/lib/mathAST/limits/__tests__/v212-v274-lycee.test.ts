/**
 * V212 et V274 (registre des écarts) : limites de lycée refusées, et une
 * valeur fausse sur un dénominateur qui oscille.
 *
 * Phase 0 validée par David le 2026-12-24. Chaque valeur est exacte ; ce que
 * le moteur ne démontre pas reste « non supporté », jamais une approchée.
 */

import { describe, it, expect } from 'vitest';
import { evaluateLimit } from '../evaluate';
import { parseLatex } from '../../parser';
import { infinity, number } from '../../factory';
import { toLatex } from '../../latex-generator';
import type { LimitDirection } from '../types';

function limitOf(latex: string, at: string) {
	const infinite = at === '+∞' || at === '-∞';
	const point = infinite
		? infinity(at === '+∞' ? 'positive' : 'negative')
		: number(at.replace(/[+-]$/, ''));
	const direction: LimitDirection =
		infinite || at === '0' ? 'both' : at.endsWith('+') ? 'right' : 'left';
	const result = evaluateLimit(parseLatex(latex), 'x', point, direction);
	return {
		status: result.status,
		value: result.value === null ? null : toLatex(result.value).replace(/\s/g, ''),
		reason: result.noLimitReason
	};
}

describe('V212 — limites de lycée', () => {
	it.each([
		['\\arctan(x)', '+∞', '\\dfrac{\\pi}{2}'],
		['\\arctan(x)', '-∞', '-\\dfrac{\\pi}{2}'],
		['\\arctan(x^2-x)', '+∞', '\\dfrac{\\pi}{2}'],
		['\\frac{1}{1+e^{-x}}', '+∞', '1'],
		['\\frac{1}{1+e^{-x}}', '-∞', '0'],
		['xe^{\\frac{1}{x}}-x', '+∞', '1'],
		['xe^{\\frac{1}{x}}-x', '-∞', '1'],
		['xe^{\\frac{1}{x}}-x', '0-', '0'],
		['\\ln(1+e^x)-x', '+∞', '0'],
		['\\frac{x-\\ln(x)}{x}', '+∞', '1'],
		['\\frac{2x-1+\\frac{\\ln(x)}{x}}{x}', '+∞', '2']
	])('%s en %s → %s, exact', (latex, at, expected) => {
		const { status, value } = limitOf(latex, at);
		expect({ status, value }).toEqual({ status: 'exact', value: expected });
	});

	it.each([
		['|x-2|', '+∞', '+\\infty'],
		['|x-2|', '-∞', '+\\infty'],
		['xe^{\\frac{1}{x}}-x', '0+', '+\\infty'],
		['xe^{\\frac{1}{x}}', '0+', '+\\infty']
	])('%s en %s → %s', (latex, at, expected) => {
		const { status, value } = limitOf(latex, at);
		expect({ status, value }).toEqual({ status: 'infinite', value: expected });
	});
});

describe('V212 — en 0, sans côté, x e^{1/x} n’a pas de limite', () => {
	// `x e^{1/x} − x` en 0 rendait +∞, le côté gauche (0) n'étant pas regardé
	it.each([['xe^{\\frac{1}{x}}'], ['xe^{\\frac{1}{x}}-x']])('%s', (latex) => {
		const result = evaluateLimit(parseLatex(latex), 'x', number('0'));
		expect(result.status).toBe('does-not-exist');
		expect(result.noLimitReason).toBe('sides-differ');
	});
});

describe('V274 — un dénominateur qui oscille n’a pas de signe', () => {
	it.each([
		['\\frac{1}{e^{-\\frac{1}{x}}\\sin(\\frac{1}{x})}', '0+'],
		['\\frac{1}{e^{-\\frac{1}{x}}\\sin(\\frac{1}{x})}', '0-'],
		['\\frac{1}{e^{-x}\\sin(x)}', '+∞'],
		['\\frac{1}{e^{-x}\\cos(x)}', '+∞']
	])('%s en %s : pas de limite, oscillation', (latex, at) => {
		expect(limitOf(latex, at)).toEqual({
			status: 'does-not-exist',
			value: null,
			reason: 'oscillation'
		});
	});

	it.each([
		['\\frac{1}{x(2+\\sin(\\frac{1}{x}))}', '0+', '+\\infty'],
		['\\frac{1}{e^{-x}(2+\\sin(x))}', '+∞', '+\\infty'],
		['e^{-x}\\sin(x)', '+∞', '0'],
		['\\frac{\\sin(x)}{x}', '+∞', '0'],
		['x\\sin(\\frac{1}{x})', '0+', '0']
	])('%s en %s garde sa limite %s', (latex, at, expected) => {
		expect(limitOf(latex, at).value).toBe(expected);
	});

	it('jamais ±∞ quand l’inverse d’une oscillation amortie est demandé', () => {
		expect(limitOf('\\frac{1}{\\frac{\\sin(x)}{x}}', '+∞').value).toBeNull();
	});
});

describe('V212 — relevés de la revue : ni valeur fausse, ni côté oublié', () => {
	it.each([
		['\\frac{1}{e^{-\\frac{1}{x}}(x-1)}', '0+', '-\\infty'],
		['\\frac{e^{\\frac{1}{x}}-1}{x(x-1)}', '0+', '-\\infty'],
		['\\frac{\\ln(x)}{e^{-\\frac{1}{x}}(x-1)}', '0+', '+\\infty'],
		['\\frac{e^{\\frac{1}{x}}}{\\arctan(x)|x-2|}', '0+', '+\\infty'],
		['\\frac{1}{xe^{-\\frac{1}{x}}-e^{-\\frac{1}{x}}}', '0+', '-\\infty'],
		['\\frac{1}{e^{-x}(x+200\\sin(x))}', '+∞', '+\\infty'],
		['\\frac{1}{e^{-x}(x-101+\\sin(x))}', '+∞', '+\\infty']
	])('%s en %s → %s', (latex, at, expected) => {
		expect(limitOf(latex, at).value).toBe(expected);
	});

	it('la borne de L’Hôpital laisse passer un quotient déjà résolu', () => {
		const { status, value } = limitOf('(\\frac{\\sin(x)}{x^2})(\\frac{\\arctan(x)}{x-1})', '0+');
		expect({ status, value }).toEqual({ status: 'exact', value: '-1' });
	});

	// Une valeur juste ou un refus, jamais une autre valeur
	it.each([
		['\\frac{e^{\\frac{1}{x}}-1}{x(x-1)}', '0', ['-\\infty']],
		['\\frac{1}{e^{-x}(1-x)}', '+∞', ['-\\infty']],
		['\\frac{\\frac{1}{x}}{e^{\\frac{1}{x}}+1}', '0', []],
		['\\frac{\\ln(1+e^{\\frac{1}{x}})}{e^{\\frac{1}{x}}+1}', '0', ['0']],
		['\\sqrt{x}e^{\\frac{1}{x}}\\sin(\\frac{1}{x})', '0+', []],
		['\\sqrt{x}e^{\\frac{1}{x}}\\cos(\\frac{1}{x})', '0+', []],
		['\\frac{1}{e^{-\\frac{1}{x^4}}(\\sin(\\frac{1}{x})+\\cos(\\frac{1}{x}))}', '0+', []]
	] as const)('%s en %s : jamais une valeur fausse', (latex, at, allowed) => {
		expect([null, ...allowed]).toContain(limitOf(latex, at).value);
	});

	it.each([
		['\\frac{\\ln(1+e^{\\frac{1}{x}})}{e^{\\frac{1}{x}}}', '0'],
		['\\frac{\\ln(1+e^x)-\\arctan(x)}{e^{\\frac{1}{x}}\\sqrt{x}}', '0'],
		['\\ln(1+e^x)-\\sqrt{x^2+1}', '+∞'],
		['e^{2x}e^{-x}e^{-\\frac{1}{x^2}}', '+∞'],
		['\\frac{e^{\\frac{1}{2x}}}{e^{\\frac{1}{x^2}}+\\cos(2x)}', '0']
	])('%s en %s : répond vite', { timeout: 3000 }, (latex, at) => {
		const start = performance.now();
		limitOf(latex, at);
		expect(performance.now() - start).toBeLessThan(1500);
	});
});
