import { describe, expect, it } from 'vitest';

import {
	drawFractionGrid,
	FRACTION_CARDS,
	FRACTION_QUESTIONS,
	fractionCard,
	fractionLabel,
	fractionOf,
	type FractionQuestion
} from './fractions.ts';
import { GRID_SIZE } from './grid.ts';
import { answerQuestion, questionFact, questionKey, questionText } from './questions.ts';

// Générateur pseudo-aléatoire déterministe (mulberry32) pour les tests
function seeded(seed: number): () => number {
	let a = seed;
	return () => {
		a = (a + 0x6d2b79f5) | 0;
		let t = Math.imul(a ^ (a >>> 15), 1 | a);
		t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
		return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
	};
}

function card(num: number, den: number): number {
	return fractionCard(num, den);
}

const GREATER_THAN_HALF: FractionQuestion = { kind: 'frac_greater_than', threshold: '1/2' };
const GREATER_THAN_ONE: FractionQuestion = { kind: 'frac_greater_than', threshold: '1' };
const GREATER_THAN_TWO: FractionQuestion = { kind: 'frac_greater_than', threshold: '2' };
const INTEGER: FractionQuestion = { kind: 'frac_integer' };
const BETWEEN: FractionQuestion = { kind: 'frac_between_1_2' };
const SIMPLIFIABLE: FractionQuestion = { kind: 'frac_simplifiable' };
const NUMERATOR_EVEN: FractionQuestion = { kind: 'frac_numerator_even' };

describe('les cartes du pack des fractions (D27)', () => {
	it('dénominateur de 2 à 10, numérateur au moins 1, valeur jusqu’à 3 comprise', () => {
		for (const { num, den } of FRACTION_CARDS) {
			expect(den).toBeGreaterThanOrEqual(2);
			expect(den).toBeLessThanOrEqual(10);
			expect(num).toBeGreaterThanOrEqual(1);
			expect(num).toBeLessThanOrEqual(3 * den);
		}
		// 3 × (2 + 3 + … + 10) écritures
		expect(FRACTION_CARDS).toHaveLength(162);
	});

	it('une carte est son rang dans la liste, et se relit', () => {
		expect(fractionOf(card(3, 4))).toEqual({ num: 3, den: 4 });
		expect(fractionLabel(card(7, 10))).toBe('7/10');
		expect(fractionLabel(card(6, 2))).toBe('6/2');
		expect(() => fractionCard(7, 1)).toThrow();
		expect(() => fractionCard(10, 3)).toThrow();
	});
});

