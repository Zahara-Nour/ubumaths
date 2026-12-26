/**
 * `.résoudre` à la porte du registre — PR C10a du chantier `registre-reference`
 * (phase 0 validée par David le 2026-12-03, « je te suis »).
 *
 * - V189 : une équation du second degré dont le membre de droite n'est pas nul
 *   (`x^2-4x+1=3`) répondait « Écriture non reconnue » : les étapes écrivaient
 *   le coefficient c en texte (`1+-3`) puis le relisaient.
 * - V190 : une racine que le moteur ne trouve qu'approchée s'écrivait en
 *   fraction géante, comme une valeur exacte (`x^3-3x+1=0` →
 *   `-36706743/19531250`) ; une bicarrée (`x^4-2x^2=0`) était résolue en
 *   flottants au lieu de `±√2`.
 * - Q-C10a-1 (a) : `S ≈ {…}` à 4 décimales ; C10a-N4 : les solutions rangées
 *   à pleine précision dans `quantities` (demande de la calculatrice, Q5).
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import type { ReplExecutionResult } from '../types';

function solved(line: string): ReplExecutionResult {
	const result = new WebReplEngine().executeTyped(`.solve ${line}`);
	expect(result.error?.message, line).toBeUndefined();
	expect(result.success, line).toBe(true);
	return result;
}

describe('V189 — second degré, membre de droite non nul', () => {
	it.each([
		['x^2-4x+1=3', 'S = \\left\\{ 2 - \\sqrt{6} \\,;\\, 2 + \\sqrt{6} \\right\\}'],
		['x^2+1=3', 'S = \\left\\{ -\\sqrt{2} \\,;\\, \\sqrt{2} \\right\\}'],
		['x^2-4x+1=2x+1', 'S = \\left\\{ 0 \\,;\\, 6 \\right\\}'],
		['x^2-4x+1=-3', 'S = \\left\\{ 2 \\right\\}']
	])('%s', (line, answer) => {
		expect(solved(line).answer).toBe(answer);
	});

	it('les étapes disent c = -2', () => {
		const output = new WebReplEngine().execute('.solve x^2-4x+1=3').output;
		expect(output).toContain('c = -2');
	});
});

describe('V190 — bicarrées exactes', () => {
	it.each([
		['x^4-2x^2=0', 'S = \\left\\{ -\\sqrt{2} \\,;\\, 0 \\,;\\, \\sqrt{2} \\right\\}'],
		['2x^4-4x^2=0', 'S = \\left\\{ -\\sqrt{2} \\,;\\, 0 \\,;\\, \\sqrt{2} \\right\\}'],
		['x^4-x^2-2=0', 'S = \\left\\{ -\\sqrt{2} \\,;\\, \\sqrt{2} \\right\\}'],
		['x^4-2x^2-3=0', 'S = \\left\\{ -\\sqrt{3} \\,;\\, \\sqrt{3} \\right\\}'],
		['x^4-2x^2=3', 'S = \\left\\{ -\\sqrt{3} \\,;\\, \\sqrt{3} \\right\\}'],
		['x^4-5x^2+4=0', 'S = \\left\\{ -2 \\,;\\, -1 \\,;\\, 1 \\,;\\, 2 \\right\\}']
	])('%s', (line, answer) => {
		expect(solved(line).answer).toBe(answer);
	});

	it('x^4-3x^2+1=0 : quatre racines avec des radicaux, sans fraction géante', () => {
		const answer = solved('x^4-3x^2+1=0').answer ?? '';
		expect(answer.startsWith('S = ')).toBe(true);
		expect(answer).toContain('\\sqrt{5}');
		expect(answer).not.toMatch(/\d{6,}/);
		expect(answer.split('\\,;\\,')).toHaveLength(4);
	});
});

describe('V190 — solutions seulement approchées : S ≈ {…}', () => {
	it.each([
		['x^3-3x+1=0', 'S \\approx \\left\\{ -1{,}8794 \\,;\\, 0{,}3473 \\,;\\, 1{,}5321 \\right\\}'],
		['x^3-3x+1=x', 'S \\approx \\left\\{ -2{,}1149 \\,;\\, 0{,}2541 \\,;\\, 1{,}8608 \\right\\}'],
		['x^3-3x^2+1=0', 'S \\approx \\left\\{ -0{,}5321 \\,;\\, 0{,}6527 \\,;\\, 2{,}8794 \\right\\}'],
		['x^4-x-1=0', 'S \\approx \\left\\{ -0{,}7245 \\,;\\, 1{,}2207 \\right\\}']
	])('%s', (line, answer) => {
		expect(solved(line).answer).toBe(answer);
	});

	it('une solution exacte au milieu reste écrite telle quelle', () => {
		expect(solved('x^4-3x^2+x=0').answer).toBe(
			'S \\approx \\left\\{ -1{,}8794 \\,;\\, 0 \\,;\\, 0{,}3473 \\,;\\, 1{,}5321 \\right\\}'
		);
	});

	it('pas de bouton ≈ qui redirait la même chose', () => {
		expect(solved('x^3-3x+1=0').approximateLatex).toBeUndefined();
	});

	it('le texte du terminal dit aussi « ≈ », sans fraction', () => {
		const output = new WebReplEngine().execute('.solve x^3-3x+1=0').output;
		expect(output).toContain('S ≈ {-1.8794 ; 0.3473 ; 1.5321}');
		expect(output).not.toMatch(/\d{6,}\//);
	});

	it('une inéquation dont les bornes sont approchées : S ≈', () => {
		expect(solved('x^3-3x+1>0').answer).toBe(
			'S \\approx ]-1{,}8794 ; 0{,}3473[ \\cup ]1{,}5321 ; +\\infty['
		);
	});

	it('avec « dans » aussi (revue de la PR C10a)', () => {
		expect(solved('x^3-3x+1=0 dans [0;1]').answer).toBe('S \\approx \\left\\{ 0{,}3473 \\right\\}');
		expect(solved('x^3-3x+1>0 dans [0;1]').answer).toBe('S \\approx [0 ; 0{,}3473[');
	});

	it.each([
		['tan(x)>=0 dans [-1;1]', 'S = [0 ; 1]'],
		['sin(x)>0 dans [0;10]', 'S = ]0 ; \\pi[ \\cup ]2 \\pi ; 3 \\pi['],
		['x^2>1 dans [0;5]', 'S = ]1 ; 5]']
	])('%s : résolue sur l’intervalle quand elle ne l’est pas sur ℝ (L181)', (line, answer) => {
		expect(solved(line).answer).toBe(answer);
	});

	it('sin(x)<x dans [0;5] : le signe reste inconnu, toujours refusée', () => {
		expect(new WebReplEngine().executeTyped('.solve sin(x)<x dans [0;5]').success).toBe(false);
	});

	it('les équations exactes ne changent pas', () => {
		expect(solved('x^3-x=0').answer).toBe('S = \\left\\{ -1 \\,;\\, 0 \\,;\\, 1 \\right\\}');
		expect(solved('x^2-2=0').approximateLatex).toBe(
			'S \\approx \\left\\{ -1{,}4142 \\,;\\, 1{,}4142 \\right\\}'
		);
	});
});

describe('C10a-N4 — solutions rangées à pleine précision', () => {
	it('approchées : valeur pleine, exact faux', () => {
		const { quantities } = solved('x^3-3x+1=0');
		expect(quantities?.map((q) => q.id)).toEqual(['solution1', 'solution2', 'solution3']);
		const [first] = quantities ?? [];
		expect(first.exact).toBe(false);
		expect(first.value).toBeCloseTo(-2 * Math.cos(Math.PI / 9), 12);
		expect(first.fraction).toBeUndefined();
	});

	it('exactes : écriture exacte, valeur approchée, fraction quand rationnelle', () => {
		const { quantities } = solved('x^2-2=0');
		expect(quantities?.map((q) => [q.id, q.label, q.text, q.exact])).toEqual([
			['solution1', 'x₁', '-sqrt(2)', true],
			['solution2', 'x₂', 'sqrt(2)', true]
		]);
		expect(quantities?.[1].value).toBeCloseTo(Math.SQRT2, 14);
		const half = solved('2x=1').quantities;
		expect(half?.map((q) => [q.text, q.exact, q.fraction])).toEqual([['1/2', true, '1/2']]);
	});

	it('aucune solution, une inéquation : pas de solutions rangées', () => {
		expect(solved('x^2=-1').quantities).toBeUndefined();
		expect(solved('x^2>1').quantities).toBeUndefined();
	});
});
