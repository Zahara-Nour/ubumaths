/**
 * Une fonction par morceaux dans la console, par le chemin de l'Atelier : le
 * contexte de calcul porte f, l'arbre où les valeurs de l'atelier (ici k) sont
 * DÉJÀ remplacées (`expressionOf`), et k (ADR 0048). Puis l'élève tape `f(3)`.
 */

import { describe, it, expect, beforeEach } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import { NO_CONTEXT, type CalculationContext } from '../../core/calculation-context';
import type { MathNode } from '../../../types';
import { parseLatex } from '../../../parser';
import { substitute } from '../../../eval/substitute';
import { piecewise, piecewisePiece, number } from '../../../factory';

/** Le contexte d'un atelier où f est une fonction de x, et les valeurs données. */
function contextWith(
	f: MathNode,
	values: Readonly<Record<string, MathNode>> = {}
): CalculationContext {
	return {
		...NO_CONTEXT,
		values: new Map(Object.entries(values)),
		functions: { f: { expression: f, parameters: ['x'] } },
		names: new Map([
			['f', 'function'],
			...Object.keys(values).map((name) => [name, 'value'] as const)
		])
	};
}

describe('WebReplEngine — f(x) = 3x pour x < k, x² pour x ≥ k, k = 2', () => {
	let calculate: (line: string) => ReturnType<WebReplEngine['execute']>;

	beforeEach(() => {
		const engine = new WebReplEngine();
		const body = piecewise([
			piecewisePiece(parseLatex('x<k'), parseLatex('3x')),
			piecewisePiece(parseLatex('x\\geq k'), parseLatex('x^2'))
		]);
		const k = number('2');
		const context = contextWith(substitute(body, { k }), { k });
		calculate = (line) => engine.execute(line, context);
	});

	it('f(3) = 9', () => {
		const result = calculate('f(3)');
		expect(result.success).toBe(true);
		expect(result.output).toBe('9');
	});

	it('f(1) = 3', () => {
		expect(calculate('f(1)').output).toBe('3');
	});

	it('f(2) = 4 (la borne va au morceau ≥)', () => {
		expect(calculate('f(2)').output).toBe('4');
	});

	it('f(√2) = 3√2, exact', () => {
		const result = calculate('f(\\sqrt{2})');
		expect(result.success).toBe(true);
		expect(result.answer).toMatch(/^3 ?\\sqrt\{2\}$/);
	});
});

describe('WebReplEngine — valeur hors des morceaux', () => {
	it('f(1/2) avec f(x) = 3x pour x < 0, x² pour x > 1 : refus en français', () => {
		const f = piecewise([
			piecewisePiece(parseLatex('x<0'), parseLatex('3x')),
			piecewisePiece(parseLatex('x>1'), parseLatex('x^2'))
		]);
		const result = new WebReplEngine().execute('f(1/2)', contextWith(f));
		expect(result.success).toBe(false);
		expect(result.output).toContain('Aucun morceau');
	});
});
