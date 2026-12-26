/**
 * Coefficients exacts d'un développement (écart V325) : `e/2`, `√2/4`, `ln(2)`,
 * jamais une valeur approchée — exact même quand c'est long (David, 2026-12-26).
 */

import { describe, it, expect } from 'vitest';
import { parse } from '../../cli/core/pipeline';
import { toCustom } from '../../custom-generator';
import { taylorExpand } from '../expand';

function taylor(input: string, order: number, center = 0): string {
	const { ast } = parse(input);
	if (!ast) throw new Error(`illisible : ${input}`);
	return toCustom(taylorExpand(ast, { order, center }));
}

describe('taylorExpand — coefficients exacts', () => {
	it.each([
		['e^x', 3, 1, 'e+e(x-1)+{e/2}(x-1)^2+{e/6}(x-1)^3'],
		['e^x', 1, -1, '1/e+{1/e}(x+1)'],
		['ln(x)', 2, 2, 'ln(2)+{1/2}(x-2)-{1/8}(x-2)^2'],
		['sqrt(x)', 2, 2, 'sqrt(2)+{sqrt(2)/4}(x-2)-{sqrt(2)/32}(x-2)^2'],
		['cos(x)', 1, 1, 'cos(1)-sin(1)(x-1)'],
		['arctan(x)', 2, 1, '\\pi/4+{1/2}(x-1)-{1/4}(x-1)^2']
	])('%s, ordre %i en %i', (input, order, center, expected) => {
		expect(taylor(input, order, center)).toBe(expected);
	});

	it('les coefficients rationnels restent des fractions, un décimal tapé compris', () => {
		expect(taylor('sin(x)', 5)).toBe('x-{1/6}x^3+{1/120}x^5');
		expect(taylor('e^(0.5x)', 2)).toBe('1+{1/2}x+{1/8}x^2');
	});

	// La dérivée brute remplissait la mémoire (tan) ou ne se chiffrait plus (√x)
	it.each([
		['tan(x)', 10, 1],
		['sqrt(x)', 12, 2],
		['ln(x)', 19, 2]
	])('%s, ordre %i en %i : exact jusqu’au bout', (input, order, center) => {
		const result = taylor(input, order, center);
		expect(result).toContain(`(x-${center})^${order}`);
		expect(result).not.toMatch(/\d\.\d/);
	});

	// Revue du lot : la dérivée réduite à chaque ordre ne répondait plus en 35 s
	it.each([
		['sqrt(1+x^2)', 5, 0],
		['e^(1/x)', 5, 1],
		['e^x/(x^2+1)', 5, 1],
		['1/(1+e^x)', 6, 1],
		['x^x', 6, 2]
	])('%s, ordre %i en %i : exact, en moins de 2 s', (input, order, center) => {
		const start = performance.now();
		expect(taylor(input, order, center)).not.toMatch(/\d\.\d/);
		expect(performance.now() - start).toBeLessThan(2000);
	});

	it('un coefficient nul ou entier s’écrit court', () => {
		expect(taylor('cos(2x)-2cos(x)^2+1', 2, 1)).toBe('0');
		expect(taylor('sin(x)^2+cos(x)^2', 3, 1)).toBe('1');
		expect(taylor('arcsin(sin(x))', 2, 1)).toBe('1+(x-1)');
	});

	it('racine d’indice impair d’un négatif', () => {
		expect(taylor('x^(1/3)', 2, -1)).toBe('-1+{1/3}(x+1)+{1/9}(x+1)^2');
		expect(taylor('x^(1/3)', 1, -8)).toBe('-2+{1/12}(x+8)');
	});

	it('hors du domaine : toujours un refus', () => {
		expect(() => taylor('ln(x)', 2, 0)).toThrow();
		expect(() => taylor('sqrt(x)', 1, 0)).toThrow();
		expect(() => taylor('x^(1/2)*x^(1/2)', 1, 0)).toThrow();
	});
});
