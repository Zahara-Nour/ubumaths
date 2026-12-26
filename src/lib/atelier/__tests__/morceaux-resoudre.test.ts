/**
 * Résoudre une équation avec une fonction par morceaux (chantier
 * `morceaux-etude`, PR 2, phase 0 validée par David le 2026-11-29, Q1 : une
 * étape par morceau ; journal `docs/wip/morceaux-etude-progress.md`).
 *
 * Avant : `.résoudre f(x) = 4` et le bouton « Résoudre f(x) = 0 » refusaient
 * (« f est définie par morceaux : .résoudre ne l'étudie pas encore… », Q3 de
 * `fonctions-par-morceaux`).
 */

import { describe, it, expect } from 'vitest';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { Atelier } from '../atelier.svelte';
import { WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import { runAction, runInput, type CalcResult } from '#lib/conduite/line.ts';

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

function refusal(result: CalcResult): string {
	if (result.kind !== 'refus') throw new Error(`pas un refus : ${JSON.stringify(result)}`);
	return result.message;
}

// =============================================================================
// Cas normal
// =============================================================================

describe('.résoudre f(x) = … avec f par morceaux', () => {
	it('f(x) = 4 : seul le second morceau donne une solution', () => {
		const s = session(['f', PIECEWISE]);

		expect(solved(runInput(s, '.résoudre f(x) = 4')).latex).toBe('S = \\left\\{ 2 \\right\\}');
	});

	it('une étape par morceau, avec ses sous-étapes, puis la réunion (Q1)', () => {
		const s = session(['f', PIECEWISE]);

		const { steps } = solved(runInput(s, '.résoudre f(x) = 4'));

		expect(steps.map((step) => step.title)).toEqual([
			'Pour x < 0, $f(x) = x$',
			'Pour x ≥ 0, $f(x) = x^2$',
			'On réunit les solutions des morceaux'
		]);
		expect(steps[0].expressionLatex).toBe('x = 4');
		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = \\emptyset');
		expect(steps[1].expressionLatex).toBe('x^2 = 4');
		expect(steps[1].subSteps?.at(-1)?.expressionLatex).toBe('S = \\left\\{ 2 \\right\\}');
		expect(steps[2].expressionLatex).toBe('S = \\left\\{ 2 \\right\\}');
		expect(steps.map((step) => step.id)).toEqual([1, 2, 3]);
	});

	it('f(x) = -3 : seul le premier morceau en donne une', () => {
		const s = session(['f', PIECEWISE]);

		expect(solved(runInput(s, '.résoudre f(x) = -3')).latex).toBe('S = \\left\\{ -3 \\right\\}');
	});

	it('f(x) = 0 : 0 vient du second morceau', () => {
		const s = session(['f', PIECEWISE]);

		expect(solved(runInput(s, '.résoudre f(x) = 0')).latex).toBe('S = \\left\\{ 0 \\right\\}');
	});

	it('f dans une expression : f(x) + 1 = 5', () => {
		const s = session(['f', PIECEWISE]);

		expect(solved(runInput(s, '.résoudre f(x) + 1 = 5')).latex).toBe('S = \\left\\{ 2 \\right\\}');
	});

	it('f(x) = g(x), g ordinaire : chaque morceau de f contre g', () => {
		const s = session(['f', PIECEWISE], ['g', '2x']);

		// x < 0 : x = 2x donne 0, pas < 0 ; x ≥ 0 : x² = 2x donne 0 et 2
		expect(solved(runInput(s, '.résoudre f(x) = g(x)')).latex).toBe(
			'S = \\left\\{ 0 \\,;\\, 2 \\right\\}'
		);
	});

	it('des solutions de deux morceaux, rangées', () => {
		const s = session(['f', 'x+3 pour x < 0, x^2 sinon']);

		// x < 0 : x = −2 ; x ≥ 0 : x = 1
		expect(solved(runInput(s, '.résoudre f(x) = 1')).latex).toBe(
			'S = \\left\\{ -2 \\,;\\, 1 \\right\\}'
		);
	});
});

// =============================================================================
// Cas limites
// =============================================================================

describe('.résoudre f(x) = … : cas limites', () => {
	it('aucune solution : S = ∅', () => {
		const s = session(['f', '2 pour x < 0, x^2 + 3 sinon']);

		expect(solved(runInput(s, '.résoudre f(x) = 1')).latex).toBe('S = \\emptyset');
	});

	it('un morceau constant égal au second membre : tout le morceau est solution', () => {
		const s = session(['f', '2 pour x < 0, x^2 + 3 sinon']);

		const { latex, steps } = solved(runInput(s, '.résoudre f(x) = 2'));

		expect(latex).toBe('S = ]-\\infty ; 0[');
		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = ]-\\infty ; 0[');
	});

	it('un morceau en un point (1 pour x = 0) compte : 0 est solution', () => {
		const s = session(['f', 'x pour x < 0, 1 pour x = 0, x^2 pour x > 0']);

		const { latex, steps } = solved(runInput(s, '.résoudre f(x) = 1'));

		expect(latex).toBe('S = \\left\\{ 0 \\,;\\, 1 \\right\\}');
		expect(steps[1].title).toBe('Pour x = 0, $f(x) = 1$');
	});

	it('f(x) = x : un morceau x est solution partout, x² = x donne 0 et 1', () => {
		const s = session(['f', PIECEWISE]);

		const { latex, steps } = solved(runInput(s, '.résoudre f(x) = x'));

		expect(latex).toBe('S = ]-\\infty ; 0] \\cup \\{1\\}');
		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = ]-\\infty ; 0[');
	});

	it('un second membre décimal : la réponse en décimaux, comme celle du morceau', () => {
		const s = session(['f', PIECEWISE]);

		expect(solved(runInput(s, '.résoudre f(x) = 0,25')).latex).toBe(
			'S = \\left\\{ 0{,}5 \\right\\}'
		);
	});

	it('une fonction écrite en t : .résoudre f(t) = 4, étapes en t', () => {
		const atelier = new Atelier();
		const created = atelier.create(
			{ kind: 'function', name: 'f', letter: 't', definition: PIECEWISE },
			'text'
		);
		if (!created.ok) throw new Error(created.message);
		const s = { atelier, engine: new WebReplEngine() };

		const { latex, steps } = solved(runInput(s, '.résoudre f(t) = 4'));

		expect(latex).toBe('S = \\left\\{ 2 \\right\\}');
		expect(steps[1].title).toBe('Pour t ≥ 0, $f(t) = t^2$');
	});

	it('revue : une contradiction sur un morceau (x = x + 1) n’y donne aucune solution', () => {
		const s = session(['f', PIECEWISE]);

		// x < 0 : x = x + 1, jamais ; x ≥ 0 : x² = x + 1 → (1 + √5)/2 seule
		const { latex, steps } = solved(runInput(s, '.résoudre f(x) = x + 1'));

		expect(steps[0].subSteps?.at(-1)?.expressionLatex).toBe('S = \\emptyset');
		expect(latex).not.toBe('S = \\emptyset');
	});

	it('revue : 1/3 n’est pas 0,333333333333 (comparaison exacte)', () => {
		const s = session(['f', '1/3 pour x < 0, x sinon']);

		expect(solved(runInput(s, '.résoudre f(x) = 0,333333333333')).latex).toBe(
			'S = \\left\\{ 0{,}333\\,333\\,333\\,333 \\right\\}'
		);
	});

	it('revue : réponse mêlée (ensemble et point) gardée en décimaux', () => {
		const s = session(['f', '2,25 pour x < 0, x^2 sinon']);

		expect(solved(runInput(s, '.résoudre f(x) = 2,25')).latex).toBe(
			'S = ]-\\infty ; 0[ \\cup \\{1{,}5\\}'
		);
	});

	it('une valeur dans une condition (x < k)', () => {
		const s = session(['k', '1'], ['f', 'x pour x < k, x^2 sinon']);

		// x < 1 : x = 4 non ; x ≥ 1 : x = 2
		expect(solved(runInput(s, '.résoudre f(x) = 4')).latex).toBe('S = \\left\\{ 2 \\right\\}');
	});

	it('une fonction écrite sur un ensemble partiel (sans « sinon »)', () => {
		const s = session(['f', 'x pour x < 0, x^2 pour x > 1']);

		// x < 0 : x = 4 non ; x > 1 : x = 2 (−2 hors)
		expect(solved(runInput(s, '.résoudre f(x) = 4')).latex).toBe('S = \\left\\{ 2 \\right\\}');
	});
});

// =============================================================================
// Le bouton
// =============================================================================

describe('le bouton « Résoudre f(x) = 0 »', () => {
	it('dit ce que dit la commande', () => {
		const s = session(['f', 'x+3 pour x < 0, x^2 - 1 sinon']);

		const outcome = runAction(s, 'solve', 'f');

		if (!outcome.ok) throw new Error(outcome.message);
		// x < 0 : x = −3 ; x ≥ 0 : x = 1 (−1 hors)
		expect(outcome.latex).toBe('S = \\left\\{ -3 \\,;\\, 1 \\right\\}');
		expect(outcome.steps?.length).toBe(3);
	});
});

// =============================================================================
// Refus
// =============================================================================

describe('.résoudre f(x) = … : refus', () => {
	it('deux fonctions par morceaux l’une contre l’autre : refus qui le dit', () => {
		const s = session(['f', PIECEWISE], ['g', '1 pour x < 2, x sinon']);

		expect(refusal(runInput(s, '.résoudre f(x) = g(x)'))).toBe(
			'f et g sont définies par morceaux : .résoudre ne résout pas encore une équation entre deux fonctions par morceaux.'
		);
	});

	it('un morceau que le moteur ne sait pas résoudre : le refus dit lequel', () => {
		const s = session(['f', 'x^3 + x pour x < 0, x sinon']);

		expect(refusal(runInput(s, '.résoudre f(x) = -2'))).toMatch(/^Pour x < 0 : /);
	});

	it('la condition « x ≠ 0 » s’écrit ainsi, pas « x ∈ ℝ et x ≠ 0 »', () => {
		const s = session(['f', 'sin(x)/x pour x ≠ 0, 1 pour x = 0']);

		expect(refusal(runInput(s, '.résoudre f(x) = 1'))).toMatch(
			/^Pour x ≠ 0 : je ne sais pas encore résoudre /
		);
	});

	it('f appelée en autre chose que x (f(2x)) : refus d’aujourd’hui', () => {
		const s = session(['f', PIECEWISE]);

		expect(refusal(runInput(s, '.résoudre f(2x) = 4'))).toMatch(
			/^f est définie par morceaux : \.résoudre ne l'étudie pas encore/
		);
	});

	it('une fonction qui cite une fonction par morceaux : refus d’aujourd’hui', () => {
		const s = session(['f', PIECEWISE], ['g', 'f(x) + 1']);

		expect(refusal(runInput(s, '.résoudre g(x) = 3'))).toMatch(
			/^g cite une fonction définie par morceaux : \.résoudre ne l'étudie pas encore/
		);
	});

	it('≠ : pas encore', () => {
		const s = session(['f', PIECEWISE]);

		expect(refusal(runInput(s, '.résoudre f(x) \\neq 4'))).toMatch(
			/^f est définie par morceaux : \.résoudre ne l'étudie pas encore/
		);
	});

	it('les autres commandes refusent toujours', () => {
		const s = session(['f', PIECEWISE]);

		expect(refusal(runInput(s, '.variations f'))).toMatch(/^f est définie par morceaux/);
		const outcome = runAction(s, 'variations', 'f');
		expect(outcome.ok).toBe(false);
	});
});
