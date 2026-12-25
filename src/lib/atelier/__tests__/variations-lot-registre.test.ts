/**
 * Lot d'écarts `variations` (réponses de David du 2026-12-25) :
 * - V194 (a) : valeur absolue, étude complète et exacte, avec ou sans intervalle ;
 * - V200 : une borne fermée où le minimum (ou maximum) global est atteint est
 *   citée, même si un extremum intérieur l'atteint aussi ;
 * - V201 : x^x n'est jamais nul, f'(x) = 0 se résout.
 *
 * Toutes les lignes passent par la porte (`executeTyped` ou `runInput`) : ce que
 * voit l'élève.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { calculationContextOf } from '../engine';
import { runInput } from '#lib/conduite/line.ts';

function run(line: string): ReplExecutionResult {
	return new WebReplEngine().executeTyped(line, calculationContextOf(new Atelier().memory));
}

function shown(line: string) {
	const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	if (result.kind !== 'commande') throw new Error(`${line} : ${JSON.stringify(result)}`);
	return result;
}

/** `[abscisse, ordonnée, nature]` de chaque point, tous exacts. */
function exactPoints(line: string) {
	const result = run(line);
	expect(result.error?.message).toBeUndefined();
	expect(result.approached).toBeUndefined();
	return (result.points ?? []).map((p) => {
		expect(p.x.exact && p.y.exact).toBe(true);
		return [p.x.value, p.y.value, p.extremum];
	});
}

describe('V200 — extremum global atteint aussi sur une borne fermée', () => {
	it('x³ − 3x dans [-2 ; 3] : f(-2) = f(1) = -2, minimum global deux fois', () => {
		expect(exactPoints('.variations x^3-3x dans [-2;3]')).toEqual([
			[-2, -2, 'global_minimum'],
			[-1, 2, 'local_maximum'],
			[1, -2, 'global_minimum'],
			[3, 18, 'global_maximum']
		]);
	});

	it('le texte les cite de gauche à droite', () => {
		expect(run('.variations x^3-3x dans [-2;3]').output).toMatch(
			/Minimum global : f\(-2\) = -2\s+Maximum local : f\(-1\) = 2\s+Minimum global : f\(1\) = -2\s+Maximum global : f\(3\) = 18/
		);
	});

	it('x³ − 3x dans [-2 ; 2] : le maximum aussi', () => {
		expect(exactPoints('.variations x^3-3x dans [-2;2]')).toEqual([
			[-2, -2, 'global_minimum'],
			[-1, 2, 'global_maximum'],
			[1, -2, 'global_minimum'],
			[2, 2, 'global_maximum']
		]);
	});

	it('x²e^(−x) dans [-1 ; 40] : f(40) = 1600/e^40 n’est pas le minimum 0', () => {
		expect(
			exactPoints('.variations x^2*e^(-x) dans [-1;40]').filter(([, , n]) => n === 'global_minimum')
		).toEqual([[0, 0, 'global_minimum']]);
		expect(
			exactPoints('.variations x^2*e^(-x)+1 dans [-1;40]').filter(
				([, , n]) => n === 'global_minimum'
			)
		).toEqual([[0, 1, 'global_minimum']]);
	});

	it('grandes valeurs : une borne égale à l’extremum reste citée', () => {
		const natures = exactPoints('.variations x^3-6000000x dans [-2000sqrt(2);2000sqrt(2)]').map(
			([, , n]) => n
		);
		expect(natures).toEqual([
			'global_minimum',
			'global_maximum',
			'global_minimum',
			'global_maximum'
		]);
	});

	it('borne ouverte : jamais citée', () => {
		expect(exactPoints('.variations x^3-3x dans ]-2;3]').map(([x]) => x)).toEqual([-1, 1, 3]);
	});

	it('borne fermée ni la plus basse ni la plus haute : non citée', () => {
		expect(exactPoints('.variations x^3-3x dans [-1.5;3]').map(([x]) => x)).toEqual([-1, 1, 3]);
	});
});

