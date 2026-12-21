/**
 * Le Polonais masqué : le pack des fractions (6e, CM2 pour la comparaison à 1). Décisions de
 * David D27 et D28 du journal docs/archive/wip/qui-est-ce-progress.md.
 *
 * Une carte est un NUMÉRO : son rang dans `FRACTION_CARDS`, qui liste toutes les fractions
 * num/den de dénominateur 2 à 10 et de valeur au plus 3 (6/2 compris). Les réponses se calculent
 * en entiers, sans nombre à virgule.
 */

import { GRID_SIZE } from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

export interface Fraction {
	num: number;
	den: number;
}

export type FractionThreshold = '1/2' | '1' | '2';
export type FractionDenominator = 2 | 3 | 4 | 5 | 10;

export type FractionQuestion =
	| { kind: 'frac_greater_than'; threshold: FractionThreshold }
	| { kind: 'frac_integer' }
	| { kind: 'frac_between_1_2' }
	| { kind: 'frac_denominator'; den: FractionDenominator }
	| { kind: 'frac_numerator_even' }
	| { kind: 'frac_simplifiable' };

// ============================================================================
// Constantes
// ============================================================================

const MIN_DEN = 2;
const MAX_DEN = 10;
/** Valeur la plus grande d'une carte : num ≤ MAX_VALUE × den. */
const MAX_VALUE = 3;

const THRESHOLDS: readonly FractionThreshold[] = ['1/2', '1', '2'];
const DENOMINATORS: readonly FractionDenominator[] = [2, 3, 4, 5, 10];

/** Toutes les fractions du pack, par dénominateur puis numérateur croissants. */
export const FRACTION_CARDS: readonly Fraction[] = Array.from(
	{ length: MAX_DEN - MIN_DEN + 1 },
	(_, i) => i + MIN_DEN
).flatMap((den) => Array.from({ length: MAX_VALUE * den }, (_, j) => ({ num: j + 1, den })));

/** Les questions du pack, dans l'ordre où la liste les montre (D28). */
export const FRACTION_QUESTIONS: readonly FractionQuestion[] = [
	...THRESHOLDS.map((threshold): FractionQuestion => ({ kind: 'frac_greater_than', threshold })),
	{ kind: 'frac_integer' },
	{ kind: 'frac_between_1_2' },
	...DENOMINATORS.map((den): FractionQuestion => ({ kind: 'frac_denominator', den })),
	{ kind: 'frac_numerator_even' },
	{ kind: 'frac_simplifiable' }
];

// ============================================================================
// Fonctions
// ============================================================================

function gcd(a: number, b: number): number {
	return b === 0 ? a : gcd(b, a % b);
}

export function isFractionCard(card: number): boolean {
	return Number.isInteger(card) && card >= 0 && card < FRACTION_CARDS.length;
}

/** La fraction d'une carte du pack. */
export function fractionOf(card: number): Fraction {
	if (!isFractionCard(card)) throw new Error(`Carte inconnue du pack des fractions : ${card}`);
	return FRACTION_CARDS[card];
}

/** Le numéro de la carte num/den. */
export function fractionCard(num: number, den: number): number {
	const card = FRACTION_CARDS.findIndex((f) => f.num === num && f.den === den);
	if (card < 0) throw new Error(`${num}/${den} n'est pas une carte du pack des fractions.`);
	return card;
}

export function fractionLabel(card: number): string {
	const { num, den } = fractionOf(card);
	return `${num}/${den}`;
}

export function isFractionQuestion(question: { kind: string }): question is FractionQuestion {
	return question.kind.startsWith('frac_');
}

/** num/den > seuil, en entiers. */
function greaterThan({ num, den }: Fraction, threshold: FractionThreshold): boolean {
	switch (threshold) {
		case '1/2':
			return 2 * num > den;
		case '1':
			return num > den;
		case '2':
			return num > 2 * den;
	}
}

