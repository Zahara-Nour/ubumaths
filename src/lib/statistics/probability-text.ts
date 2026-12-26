/**
 * Statistiques — écrire une probabilité loin du centre (chantier lois-post-bac,
 * PR L1b ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 3, Q-L1-4)
 *
 * Une probabilité qui s'arrondirait à 0 garde deux chiffres significatifs
 * (« ≈ 0,00042 », « ≈ 6,2 × 10⁻¹⁶ »), jamais « ≈ 0,000 » ; plus petite que ce
 * que les flottants savent écrire : « < 10⁻³⁰⁰ », jamais « = 0 ». Une
 * probabilité qui s'arrondirait à 1 s'écrit « ≈ 1 », suivie de la probabilité
 * de l'événement contraire, plutôt que « ≈ 1,000 ».
 *
 * L'appelant donne la probabilité ET celle de l'événement contraire, chacune
 * calculée par sa queue (pas de 1 − p, qui perdrait les petites valeurs).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/probability-text
 */

import type { StatLocale } from './format';
import { roundExact } from './rounding';

// =============================================================================
// Types
// =============================================================================

/**
 * Une probabilité tirée des flottants, et celle de l'événement contraire.
 * `possible` : l'événement rencontre le support (une valeur 0 n'est alors
 * qu'un sous-dépassement) ; `complementPossible` : de même pour le contraire.
 */
export interface FloatProbability {
	readonly value: number;
	readonly complement: number;
	readonly possible: boolean;
	readonly complementPossible: boolean;
	/** P(A | B) dont P(B) est sous les flottants : pas de valeur à donner */
	readonly conditionTooSmall?: boolean;
}

/** m × 10^e, 1 ⩽ m < 10 */
interface Scientific {
	readonly mantissa: number;
	readonly exponent: number;
}

// =============================================================================
// Constantes
// =============================================================================

/** En deçà, l'écriture scientifique (« 4,2 × 10⁻⁵ ») plutôt que « 0,000042 » */
const SCIENTIFIC_BELOW = 1e-4;

/** Sous les flottants : « < 10⁻³⁰⁰ » (phase 0, § 3) */
const BELOW_FLOATS = '< 10⁻³⁰⁰';

const SUPERSCRIPTS: Readonly<Record<string, string>> = {
	'-': '⁻',
	'0': '⁰',
	'1': '¹',
	'2': '²',
	'3': '³',
	'4': '⁴',
	'5': '⁵',
	'6': '⁶',
	'7': '⁷',
	'8': '⁸',
	'9': '⁹'
};

// =============================================================================
// Fonctions
// =============================================================================

/** « 0,975 » ou « 0.975 » */
function withMark(text: string, locale: StatLocale): string {
	return locale === 'en' ? text : text.replace('.', ',');
}

/** « 6,2 × 10⁻¹⁶ » */
function scientificText({ mantissa, exponent }: Scientific, locale: StatLocale): string {
	const power = [...String(exponent)].map((c) => SUPERSCRIPTS[c] ?? c).join('');
	return `${withMark(mantissa.toFixed(1), locale)} × 10${power}`;
}

/** m × 10^e d'un flottant strictement positif, m arrondi à un chiffre après la virgule */
function scientificOf(value: number): Scientific {
	const [mantissa, exponent] = value.toExponential(1).split('e');
	return { mantissa: Number(mantissa), exponent: Number(exponent) };
}

/** Un nombre non nul en écriture scientifique : « 1,0 × 10⁻²² », « −2,7 × 10²² » */
export function scientificNumberText(value: number, locale: StatLocale): string {
	if (!(Number.isFinite(value) && value !== 0))
		throw new RangeError(`nombre fini non nul attendu : ${value}`);
	return `${value < 0 ? '−' : ''}${scientificText(scientificOf(Math.abs(value)), locale)}`;
}

/**
 * Une petite probabilité (> 0) à deux chiffres significatifs : « 0,00042 » à
 * partir de 10⁻⁴, « 4,2 × 10⁻⁵ » en deçà
 */
export function smallProbabilityText(value: number, locale: StatLocale): string {
	if (value >= SCIENTIFIC_BELOW) return withMark(value.toPrecision(2), locale);
	return scientificText(scientificOf(value), locale);
}

/** Arrondie à `places` décimales, la valeur tombe-t-elle à 0 ? */
function roundsToZero(value: number, places: number): boolean {
	return value * 10 ** places < 0.5;
}

