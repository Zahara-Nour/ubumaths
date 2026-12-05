/**
 * Écarts du registre, domaine trigonométrie (V88, V89, V90, V91, L64, L69),
 * comportements tranchés par David : venus de `tests/ecarts/mathast.test.ts`,
 * l'assertion renforcée (réponse ET étapes).
 *
 * Sonde : le chemin de l'Atelier (`runInput`).
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';

// =============================================================================
// Outils
// =============================================================================

/** Une saisie de l'Atelier, dans une session neuve. */
function run(input: string): CalcResult {
	return runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, input);
}

/** La ligne affichée, les règles, les titres et les lignes des étapes. */
function line(input: string) {
	const result = run(input);
	const steps = 'steps' in result && result.steps ? result.steps : [];
	return {
		latex: 'latex' in result && result.latex ? result.latex : '',
		rules: steps.map((step) => step.rule),
		titles: steps.map((step) => step.title),
		shown: steps.map((step) => step.expressionLatex ?? ''),
		alternative: 'alternative' in result ? result.alternative : undefined
	};
}

/** La ligne d'arrivée d'une étape `\begin{aligned} avant & \\ = après \end{aligned}`. */
function arrival(shown: string): string {
	return shown.split('= ').slice(1).join('= ');
}

// =============================================================================
// Tests
// =============================================================================

describe('V88 — simplifier sin(−(π/6)) va jusqu’à −1/2', () => {
	it('la parité donne −sin(π/6) sans parenthèse doublée, puis la valeur remarquable', () => {
		const { latex, rules, titles, shown } = line('.simplifier \\sin(-(\\pi/6))');

		expect(latex).toBe('-\\dfrac{1}{2}');
		expect(rules).toEqual(['sin-negative', 'sin-remarkable-value']);
		expect(titles[0]).toBe('sin est impaire : sin(-x) = -sin(x)');
		expect(arrival(shown[0])).toContain('-\\sin\\left( \\pi / 6 \\right)');
		expect(arrival(shown[0])).not.toContain('\\left( \\left(');
	});
});

describe('V89 — sin(π/3) + cos(π/6) + tan(7π/3) : chaque étape fait ce que dit son titre', () => {
	it('valeurs de sin et cos (tan(7π/3) intact), période de tan, valeur de tan, regroupement', () => {
		const { latex, rules, shown } = line('.simplifier \\sin(\\pi/3)+\\cos(\\pi/6)+\\tan(7\\pi/3)');

		expect(latex).toBe('2 \\sqrt{3}');
		expect(rules).toEqual([
			'sin-remarkable-value',
			'tan-remarkable-period',
			'tan-remarkable-value',
			'tidy-collect-like-terms'
		]);
		expect(arrival(shown[0])).toBe(
			'\\dfrac{\\sqrt{3}}{2} + \\dfrac{\\sqrt{3}}{2} + \\tan\\left( 7 \\pi / 3 \\right)\n\\end{aligned}'
		);
		expect(arrival(shown[1])).toContain('\\tan\\left( \\dfrac{\\pi}{3} \\right)');
		// Aucune étape ne répète la ligne de la précédente
		const arrivals = shown.map(arrival);
		expect(new Set(arrivals).size).toBe(arrivals.length);
	});
});

describe('V90 — simplifier cos(30° + 30°) va jusqu’à 1/2', () => {
	it('on met au propre (cos(60°)), puis la valeur remarquable, en degrés', () => {
		const { latex, rules, titles, shown } = line('.simplifier \\cos(30°+30°)');

		expect(latex).toBe('\\dfrac{1}{2}');
		expect(rules).toEqual(['tidy-terms', 'cos-remarkable-value']);
		expect(titles[1]).toBe(
			'On utilise une valeur remarquable : $\\cos\\left( 60{}^{\\circ} \\right) = \\dfrac{1}{2}$'
		);
		expect(shown.some((written) => written.includes('\\pi'))).toBe(false);
	});
});

describe('V91 — résoudre cos(π/5)x = 1 : « on divise par cos(π/5) »', () => {
	it('le titre et le diviseur bleu écrivent π/5, la solution ne change pas', () => {
		const { latex, rules, titles, shown } = line('.résoudre \\cos(\\pi/5)x=1');
		const index = rules.indexOf('divide-both-sides');

		expect(index).toBeGreaterThan(-1);
		// Les opérandes du renderer collent `}` et `\right` (`fmt`) : même rendu
		expect(titles[index]).toBe(
			'On divise les deux membres par $\\cos\\left( \\dfrac{\\pi}{5}\\right)$'
		);
		expect(shown[index]).toContain('\\textcolor{blue}{\\cos\\left( \\dfrac{\\pi}{5}\\right)}');
		expect(shown[index]).not.toContain('\\dfrac{1}{5}');
		expect(latex).toBe(
			'S = \\left\\{ \\dfrac{1}{\\cos\\left( \\dfrac{\\pi}{5} \\right)} \\right\\}'
		);
	});
});

describe('L64 — simplifier cot x · sin x propose cos x', () => {
	it('la ligne reste, le bouton rend cos(x) pour sin(x) ≠ 0, comme cos x / sin x · sin x', () => {
		const cot = line('.simplifier \\cot(x)\\sin(x)');
		const neighbour = line('.simplifier \\frac{\\cos x}{\\sin x}\\sin x');

		expect(cot.latex).toBe('\\cot\\left( x \\right) \\sin\\left( x \\right)');
		expect(cot.alternative?.latex).toBe(neighbour.alternative?.latex);
		expect(cot.alternative?.label).toBe('Simplifier pour sin(x) ≠ 0');
		expect(cot.alternative?.latex).toContain('\\cos');
		expect(cot.alternative?.latex).not.toContain('\\cot');
	});
});

describe('L69 — simplifier cos(0,5π)x donne 0 avec des étapes', () => {
	it('0,5π en fraction, la valeur remarquable, puis la mise au propre', () => {
		const { latex, rules, shown } = line('.simplifier \\cos(0.5\\pi)x');

		expect(latex).toBe('0');
		expect(rules).toEqual(['cos-decimal-angle', 'cos-remarkable-value', 'tidy-terms']);
		expect(arrival(shown[0])).toContain('\\cos\\left( \\dfrac{\\pi}{2} \\right) x');
		expect(arrival(shown[1])).toContain('0 x');
	});
});
