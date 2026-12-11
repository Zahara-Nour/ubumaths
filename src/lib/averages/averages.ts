/**
 * Simulateur de moyennes (`/moyennes`) : les calculs, sans rien d'affiché.
 *
 * Trois façons de calculer une moyenne (phase 0 validée le 2026-12-11, journal
 * `docs/archive/wip/simulateur-moyennes-progress.md`) :
 * - A, `scaled` : chaque note ramenée sur 20, puis moyenne simple (coefficients ignorés) ;
 * - B, `weighted` : chaque note ramenée sur 20, puis moyenne pondérée par les coefficients ;
 * - C, `points` : total des points obtenus ÷ total des points possibles × 20, chaque note
 *   comptée « coefficient » fois (sans coefficient différent de 1, c'est le total simple).
 *
 * Avec une nouvelle note x, chaque moyenne est une fonction affine de x : `averageLine` la
 * rend, `requiredScore` la résout pour une moyenne visée.
 *
 * @module averages/averages
 */

// Types

export type AverageMethod = 'scaled' | 'weighted' | 'points';

/** Une note valide : 0 ≤ score ≤ outOf, outOf > 0, coefficient ≥ 0 */
export interface Grade {
	score: number;
	outOf: number;
	coefficient: number;
}

/** Une ligne telle que l'élève l'a tapée */
export interface GradeRow {
	score: string;
	outOf: string;
	coefficient: string;
}

/** Une ligne de la page, avec sa clé d’affichage */
export type EditableRow = GradeRow & { id: number };

export type GradeField = keyof GradeRow;

export type ParsedRow =
	| { ok: true; grade: Grade }
	| { ok: false; field: GradeField; reason: string }
	/** Note pas encore tapée : la ligne est ignorée, sans erreur */
	| { ok: false; empty: true };

/** Le barème et le coefficient de la prochaine note */
export interface NextGrade {
	outOf: number;
	coefficient: number;
}

/** La moyenne en fonction de la prochaine note x : intercept + slope × x */
export interface AffineLine {
	intercept: number;
	slope: number;
	at: (x: number) => number;
}

export type RequiredScore =
	| { kind: 'needed'; score: number }
	/** Il faudrait `score`, plus que le barème */
	| { kind: 'impossible'; score: number }
	/** Même 0 suffit */
	| { kind: 'reached' }
	/** La prochaine note ne change pas cette moyenne (coefficient 0) */
	| { kind: 'noEffect' };

// Constantes

export const MAX_OUT_OF = 1000;
export const MAX_COEFFICIENT = 100;

/** Tolérance des flottants : 0,1 + 0,2 n'est pas 0,30000000000000004 pour un élève */
const EPSILON = 1e-9;

const NUMBER_PATTERN = /^-?(\d+([.,]\d*)?|[.,]\d+)$/;

const FORMAT = new Intl.NumberFormat('fr-FR', { maximumFractionDigits: 2 });

// Functions

/** Lit un nombre tapé à la française (virgule) ou à l'anglaise (point) ; null sinon */
export function parseNumber(raw: string): number | null {
	const text = raw.trim();
	if (!NUMBER_PATTERN.test(text)) return null;
	const value = Number(text.replace(',', '.'));
	if (!Number.isFinite(value)) return null;
	// « -0 » est 0 : jamais de « -0 » affiché
	return value === 0 ? 0 : value;
}

/** Valide une ligne ; un coefficient vide vaut 1 */
export function parseGradeRow(row: GradeRow): ParsedRow {
	if (row.score.trim() === '') return { ok: false, empty: true };

	const outOf = parseNumber(row.outOf);
	if (outOf === null) return { ok: false, field: 'outOf', reason: 'Écris un nombre.' };
	if (outOf <= 0) {
		return { ok: false, field: 'outOf', reason: 'Le barème doit être plus grand que 0.' };
	}
	if (outOf > MAX_OUT_OF) {
		return { ok: false, field: 'outOf', reason: `Le barème ne dépasse pas ${MAX_OUT_OF}.` };
	}

	const score = parseNumber(row.score);
	if (score === null) return { ok: false, field: 'score', reason: 'Écris un nombre.' };
	if (score < 0) return { ok: false, field: 'score', reason: 'La note ne peut pas être négative.' };
	if (score > outOf) {
		return {
			ok: false,
			field: 'score',
			reason: `La note dépasse le barème (${formatGrade(outOf)}).`
		};
	}

	const coefficient = row.coefficient.trim() === '' ? 1 : parseNumber(row.coefficient);
	if (coefficient === null) {
		return { ok: false, field: 'coefficient', reason: 'Écris un nombre.' };
	}
	if (coefficient < 0) {
		return {
			ok: false,
			field: 'coefficient',
			reason: 'Le coefficient ne peut pas être négatif.'
		};
	}
	if (coefficient > MAX_COEFFICIENT) {
		return {
			ok: false,
			field: 'coefficient',
			reason: `Le coefficient ne dépasse pas ${MAX_COEFFICIENT}.`
		};
	}

	return { ok: true, grade: { score, outOf, coefficient } };
}

