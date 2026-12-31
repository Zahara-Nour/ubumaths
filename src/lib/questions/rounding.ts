/**
 * Arrondis demandés à l'élève (`precision` decimal / significant)
 * ===============================================================
 *
 * La réponse de l'élève n'est PAS arrondie pour être jugée juste (sinon 3,14159
 * passait pour « arrondis au centième ») :
 *
 * - plus de décimales (resp. de chiffres significatifs) que demandé, mais la
 *   réponse, arrondie à la précision demandée (même règle que l'attendu),
 *   redonne l'attendu (1,136 pour « au centième » de 1,136) → MAUVAISE FORME
 *   (`bad_form`, violation `rounding`, 0 point), avec un message qui dit quoi
 *   faire (« Arrondis au centième. ») — décision de David, 2026-10-03 ;
 * - plus de chiffres que demandé, et une valeur qui ne s'arrondit pas en
 *   l'attendu (troncature, calcul faux) → faux, avec le même message ;
 * - moins de décimales → accepté si la valeur est EXACTEMENT l'arrondi de la
 *   valeur attendue (3,1 pour 3,10).
 *
 * Cases sans ordre (`orderIndependent`) : même verdict. Une réponse juste à
 * l'arrondi près est appariée à sa case APRÈS les réponses exactes (cf.
 * `matchAnswersToBlanks`, utils/answer-validator), puis jugée mauvaise forme.
 *
 * Le nombre de décimales se lit sur l'ÉCRITURE de l'élève (LaTeX MathLive :
 * `3{,}14`, `12\,345{,}6`) : la valeur seule ne distingue pas 3,1 de 3,10.
 *
 * @module questions/rounding
 */

import type { PrecisionType } from './types';

// ============================================================================
// TYPES
// ============================================================================

/** Précision d'arrondi jugée ici */
export type RoundingPrecision = { type: 'decimal' | 'significant'; digits: number };

/** Écriture décimale lue : décimales et chiffres significatifs tapés */
interface DecimalWriting {
	decimals: number;
	significant: number;
}

