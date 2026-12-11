/**
 * Simulateur de moyennes : le calcul de chaque méthode, écrit avec les vrais nombres de
 * l'élève, pour qu'il voie d'où vient la différence (phase 0, point 2).
 *
 * @module averages/calculation-text
 */
import {
	computeAverage,
	formatGrade,
	onTwenty,
	roundUpHundredth,
	type AverageMethod,
	type Grade,
	type RequiredScore
} from './averages.ts';

// Types

export interface MethodInfo {
	method: AverageMethod;
	letter: string;
	title: string;
	/** La règle, en une phrase */
	rule: string;
	/** La couleur de sa droite et de sa pastille */
	color: string;
	/** Droite en pointillés : sans coefficients, B se confond avec A et ne doit pas la cacher */
	dashed: boolean;
}

export interface CalculationText {
	/** Le calcul, sans le résultat : « (8 + 15) ÷ 2 » */
	expression: string;
	/** « = 11,5 » ou « ≈ 12,33 » */
	result: string;
}

// Constantes

export const METHODS: MethodInfo[] = [
	{
		method: 'scaled',
		letter: 'A',
		title: 'Ramenées sur 20',
		rule: 'Chaque note est mise sur 20, puis on fait la moyenne simple.',
		color: 'var(--color-curve-1)',
		dashed: false
	},
	{
		method: 'weighted',
		letter: 'B',
		title: 'Sur 20, avec coefficients',
		rule: 'Chaque note est mise sur 20, puis compte autant de fois que son coefficient.',
		color: 'var(--color-curve-2)',
		dashed: true
	},
	{
		method: 'points',
		letter: 'C',
		title: 'Total des points',
		rule: 'Total des points obtenus ÷ total des points possibles, puis × 20.',
		color: 'var(--color-curve-3)',
		dashed: false
	}
];

// Functions

/** Un nombre arrondi à l'affichage : vrai quand il a plus de deux décimales */
function isRounded(value: number): boolean {
	return Math.abs(value * 100 - Math.round(value * 100)) > 1e-6;
}

/** « 3 × 8 », ou « 8 » quand le coefficient vaut 1 */
function times(coefficient: number, value: number): string {
	return coefficient === 1
		? formatGrade(value)
		: `${formatGrade(coefficient)} × ${formatGrade(value)}`;
}

/** Une somme entre parenthèses, sans parenthèses pour un seul terme */
function sum(terms: string[]): string {
	return terms.length === 1 ? terms[0] : `(${terms.join(' + ')})`;
}

/** Le calcul de la méthode ; null quand la moyenne n'existe pas */
export function calculationText(method: AverageMethod, grades: Grade[]): CalculationText | null {
	const average = computeAverage(method, grades);
	if (average === null) return null;

	let expression: string;
	let rounded: boolean;

	if (method === 'scaled') {
		const scaled = grades.map(onTwenty);
		expression = `${sum(scaled.map(formatGrade))} ÷ ${grades.length}`;
		rounded = scaled.some(isRounded);
	} else if (method === 'weighted') {
		const scaled = grades.map(onTwenty);
		const weights = grades.reduce((total, g) => total + g.coefficient, 0);
		const allOne = grades.every((g) => g.coefficient === 1);
		const numerator = sum(grades.map((g, i) => times(g.coefficient, scaled[i])));
		const denominator = allOne
			? formatGrade(weights)
			: sum(grades.map((g) => formatGrade(g.coefficient)));
		expression = `${numerator} ÷ ${denominator}`;
		rounded = scaled.some(isRounded);
	} else {
		const numerator = sum(grades.map((g) => times(g.coefficient, g.score)));
		const denominator = sum(grades.map((g) => times(g.coefficient, g.outOf)));
		expression = `${numerator} ÷ ${denominator} × 20`;
		rounded = false;
	}

	const approximate = rounded || isRounded(average);
	return { expression, result: `${approximate ? '≈' : '='} ${formatGrade(average)}` };
}

/** La phrase de la note nécessaire (phase 0, points 3 et 3 bis) */
export function requiredText(required: RequiredScore, outOf: number): string {
	const over = `/ ${formatGrade(outOf)}`;
	switch (required.kind) {
		case 'needed':
			// L'arrondi par excès ne dépasse jamais le barème (barème 0,5 : 0,504 → 0,5)
			return `Il faut ${formatGrade(Math.min(roundUpHundredth(required.score), outOf))} ${over}`;
		case 'impossible':
			return `Impossible en un seul devoir : il faudrait ${formatGrade(roundUpHundredth(required.score))} ${over}`;
		case 'reached':
			return 'Déjà acquis, même avec 0';
		case 'noEffect':
			return 'La nouvelle note ne change pas cette moyenne (coefficient 0)';
	}
}

/** Un écart de moyenne signé : « +0,8 », « −0,7 » (vrai signe moins), « inchangée » */
export function formatDelta(delta: number): string {
	if (Math.abs(delta) < 0.005) return 'inchangée';
	return `${delta > 0 ? '+' : '−'}${formatGrade(Math.abs(delta))}`;
}
