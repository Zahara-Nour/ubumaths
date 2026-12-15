/**
 * `.résoudre ÉQ1 et ÉQ2` : les systèmes de deux équations du premier degré à
 * deux inconnues — K9b du chantier `calculatrice` (phase 0 validée par David
 * le 2026-12-06 : Q-K9b-1 (a) « et » et `;`, Q-K9b-3 (a) l'écriture du lycée
 * pour une infinité de solutions, Q-K9b-4 (a) refus hors premier degré).
 *
 * Le solveur est au registre : l'Atelier et la calculatrice reçoivent la même
 * réponse, un ensemble de couples `S = {(x ; y)}`.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import type { ReplExecutionResult } from '../types';
import type { CalculationContext } from '../../core/calculation-context';
import { parse } from '../../core/pipeline';
import type { MathNode } from '../../../types';

function solved(line: string, context?: CalculationContext): ReplExecutionResult {
	const result = new WebReplEngine().executeTyped(`.solve ${line}`, context);
	expect(result.error?.message, line).toBeUndefined();
	expect(result.success, line).toBe(true);
	return result;
}

function refusal(line: string): string | undefined {
	const result = new WebReplEngine().executeTyped(`.solve ${line}`);
	expect(result.success, line).toBe(false);
	return result.error?.message;
}

function ast(text: string): MathNode {
	const read = parse(text).ast;
	if (read === undefined) throw new Error(`illisible : ${text}`);
	return read;
}

/** Le couple exact, écrit comme l'ensemble du registre. */
function couple(x: string, y: string): string {
	return `S = \\left\\{ \\left( ${x} \\,;\\, ${y} \\right) \\right\\}`;
}

describe('K9b-N1 — un couple solution', () => {
	it('2x + y = 5 et x − y = 1 → S = {(2 ; 1)}', () => {
		const result = solved('2x + y = 5 et x - y = 1');
		expect(result.answer).toBe(couple('2', '1'));
		expect(result.output.split('\n').pop()).toBe('S = {(2 ; 1)}');
	});

	it('« ; » sépare aussi les deux équations', () => {
		expect(solved('2x + y = 5 ; x - y = 1').answer).toBe(couple('2', '1'));
		expect(solved('2x+y=5;x-y=1').answer).toBe(couple('2', '1'));
	});

	it('les deux coordonnées sont rangées (x puis y), exactes', () => {
		const quantities = solved('2x + y = 5 et x - y = 1').quantities;
		expect(quantities?.map((q) => [q.id, q.label, q.value, q.text, q.exact])).toEqual([
			['solution1', 'x', 2, '2', true],
			['solution2', 'y', 1, '1', true]
		]);
	});
});

describe('K9b-N2 — une solution non décimale reste exacte', () => {
	it('x + y = 2 et x − 2y = 3 → S = {(7/3 ; −1/3)}', () => {
		const result = solved('x + y = 2 et x - 2y = 3');
		expect(result.answer).toBe(couple('\\dfrac{7}{3}', '-\\dfrac{1}{3}'));
		expect(result.output.split('\n').pop()).toBe('S = {(7/3 ; -1/3)}');
	});

	it('les coordonnées rangées portent leur fraction et leur pleine précision', () => {
		const quantities = solved('x + y = 2 et x - 2y = 3').quantities ?? [];
		expect(quantities.map((q) => [q.id, q.label, q.text, q.exact, q.fraction])).toEqual([
			['solution1', 'x', '7/3', true, '7/3'],
			['solution2', 'y', '-1/3', true, '-1/3']
		]);
		expect(quantities[0].value).toBeCloseTo(7 / 3, 14);
		expect(quantities[1].value).toBeCloseTo(-1 / 3, 14);
	});

	it('la valeur approchée du couple, pour le bouton ≈', () => {
		const result = solved('x + y = 2 et x - 2y = 3');
		expect(result.approximateLatex).toBe(
			'S \\approx \\left\\{ \\left( 2{,}3333 \\,;\\, -0{,}3333 \\right) \\right\\}'
		);
		// Un couple déjà entier : rien à approcher
		expect(solved('2x + y = 5 et x - y = 1').approximateLatex).toBeUndefined();
	});
});

describe('K9b-N3 — inconnues des deux côtés, parenthèses, fractions, décimaux, racines', () => {
	it('y = 2x − 3 et y = −x + 6 → S = {(3 ; 3)}', () => {
		expect(solved('y = 2x - 3 et y = -x + 6').answer).toBe(couple('3', '3'));
	});

	it('2(x + y) = 3 et x = y/2 → S = {(1/2 ; 1)}', () => {
		expect(solved('2(x + y) = 3 et x = y/2').answer).toBe(couple('\\dfrac{1}{2}', '1'));
	});

	it('des décimaux tapés : la réponse en décimaux', () => {
		const result = solved('x + y = 1,5 et x - y = 0,5');
		expect(result.answer).toBe(couple('1', '0{,}5'));
		// Déjà écrit en décimaux : le bouton ≈ ne redirait que la même chose
		expect(result.approximateLatex).toBeUndefined();
	});

	it('√2·x + y = 1 et x − y = 0 : la valeur exacte, avec √2', () => {
		const result = solved('\\sqrt{2}x + y = 1 et x - y = 0');
		expect(result.answer).toContain('\\sqrt{2}');
		expect(result.answer).not.toContain('\\approx');
		const quantities = result.quantities ?? [];
		expect(quantities.map((q) => q.exact)).toEqual([true, true]);
		expect(quantities[0].value).toBeCloseTo(Math.SQRT2 - 1, 12);
		expect(quantities[1].value).toBeCloseTo(Math.SQRT2 - 1, 12);
	});
});

