/**
 * PR C10b-1 du chantier `registre-reference` : la vue Graphe demande ses zéros
 * et ses intersections au registre des commandes (une seule réponse par
 * question, ADR 0049, complément du 2026-12-03).
 *
 * @module grapheur/__tests__/questions-au-registre
 */

import { describe, expect, it } from 'vitest';
import {
	analyzeAllFunctions,
	bindParameters,
	buildAnalysisAST,
	integralRefusal,
	integralUnder,
	tangentAt,
	tangentQuestion,
	toAnalysisInputs
} from '../analysis';
import { createEvaluator } from '../evaluator';
import { findAllIntersections } from '../intersections';
import { parseFunction } from '../evaluator';
import {
	asymptotesLine,
	integralLine,
	registryLine,
	tangentLine,
	variationsLine
} from '../registry-questions';
import type { ExplicitFunction, Viewport } from '../types';
import { toLatex } from '#lib/mathAST/latex-generator.ts';

function curve(latex: string): ExplicitFunction {
	const parsed = parseFunction(latex);
	return {
		id: latex,
		type: 'explicit',
		latex,
		ast: parsed.ast ?? undefined,
		parseError: parsed.error ?? undefined,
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

const viewport: Viewport = { xMin: -10, xMax: 10, yMin: -10, yMax: 10 };

describe('la ligne posée au registre', () => {
	it('bornes de la fenêtre arrondies vers l’extérieur, un pas de plus, intervalle ouvert', () => {
		const ast = parseFunction('x^2-4x+1').ast;
		if (!ast) throw new Error('lecture');
		expect(registryLine(ast, null, { xMin: -2.0004, xMax: 8.3337, yMin: -5, yMax: 15 })).toBe(
			'.solve x^2-4x+1 = 0 dans ]-2.02 ; 8.35['
		);
	});
});

describe('zéros demandés au registre', () => {
	it('x³ − 3x + 1 : trois zéros approchés', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('x^3-3x+1')]), viewport);
		expect(analysis.roots.map((r) => r.x)).toHaveLength(3);
		[-1.87938524, 0.34729636, 1.53208889].forEach((x, i) => {
			expect(analysis.roots[i].x).toBeCloseTo(x, 6);
		});
	});

	it('eˣ − x − 2 : les deux zéros, que l’exact ne trouve pas', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('e^x-x-2')]), viewport);
		expect(analysis.roots).toHaveLength(2);
		expect(analysis.roots[0].x).toBeCloseTo(-1.84140566, 6);
		expect(analysis.roots[1].x).toBeCloseTo(1.14619322, 6);
		expect(analysis.roots.every((r) => r.exactX === undefined)).toBe(true);
	});

	it('sin x : les zéros kπ, exacts', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('\\sin(x)')]), viewport);
		expect(analysis.roots).toHaveLength(7);
		expect(analysis.roots.every((r) => r.exactX !== undefined)).toBe(true);
	});
});

describe('intersections demandées au registre', () => {
	it('x² − 4x + 1 et 2x + 1 : (0 ; 1) et (6 ; 13), exactes', () => {
		const window: Viewport = { xMin: -2, xMax: 8, yMin: -5, yMax: 15 };
		const found = findAllIntersections(
			toAnalysisInputs([curve('x^2-4x+1'), curve('2x+1')]),
			window
		).sort((a, b) => a.point.x - b.point.x);
		expect(found.map((r) => [r.point.x, r.point.y])).toEqual([
			[0, 1],
			[6, 13]
		]);
		expect(
			found.map((r) => [r.exactX && toLatex(r.exactX), r.exactY && toLatex(r.exactY)])
		).toEqual([
			['0', '1'],
			['6', '13']
		]);
	});
});

