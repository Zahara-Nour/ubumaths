/**
 * Statistiques — les lignes de réponse d'un quantile (chantier lois-post-bac,
 * PR L1c ; phase 0 : `docs/wip/lois-post-bac-phase0-lot1.md` § 2) :
 *
 * - loi à densité : « P(X ⩽ a) = 0,95 pour a ≈ 1,645 » ; deux `?` :
 *   « P(a ⩽ X ⩽ b) = 0,95 pour a ≈ −1,960 et b ≈ 1,960 », puis « autant de
 *   probabilité de chaque côté : P(X < a) = P(X > b) = 0,025 » ;
 * - loi discrète : « plus petit k tel que P(X ⩽ k) ⩾ 0,95 : k = 8
 *   (P(X ⩽ 7) ≈ 0,949 < 0,95 et P(X ⩽ 8) ≈ 0,979 ⩾ 0,95) » ; « = » quand une
 *   valeur tombe pile (« P(X ⩽ k) = 0,5 pour k = 1 ») ; deux `?` : la forme de
 *   `intervalle:`.
 *
 * Les probabilités qui justifient k gardent assez de décimales pour ne jamais
 * s'écrire comme p : « 0,94996 < 0,95 », pas « 0,950 < 0,95 ».
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/quantile-text
 */

import type { StatLocale } from './format';
import type { Fraction } from './fraction';
import {
	chanceValue,
	isRatio,
	type BetweenQuantile,
	type OneSideQuantile,
	type QuantileChance,
	type QuantileShape
} from './law-quantile';
import { exactExtremeProbabilityText, floatProbabilityText } from './probability-text';
import { roundExact } from './rounding';

// =============================================================================
// Types
// =============================================================================

/**
 * Un quantile d'une loi à densité : sa valeur, et son écriture exacte quand
 * la loi en a une simple (`0`, `ln(20)/0,5`, `9,5`) ; `decimal` : l'écriture
 * exacte est déjà un décimal (rien à approcher derrière)
 */
export interface ContinuousValue {
	readonly value: number;
	readonly exact?: { readonly text: string; readonly decimal: boolean };
}

/** Des lignes et leurs valeurs sans arrondi (k, a), ligne pour ligne */
export interface QuantileLines {
	readonly lines: string[];
	readonly values: (number | null)[];
}

/** Ce qu'il faut pour écrire une réponse */
export interface QuantileWriting {
	readonly variable: string;
	readonly shape: QuantileShape;
	/** p tel qu'écrit, déjà dans la langue (`0,95`) */
	readonly shownP: string;
	readonly p: Fraction;
	readonly places: number;
	readonly locale: StatLocale;
}

// =============================================================================
// Constantes
// =============================================================================

/** Au plus tant de décimales pour départager une probabilité de p */
const MAX_PLACES = 15;

/** L'opérateur contraire, pour écrire la probabilité qui ne convient pas encore */
const FAILING: Readonly<Record<'⩽' | '<' | '⩾' | '>', string>> = {
	'⩽': '<',
	'<': '<',
	'⩾': '>',
	'>': '>'
};

/** La comparaison qui convient : P(X ⩽ k) ⩾ p, P(X > k) ⩽ p */
const HOLDING: Readonly<Record<'⩽' | '<' | '⩾' | '>', string>> = {
	'⩽': '⩾',
	'<': '⩾',
	'⩾': '⩽',
	'>': '⩽'
};

// =============================================================================
// Fonctions
// =============================================================================

function withMark(text: string, locale: StatLocale): string {
	return locale === 'en' ? text : text.replace('.', ',');
}

/** Les décimales écrites de p (`0,975` → 3) */
function writtenPlaces(shownP: string): number {
	return /[.,](\d+)/.exec(shownP)?.[1].length ?? 0;
}

/** Une probabilité arrondie à `places` décimales, comme le reste du bloc */
export function chanceText(chance: QuantileChance, places: number, locale: StatLocale): string {
	if (!isRatio(chance)) return floatProbabilityText(chance, places, locale);
	const extreme = exactExtremeProbabilityText(chance.num, chance.den, places, locale);
	if (extreme !== null) return extreme;
	const { digits, exact } = roundExact(chance.num, chance.den, places);
	// Exacte : sans zéros inutiles (`= 0,5`)
	const shown = exact ? digits.replace(/\.?0+$/, '') || '0' : digits;
	return `${exact ? '=' : '≈'} ${withMark(shown, locale)}`;
}

