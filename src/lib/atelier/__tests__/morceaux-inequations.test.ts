/**
 * Résoudre une inéquation avec une fonction par morceaux (chantier
 * `morceaux-etude`, PR 3, phase 0 validée par David le 2026-11-29, Q1 : une
 * étape par morceau, l'inéquation résolue sur ℝ puis « on garde les nombres du
 * morceau » ; journal `docs/wip/morceaux-etude-progress.md`).
 *
 * Avant : `.résoudre f(x) < 4` refusait (« f est définie par morceaux :
 * .résoudre ne l'étudie pas encore… », Q3 de `fonctions-par-morceaux`).
 */

import { describe, it, expect } from 'vitest';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runInput, type CalcResult } from '#lib/conduite/line.ts';

// =============================================================================
// Aides
// =============================================================================

const PIECEWISE = 'x pour x < 0, x^2 sinon';

function session(...objects: Array<[name: string, definition: string]>) {
	const atelier = new Atelier();
	for (const [name, definition] of objects) {
		const kind = /^[a-z]$/.test(name) && !/^[fghpq]$/.test(name) ? 'value' : 'function';
		const created = atelier.create({ kind, name, definition }, 'text');
		if (!created.ok) throw new Error(`${name} refusée : ${created.message}`);
	}
	return { atelier, engine: new WebReplEngine() };
}

function solved(result: CalcResult): { latex: string; steps: readonly RenderedStep[] } {
	if (result.kind === 'refus') throw new Error(`refus : ${result.message}`);
	if (result.kind !== 'commande') throw new Error(result.kind);
	return { latex: result.latex ?? '', steps: result.steps ?? [] };
}

function answer(s: ReturnType<typeof session>, line: string): string {
	return solved(runInput(s, line)).latex;
}

function refusal(result: CalcResult): string {
	if (result.kind !== 'refus') throw new Error(`pas un refus : ${JSON.stringify(result)}`);
	return result.message;
}

// =============================================================================
// Cas normal
// =============================================================================

