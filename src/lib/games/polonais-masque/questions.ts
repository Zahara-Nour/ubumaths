/**
 * Le Polonais masqué : les questions fermées du pack des entiers de 2 à 99 (CM2, 6e).
 *
 * Une question se choisit dans une liste, jamais en texte libre (D5 du journal
 * docs/wip/qui-est-ce-progress.md). « Premier » n'y est pas : c'est une notion de 5e.
 */

// ============================================================================
// Types
// ============================================================================

export type Divisor = 3 | 4 | 5 | 9 | 10;
export type Digit = 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9;

export type Question =
	| { kind: 'even' }
	| { kind: 'multiple_of'; divisor: Divisor }
	| { kind: 'greater_than'; threshold: number }
	| { kind: 'units_digit'; digit: Digit }
	| { kind: 'tens_digit'; digit: Digit };

// ============================================================================
// Constantes
// ============================================================================

const DIVISORS: readonly Divisor[] = [3, 4, 5, 9, 10];
const DIGITS: readonly Digit[] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
const THRESHOLDS: readonly number[] = [10, 20, 30, 40, 50, 60, 70, 80, 90];

/** Toutes les questions du pack 2-99, dans l'ordre où la liste les montre. */
export const QUESTIONS_2_99: readonly Question[] = [
	{ kind: 'even' },
	...DIVISORS.map((divisor): Question => ({ kind: 'multiple_of', divisor })),
	...THRESHOLDS.map((threshold): Question => ({ kind: 'greater_than', threshold })),
	...DIGITS.map((digit): Question => ({ kind: 'units_digit', digit })),
	...DIGITS.map((digit): Question => ({ kind: 'tens_digit', digit }))
];

// ============================================================================
// Fonctions
// ============================================================================

/** La vraie réponse à la question pour le nombre n. */
export function answerQuestion(n: number, question: Question): boolean {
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