describe('V201 — une puissance u^v, x dans u et dans v, ne s’annule jamais', () => {
	it('x^x : minimum global f(1/e) = e^(−1/e), exact, suivi de sa valeur approchée', () => {
		const result = run('.variations x^x');
		const [point] = result.points ?? [];
		expect(result.points).toHaveLength(1);
		expect(point.extremum).toBe('global_minimum');
		expect(point.x.value).toBeCloseTo(1 / Math.E, 12);
		expect(point.y.value).toBeCloseTo(Math.exp(-1 / Math.E), 12);
		expect(point.y.exact).toBe(true);
		expect(result.output).toMatch(/Minimum global : f\(1\/e\) = e\^\S+ ≈ 0,6922/);
		expect(result.output).not.toContain('ln(1/e)');
		expect(result.output).toContain('lim (x → 0⁺) f(x) = 1');
		expect(result.output).not.toContain('donne un intervalle');
	});

	it('x^x : le tableau, et l’extremum approché dans le détail', () => {
		const line = shown('.variations x^x');
		expect(line.table).toBeDefined();
		const extremum = line.steps?.find((step) => step.title === 'Extremum');
		expect(extremum?.expressionLatex).toMatch(/\\approx 0(,|\{,\})6922/);
	});

	it('x^x dans ]0 ; 5[ : exact', () => {
		expect(exactPoints('.variations x^x dans ]0;5[')).toHaveLength(1);
	});

	it.each([
		['x^(2x)', 1 / Math.E, 'global_minimum'],
		['x^(1/x)', Math.E, 'global_maximum']
	])('%s : extremum global exact', (expression, x, nature) => {
		const points = exactPoints(`.variations ${expression}`);
		expect(points).toHaveLength(1);
		expect(points[0][0]).toBeCloseTo(x, 12);
		expect(points[0][2]).toBe(nature);
	});

	it('(x+1)^x : pas de solution exacte, la réponse d’avant', () => {
		const result = run('.variations (x+1)^x');
		expect(result.points).toBeUndefined();
		expect(result.output).toContain("f'(x) = 0 n'a pas pu être résolue");
		expect(result.output).toContain('donne un intervalle');
	});

	it('pas de valeur approchée pour 1/e ni pour √2', () => {
		expect(run('.variations x*ln(x)').output).not.toContain('≈');
		expect(run('.variations x^3-6x').output).not.toContain('≈');
	});

	it('x^x = 0 : aucune solution, conclu', () => {
		expect(run('.solve x^x=0').success).toBe(true);
	});
});