/** « (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶) » */
function contrary(text: string, locale: StatLocale): string {
	return locale === 'en'
		? `(the complementary event has probability ${text})`
		: `(l’événement contraire a une probabilité ${text})`;
}

/**
 * Ce qui suit l'événement : « ≈ 0,975 », « ≈ 6,2 × 10⁻¹⁶ », « < 10⁻³⁰⁰ »,
 * « ≈ 1 (l’événement contraire a une probabilité ≈ 6,2 × 10⁻¹⁶) », « = 0 »
 * (événement hors du support), « = 1 » (contraire hors du support).
 */
export function floatProbabilityText(
	probability: FloatProbability,
	places: number,
	locale: StatLocale
): string {
	const { value, complement, possible, complementPossible } = probability;
	if (!possible) return '= 0';
	if (!complementPossible) return '= 1';
	if (probability.conditionTooSmall === true) {
		return locale === 'en'
			? 'not computed (the condition has probability < 10⁻³⁰⁰)'
			: 'non calculée (la condition a une probabilité < 10⁻³⁰⁰)';
	}
	if (value <= 0) return BELOW_FLOATS;
	if (roundsToZero(value, places)) return `≈ ${smallProbabilityText(value, locale)}`;
	if (roundsToZero(complement, places)) {
		const shown = complement <= 0 ? BELOW_FLOATS : `≈ ${smallProbabilityText(complement, locale)}`;
		return `≈ 1 ${contrary(shown, locale)}`;
	}
	return `≈ ${withMark(value.toFixed(places), locale)}`;
}

/**
 * Une probabilité à `digits` chiffres significatifs, quand l'arrondi décimal ne
 * suffit plus à la départager d'une autre (quantile, p = 1 − 10⁻¹⁴) : `small`
 * (la probabilité, ou son contraire si `nearOne`) en écriture scientifique —
 * « ≈ 9,9999012 × 10⁻¹⁵ », « ≈ 1 (l’événement contraire a une probabilité ≈ …) ».
 */
export function significantProbabilityText(
	small: number,
	nearOne: boolean,
	digits: number,
	locale: StatLocale
): string {
	const [mantissa, exponent] = small.toExponential(digits - 1).split('e');
	const power = [...String(Number(exponent))].map((c) => SUPERSCRIPTS[c] ?? c).join('');
	const text = `≈ ${withMark(mantissa, locale)} × 10${power}`;
	return nearOne ? `≈ 1 ${contrary(text, locale)}` : text;
}

/** m × 10^e d'une fraction num/den (0 < num < den), même hors des flottants */
function fractionScientific(num: bigint, den: bigint): Scientific {
	// 17 chiffres significatifs : le quotient entier tient dans un flottant
	const shift = den.toString().length - num.toString().length + 17;
	const scaled =
		shift >= 0 ? (num * 10n ** BigInt(shift)) / den : num / (den * 10n ** BigInt(-shift));
	const digits = Number(scaled);
	const { mantissa, exponent } = scientificOf(digits);
	return { mantissa, exponent: exponent - shift };
}

/** Une petite fraction (> 0) à deux chiffres significatifs, comme `smallProbabilityText` */
function smallFractionText(num: bigint, den: bigint, locale: StatLocale): string {
	const scientific = fractionScientific(num, den);
	if (scientific.exponent >= Math.log10(SCIENTIFIC_BELOW)) {
		return smallProbabilityText(scientific.mantissa * 10 ** scientific.exponent, locale);
	}
	return scientificText(scientific, locale);
}

/**
 * Une probabilité EXACTE (fraction, loi binomiale jusqu'à n = 1 000) qui
 * s'arrondirait à 0 ou à 1 : « ≈ 9,3 × 10⁻³⁰² », « ≈ 1 (l’événement contraire
 * a une probabilité ≈ 9,3 × 10⁻³⁰²) » — calculés en entiers, sans limite de
 * taille. `null` : l'arrondi ordinaire convient (0, 1, ou une valeur lisible).
 */
export function exactExtremeProbabilityText(
	num: bigint,
	den: bigint,
	places: number,
	locale: StatLocale
): string | null {
	if (num <= 0n || num >= den) return null;
	const rounded = roundExact(num, den, places);
	if (rounded.exact) return null;
	const value = Number(rounded.digits);
	if (value === 0) return `≈ ${smallFractionText(num, den, locale)}`;
	if (value === 1)
		return `≈ 1 ${contrary(`≈ ${smallFractionText(den - num, den, locale)}`, locale)}`;
	return null;
}
