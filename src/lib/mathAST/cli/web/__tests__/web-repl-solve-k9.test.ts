/**
 * `.résoudre` pour l'application Résoudre de la calculatrice — K9a du chantier
 * `calculatrice` (phase 0 validée par David le 2026-12-06, K9-L2).
 *
 * - Défaut 3 de la sonde : `ln(x) > 2` répondait le seuil « x > e² ≈ 7,39 »,
 *   pas l'ensemble du lycée `S = ]e² ; +∞[` (l'exemple de la décision 20).
 *   Le seuil `n > … ≈ …` reste celui des suites (décision du 2026-10-09).
 * - V197 : une valeur interdite seulement approchée s'écrivait à 16 chiffres ;
 *   `S ≈` à 4 décimales, comme les racines approchées (V190, C10a).
 * - Les solutions rangées (`quantities`, C10a-N4) aussi avec `dans [a ; b]`
 *   quand l'ensemble restreint est fini.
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

describe('K9-L2 — inéquations ln / exp : l’ensemble, pas le seuil', () => {
	it.each([
		['ln(x)>2', 'S = ]\\exponentialE^2 ; +\\infty['],
		['ln(x)>=2', 'S = [\\exponentialE^2 ; +\\infty['],
		['ln(x)<2', 'S = ]0 ; \\exponentialE^2['],
		['ln(x)<=1', 'S = ]0 ; \\exponentialE]'],
		['exp(x)>2', 'S = ]\\ln\\left( 2 \\right) ; +\\infty['],
		['exp(x)>=2', 'S = [\\ln\\left( 2 \\right) ; +\\infty['],
		['exp(x)<2', 'S = ]-\\infty ; \\ln\\left( 2 \\right)['],
		['exp(x)<=2', 'S = ]-\\infty ; \\ln\\left( 2 \\right)]'],
		['exp(x)<-1', 'S = \\emptyset'],
		['exp(x)>-1', 'S = \\mathbb{R}']
	])('%s → %s', (line, answer) => {
		expect(solved(line).answer).toBe(answer);
	});

	it('le texte dit le même ensemble, sans « ≈ »', () => {
		const result = solved('ln(x)>2');
		expect(result.output.split('\n').pop()).toBe('S = ]e^2 ; +∞[');
		expect(solved('exp(x)>2').output).not.toContain('≈');
	});

	it('le seuil d’une suite garde son écriture (décision du 2026-10-09)', () => {
		expect(solved('0.8^n<0.1').answer).toBe(
			'n > \\dfrac{\\ln\\left( 0{,}1 \\right)}{\\ln\\left( 0{,}8 \\right)} \\approx 10{,}32'
		);
	});

	it('les équations ne changent pas', () => {
		expect(solved('ln(x)=2').answer).toBe('S = \\left\\{ \\exponentialE^2 \\right\\}');
		expect(solved('exp(x)=2').answer).toBe('S = \\left\\{ \\ln\\left( 2 \\right) \\right\\}');
	});
});

describe('V197 — valeur interdite seulement approchée : S ≈ à 4 décimales', () => {
	it.each([
		['1/(x^3-3x+1)>0', 'S \\approx ]-1{,}8794 ; 0{,}3473[ \\cup ]1{,}5321 ; +\\infty['],
		['1/(x^3-3x+1)<=0', 'S \\approx ]-\\infty ; -1{,}8794[ \\cup ]0{,}3473 ; 1{,}5321['],
		[
			'(x^3-3x+1)/(x^3-3x+1)>0',
			'S \\approx \\mathbb{R} \\setminus \\left\\{ -1{,}8794 \\,;\\, 0{,}3473 \\,;\\, 1{,}5321 \\right\\}'
		],
		['1/(x^3-3x+1)>0 dans [0;1]', 'S \\approx [0 ; 0{,}3473[']
	])('%s → %s', (line, answer) => {
		expect(solved(line).answer).toBe(answer);
	});

	it('le texte aussi : S ≈, sans 16 chiffres', () => {
		const output = solved('1/(x^3-3x+1)>0').output;
		expect(output).toContain('S ≈ ');
		expect(output).not.toMatch(/\d{6,}/);
	});

	it('une valeur interdite exacte reste exacte', () => {
		expect(solved('1/(x-2)>0').answer).toBe('S = ]2 ; +\\infty[');
		expect(solved('1/(x^2-2)>0').answer).toBe(
			'S = ]-\\infty ; -\\sqrt{2}[ \\cup ]\\sqrt{2} ; +\\infty['
		);
	});
});

describe('K9 — solutions rangées avec « dans » quand l’ensemble est fini', () => {
	it('cos(x)=1/2 dans [0;2π] : π/3 et 5π/3, exactes', () => {
		const result = solved('cos(x)=1/2 dans [0;2\\pi]');
		const quantities = result.quantities ?? [];
		expect(quantities.map((q) => [q.id, q.label, q.exact])).toEqual([
			['solution1', 'x₁', true],
			['solution2', 'x₂', true]
		]);
		expect(quantities[0].value).toBeCloseTo(Math.PI / 3, 12);
		expect(quantities[1].value).toBeCloseTo((5 * Math.PI) / 3, 12);
		expect(quantities[0].text).toMatch(/pi/);
		expect(quantities[0].fraction).toBeUndefined();
	});

	it('x^2=2 dans [0;+∞[ : √2', () => {
		const quantities = solved('x^2=2 dans [0;+\\infty[').quantities;
		expect(quantities?.map((q) => [q.id, q.text, q.exact])).toEqual([
			['solution1', 'sqrt(2)', true]
		]);
		expect(quantities?.[0].value).toBeCloseTo(Math.SQRT2, 14);
	});

	it('x·exp(x)=1 dans [-10;10] : une approchée', () => {
		const quantities = solved('x*exp(x)=1 dans [-10;10]').quantities;
		expect(quantities?.map((q) => [q.id, q.text, q.exact])).toEqual([
			['solution1', '0,5671', false]
		]);
		expect(quantities?.[0].value).toBeCloseTo(0.567143290409784, 10);
	});

	it('une fraction se range avec sa fraction', () => {
		expect(solved('2x=1 dans [0;1]').quantities?.map((q) => q.fraction)).toEqual(['1/2']);
	});

	it('l’answer ne change pas', () => {
		expect(solved('cos(x)=1/2 dans [0;2\\pi]').answer).toBe(
			'S = \\left\\{ \\dfrac{\\pi}{3} \\,;\\, \\dfrac{5 \\pi}{3} \\right\\}'
		);
		expect(solved('x*exp(x)=1 dans [-10;10]').answer).toBe(
			'S \\approx \\left\\{ 0{,}5671 \\right\\}'
		);
	});

	it('rien pour une inéquation, aucune solution, une famille, un paramètre', () => {
		expect(solved('x^2>1 dans [0;5]').quantities).toBeUndefined();
		expect(solved('x^2=-1 dans [0;5]').quantities).toBeUndefined();
		expect(solved('cos(x)=1/2').quantities).toBeUndefined();
		const parameter = new WebReplEngine().executeTyped('.solve a*exp(x)=x+2 dans [0;1]');
		expect(parameter.quantities).toBeUndefined();
	});
});