describe('V194 — valeur absolue : étude complète', () => {
	it.each(['|x-2|', 'abs(x-2)'])('%s : décroissante, croissante, minimum global f(2) = 0', (e) => {
		expect(exactPoints(`.variations ${e}`)).toEqual([[2, 0, 'global_minimum']]);
		const { output } = run(`.variations ${e}`);
		expect(output).toContain("x = 2 (f' non définie)");
		expect(output).toMatch(/\]-∞ ; 2\[\s*: -\s+\(f décroissante\)/);
		expect(output).toMatch(/\]2 ; \+∞\[\s*: \+\s+\(f croissante\)/);
		expect(output).toContain('lim (x → -∞) f(x) = +∞');
		expect(output).toContain('lim (x → +∞) f(x) = +∞');
		expect(output).not.toMatch(/lim \(x → 2/);
		expect(output).toMatch(/f'\(x\) = -1 si x ?< ?2 ; 1 si x ?> ?2/);
	});

	it('|x − 2| : le tableau, double barre pour f’ en 2, valeur 0 pour f', () => {
		const line = shown('.variations |x-2|');
		expect(line.latex).toContain('\\begin{cases}');
		const [signs, values] = line.table?.rows ?? [];
		expect(signs.values.get('2')).toEqual({ type: 'marker', marker: 'asymptote' });
		expect(values.values.get('2')).toEqual({ expression: '0', position: 'bottom' });
	});

	it('|x − 2| dans ]-10 ; 10[ : exact', () => {
		expect(exactPoints('.variations |x-2| dans ]-10;10[')).toEqual([[2, 0, 'global_minimum']]);
	});

	it('|x − 2| dans [0 ; 5] : le maximum en 5', () => {
		expect(exactPoints('.variations |x-2| dans [0;5]')).toEqual([
			[2, 0, 'global_minimum'],
			[5, 3, 'global_maximum']
		]);
	});

	it('|x − 2| dans [2 ; 5] : une seule formule, f’(x) = 1', () => {
		const result = run('.variations |x-2| dans [2;5]');
		expect(result.output).toMatch(/f'\(x\) = 1\n/);
		expect(exactPoints('.variations |x-2| dans [2;5]')).toEqual([
			[2, 0, 'global_minimum'],
			[5, 3, 'global_maximum']
		]);
	});

	it('|x² − 1| : deux minimums, un maximum local', () => {
		expect(exactPoints('.variations |x^2-1|')).toEqual([
			[-1, 0, 'global_minimum'],
			[0, 1, 'local_maximum'],
			[1, 0, 'global_minimum']
		]);
	});

	it('|x − 1| + |x + 1| : constante au milieu, minimum global 2 aux deux bouts', () => {
		expect(exactPoints('.variations |x-1|+|x+1|')).toEqual([
			[-1, 2, 'global_minimum'],
			[1, 2, 'global_minimum']
		]);
		expect(run('.variations |x-1|+|x+1|').output).toMatch(/\]-1 ; 1\[\s*: 0\s+\(f constante\)/);
	});

	it('x|x| : dérivable en 0, aucun extremum', () => {
		const result = run('.variations x|x|');
		expect(result.success).toBe(true);
		expect(result.points).toBeUndefined();
		expect(result.output).toContain("x = 0 (f'=0)");
		expect(result.output).toContain("f'(x) = -2x si x ≤ 0 ; 2x si x > 0");
		expect(result.output).toContain('Extrema : aucun');
	});

	it('|x| + 2x : un angle sans extremum, croissante partout', () => {
		const result = run('.variations |x|+2x');
		expect(result.success).toBe(true);
		expect(result.points).toBeUndefined();
		expect(result.output).toContain('Extrema : aucun');
		expect(result.output).not.toContain('décroissante');
	});

	it('1/(|x| − 2) : coupée en −2, 0 et 2, maximum local f(0) = −1/2', () => {
		expect(exactPoints('.variations 1/(abs(x)-2)')).toEqual([[0, -0.5, 'local_maximum']]);
	});

	it('|sin x| dans [0 ; 7] : angles en π et 2π, extremums exacts', () => {
		const natures = exactPoints('.variations abs(sin(x)) dans [0;7]').map(([, y, n]) => [
			Math.round(Number(y) * 1e9) / 1e9,
			n
		]);
		expect(natures).toEqual([
			[0, 'global_minimum'],
			[1, 'global_maximum'],
			[0, 'global_minimum'],
			[1, 'global_maximum'],
			[0, 'global_minimum']
		]);
	});

	// Revue du 2026-12-25 : l'image est lue sur la formule du morceau, sans |u|
	it.each([
		['e^(|x^2-2|)', /Minimum global : f\(√2\) = 1\n/],
		['e^(-|x^2-3|)', /Maximum global : f\(√3\) = 1\n/],
		['2^(|x-sqrt(2)|) dans [0;3]', /Maximum global : f\(3\) = 2\^\S*3 ?- ?sqrt\(2\)/],
		['e^(|\\pi-x|) dans [0;5]', /Maximum global : f\(0\) = e\^\\pi/]
	])('%s : la valeur exacte écrite', (e, expected) => {
		const { output } = run(`.variations ${e}`);
		expect(output).toMatch(expected);
		expect(output).not.toMatch(/\d{9}/);
	});

	it('x/(|x² − 1| − 1) dans [-1 ; 1] : 0 est interdit, deux intervalles', () => {
		const line = '.variations x/(|x^2-1|-1) dans [-1;1]';
		const { output } = run(line);
		expect(output).toMatch(/\[-1 ; 0\[\s*: \+/);
		expect(output).toMatch(/\]0 ; 1\]\s*: \+/);
		expect(output).not.toMatch(/\[-1 ; 1\]\s*: \+/);
		expect(output).toContain('lim (x → 0⁻) f(x) = +∞');
		expect(shown(line).table?.rows[1].values.get('0')).toMatchObject({ marker: 'asymptote' });
	});

	it('1/(|x² − 1| − 1) dans [0 ; 1] : ]0 ; 1]', () => {
		expect(run('.variations 1/(|x^2-1|-1) dans [0;1]').output).toContain(']0 ; 1]');
		expect(run('.variations 1/(||x|-1|-1) dans [0;2]').output).toContain(']0 ; 2[');
	});

	it.each(['|x^2-10000022|', '|ln(x)-12|', '|ln(x)-20|'])('%s : l’angle est vu', (e) => {
		const { output } = run(`.variations ${e}`);
		expect(output).toContain("f' non définie");
		expect(output).toMatch(/Minimum global : f\(.+\) = 0\n/);
	});

	it('(x² − 2)|x² − 2| : dérivable en √2, aucun angle', () => {
		const { output } = run('.variations (x^2-2)*|x^2-2|');
		expect(output).toContain("x = √2 (f'=0)");
		expect(output).not.toContain('non définie');
	});

	it('ln|x| : une seule formule 1/x, coupée en 0', () => {
		const result = run('.variations ln(abs(x))');
		expect(result.success).toBe(true);
		expect(result.points).toBeUndefined();
		expect(result.output).toMatch(/f'\(x\) = 1\/x\n/);
		expect(result.output).toMatch(/\]-∞ ; 0\[\s*: -/);
	});

	it.each(['|cos(x^2)+x|', '|sin(x)|'])(
		'%s sans intervalle : on ne sait pas couper, le message d’avant',
		(e) => {
			const result = run(`.variations ${e}`);
			expect(result.success).toBe(false);
			expect(result.error?.message).toContain('donne un intervalle');
		}
	);

	/**
	 * Oracle indépendant : les extremums annoncés sont ceux d'un balayage de f
	 * calculée en flottants.
	 */
	it.each<[string, (x: number) => number]>([
		['|x-2|', (x) => Math.abs(x - 2)],
		['|x^2-1|', (x) => Math.abs(x * x - 1)],
		['|x-1|+|x+1|', (x) => Math.abs(x - 1) + Math.abs(x + 1)],
		['|x|+2x', (x) => Math.abs(x) + 2 * x],
		['x|x|', (x) => x * Math.abs(x)],
		['|x-2|+x^2', (x) => Math.abs(x - 2) + x * x],
		['||x|-1|', (x) => Math.abs(Math.abs(x) - 1)],
		['x^2-4|x|', (x) => x * x - 4 * Math.abs(x)]
	])('%s : extremums = ceux d’un balayage de f', (expression, f) => {
		const points = exactPoints(`.variations ${expression} dans ]-5;5[`);
		const step = 1 / 64;
		const found: number[] = [];
		for (let x = -5 + 2 * step; x < 5 - step; x += step) {
			const [l, m, r] = [f(x - step), f(x), f(x + step)];
			if ((m < l && m < r) || (m > l && m > r)) found.push(x);
		}
		const strict = points.filter(([x]) => {
			const at = Number(x);
			const [l, m, r] = [f(at - step), f(at), f(at + step)];
			return (m < l && m < r) || (m > l && m > r);
		});
		expect(strict).toHaveLength(found.length);
		strict.forEach(([x], i) => expect(Math.abs(Number(x) - found[i])).toBeLessThan(2 * step));
	});
});
