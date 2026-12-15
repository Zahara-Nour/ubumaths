/**
 * Lot `ecarts-mathast-solveur`, PR 3 (V141, V142, V150, V198 ; réponses
 * validées par David en phase 0 le 2026-12-06). V197 a été clos à part (K9a).
 *
 * - V141 : `√(x + a) = 1` répondait S = ∅ (la solution 1 − a, sans valeur
 *   approchée, était sautée par la décomposition du radical) ;
 * - V142 : `x − x = a`, `0x = a` répondaient S = ∅, faux pour a = 0 ;
 * - V150 : `|1/x| = 2` faisait déborder la pile (la décomposition rationnelle
 *   se rappelait sur la même équation) : « Je n'ai pas su lire » ;
 * - V198 : `.variations sin(x^2)` sur ℝ annonçait trois points critiques (le
 *   solveur ne gardait que k = 0 dans x² = π/2 + kπ).
 *
 * Sonde : le chemin de l'Atelier (`runInput`), le LaTeX affiché ou le refus.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '#lib/atelier/atelier.svelte.ts';
import { calculationContextOf } from '#lib/atelier/engine.ts';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput } from '#lib/conduite/line.ts';
import { parseLatex } from '#lib/mathAST/parser/index.ts';
import { isRelation } from '#lib/mathAST/guards.ts';
import { solve } from '#lib/mathAST/solve/solve.ts';
import { isSolverFailure } from '#lib/mathAST/solve/types.ts';

/** Ce que l'Atelier rend pour une ligne : le LaTeX (sans `\dfrac` ni espaces), sinon le refus. */
function answer(line: string): string {
	const result = runInput({ atelier: new Atelier(), engine: new WebReplEngine() }, line);
	if ('latex' in result && typeof result.latex === 'string') {
		return result.latex.replaceAll('\\dfrac', '\\frac').replaceAll(' ', '');
	}
	return 'message' in result && typeof result.message === 'string' ? result.message : '';
}

const DEPENDS_ON_A = "Le résultat dépend de a : donne-lui une valeur (a = 2) pour l'étudier.";

describe('V141 — paramètre sous le radical : la solution littérale reste', () => {
	it.each([
		['\\sqrt{x+a}=1', 'S=\\left\\{1-a\\right\\}'],
		['\\sqrt{2x+a}=3', 'S=\\left\\{\\frac{9-a}{2}\\right\\}']
	])('%s', (equation, expected) => {
		expect(answer(`.résoudre ${equation}`)).toBe(expected);
	});

	// Revue : la sous-équation vide (x/(x + a) = 1 → ∅) ne vaut pas pour a = 0
	it.each(['\\sqrt{\\frac{x}{x+a}}=1', '\\sqrt{\\frac{x+a}{x}}=1'])(
		'%s : refus, jamais ∅ (tout x ≠ 0 convient si a = 0)',
		(equation) => {
			expect(answer(`.résoudre ${equation}`)).toBe(DEPENDS_ON_A);
		}
	);

	it('√(x + a) = −1 : toujours aucune solution', () => {
		expect(answer('.résoudre \\sqrt{x+a}=-1')).toBe('S=\\emptyset');
	});
});

describe('V142 — l’inconnue disparaît, le paramètre reste : refus', () => {
	it.each(['x-x=a', '0x=a', 'x+a=x+1'])('%s', (equation) => {
		expect(answer(`.résoudre ${equation}`)).toBe(DEPENDS_ON_A);
	});

	it('x − x = a − a : tout réel (aucun paramètre après simplification)', () => {
		expect(answer('.résoudre x-x=a-a')).toBe('S=\\mathbb{R}');
	});
});

describe('V150 — valeur absolue d’un quotient : résolue, sans débordement', () => {
	it.each([
		['\\left|\\frac{1}{x}\\right|=2', 'S=\\left\\{-\\frac{1}{2}\\,;\\,\\frac{1}{2}\\right\\}'],
		['\\left|\\frac{x}{x+1}\\right|=x', 'S=\\left\\{0\\right\\}'],
		['\\left|\\frac{1}{x-1}\\right|=3', 'S=\\left\\{\\frac{2}{3}\\,;\\,\\frac{4}{3}\\right\\}']
	])('%s', (equation, expected) => {
		expect(answer(`.résoudre ${equation}`)).toBe(expected);
	});
});

describe('V198 — argument non affine : jamais une seule période de u', () => {
	it('.variations sin(x^2) sur ℝ : points critiques non déterminés, intervalle proposé', () => {
		const output = new WebReplEngine().executeTyped(
			'.variations sin(x^2)',
			calculationContextOf(new Atelier().memory)
		).output;
		expect(output).toContain('Points critiques : non déterminés');
		expect(output).not.toContain('Minimum local');
		expect(output).toContain('donne un intervalle');
	});

	it.each(['\\sin(x^2)=0', '\\cos(x^2)=0', '\\cos(\\sqrt{x})=0', '\\sin(\\frac{1}{x})=0'])(
		'%s : échec du solveur, aucune liste finie',
		(equation) => {
			const relation = parseLatex(equation);
			if (!isRelation(relation)) throw new Error('relation attendue');
			const result = solve(relation, { variable: 'x' });
			expect(isSolverFailure(result)).toBe(true);
		}
	);

	it('sin(x²) = 2 : toujours aucune solution', () => {
		expect(answer('.résoudre \\sin(x^2)=2')).toBe('S=\\emptyset');
	});

	it('sur un intervalle borné : les trois solutions, approchées', () => {
		expect(answer('.résoudre \\sin(x^2)=0 dans [0.5;3.2]')).toContain('\\approx');
	});
});