/** Arrondie à `places`, la probabilité s'écrit-elle comme p sans l'être ? */
function looksLikeP(chance: QuantileChance, places: number, p: Fraction): boolean {
	const target = p.toNumber();
	if (isRatio(chance)) {
		const { digits, exact } = roundExact(chance.num, chance.den, places);
		return !exact && Number(digits) === target;
	}
	return chance.value !== target && Number(chance.value.toFixed(places)) === target;
}

/** Assez de décimales pour qu'aucune des probabilités ne s'écrive comme p */
function placesFor(chances: readonly QuantileChance[], writing: QuantileWriting): number {
	let places = Math.max(writing.places, writtenPlaces(writing.shownP));
	while (places < MAX_PLACES && chances.some((chance) => looksLikeP(chance, places, writing.p))) {
		places++;
	}
	return places;
}

/** Une valeur de quantile arrondie : « 1,645 », « −1,960 » ; hors des flottants : « > 10³⁰⁰ » */
export function quantileValueText(value: number, places: number, locale: StatLocale): string {
	if (value === Infinity) return '> 10³⁰⁰';
	if (value === -Infinity) return '< −10³⁰⁰';
	const digits = Math.abs(value).toFixed(places);
	// Pas de « −0,000 » : un arrondi nul n'a pas de signe
	const sign = value < 0 && /[1-9]/.test(digits) ? '−' : '';
	return `${sign}${withMark(digits, locale)}`;
}

/** « a ≈ 1,645 », « a = 0 », « a = ln(20)/0,5 ≈ 5,991 » */
function valueText(name: string, quantile: ContinuousValue, writing: QuantileWriting): string {
	const approx = quantileValueText(quantile.value, writing.places, writing.locale);
	if (quantile.exact === undefined) {
		// Hors des flottants, le texte porte déjà sa comparaison (« a > 10³⁰⁰ »)
		return Number.isFinite(quantile.value) ? `${name} ≈ ${approx}` : `${name} ${approx}`;
	}
	if (quantile.exact.decimal) return `${name} = ${quantile.exact.text}`;
	return `${name} = ${quantile.exact.text} ≈ ${approx}`;
}

/** L'événement d'un côté, borne nommée : « P(X ⩽ a) » */
function oneSideEvent(variable: string, shape: '⩽' | '<' | '⩾' | '>', bound: string): string {
	return `P(${variable} ${shape} ${bound})`;
}

/** L'opérateur des deux `?` : `⩽` ou `<` des deux côtés, tel qu'écrit */
function betweenEvent(variable: string, strict: boolean, a: string, b: string): string {
	const op = strict ? '<' : '⩽';
	return `P(${a} ${op} ${variable} ${op} ${b})`;
}

/** Loi à densité, un côté : « P(X ⩽ a) = 0,95 pour a ≈ 1,645 » */
export function continuousOneSideLines(
	writing: QuantileWriting,
	quantile: ContinuousValue
): QuantileLines {
	const shape = writing.shape as '⩽' | '<' | '⩾' | '>';
	const event = oneSideEvent(writing.variable, shape, 'a');
	const join = writing.locale === 'en' ? 'for' : 'pour';
	return {
		lines: [`${event} = ${writing.shownP} ${join} ${valueText('a', quantile, writing)}`],
		values: [Number.isFinite(quantile.value) ? quantile.value : null]
	};
}

/**
 * Loi à densité, deux `?` : a et b, puis ce qui reste de chaque côté.
 * `strict` : écrit avec `<` ; `shownHalf` : (1 − p)/2 écrit.
 */
