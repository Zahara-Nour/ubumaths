/**
 * V313 : zéros, extremums et intersections d'une fonction par morceaux dans la
 * vue Graphe (phase 0 validée par David le 2026-12-26, saut : réponse A).
 *
 * @module grapheur/__tests__/morceaux-points-remarquables
 */

import { describe, expect, it } from 'vitest';
import { analyzeAllFunctions, toAnalysisInputs } from '../analysis';
import { parseFunction } from '../evaluator';
import { findAllIntersections } from '../intersections';
import type { ExplicitFunction, FunctionAnalysis, Viewport } from '../types';
import type { VariableBindings } from '../evaluator';
import { toLatex } from '#lib/mathAST/latex-generator.ts';

const viewport: Viewport = { xMin: -10, xMax: 10, yMin: -10, yMax: 10 };

function curve(latex: string): ExplicitFunction {
	const parsed = parseFunction(latex);
	if (!parsed.ast) throw new Error(`illisible : ${latex}`);
	return {
		id: latex,
		type: 'explicit',
		latex,
		ast: parsed.ast,
		parseError: undefined,
		variable: 'x',
		showDerivative: false,
		tangentAt: null,
		integral: null,
		showOsculating: false,
		showArcLength: false,
		color: '#0000ff',
		visible: true,
		lineWidth: 2,
		lineStyle: 'solid'
	};
}

/** `cases('x^2-1', 'x<2', '5-x')` : le dernier morceau, sans condition, est « sinon ». */
function cases(...parts: string[]): string {
	const rows: string[] = [];
	for (let i = 0; i < parts.length; i += 2) {
		rows.push(
			i + 1 < parts.length ? `${parts[i]} & ${parts[i + 1]}` : `${parts[i]} & \\text{sinon}`
		);
	}
	return `\\begin{cases} ${rows.join(' \\\\ ')} \\end{cases}`;
}

function analysisOf(latex: string, bindings: VariableBindings = {}): FunctionAnalysis {
	const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve(latex)], bindings), viewport);
	return analysis;
}

const zeros = (latex: string) => analysisOf(latex).roots.map((r) => r.x);
const extrema = (latex: string) => analysisOf(latex).extrema.map((e) => [e.type, e.x, e.y]);

describe('V313 : zéros d’une fonction par morceaux', () => {
	it('x² − 1 si x < 2, 5 − x sinon : −1, 1 et 5, exacts', () => {
		const { roots } = analysisOf(cases('x^2-1', 'x<2', '5-x'));
		expect(roots.map((r) => r.exactX && toLatex(r.exactX))).toEqual(['-1', '1', '5']);
	});

	it('un zéro de la formule hors de son morceau n’est pas gardé', () => {
		expect(zeros(cases('x-3', 'x<2', 'x+5'))).toEqual([]);
	});

	it('un saut par-dessus l’axe n’est pas un zéro', () => {
		expect(zeros(cases('x+1', 'x<0', 'x-3'))).toEqual([-1, 3]);
	});

	it('un zéro pile à la coupure : gardé si la valeur y est prise, sinon non', () => {
		expect(zeros(cases('x-2', 'x\\le 2', 'x+1'))).toEqual([2]);
		expect(zeros(cases('x-2', 'x<2', 'x+1'))).toEqual([]);
	});

	it('coupure irrationnelle : √2, exact', () => {
		const { roots } = analysisOf(cases('x^2-2', 'x\\le \\sqrt{2}', '7'));
		expect(roots.map((r) => r.exactX && toLatex(r.exactX))).toEqual(['-\\sqrt{2}', '\\sqrt{2}']);
	});

	it('un morceau nul n’est pas couvert de points', () => {
		expect(zeros(cases('0', 'x<0', 'x+1'))).toEqual([]);
	});

	it('un point isolé sur l’axe est un zéro', () => {
		expect(zeros(cases('x^2+1', 'x\\ne 1', '0'))).toEqual([1]);
	});
});