describe('.résoudre f(x) < … avec f par morceaux', () => {
	it('f(x) < 4 : tout x < 0, et 0 ≤ x < 2', () => {
		const s = session(['f', PIECEWISE]);

		expect(answer(s, '.résoudre f(x) < 4')).toBe('S = ]-\\infty ; 2[');
	});

	it('une étape par morceau : résolue sur ℝ, puis on garde les nombres du morceau (Q1)', () => {
		const s = session(['f', PIECEWISE]);

		const { steps } = solved(runInput(s, '.résoudre f(x) < 4'));

		expect(steps.map((step) => step.title)).toEqual([
			'Pour x < 0, $f(x) = x$',
			'Pour x ≥ 0, $f(x) = x^2$',
			'On réunit les solutions des morceaux'
		]);
		expect(steps[0].expressionLatex).toBe('x < 4');
		expect(steps[1].expressionLatex).toBe('x^2 < 4');
		// Les étapes habituelles de x² < 4 passent par ]−2 ; 2[ …
		const second = steps[1].subSteps ?? [];
		expect(second.some((step) => step.expressionLatex === 'S = ]-2 ; 2[')).toBe(true);
		// … puis on ne garde que les nombres ≥ 0
		expect(second.at(-1)?.title).toBe('On ne garde que les nombres de [0 ; +∞[');
		expect(second.at(-1)?.expressionLatex).toBe('S = [0 ; 2[');
		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = ]-\\infty ; 0[');
		expect(steps[2].expressionLatex).toBe('S = ]-\\infty ; 2[');
		expect(steps.map((step) => step.id)).toEqual([1, 2, 3]);
	});

	it.each([
		['.résoudre f(x) > 0', 'S = ]0 ; +\\infty['],
		['.résoudre f(x) \\geq 1', 'S = [1 ; +\\infty['],
		['.résoudre f(x) >= 1', 'S = [1 ; +\\infty['],
		['.résoudre f(x) ≥ 1', 'S = [1 ; +\\infty['],
		['.résoudre f(x) \\le -1', 'S = ]-\\infty ; -1]'],
		['.résoudre f(x) + 1 < 5', 'S = ]-\\infty ; 2['],
		['.résoudre 4 > f(x)', 'S = ]-\\infty ; 2[']
	])('%s', (line, expected) => {
		const s = session(['f', PIECEWISE]);

		expect(answer(s, line)).toBe(expected);
	});

	it('f(x) < g(x), g ordinaire : chaque morceau de f contre g', () => {
		const s = session(['f', PIECEWISE], ['g', '2x']);

		// x < 0 : x < 2x donne x > 0, rien ; x ≥ 0 : x² < 2x donne ]0 ; 2[
		expect(answer(s, '.résoudre f(x) < g(x)')).toBe('S = ]0 ; 2[');
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('.résoudre f(x) < … : cas limites', () => {
	it('à la coupure : ]−∞ ; 0[ et {0} réunis en un seul intervalle', () => {
		const s = session(['f', PIECEWISE]);

		expect(answer(s, '.résoudre f(x) \\leq 0')).toBe('S = ]-\\infty ; 0]');
	});

	it('aucune solution : S = ∅', () => {
		const s = session(['f', 'x^2 + 1 pour x < 0, x^2 + 3 sinon']);

		expect(answer(s, '.résoudre f(x) < 0')).toBe('S = \\emptyset');
	});

	it('tous les nombres : S = ℝ', () => {
		const s = session(['f', 'x^2 + 1 pour x < 0, x^2 + 3 sinon']);

		expect(answer(s, '.résoudre f(x) > 0')).toBe('S = \\mathbb{R}');
	});

	it('un morceau constant vrai : tout le morceau ; faux : rien', () => {
		const s = session(['f', '2 pour x < 0, x^2 sinon']);

		const { latex, steps } = solved(runInput(s, '.résoudre f(x) < 4'));
		expect(latex).toBe('S = ]-\\infty ; 2[');
		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = ]-\\infty ; 0[');
		// 2 > 4 est fausse : seul le second morceau donne des nombres
		expect(answer(s, '.résoudre f(x) > 4')).toBe('S = ]2 ; +\\infty[');
	});

	it('un morceau en un point (1 pour x = 0) : 0 gardé si 1 < 4', () => {
		const s = session(['f', 'x + 10 pour x < 0, 1 pour x = 0, x + 10 sinon']);

		// x + 10 < 4 : x < −6 ; 1 < 4 vraie en 0 ; x + 10 < 4 rien pour x > 0
		expect(answer(s, '.résoudre f(x) < 4')).toBe('S = ]-\\infty ; -6[ \\cup \\{0\\}');
		expect(answer(s, '.résoudre f(x) > 4')).toBe('S = ]-6 ; 0[ \\cup ]0 ; +\\infty[');
	});
});

describe('.résoudre f(x) < … : revue', () => {
	it('un point exclu hors des intervalles ne s’écrit pas (1/x > 1 sur x ≠ 0)', () => {
		const s = session(['f', '1/x pour x \\neq 0, 0 sinon']);

		const { latex, steps } = solved(runInput(s, '.résoudre f(x) > 1'));
		expect(latex).toBe('S = ]0 ; 1[');
		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = ]0 ; 1[');
	});

	it('une inéquation qui ne dépend plus de x : vraie ou fausse pour tout le morceau', () => {
		const s = session(['f', PIECEWISE], ['g', 'x + 2']);

		// x < 0 : x ≥ x + 2 fausse ; x ≥ 0 : x² ≥ x + 2 donne [2 ; +∞[
		expect(answer(s, '.résoudre f(x) \\geq g(x)')).toBe('S = [2 ; +\\infty[');
		// x < 0 : x < x + 1 vraie ; x ≥ 0 : x² < x + 1
		expect(answer(s, '.résoudre f(x) < x + 1')).toMatch(/^S = \]-\\infty ; /);
	});

	it('\\leqslant, comme l’écrivent les étapes', () => {
		const s = session(['f', PIECEWISE]);

		expect(answer(s, '.résoudre f(x) \\leqslant 4')).toBe('S = ]-\\infty ; 2]');
	});
});

// =============================================================================
// Refus gardés
// =============================================================================

describe('.résoudre f(x) < … : refus gardés', () => {
	it.each([
		[
			'.résoudre f(x) < 4 dans [0 ; 5]',
			/^f est définie par morceaux : \.résoudre ne l'étudie pas encore/
		],
		['.résoudre f(x) \\neq 4', /^f est définie par morceaux : \.résoudre ne l'étudie pas encore/],
		['.résoudre f(x) ≠ 4', /^f est définie par morceaux : \.résoudre ne l'étudie pas encore/],
		['.résoudre f(2x) < 4', /^f est définie par morceaux : \.résoudre ne l'étudie pas encore/],
		['.résoudre 0 < f(x) < 4', /^f est définie par morceaux : \.résoudre ne l'étudie pas encore/]
	])('%s', (line, expected) => {
		const s = session(['f', PIECEWISE]);

		expect(refusal(runInput(s, line))).toMatch(expected);
	});

	it('une fonction qui cite une fonction par morceaux', () => {
		const s = session(['f', PIECEWISE], ['g', 'f(x) + 1']);

		expect(refusal(runInput(s, '.résoudre g(x) < 3'))).toMatch(
			/^g cite une fonction définie par morceaux : \.résoudre ne l'étudie pas encore/
		);
	});

	it('deux fonctions par morceaux', () => {
		const s = session(['f', PIECEWISE], ['g', '1 pour x < 2, x sinon']);

		expect(refusal(runInput(s, '.résoudre f(x) < g(x)'))).toBe(
			'f et g sont définies par morceaux : .résoudre ne résout pas encore une équation entre deux fonctions par morceaux.'
		);
	});

	it('un morceau que le moteur ne sait pas résoudre : le dit, avec le morceau', () => {
		const s = session(['f', 'x^5 + x pour x < 0, x sinon']);

		expect(refusal(runInput(s, '.résoudre f(x) < -2'))).toBe(
			'Pour x < 0 : je ne sais pas encore résoudre x^5+x<-2.'
		);
	});
});