describe('revue de C10b-1', () => {
	it('sin(x²) sur [-10 ; 10] : les 63 zéros, pas seulement ceux de base', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('\\sin(x^2)')]), viewport);
		expect(analysis.roots).toHaveLength(63);
	});

	it('sin(πx) : les zéros ±10 sur les bords de la fenêtre restent', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('\\sin(\\pi x)')]), viewport);
		expect(analysis.roots).toHaveLength(21);
	});

	/** Une courbe dont le paramètre a été lié (comme `toAnalysisInputs`), sans passer par le store. */
	function bound(latex: string, a: number) {
		const ast = parseFunction(latex).ast;
		const node = ast && bindParameters(ast, { a });
		const info = node && buildAnalysisAST(node);
		if (!node || !info) throw new Error('lecture');
		return { id: latex, evaluator: createEvaluator(node), ast: info };
	}

	it('a = 1e-7 : ax − 1 n’a pas de zéro dans la fenêtre (le « e » n’est pas Euler)', () => {
		const [analysis] = analyzeAllFunctions([bound('ax-1', 1e-7)], viewport);
		expect(analysis.roots).toEqual([]);
	});

	it('a = 5e-8 : x² − a a ses zéros en ±√a', () => {
		const [analysis] = analyzeAllFunctions([bound('x^2-a', 5e-8)], viewport);
		expect(analysis.roots.map((r) => r.x)).toHaveLength(2);
		expect(analysis.roots[1].x).toBeCloseTo(Math.sqrt(5e-8), 9);
	});

	it('a = 1e-7 : ax ∩ 0,5 hors de la fenêtre', () => {
		expect(findAllIntersections([bound('ax', 1e-7), bound('0.5', 1e-7)], viewport)).toEqual([]);
	});
});

// =============================================================================
// PR C10b-2 : les extremums demandés au registre
// =============================================================================

describe('extremums demandés au registre (C10b-2)', () => {
	it('la ligne posée : .variations <f> dans ]a ; b[', () => {
		const ast = parseFunction('x^2-4x+1').ast;
		if (!ast) throw new Error('lecture');
		expect(variationsLine(ast, { xMin: -2.0004, xMax: 8.3337, yMin: -5, yMax: 15 })).toBe(
			'.variations x^2-4x+1 dans ]-2.02 ; 8.35['
		);
	});

	it('x² − 4x + 1 : le minimum (2 ; −3), exact', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('x^2-4x+1')]), {
			...viewport,
			yMin: -5
		});
		expect(analysis.extrema).toHaveLength(1);
		const [min] = analysis.extrema;
		expect(min.type).toBe('min');
		expect(min.x).toBeCloseTo(2, 10);
		expect(min.y).toBeCloseTo(-3, 10);
		expect(min.exactX && toLatex(min.exactX)).toBe('2');
		expect(min.exactY && toLatex(min.exactY)).toBe('-3');
	});

	it('sin(x²) sur [-3 ; 3] : les sept extremums, approchés', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('\\sin(x^2)')]), {
			xMin: -3,
			xMax: 3,
			yMin: -2,
			yMax: 2
		});
		expect(analysis.extrema.map((e) => e.type)).toEqual([
			'max',
			'min',
			'max',
			'min',
			'max',
			'min',
			'max'
		]);
		// f′(x) = 0 n'est plus résolue sur ℝ (V198) : les sept sont approchés
		expect(analysis.extrema.every((e) => e.exactX === undefined)).toBe(true);
	});

	it('V195 (moitié extremums) : |x − 2| a son minimum en 2', () => {
		const [analysis] = analyzeAllFunctions(
			toAnalysisInputs([curve('\\left|x-2\\right|')]),
			viewport
		);
		expect(analysis.extrema).toHaveLength(1);
		expect(analysis.extrema[0].type).toBe('min');
		expect(analysis.extrema[0].x).toBeCloseTo(2, 6);
		expect(analysis.extrema[0].y).toBeCloseTo(0, 6);
	});

	it('un extremum hors de la fenêtre en y n’est pas marqué (C10b-L1)', () => {
		const [analysis] = analyzeAllFunctions(toAnalysisInputs([curve('x^2-4x+1')]), viewport);
		expect(analysis.extrema).toHaveLength(1);
		const [high] = analyzeAllFunctions(toAnalysisInputs([curve('x^2-4x+20')]), viewport);
		expect(high.extrema).toHaveLength(0);
	});
});

