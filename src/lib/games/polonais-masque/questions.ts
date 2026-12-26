/**
 * Le Polonais masqué : les questions fermées. Celles du pack des entiers de 2 à 99 (CM2, 6e)
 * sont ici ; celles des fractions dans `fractions.ts`, des figures dans `figures.ts`, des courbes dans `curves.ts`. Le genre (`kind`) d'une question dit à
 * quel pack elle appartient, donc comment lire la carte (valeur, ou rang d'une fraction).
 *
 * Une question se choisit dans une liste, jamais en texte libre (D5 du journal
 * docs/archive/wip/qui-est-ce-progress.md). « Premier » n'y est pas : c'est une notion de 5e.
 */

import {
	answerCurveQuestion,
	CURVE_QUESTIONS,
	curveQuestionFact,
	curveQuestionKey,
	curveQuestionText,
	isCurveQuestion,
	type CurveQuestion
} from './curves.ts';
import {
	answerFigureQuestion,
	FIGURE_QUESTIONS,
	figureQuestionFact,
	figureQuestionKey,
	figureQuestionText,
	isFigureQuestion,
	type FigureQuestion
} from './figures.ts';
import {
	answerFractionQuestion,
	FRACTION_QUESTIONS,
	fractionQuestionFact,
	fractionQuestionKey,
	fractionQuestionText,
	isFractionQuestion,
	type FractionQuestion
} from './fractions.ts';
import { DEFAULT_PACK, type PackId } from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

export type Divisor = 3 | 4 | 5 | 9 | 10;
export type Digit = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9;

export type IntegerQuestion =
	| { kind: 'even' }
	| { kind: 'multiple_of'; divisor: Divisor }
	| { kind: 'greater_than'; threshold: number }
	| { kind: 'units_digit'; digit: Digit }
	| { kind: 'tens_digit'; digit: Digit };

export type Question = IntegerQuestion | FractionQuestion | FigureQuestion | CurveQuestion;

// ============================================================================
// Constantes
// ============================================================================

const DIVISORS: readonly Divisor[] = [3, 4, 5, 9, 10];
const DIGITS: readonly Digit[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
const THRESHOLDS: readonly number[] = [10, 20, 30, 40, 50, 60, 70, 80, 90];

/** Toutes les questions du pack 2-99, dans l'ordre où la liste les montre. */
export const QUESTIONS_2_99: readonly IntegerQuestion[] = [
	{ kind: 'even' },
	...DIVISORS.map((divisor): IntegerQuestion => ({ kind: 'multiple_of', divisor })),
	...THRESHOLDS.map((threshold): IntegerQuestion => ({ kind: 'greater_than', threshold })),
	...DIGITS.map((digit): IntegerQuestion => ({ kind: 'units_digit', digit })),
	...DIGITS.map((digit): IntegerQuestion => ({ kind: 'tens_digit', digit }))
];

// ============================================================================
// Fonctions
// ============================================================================

const PACK_QUESTIONS: Record<PackId, readonly Question[]> = {
	'entiers-2-99': QUESTIONS_2_99,
	fractions: FRACTION_QUESTIONS,
	figures: FIGURE_QUESTIONS,
	courbes: CURVE_QUESTIONS
};

/** La liste des questions d'un pack. */
export function questionsOf(pack: PackId): readonly Question[] {
	return PACK_QUESTIONS[pack];
}

/** La vraie réponse à la question pour la carte n. */
export function answerQuestion(n: number, question: Question): boolean {
	if (isFractionQuestion(question)) return answerFractionQuestion(n, question);
	if (isFigureQuestion(question)) return answerFigureQuestion(n, question);
	if (isCurveQuestion(question)) return answerCurveQuestion(n, question);
	switch (question.kind) {
		case 'even':
			return n % 2 === 0;
		case 'multiple_of':
			return n % question.divisor === 0;
		case 'greater_than':
			return n > question.threshold;
		case 'units_digit':
			return n % 10 === question.digit;
		case 'tens_digit':
			return Math.floor(n / 10) % 10 === question.digit;
	}
}

/** La question telle que l'élève la lit. */
export function questionText(question: Question): string {
	if (isFractionQuestion(question)) return fractionQuestionText(question);
	if (isFigureQuestion(question)) return figureQuestionText(question);
	if (isCurveQuestion(question)) return curveQuestionText(question);
	switch (question.kind) {
		case 'even':
			return 'Ton nombre est-il pair ?';
		case 'multiple_of':
			return `Ton nombre est-il un multiple de ${question.divisor} ?`;
		case 'greater_than':
			return `Ton nombre est-il plus grand que ${question.threshold} ?`;
		case 'units_digit':
			return `Son chiffre des unités est-il ${question.digit} ?`;
		case 'tens_digit':
			return `Son chiffre des dizaines est-il ${question.digit} ?`;
	}
}

/** Ce qui est vrai pour n, en clair : sert à corriger une réponse fausse et au bilan de fin. */
export function questionFact(n: number, question: Question): string {
	if (isFractionQuestion(question)) return fractionQuestionFact(n, question);
	if (isFigureQuestion(question)) return figureQuestionFact(n, question);
	if (isCurveQuestion(question)) return curveQuestionFact(n, question);
	const yes = answerQuestion(n, question);
	const is = yes ? 'est' : 'n’est pas';
	switch (question.kind) {
		case 'even':
			return `${n} ${is} pair`;
		case 'multiple_of':
			return `${n} ${is} un multiple de ${question.divisor}`;
		case 'greater_than':
			return `${n} ${is} plus grand que ${question.threshold}`;
		case 'units_digit':
			return `le chiffre des unités de ${n} ${is} ${question.digit}`;
		case 'tens_digit':
			return `le chiffre des dizaines de ${n} ${is} ${question.digit}`;
	}
}

/** Clé texte d'une question (valeur d'une liste à choix, sauvegarde). */
export function questionKey(question: Question): string {
	if (isFractionQuestion(question)) return fractionQuestionKey(question);
	if (isFigureQuestion(question)) return figureQuestionKey(question);
	if (isCurveQuestion(question)) return curveQuestionKey(question);
	switch (question.kind) {
		case 'even':
			return 'even';
		case 'multiple_of':
			return `multiple_of:${question.divisor}`;
		case 'greater_than':
			return `greater_than:${question.threshold}`;
		case 'units_digit':
			return `units_digit:${question.digit}`;
		case 'tens_digit':
			return `tens_digit:${question.digit}`;
	}
}

/** La question de la liste du pack qui porte cette clé, ou undefined (autre pack compris). */
export function questionFromKey(key: string, pack: PackId = DEFAULT_PACK): Question | undefined {
	return questionsOf(pack).find((question) => questionKey(question) === key);
}
