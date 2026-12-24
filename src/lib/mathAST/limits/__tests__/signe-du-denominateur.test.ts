/**
 * Le sens d'un infini suit le signe du dénominateur près du point, jamais celui
 * du numérateur au point même (écart D34, tranché par David le 2026-11-24).
 */

import { describe, it, expect } from 'vitest';
import { classifyWithSign } from '../sign-tracking';
import { parseLatex } from '../../parser';
import { number } from '../../factory';

const at0 = (latex: string, direction: 'left' | 'right' | 'both') =>
	classifyWithSign(parseLatex(latex), 'x', number('0'), direction).type;

describe('classifyWithSign — dénominateur négatif près de 0', () => {
	it('1/(−x) : −∞ à droite, +∞ à gauche, rien des deux côtés', () => {
		expect(at0('\\frac{1}{-x}', 'right')).toBe('neg-infinity');
		expect(at0('\\frac{1}{-x}', 'left')).toBe('pos-infinity');
		expect(at0('\\frac{1}{-x}', 'both')).toBe('unknown');
	});

	it('1/(−x²) : −∞ des deux côtés', () => {
		expect(at0('\\frac{1}{-x^2}', 'both')).toBe('neg-infinity');
	});

	it('un seul côté dans le domaine : jamais le signe du numérateur', () => {
		expect(at0('\\frac{1+\\sqrt{x}}{-x}', 'right')).toBe('neg-infinity');
		expect(at0('\\frac{1+\\sqrt{x}}{-x}', 'both')).not.toBe('pos-infinity');
		expect(at0('\\ln(x)', 'both')).toBe('neg-infinity');
	});
});