describe('tangente et intégrale demandées au registre (C10b-3)', () => {
	it('les lignes posées : .tangent <f> en a, .integrate <f> de a à b', () => {
		const ast = parseFunction('x^2-4x+1').ast;
		if (!ast) throw new Error('lecture');
		expect(tangentLine(ast, 1)).toBe('.tangent x^2-4x+1 en 1');
		expect(tangentLine(ast, 1e-7)).toBe('.tangent x^2-4x+1 en 0.0000001');
		expect(integralLine(ast, 0, 2.5)).toBe('.integrate x^2-4x+1 de 0 à 2.5');
	});

	it('x² − 4x + 1 en 1 : pente −2 exacte, y = −2x', () => {
		const answer = tangentQuestion(curve('x^2-4x+1'), 1);
		expect(answer.kind).toBe('line');
		if (answer.kind !== 'line') return;
		expect(answer.tangent.slope).toBe(-2);
		expect(answer.tangent.y).toBe(-2);
		expect(answer.tangent.approached).toBe(false);
		expect(answer.tangent.equationLatex).toBe('y = -2 x');
		expect(answer.tangent.slopeLatex).toBe('-2');
	});

	it('sin(x²) en 2 : la pente exacte 4cos(4)', () => {
		const tangent = tangentAt(curve('\\sin(x^2)'), 2);
		expect(tangent?.slope).toBeCloseTo(-2.6145744834544478, 10);
		expect(tangent?.slopeLatex).toBe('4 \\cos\\left( 4 \\right)');
	});

	it('|x − 2| en 3 : pente exacte (V208, David 2026-12-07), y = x − 2', () => {
		const tangent = tangentAt(curve('|x-2|'), 3);
		expect(tangent?.slope).toBeCloseTo(1, 6);
		expect(tangent?.approached).toBeFalsy();
		expect(tangent?.equationLatex).toBe('y = x - 2');
	});

	it('|x − 2| en 2 : pas de tangente, la phrase du registre', () => {
		const answer = tangentQuestion(curve('|x-2|'), 2);
		expect(answer).toEqual({
			kind: 'refused',
			message: 'Pas de tangente en 2 : la courbe fait un angle (pente -1 à gauche, 1 à droite).'
		});
		expect(tangentAt(curve('|x-2|'), 2)).toBeUndefined();
	});

	it('√x en 0 : tangente verticale, dite, pas tracée', () => {
		const answer = tangentQuestion(curve('\\sqrt{x}'), 0);
		expect(answer).toEqual({ kind: 'vertical', equationLatex: 'x = 0' });
		expect(tangentAt(curve('\\sqrt{x}'), 0)).toBeUndefined();
	});

	it('intégrale exacte : e^x − 2x de 0 à 1 = e − 2', () => {
		const area = integralUnder(curve('e^x-2x'), 0, 1);
		expect(area?.value).toBeCloseTo(Math.E - 2, 10);
		expect(area?.exact).toBeDefined();
		// \exponentialE : le e de MathLive, celui de la carte .intégrer
		expect(area?.exactLatex).toBe('\\exponentialE - 2');
	});

	it('intégrale sans primitive : e^(−x²) de 0 à 1 ≈ 0,7468, la même que .intégrer', () => {
		const area = integralUnder(curve('e^{-x^2}'), 0, 1);
		expect(area?.value).toBeCloseTo(0.746824, 4);
		expect(area?.exact).toBeUndefined();
	});

	it('pôle entre les bornes : le refus du registre, mot pour mot', () => {
		const f = curve('\\frac{2x+1}{x-1}');
		expect(integralUnder(f, 0, 2)).toBeUndefined();
		expect(integralRefusal(f, 0, 2)).toBe(
			"L'intégrale diverge ou n'est pas définie sur [0 ; 2] : la primitive n'y est pas définie (x ≈ 1)."
		);
	});
});