export function continuousBetweenLines(
	writing: QuantileWriting,
	low: ContinuousValue,
	high: ContinuousValue,
	strict: boolean,
	shownHalf: string
): QuantileLines {
	const v = writing.variable;
	const event = betweenEvent(v, strict, 'a', 'b');
	const first =
		writing.locale === 'en'
			? `${event} = ${writing.shownP} for ${valueText('a', low, writing)} and ${valueText('b', high, writing)}`
			: `${event} = ${writing.shownP} pour ${valueText('a', low, writing)} et ${valueText('b', high, writing)}`;
	const second =
		writing.locale === 'en'
			? `the same probability on each side: P(${v} < a) = P(${v} > b) = ${shownHalf}`
			: `autant de probabilité de chaque côté : P(${v} < a) = P(${v} > b) = ${shownHalf}`;
	return { lines: [first, second], values: [null, null] };
}

/**
 * Loi discrète, un côté. `label(i)` : l'écriture du point i (`8`, `1,5`), null
 * hors du support ; `letter` : `k` (loi à valeurs entières) ou `x` (tableau).
 */
export function discreteOneSideLines(
	writing: QuantileWriting,
	result: OneSideQuantile,
	label: (i: number) => string | null,
	letter: 'k' | 'x',
	pointValue: (i: number) => number
): QuantileLines {
	const shape = writing.shape as '⩽' | '<' | '⩾' | '>';
	const { variable: v, shownP, locale } = writing;
	const condition = oneSideEvent(v, shape, letter);
	const smallest =
		locale === 'en'
			? `smallest ${letter} such that ${condition} ${HOLDING[shape]} ${shownP}`
			: letter === 'k'
				? `plus petit k tel que ${condition} ${HOLDING[shape]} ${shownP}`
				: `plus petite valeur x telle que ${condition} ${HOLDING[shape]} ${shownP}`;
	const shown = label(result.index);
	// Aucune valeur du tableau ne convient (`P(X ⩾ ?)`, la dernière valeur trop probable)
	if (shown === null) {
		return {
			lines: [
				locale === 'en'
					? `no value of ${v} satisfies ${condition} ${HOLDING[shape]} ${shownP}`
					: `aucune valeur de ${v} ne vérifie ${condition} ${HOLDING[shape]} ${shownP}`
			],
			values: [null]
		};
	}
	const places = placesFor(
		result.before === null ? [result.at] : [result.at, result.before],
		writing
	);
	if (result.hit) {
		const join = locale === 'en' ? 'for' : 'pour';
		return {
			lines: [`${oneSideEvent(v, shape, letter)} = ${shownP} ${join} ${letter} = ${shown}`],
			values: [pointValue(result.index)]
		};
	}
	const reached = `${oneSideEvent(v, shape, shown)} ${chanceText(result.at, places, locale)} ${HOLDING[shape]} ${shownP}`;
	const previous = label(result.index - 1);
	const parts =
		result.before === null || previous === null
			? reached
			: `${oneSideEvent(v, shape, previous)} ${chanceText(result.before, places, locale)} ${FAILING[shape]} ${shownP} ${locale === 'en' ? 'and' : 'et'} ${reached}`;
	return {
		lines: [`${smallest}${locale === 'en' ? ':' : ' :'} ${letter} = ${shown} (${parts})`],
		values: [pointValue(result.index)]
	};
}

/**
 * Loi discrète, deux `?` : la forme de `intervalle:` — « P(a ⩽ X ⩽ b) ≈ 0,962
 * ⩾ 0,95 pour a = 12 et b = 25 », puis la règle qui a choisi a et b.
 */
export function discreteBetweenLines(
	writing: QuantileWriting,
	result: BetweenQuantile,
	label: (i: number) => string,
	strict: boolean,
	shownHalf: string
): QuantileLines {
	const { variable: v, shownP, locale } = writing;
	const places = placesFor([result.inside], writing);
	const event = betweenEvent(v, strict, 'a', 'b');
	const inside = `${event} ${chanceText(result.inside, places, locale)} ⩾ ${shownP}`;
	const [a, b] = [label(result.low), label(result.high)];
	return {
		lines:
			locale === 'en'
				? [
						`${inside} for a = ${a} and b = ${b}`,
						`a and b chosen so that P(${v} < a) ⩽ ${shownHalf} and P(${v} > b) ⩽ ${shownHalf}`
					]
				: [
						`${inside} pour a = ${a} et b = ${b}`,
						`a et b choisis pour que P(${v} < a) ⩽ ${shownHalf} et P(${v} > b) ⩽ ${shownHalf}`
					],
		values: [chanceValue(result.inside), null]
	};
}