export function answerFractionQuestion(card: number, question: FractionQuestion): boolean {
	const f = fractionOf(card);
	switch (question.kind) {
		case 'frac_greater_than':
			return greaterThan(f, question.threshold);
		case 'frac_integer':
			return f.num % f.den === 0;
		case 'frac_between_1_2':
			return f.num > f.den && f.num < 2 * f.den;
		case 'frac_denominator':
			return f.den === question.den;
		case 'frac_numerator_even':
			return f.num % 2 === 0;
		case 'frac_simplifiable':
			return gcd(f.num, f.den) > 1;
	}
}

export function fractionQuestionText(question: FractionQuestion): string {
	switch (question.kind) {
		case 'frac_greater_than':
			return `Ta fraction est-elle plus grande que ${question.threshold} ?`;
		case 'frac_integer':
			return 'Ta fraction est-elle égale à un nombre entier ?';
		case 'frac_between_1_2':
			return 'Ta fraction est-elle plus grande que 1 et plus petite que 2 ?';
		case 'frac_denominator':
			return `Son dénominateur est-il ${question.den} ?`;
		case 'frac_numerator_even':
			return 'Son numérateur est-il pair ?';
		case 'frac_simplifiable':
			return 'Peut-on simplifier ta fraction ?';
	}
}

export function fractionQuestionFact(card: number, question: FractionQuestion): string {
	const label = fractionLabel(card);
	const yes = answerFractionQuestion(card, question);
	const is = yes ? 'est' : 'n’est pas';
	switch (question.kind) {
		case 'frac_greater_than':
			return `${label} ${is} plus grande que ${question.threshold}`;
		case 'frac_integer':
			return `${label} ${is} égale à un nombre entier`;
		case 'frac_between_1_2':
			return yes
				? `${label} est plus grande que 1 et plus petite que 2`
				: `${label} n’est pas à la fois plus grande que 1 et plus petite que 2`;
		case 'frac_denominator':
			return `le dénominateur de ${label} ${is} ${question.den}`;
		case 'frac_numerator_even':
			return `le numérateur de ${label} ${is} pair`;
		case 'frac_simplifiable':
			return yes ? `${label} peut se simplifier` : `${label} ne peut pas se simplifier`;
	}
}

export function fractionQuestionKey(question: FractionQuestion): string {
	switch (question.kind) {
		case 'frac_greater_than':
			return `frac_greater_than:${question.threshold}`;
		case 'frac_denominator':
			return `frac_denominator:${question.den}`;
		default:
			return question.kind;
	}
}

/** Les réponses d'une carte à toutes les questions : deux cartes de même signature sont inséparables. */
function signature(card: number): string {
	return FRACTION_QUESTIONS.map((q) => (answerFractionQuestion(card, q) ? '1' : '0')).join('');
}

/**
 * 24 cartes, rangées par valeur croissante. Jamais deux fractions de même valeur (D27), ni deux
 * cartes qu'aucune question ne départage : on peut toujours finir par une question.
 */
export function drawFractionGrid(rng: () => number): number[] {
	const pool = FRACTION_CARDS.map((_, i) => i);
	const chosen: number[] = [];
	const signatures = new Set<string>();
	for (let i = 0; i < pool.length && chosen.length < GRID_SIZE; i++) {
		const j = i + Math.floor(rng() * (pool.length - i));
		[pool[i], pool[j]] = [pool[j], pool[i]];
		const card = pool[i];
		const f = FRACTION_CARDS[card];
		const sameValue = chosen.some(
			(c) => FRACTION_CARDS[c].num * f.den === f.num * FRACTION_CARDS[c].den
		);
		const sig = signature(card);
		if (sameValue || signatures.has(sig)) continue;
		chosen.push(card);
		signatures.add(sig);
	}
	if (chosen.length < GRID_SIZE)
		throw new Error('Pas assez de fractions séparables pour une grille.');
	return chosen.sort((a, b) => {
		const x = FRACTION_CARDS[a];
		const y = FRACTION_CARDS[b];
		return x.num * y.den - y.num * x.den;
	});
}