describe('asymptotes demandées au registre (C10b-4)', () => {
	const analysisOf = (latex: string, window: Viewport = viewport) =>
		analyzeAllFunctions(toAnalysisInputs([curve(latex)]), window)[0];

	it('la ligne posée : .asymptotes <f> dans ]a ; b[', () => {
		const ast = parseFunction('\\frac{1}{x}').ast;
		if (!ast) throw new Error('lecture');
		expect(asymptotesLine(ast, { xMin: -2.0004, xMax: 8.3337, yMin: -5, yMax: 15 })).toBe(
			'.asymptotes 1/x dans ]-2.02 ; 8.35['
		);
	});

	it('(2x + 1)/(x − 1) : x = 1 et y = 2, exactes', () => {
		const analysis = analysisOf('\\frac{2x+1}{x-1}');
		expect(analysis.verticalAsymptotes.map((a) => [a.x, a.exactLatex])).toEqual([[1, 'x = 1']]);
		expect(analysis.horizontalAsymptotes.map((a) => [a.y, a.direction, a.exactLatex])).toEqual([
			[2, 'both', 'y = 2']
		]);
	});

	it('V195 : |x − 2| n’a pas d’asymptote (plus de faux y = x − 2)', () => {
		const analysis = analysisOf('|x-2|');
		expect(analysis.obliqueAsymptotes).toEqual([]);
		expect(analysis.horizontalAsymptotes).toEqual([]);
		expect(analysis.verticalAsymptotes).toEqual([]);
	});

	it('tan x : les verticales de la fenêtre, abscisses exactes (π/2, …)', () => {
		const analysis = analysisOf('\\tan(x)', { xMin: -5, xMax: 5, yMin: -10, yMax: 10 });
		expect(analysis.verticalAsymptotes.map((a) => a.x)).toEqual(
			[-1.5, -0.5, 0.5, 1.5].map((k) => k * Math.PI)
		);
		expect(analysis.verticalAsymptotes[2].exactLatex).toBe('x = \\dfrac{\\pi}{2}');
	});

	it('√(x² + 1) : y = −x en −∞, y = x en +∞, exactes', () => {
		const analysis = analysisOf('\\sqrt{x^2+1}');
		expect(analysis.obliqueAsymptotes.map((a) => [a.m, a.b, a.direction, a.exactLatex])).toEqual([
			[-1, 0, 'left', 'y = -x'],
			[1, 0, 'right', 'y = x']
		]);
	});

	it('x arctan(x) sin(1/x) : deux horizontales APPROCHÉES, sans écriture exacte', () => {
		const analysis = analysisOf('\\arctan(x) \\times x \\times \\sin(\\frac{1}{x})');
		const found = analysis.horizontalAsymptotes.map((a) => [a.direction, a.exactLatex]);
		expect(found).toEqual([
			['left', undefined],
			['right', undefined]
		]);
		expect(analysis.horizontalAsymptotes[1].y).toBeCloseTo(Math.PI / 2, 3);
	});

	it('fonction par morceaux, ligne que le registre ne relit pas : le sondage d’avant', () => {
		// `toCustom` écrit `{ e^x si x<0, 1+x si x>=0 }`, illisible pour le registre :
		// la question n'a pas été posée, ce n'est pas un refus (revue de C10b-4)
		const analysis = analysisOf(
			'\\begin{cases} e^{x} & \\text{si } x < 0 \\\\ 1+x & \\text{si } x \\ge 0 \\end{cases}'
		);
		expect(analysis.horizontalAsymptotes.map((a) => [a.y, a.direction])).toEqual([[0, 'left']]);
	});

	it('x³/(x − 1) : la courbe asymptote y = x² + x + 1', () => {
		const analysis = analysisOf('\\frac{x^3}{x-1}');
		expect(analysis.polynomialAsymptotes.map((a) => [a.coefficients, a.direction])).toEqual([
			[[1, 1, 1], 'both']
		]);
	});
});
