/**
 * Inéquations rationnelles : P et Q sont ceux de la fraction tapée (écart D36,
 * tranché par David le 2026-11-24 : « corriger seulement ce qui peut troubler
 * l'élève », c'est-à-dire la valeur interdite qui disparaît des étapes et un
 * P(x) qui ne ressemble pas à ce qui est tapé).
 */

import { describe, it, expect } from 'vitest';
import { generateRationalInequalitySteps } from '../rational-inequality';
import { QuadraticEquationRenderer, rationalSignTableGrid } from '../quadratic-renderer';
import { InequalityNotSolvable } from '../../solve/inequality/types';
import { parseLatex } from '../../parser';
import { toLatex } from '../../latex-generator';
import type { EquationOperation } from '../types';

// =============================================================================
// Décor
// =============================================================================

function operations(latex: string): EquationOperation[] {
	const node = parseLatex(latex);
	if (node.type !== 'relation') throw new Error(`pas une relation : ${latex}`);
	return generateRationalInequalitySteps(node, { level: 'lycee' }).flatMap((s) =>
		s.operation ? [s.operation] : []
	);
}

function find<K extends EquationOperation['kind']>(
	all: readonly EquationOperation[],
	kind: K
): EquationOperation & { kind: K } {
	const found = all.find((op): op is EquationOperation & { kind: K } => op.kind === kind);
	if (found === undefined) throw new Error(`pas d’étape ${kind}`);
	return found;
}

const flat = (latex: string) => latex.replace(/\\left|\\right|\s/g, '');

/** P et Q annoncés, valeurs interdites, et les lignes de signes du tableau. */
function read(latex: string) {
	const all = operations(latex);
	const { numerator, denominator } = find(all, 'identify-rational');
	const grid = rationalSignTableGrid(find(all, 'rational-sign-table'));
	if (grid === null) throw new Error('pas de tableau');
	return {
		p: flat(toLatex(numerator)),
		q: flat(toLatex(denominator)),
		excluded: find(all, 'rational-domain-restriction').excluded.map((n) => flat(toLatex(n))),
		points: grid.points.map(flat),
		signs: grid.rows.map((row) => row.intervals.join('')),
		quotientMarks: grid.rows[2].marks,
		solution: find(all, 'inequality-conclude-rational').solutionDescription
	};
}

// =============================================================================
// Comportements
// =============================================================================

describe('P(x) et Q(x) comme ils sont tapés', () => {
	it('(x − 0,5)/(x + 1) > 0 : P = x − 0,5, pas 2x − 1', () => {
		const { p, q } = read('\\frac{x-0.5}{x+1}>0');
		expect([p, q]).toEqual(['x-0.5', 'x+1']);
	});

	it('1/(x − 0,3) < 0 : P = 1, pas 10', () => {
		const { p, q, signs } = read('\\frac{1}{x-0.3}<0');
		expect([p, q]).toEqual(['1', 'x-0.3']);
		expect(signs).toEqual(['++', '-+', '-+']);
	});

	it('(2x − 2)/(4x + 4) > 0 : la fraction n’est pas simplifiée par 2', () => {
		const { p, q } = read('\\frac{2x-2}{4x+4}>0');
		expect([p, q]).toEqual(['2x-2', '4x+4']);
	});

	it('un numérateur factorisé reste factorisé, ses signes sont justes', () => {
		const { p, points, signs } = read('\\frac{(x-1)(x+2)}{3-x}>0');
		expect(p).toBe('(x-1)(x+2)');
		expect(points).toEqual(['-\\infty', '-2', '1', '3', '+\\infty']);
		expect(signs).toEqual(['+-++', '+++-', '+-+-']);
	});
});

describe('une valeur interdite ne disparaît pas des étapes', () => {
	it('(x − 1)/(x² − 1) ≥ 0 : D = ℝ privé de −1 et 1, double barre aux deux', () => {
		const { p, q, excluded, points, signs, quotientMarks, solution } = read(
			'\\frac{x-1}{x^2-1}\\geq 0'
		);
		expect([p, q]).toEqual(['x-1', 'x^2-1']);
		expect(excluded).toEqual(['-1', '1']);
		expect(points).toEqual(['-\\infty', '-1', '1', '+\\infty']);
		expect(signs).toEqual(['--+', '+-+', '-++']);
		expect(quotientMarks).toEqual([null, 'bar', 'bar', null]);
		expect(flat(solution)).toBe(']-1;1[∪]1;+∞[');
	});

	it('racine double commune : (x − 1)²/(x² − 1) < 0', () => {
		const { excluded, signs } = read('\\frac{(x-1)^2}{x^2-1}<0');
		expect(excluded).toEqual(['-1', '1']);
		expect(signs).toEqual(['+++', '+-+', '+-+']);
	});

	it('réduction au même dénominateur : (x − 1)/(x² − 1) ≥ 1/2 garde le 1', () => {
		expect(read('\\frac{x-1}{x^2-1}\\geq \\frac{1}{2}').excluded).toEqual(['-1', '1']);
	});

	it('degré 3 tapé et valeur interdite perdue (x²/(x³ + x)) : pas d’étapes', () => {
		expect(() => operations('\\frac{x^2}{x^3+x}>0')).toThrow(InequalityNotSolvable);
	});

	it('degré 3 tapé sans valeur perdue (1/x² + 1/x) : les étapes restent', () => {
		const { excluded } = read('\\frac{1}{x^2}+\\frac{1}{x}>0');
		expect(excluded).toEqual(['0']);
	});
});

describe('fractions imbriquées et racines irrationnelles', () => {
	it('(1/x)/(x + 1) > 0 : la forme simplifiée garde 0 et −1, les étapes restent', () => {
		expect(read('\\frac{\\frac{1}{x}}{x+1}>0').excluded).toEqual(['-1', '0']);
	});

	it('1/(1 + 1/x) > 0 : simplifier perdrait 0, pas d’étapes', () => {
		expect(() => operations('\\frac{1}{1+\\frac{1}{x}}>0')).toThrow(InequalityNotSolvable);
	});

	it('dénominateur factorisé : ses zéros se lisent facteur par facteur', () => {
		const { excluded } = read('\\frac{x-\\sqrt{2}}{(x-\\sqrt{2})(x+1)}>0');
		expect(excluded).toEqual(['-1', '\\sqrt{2}']);
	});

	it('facteur répété : (x − 1)(x − 1) garde le même signe des deux côtés', () => {
		expect(read('\\frac{(x-1)(x-1)}{x+2}>0').signs[0]).toBe('+++');
	});
});

describe('les phrases disent vrai pour une fraction', () => {
	const node = parseLatex('\\frac{x-1}{x^2-1}\\geq 0');
	if (node.type !== 'relation') throw new Error('pas une relation');
	const rendered = new QuadraticEquationRenderer().renderAll(
		generateRationalInequalitySteps(node, { level: 'lycee' }),
		{ schoolLevel: 'lycee', verbosity: 'detailed' }
	);
	const texts = rendered.map((s) => s.explanation ?? '');

	it('la première étape ne parle pas du second degré', () => {
		expect(texts[0]).toContain('dénominateur');
		expect(texts.join(' ')).not.toMatch(/second degré|discriminant/);
	});

	it('une racine commune à P et Q n’annule pas la fraction', () => {
		expect(texts[3]).toContain('sauf si le dénominateur s’y annule aussi');
	});
});