/** Une note ramenée sur 20 */
export function onTwenty(grade: Pick<Grade, 'score' | 'outOf'>): number {
	return (grade.score / grade.outOf) * 20;
}

/** La moyenne des notes ; null quand elle n'existe pas (aucune note, coefficients tous nuls) */
export function computeAverage(method: AverageMethod, grades: Grade[]): number | null {
	if (method === 'scaled') {
		if (grades.length === 0) return null;
		return grades.reduce((sum, g) => sum + onTwenty(g), 0) / grades.length;
	}
	if (method === 'weighted') {
		const weights = grades.reduce((sum, g) => sum + g.coefficient, 0);
		if (weights === 0) return null;
		return grades.reduce((sum, g) => sum + g.coefficient * onTwenty(g), 0) / weights;
	}
	const possible = grades.reduce((sum, g) => sum + g.coefficient * g.outOf, 0);
	if (possible === 0) return null;
	return (grades.reduce((sum, g) => sum + g.coefficient * g.score, 0) / possible) * 20;
}

/** Vrai quand un coefficient diffère de 1 : la méthode C le dit dans son calcul */
export function hasCoefficients(grades: Grade[]): boolean {
	return grades.some((g) => g.coefficient !== 1);
}

/**
 * La moyenne après une prochaine note x (0 ≤ x ≤ next.outOf), comme fonction affine de x ;
 * null quand elle n'existe pas, même avec la prochaine note (coefficients tous nuls)
 */
export function averageLine(
	method: AverageMethod,
	grades: Grade[],
	next: NextGrade
): AffineLine | null {
	let intercept: number;
	let slope: number;

	if (method === 'scaled') {
		const count = grades.length + 1;
		intercept = grades.reduce((sum, g) => sum + onTwenty(g), 0) / count;
		slope = 20 / next.outOf / count;
	} else if (method === 'weighted') {
		const weights = grades.reduce((sum, g) => sum + g.coefficient, 0) + next.coefficient;
		if (weights === 0) return null;
		intercept = grades.reduce((sum, g) => sum + g.coefficient * onTwenty(g), 0) / weights;
		slope = (next.coefficient * 20) / next.outOf / weights;
	} else {
		const possible =
			grades.reduce((sum, g) => sum + g.coefficient * g.outOf, 0) + next.coefficient * next.outOf;
		if (possible === 0) return null;
		intercept = (grades.reduce((sum, g) => sum + g.coefficient * g.score, 0) / possible) * 20;
		slope = (next.coefficient * 20) / possible;
	}

	return { intercept, slope, at: (x) => intercept + slope * x };
}

/** La prochaine note qu'il faut pour atteindre la moyenne `target` */
export function requiredScore(
	method: AverageMethod,
	grades: Grade[],
	next: NextGrade,
	target: number
): RequiredScore {
	const line = averageLine(method, grades, next);
	if (line === null || line.slope === 0) return { kind: 'noEffect' };

	const score = Math.round(((target - line.intercept) / line.slope) * 1e9) / 1e9;
	if (score <= EPSILON) return { kind: 'reached' };
	if (score > next.outOf + EPSILON) return { kind: 'impossible', score };
	return { kind: 'needed', score: Math.min(score, next.outOf) };
}

/** Arrondi au centième par excès : la note annoncée suffit toujours */
export function roundUpHundredth(value: number): number {
	const rounded = Math.ceil(value * 100 - 1e-6) / 100;
	return rounded === 0 ? 0 : rounded;
}

/** Un nombre à la française, au centième au plus : 13,6 ; 12,33 ; 17 */
export function formatGrade(value: number): string {
	return FORMAT.format(value === 0 ? 0 : value);
}