/** Verdict d'arrondi ; `feedback` seulement quand l'élève a trop de chiffres */
export interface RoundingVerdict {
	isCorrect: boolean;
	feedback?: string;
	/**
	 * Trop de chiffres, mais la réponse arrondie redonne l'attendu : seul
	 * l'arrondi manque → mauvaise forme (violation `rounding`), pas faux
	 */
	onlyRoundingMissing?: boolean;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Nom des premiers rangs décimaux : « Arrondis au centième. » */
const DECIMAL_RANK_MESSAGES: Record<number, string> = {
	0: "Arrondis à l'unité.",
	1: 'Arrondis au dixième.',
	2: 'Arrondis au centième.',
	3: 'Arrondis au millième.'
};

/** Écart relatif sous lequel deux flottants sont le même arrondi */
const SAME_ROUNDED_VALUE = 1e-9;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Message d'un arrondi trop précis */
export function roundingFeedback(precision: RoundingPrecision): string {
	const { type, digits } = precision;
	if (type === 'decimal') {
		return DECIMAL_RANK_MESSAGES[digits] ?? `Arrondis à ${digits} décimales.`;
	}
	return digits === 1 ? 'Donne 1 chiffre significatif.' : `Donne ${digits} chiffres significatifs.`;
}

/**
 * Lit une écriture décimale simple (signe, séparateurs de milliers, virgule ou
 * point décimal, éventuellement `× 10^{k}`). `null` pour toute autre écriture
 * (fraction, expression…) : seule la valeur sera alors jugée.
 */
function readDecimalWriting(latex: string): DecimalWriting | null {
	const compact = latex
		.replace(/\\[,;:! ]|~|\s/g, '')
		.replace(/\{,\}|\{\.\}|,/g, '.')
		.replace(/^[+-]/, '');

	const scientific =
		/^(\d+(?:\.\d*)?)(?:(?:\\times|\\cdot)10\^(?:\{([+-]?\d+)\}|([+-]?\d)))?$/.exec(compact);
	if (!scientific) return null;

	const [, mantissa, bracedExponent, bareExponent] = scientific;
	const exponent = Number(bracedExponent ?? bareExponent ?? '0');
	const [integerPart, fractionalPart = ''] = mantissa.split('.');

	const digits = (integerPart + fractionalPart).replace(/^0+/, '');
	// Zéros finaux d'un entier (1 200) : ambigus, comptés comme non significatifs
	const significant = fractionalPart === '' ? digits.replace(/0+$/, '').length : digits.length;

	return {
		decimals: Math.max(0, fractionalPart.length - exponent),
		significant: Math.max(significant, 1)
	};
}

/**
 * Arrondi « moitié loin de zéro » à `decimals` décimales (négatif : dizaines,
 * centaines…). Passe par l'écriture décimale pour éviter `2.345 → 2.34`.
 */
function roundHalfAwayFromZero(value: number, decimals: number): number {
	const sign = value < 0 ? -1 : 1;
	const magnitude = Math.abs(value);
	const text = String(magnitude);
	const shifted = text.includes('e')
		? Math.round(magnitude * 10 ** decimals)
		: Math.round(Number(`${text}e${decimals}`));
	return sign * Number(`${shifted}e${-decimals}`);
}

/** Chiffres significatifs gardés pour effacer le bruit d'un calcul flottant */
const DENOISE_DIGITS = 12;

/**
 * Arrondi de la valeur attendue à la précision demandée. La valeur est d'abord
 * débruitée : 268 − 273,15 vaut −5,1499… en machine, et son arrondi au dixième
 * doit être celui de −5,15 (−5,2), pas un hasard du flottant.
 */
export function roundToPrecision(rawValue: number, precision: RoundingPrecision): number {
	const value = Number(rawValue.toPrecision(DENOISE_DIGITS));
	if (precision.type === 'decimal') return roundHalfAwayFromZero(value, precision.digits);
	if (value === 0) return 0;
	const magnitude = Math.floor(Math.log10(Math.abs(value)));
	return roundHalfAwayFromZero(value, precision.digits - 1 - magnitude);
}

/**
 * Verdict sur un arrondi demandé.
 *
 * @param studentLatex - écriture de l'élève (sert à compter ses chiffres)
 * @param studentValue - valeur de cette écriture
 * @param expectedValue - valeur attendue, NON arrondie (ou déjà arrondie)
 */
export function judgeRounding(
	studentLatex: string,
	studentValue: number,
	expectedValue: number,
	precision: RoundingPrecision
): RoundingVerdict {
	const rounded = roundToPrecision(expectedValue, precision);

	const writing = readDecimalWriting(studentLatex);
	if (writing) {
		const typed = precision.type === 'decimal' ? writing.decimals : writing.significant;
		if (typed > precision.digits) {
			const onlyRoundingMissing = sameRoundedValue(
				roundToPrecision(studentValue, precision),
				rounded
			);
			return {
				isCorrect: false,
				feedback: roundingFeedback(precision),
				...(onlyRoundingMissing ? { onlyRoundingMissing } : {})
			};
		}
	}

	return { isCorrect: sameRoundedValue(studentValue, rounded) };
}

/** Deux arrondis égaux, au bruit du flottant près */
export function sameRoundedValue(a: number, b: number): boolean {
	const scale = Math.max(Math.abs(a), Math.abs(b));
	return a === b || Math.abs(a - b) <= SAME_ROUNDED_VALUE * scale;
}

/** Précision qui demande UN arrondi (ni ordre de grandeur, ni tolérance) */
export function isRounding(precision: PrecisionType): precision is RoundingPrecision {
	return precision.type === 'decimal' || precision.type === 'significant';
}

/** Écriture de l'arrondi à montrer, zéros finaux compris (`1.40` au centième) */
export function roundedWriting(value: number, precision: RoundingPrecision): string {
	const rounded = roundToPrecision(value, precision);
	if (precision.type === 'decimal')
		return precision.digits >= 0 ? rounded.toFixed(precision.digits) : String(rounded);
	const text = rounded.toPrecision(precision.digits);
	return text.includes('e') ? String(rounded) : text;
}
