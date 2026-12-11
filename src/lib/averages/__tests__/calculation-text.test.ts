import { describe, expect, it } from 'vitest';
import type { Grade } from '../averages.ts';
import { calculationText, formatDelta, requiredText } from '../calculation-text.ts';

// Constantes

const EXAMPLE: Grade[] = [
	{ score: 4, outOf: 10, coefficient: 1 },
	{ score: 30, outOf: 40, coefficient: 1 }
];

const WITH_COEFFICIENT: Grade[] = [
	{ score: 15, outOf: 20, coefficient: 1 },
	{ score: 8, outOf: 20, coefficient: 3 }
];

describe('calculationText', () => {
	it('A : les notes ramenées sur 20, puis divisées par leur nombre', () => {
		expect(calculationText('scaled', EXAMPLE)).toEqual({
			expression: '(8 + 15) ÷ 2',
			result: '= 11,5'
		});
	});

	it('C : les points obtenus sur les points possibles', () => {
		expect(calculationText('points', EXAMPLE)).toEqual({
			expression: '(4 + 30) ÷ (10 + 40) × 20',
			result: '= 13,6'
		});
	});

	it('B sans coefficient : divisé par le nombre de notes', () => {
		expect(calculationText('weighted', EXAMPLE)?.expression).toBe('(8 + 15) ÷ 2');
	});

	it('B et C avec coefficients : les coefficients apparaissent', () => {
		expect(calculationText('weighted', WITH_COEFFICIENT)).toEqual({
			expression: '(15 + 3 × 8) ÷ (1 + 3)',
			result: '= 9,75'
		});
		expect(calculationText('points', WITH_COEFFICIENT)?.expression).toBe(
			'(15 + 3 × 8) ÷ (20 + 3 × 20) × 20'
		);
	});

	it('résultat arrondi : ≈', () => {
		const grades: Grade[] = [15, 14, 8].map((score) => ({ score, outOf: 20, coefficient: 1 }));
		expect(calculationText('scaled', grades)?.result).toBe('≈ 12,33');
	});

	it('une seule note : pas de parenthèses', () => {
		expect(calculationText('points', [{ score: 7, outOf: 10, coefficient: 1 }])).toEqual({
			expression: '7 ÷ 10 × 20',
			result: '= 14'
		});
	});

	it('pas de moyenne : null', () => {
		expect(calculationText('scaled', [])).toBeNull();
		expect(calculationText('weighted', [{ score: 7, outOf: 10, coefficient: 0 }])).toBeNull();
	});
});

describe('requiredText', () => {
	it('écrit la note nécessaire, arrondie par excès', () => {
		expect(requiredText({ kind: 'needed', score: 16.661 }, 20)).toBe('Il faut 16,67 / 20');
		expect(requiredText({ kind: 'impossible', score: 23 }, 20)).toBe(
			'Impossible en un seul devoir : il faudrait 23 / 20'
		);
		expect(requiredText({ kind: 'reached' }, 20)).toBe('Déjà acquis, même avec 0');
		// L'arrondi par excès ne dépasse pas le barème
		expect(requiredText({ kind: 'needed', score: 0.504 }, 0.5)).toBe('Il faut 0,5 / 0,5');
		expect(requiredText({ kind: 'noEffect' }, 20)).toMatch(/coefficient 0/);
	});
});

describe('formatDelta', () => {
	it('signe l’écart, avec le vrai signe moins', () => {
		expect(formatDelta(0.8)).toBe('+0,8');
		expect(formatDelta(-0.7)).toBe('−0,7');
		expect(formatDelta(0.001)).toBe('inchangée');
	});
});
