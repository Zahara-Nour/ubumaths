/**
 * `.domaine` calcule d'abord les valeurs remarquables (écart D31, tranché par
 * David le 2026-11-24 : ℝ privé de 1/2, pas de cos(π/3)), avec leur étape,
 * comme `.résoudre` et `.développer`.
 */

import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { CalcDesk } from '../desk.svelte';

function answer(input: string) {
	const desk = new CalcDesk(new Atelier());
	desk.submit(input);
	const entry = desk.entries[desk.entries.length - 1];
	return {
		latex: (entry.latex ?? '').replace(/\\left|\\right|\s/g, ''),
		steps: entry.steps ?? []
	};
}

describe('.domaine — valeurs remarquables', () => {
	it('1/(x − cos(π/3)) : ℝ privé de 1/2, l’étape de valeur d’abord', () => {
		const { latex, steps } = answer('.domaine 1/(x-cos(π/3))');
		expect(latex).toBe('D=\\mathbb{R}\\setminus\\{\\frac{1}{2}\\}');
		expect(steps[0].title).toContain('valeur remarquable');
		expect(steps.map((s) => s.id)).toEqual(steps.map((_, i) => i + 1));
		expect(steps[steps.length - 1].expressionLatex).toContain('\\frac{1}{2}');
		expect(steps[steps.length - 1].expressionLatex).not.toContain('\\cos');
	});

	it('√(x − cos(π/3)) et ln(x − sin(π/6)) : la borne est 1/2', () => {
		expect(answer('.domaine sqrt(x-cos(π/3))').latex).toBe('D=[\\frac{1}{2};+\\infty[');
		expect(answer('.domaine ln(x-sin(π/6))').latex).toBe('D=]\\frac{1}{2};+\\infty[');
	});

	it('une fonction de l’atelier : f(x) = 1/(x − cos(π/3)), .domaine f', () => {
		const desk = new CalcDesk(new Atelier());
		desk.submit('f(x)=1/(x-cos(π/3))');
		desk.submit('.domaine f');
		expect(desk.entries[desk.entries.length - 1].latex).not.toContain('\\cos');
	});

	it('sans valeur remarquable (cos(π/5)), rien ne change', () => {
		const { latex, steps } = answer('.domaine 1/(x-cos(π/5))');
		expect(latex).toContain('\\cos');
		expect(steps).toHaveLength(1);
	});

	it('une valeur nulle au dénominateur garde la réponse d’avant : √(x − 1/cos(π/2))', () => {
		const { latex, steps } = answer('.domaine sqrt(x-1/cos(π/2))');
		expect(latex).toBe('D=\\emptyset');
		expect(steps.length).toBeGreaterThan(0);
	});

	it('une valeur qui n’existe pas reste refusée ou vide : 1/(x − tan(π/2))', () => {
		expect(answer('.domaine 1/(x-tan(π/2))').latex).not.toContain('\\mathbb{R}');
	});
});