describe('K9b-N4 — les inconnues sont les deux lettres libres', () => {
	it('une lettre qui a une valeur dans le contexte est un nombre (a = 5)', () => {
		const context: CalculationContext = {
			values: new Map([['a', ast('5')]]),
			functions: {},
			names: new Map([['a', 'value']])
		};
		// 5x + y = 1 et x − y = 2 : x = 1/2, y = −3/2
		expect(solved('ax + y = 1 et x - y = 2', context).answer).toBe(
			couple('\\dfrac{1}{2}', '-\\dfrac{3}{2}')
		);
	});

	it('d’autres lettres que x et y : la réponse dit l’ordre du couple', () => {
		const result = solved('a + b = 3 et a - b = 1');
		expect(result.answer).toBe(
			`\\text{Couples } \\left( a \\,;\\, b \\right) : ${couple('2', '1')}`
		);
		expect(result.output.split('\n').pop()).toBe('Couples (a ; b) : S = {(2 ; 1)}');
		expect(result.quantities?.map((q) => [q.id, q.label])).toEqual([
			['solution1', 'a'],
			['solution2', 'b']
		]);
	});

	it('l’ordre est alphabétique, quel que soit l’ordre d’écriture', () => {
		// t = 1, s = 2 → (s ; t) = (2 ; 1)
		expect(solved('t = 1 et s + t = 3').answer).toBe(
			`\\text{Couples } \\left( s \\,;\\, t \\right) : ${couple('2', '1')}`
		);
	});

	it('e et π ne sont pas des inconnues', () => {
		expect(solved('x + y = \\pi et x - y = \\pi').answer).toBe(couple('\\pi', '0'));
	});
});

describe('K9b-L1 à L3 — aucune solution, une infinité, une équation à une inconnue', () => {
	it('x + y = 1 et x + y = 2 → S = ∅', () => {
		const result = solved('x + y = 1 et x + y = 2');
		expect(result.answer).toBe('S = \\emptyset');
		expect(result.output.split('\n').pop()).toBe('S = ∅');
		expect(result.quantities).toBeUndefined();
	});

	it('x + y = 1 et 2x + 2y = 2 → S = {(x ; 1 − x), x ∈ ℝ}', () => {
		const result = solved('x + y = 1 et 2x + 2y = 2');
		expect(result.answer).toBe(
			'S = \\left\\{ \\left( x \\,;\\, 1 - x \\right),\\; x \\in \\mathbb{R} \\right\\}'
		);
		expect(result.output.split('\n').pop()).toBe('S = {(x ; 1-x), x ∈ ℝ}');
		expect(result.quantities).toBeUndefined();
	});

	it('une infinité, y = 2x − 3 écrit deux fois', () => {
		expect(solved('y = 2x - 3 et 2y = 4x - 6').answer).toBe(
			'S = \\left\\{ \\left( x \\,;\\, 2 x - 3 \\right),\\; x \\in \\mathbb{R} \\right\\}'
		);
	});

	it('y ne s’écrit pas en fonction de x : S = {(1 ; y), y ∈ ℝ}', () => {
		expect(solved('x + 0y = 1 et 2x = 2').answer).toBe(
			'S = \\left\\{ \\left( 1 \\,;\\, y \\right),\\; y \\in \\mathbb{R} \\right\\}'
		);
	});

	it('x = 2 et x + y = 5 → S = {(2 ; 3)}', () => {
		expect(solved('x = 2 et x + y = 5').answer).toBe(couple('2', '3'));
	});
});

describe('K9b-E — les refus', () => {
	const NOT_LINEAR = 'Je ne résous que les systèmes du premier degré (sans x², ni xy).';
	const TWO_BY_TWO = 'Je ne résous que les systèmes de deux équations à deux inconnues.';

	it.each([['x + y = 5 et xy = 6'], ['x^2 + y = 1 et x - y = 0'], ['1/x + y = 2 et x - y = 0']])(
		'pas du premier degré : %s',
		(line) => {
			expect(refusal(line)).toBe(NOT_LINEAR);
		}
	);

	it.each([['x + y = 1 et x - y = 0 et x + 2y = 3'], ['x + y + z = 1 et x - y = 0']])(
		'trois équations ou trois inconnues : %s',
		(line) => {
			expect(refusal(line)).toBe(TWO_BY_TWO);
		}
	);

	it('une inéquation dans le système', () => {
		expect(refusal('x + y < 3 et x - y = 1')).toBe(
			"Les systèmes d'inéquations ne sont pas encore pris en charge."
		);
	});

	it('un intervalle avec un système', () => {
		expect(refusal('x + y = 1 et x - y = 0 dans [0 ; 1]')).toBe(
			"Pas d'intervalle pour un système."
		);
	});

	it('la même inconnue seule dans les deux équations', () => {
		expect(refusal('x = 2 et 2x = 4')).toBe('Une seule inconnue : écris une seule équation.');
	});
});

describe('aucune régression sur une équation seule', () => {
	it('une équation, la variable après « ; », un intervalle, « pour »', () => {
		expect(solved('2x+1=5').answer).toBe('S = \\left\\{ 2 \\right\\}');
		expect(solved('3 = 2t ; t').answer).toBe('S = \\left\\{ \\dfrac{3}{2} \\right\\}');
		expect(solved('2 t = 3 pour t').answer).toBe('S = \\left\\{ \\dfrac{3}{2} \\right\\}');
		expect(solved('cos(x)=1/2 dans [0;2\\pi]').answer).toBe(
			'S = \\left\\{ \\dfrac{\\pi}{3} \\,;\\, \\dfrac{5 \\pi}{3} \\right\\}'
		);
		expect(solved('x^2=2 dans [0;+\\infty[').answer).toBe('S = \\left\\{ \\sqrt{2} \\right\\}');
	});
});
