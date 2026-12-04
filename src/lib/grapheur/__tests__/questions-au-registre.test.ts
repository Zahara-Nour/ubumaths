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
	toAnalysisInputs
} from '../analysis';
import { createEvaluator } from '../evaluator';
import { findAllIntersections } from '../intersections';
import { parseFunction } from '../evaluator';
import { registryLine } from '../registry-questions';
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