describe('V313 : extremums d’une fonction par morceaux', () => {
	it('dans un morceau et à une coupure sans saut, exacts', () => {
		const found = analysisOf(cases('x^2-1', 'x<2', '5-x')).extrema;
		expect(
			found.map((e) => [e.type, e.exactX && toLatex(e.exactX), e.exactY && toLatex(e.exactY)])
		).toEqual([
			['min', '0', '-1'],
			['max', '2', '3']
		]);
	});

	it('−x si x < 0, x sinon : minimum en 0', () => {
		expect(extrema(cases('-x', 'x<0', 'x'))).toEqual([['min', 0, 0]]);
	});

	it('un saut : le rond plein plus bas que ses voisins est un minimum (réponse A)', () => {
		expect(extrema(cases('x+1', 'x<0', 'x-3'))).toEqual([['min', 0, -3]]);
	});

	it('un saut où le rond plein est entre les deux côtés : rien', () => {
		expect(extrema(cases('x-3', 'x<0', 'x+1'))).toEqual([]);
	});

	it('un point isolé au-dessus de la courbe est un maximum', () => {
		expect(extrema(cases('x', 'x\\ne 1', '5'))).toEqual([['max', 1, 5]]);
	});

	it('la courbe continue de monter, ou reste plate d’un côté : rien', () => {
		expect(extrema(cases('x', 'x<1', '2x-1'))).toEqual([]);
		expect(extrema(cases('1', 'x<1', 'x'))).toEqual([]);
	});

	it('la fonction n’est définie que d’un côté : rien au bord', () => {
		expect(extrema('\\begin{cases} x & x\\ge 1 \\end{cases}')).toEqual([]);
	});

	it('une branche infinie à la coupure n’en fait pas un minimum', () => {
		expect(extrema(cases('\\frac{1}{x}', 'x<0', 'x^2-2'))).toEqual([]);
	});

	it('(1 − cos x)/x² bouchée par 1/2 : maximum en 0 malgré le bruit de calcul', () => {
		const found = extrema(cases('\\frac{1-\\cos(x)}{x^2}', 'x\\ne 0', '\\frac{1}{2}'));
		expect(found.filter(([, x]) => x === 0)).toEqual([['max', 0, 0.5]]);
	});
});

describe('V313 : coupure d’abscisse grande (une année)', () => {
	const years: Viewport = { xMin: 2010, xMax: 2030, yMin: -10, yMax: 100 };
	const at2020 = (latex: string) =>
		analyzeAllFunctions(toAnalysisInputs([curve(latex)]), years)[0]
			.extrema.filter((e) => e.x === 2020)
			.map((e) => [e.type, e.y]);

	it.each([
		['(x-2021)^2', [['max', 1]]],
		['x-2019', []]
	])('(x − 2019)² jusqu’à 2020, puis %s', (after, expected) => {
		expect(at2020(cases('(x-2019)^2', 'x\\le 2020', after))).toEqual(expected);
	});

	it('−(x − 2019)² + 4 jusqu’à 2020, puis x − 2017 : minimum', () => {
		expect(at2020(cases('-(x-2019)^2+4', 'x\\le 2020', 'x-2017'))).toEqual([['min', 3]]);
	});
});

describe('V313 : expressions qui contiennent une fonction par morceaux', () => {
	it('2 f(x) + 2 : les points suivent', () => {
		const latex = `2 \\times ${cases('x^2-1', 'x<2', '5-x')} + 2`;
		expect(zeros(latex)).toEqual([0, 6]);
		expect(extrema(latex)).toEqual([
			['min', 0, 0],
			['max', 2, 8]
		]);
	});

	it('curseur à rallonge : pas de zéro inventé au saut', () => {
		const found = analysisOf(cases('x+k', 'x<0', 'x-3'), { k: 0.3333333333333333 });
		expect(found.roots.map((r) => Number(r.x.toFixed(4)))).toEqual([-0.3333, 3]);
		expect(found.extrema.map((e) => [e.type, e.x, e.y])).toEqual([['min', 0, -3]]);
	});
});

describe('V313 : intersections', () => {
	const crossings = (a: string, b: string) =>
		findAllIntersections(toAnalysisInputs([curve(a), curve(b)]), viewport)
			.map((r) => [r.point.x, r.point.y])
			.sort((p, q) => p[0] - q[0]);

	it('avec une droite', () => {
		expect(crossings(cases('x^2-1', 'x<2', '5-x'), '3')).toEqual([
			[-2, 3],
			[2, 3]
		]);
		expect(crossings('x', cases('x+1', 'x<0', 'x^2-6'))).toEqual([[3, 3]]);
	});

	it('entre deux fonctions par morceaux', () => {
		expect(crossings(cases('-x', 'x<0', 'x'), cases('4', 'x<1', '6-x'))).toEqual([
			[-4, 4],
			[3, 3]
		]);
	});
});