describe('les questions du pack des fractions (D28)', () => {
	it('douze questions, chacune coupe l’ensemble des cartes', () => {
		expect(FRACTION_QUESTIONS).toHaveLength(12);
		const all = FRACTION_CARDS.map((_, i) => i);
		for (const question of FRACTION_QUESTIONS) {
			const yes = all.filter((c) => answerQuestion(c, question)).length;
			expect(yes, questionKey(question)).toBeGreaterThan(0);
			expect(yes, questionKey(question)).toBeLessThan(all.length);
		}
		expect(new Set(FRACTION_QUESTIONS.map(questionKey)).size).toBe(12);
	});

	it('« plus grande que » est strict', () => {
		expect(answerQuestion(card(1, 2), GREATER_THAN_HALF)).toBe(false);
		expect(answerQuestion(card(3, 4), GREATER_THAN_HALF)).toBe(true);
		expect(answerQuestion(card(2, 2), GREATER_THAN_ONE)).toBe(false);
		expect(answerQuestion(card(5, 3), GREATER_THAN_ONE)).toBe(true);
		expect(answerQuestion(card(4, 2), GREATER_THAN_TWO)).toBe(false);
		expect(answerQuestion(card(6, 2), GREATER_THAN_TWO)).toBe(true);
	});

	it('entier, entre 1 et 2, simplifiable, numérateur pair', () => {
		expect(answerQuestion(card(6, 2), INTEGER)).toBe(true);
		expect(answerQuestion(card(2, 2), INTEGER)).toBe(true);
		expect(answerQuestion(card(5, 3), INTEGER)).toBe(false);
		expect(answerQuestion(card(5, 3), BETWEEN)).toBe(true);
		expect(answerQuestion(card(4, 2), BETWEEN)).toBe(false);
		expect(answerQuestion(card(2, 2), BETWEEN)).toBe(false);
		expect(answerQuestion(card(6, 8), SIMPLIFIABLE)).toBe(true);
		expect(answerQuestion(card(5, 3), SIMPLIFIABLE)).toBe(false);
		expect(answerQuestion(card(6, 8), NUMERATOR_EVEN)).toBe(true);
		expect(answerQuestion(card(5, 3), NUMERATOR_EVEN)).toBe(false);
		expect(answerQuestion(card(7, 10), { kind: 'frac_denominator', den: 10 })).toBe(true);
		expect(answerQuestion(card(7, 10), { kind: 'frac_denominator', den: 5 })).toBe(false);
	});

	it('4/2 est à la fois un nombre entier et simplifiable (cas limite validé)', () => {
		expect(answerQuestion(card(4, 2), INTEGER)).toBe(true);
		expect(answerQuestion(card(4, 2), SIMPLIFIABLE)).toBe(true);
	});

	it('se lisent et se corrigent en clair', () => {
		expect(questionText(GREATER_THAN_HALF)).toBe('Ta fraction est-elle plus grande que 1/2 ?');
		expect(questionText(BETWEEN)).toBe(
			'Ta fraction est-elle plus grande que 1 et plus petite que 2 ?'
		);
		expect(questionText({ kind: 'frac_denominator', den: 4 })).toBe('Son dénominateur est-il 4 ?');
		expect(questionText(SIMPLIFIABLE)).toBe('Peut-on simplifier ta fraction ?');
		expect(questionFact(card(6, 8), SIMPLIFIABLE)).toBe('6/8 peut se simplifier');
		expect(questionFact(card(5, 3), SIMPLIFIABLE)).toBe('5/3 ne peut pas se simplifier');
		expect(questionFact(card(2, 2), GREATER_THAN_ONE)).toBe('2/2 n’est pas plus grande que 1');
		expect(questionFact(card(4, 2), BETWEEN)).toBe(
			'4/2 n’est pas à la fois plus grande que 1 et plus petite que 2'
		);
		expect(questionFact(card(7, 10), { kind: 'frac_denominator', den: 5 })).toBe(
			'le dénominateur de 7/10 n’est pas 5'
		);
	});
});

describe('drawFractionGrid', () => {
	it('24 cartes distinctes, jamais deux de même valeur ni que rien ne départage', () => {
		for (let seed = 1; seed <= 200; seed++) {
			const grid = drawFractionGrid(seeded(seed));
			expect(grid).toHaveLength(GRID_SIZE);
			expect(new Set(grid).size).toBe(GRID_SIZE);
			const values = grid.map((c) => fractionOf(c)).map(({ num, den }) => num / den);
			for (let i = 0; i < grid.length; i++) {
				for (let j = i + 1; j < grid.length; j++) {
					const a = fractionOf(grid[i]);
					const b = fractionOf(grid[j]);
					expect(a.num * b.den, `graine ${seed}`).not.toBe(b.num * a.den);
					const separated = FRACTION_QUESTIONS.some(
						(q) => answerQuestion(grid[i], q) !== answerQuestion(grid[j], q)
					);
					expect(
						separated,
						`graine ${seed} : ${fractionLabel(grid[i])}, ${fractionLabel(grid[j])}`
					).toBe(true);
				}
			}
			// rangées par valeur croissante
			expect(values).toEqual([...values].sort((x, y) => x - y));
		}
	});

	it('même graine, même grille', () => {
		expect(drawFractionGrid(seeded(7))).toEqual(drawFractionGrid(seeded(7)));
	});
});
