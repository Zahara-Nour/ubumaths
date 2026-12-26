/**
 * Statistiques — les lignes de réponse d'un quantile (chantier lois-post-bac,
 * PR L1c ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 2) :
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
import { Fraction } from './fraction';
import {
	chanceValue,
	isRatio,
	type BetweenQuantile,
	type OneSideQuantile,
	type QuantileChance,
	type QuantileShape
} from './law-quantile';
import {
	exactExtremeProbabilityText,
	floatProbabilityText,
	significantProbabilityText
} from './probability-text';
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

/** Au plus tant de chiffres significatifs en écriture scientifique (ceux d'un flottant) */
const MAX_DIGITS = 17;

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
	// Un flottant n'est jamais p « pile » : 1 − q^k peut valoir le flottant de p à 10⁻²⁰ près
	return Number(chance.value.toFixed(places)) === target;
}

/** La probabilité vue de son côté petit : elle-même, ou son contraire si elle passe 1/2 */
function smallSide(chance: QuantileChance): { small: number; nearOne: boolean } {
	const value = chanceValue(chance);
	if (value <= 0.5) return { small: value, nearOne: false };
	const complement = isRatio(chance)
		? chanceValue({ num: chance.den - chance.num, den: chance.den })
		: chance.complement;
	return { small: complement, nearOne: true };
}

/**
 * Une écriture pour chaque probabilité, sans qu'aucune ne s'écrive comme p :
 * assez de décimales (15 au plus) ; au-delà (p = 1 − 10⁻¹⁴, cumuls voisins à
 * 10⁻²⁰ de p), écriture scientifique du côté petit — la probabilité, ou son
 * contraire face à 1 − p — à assez de chiffres significatifs.
 */
function chanceWriter(
	chances: readonly QuantileChance[],
	writing: QuantileWriting
): (chance: QuantileChance) => string {
	let places = Math.max(writing.places, writtenPlaces(writing.shownP));
	while (places < MAX_PLACES && chances.some((chance) => looksLikeP(chance, places, writing.p))) {
		places++;
	}
	if (!chances.some((chance) => looksLikeP(chance, places, writing.p))) {
		return (chance) => chanceText(chance, places, writing.locale);
	}
	const target = writing.p.toNumber();
	// 1 − p exact, puis en flottant (1 − 0,99999999999999 en flottants perd des chiffres)
	const complement = Fraction.ONE.sub(writing.p).toNumber();
	const same = (chance: QuantileChance, digits: number) => {
		const { small, nearOne } = smallSide(chance);
		const reference = nearOne ? complement : target;
		return small.toExponential(digits - 1) === reference.toExponential(digits - 1);
	};
	let digits = 2;
	while (digits < MAX_DIGITS && chances.some((chance) => same(chance, digits))) digits++;
	return (chance) => {
		const { small, nearOne } = smallSide(chance);
		return significantProbabilityText(small, nearOne, digits, writing.locale);
	};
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
	// Aucune valeur de X ne convient (`P(X ⩾ ?)`, la dernière valeur trop probable) :
	// k serait au-delà du support (B(2 ; 0,5), `P(X ⩾ ?) = 0,2` : k = 3, jamais pris)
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
	const write = chanceWriter(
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
	const reached = `${oneSideEvent(v, shape, shown)} ${write(result.at)} ${HOLDING[shape]} ${shownP}`;
	const previous = label(result.index - 1);
	const parts =
		result.before === null || previous === null
			? reached
			: `${oneSideEvent(v, shape, previous)} ${write(result.before)} ${FAILING[shape]} ${shownP} ${locale === 'en' ? 'and' : 'et'} ${reached}`;
	return {
		lines: [`${smallest}${locale === 'en' ? ':' : ' :'} ${letter} = ${shown} (${parts})`],
		values: [pointValue(result.index)]
	};
}

/**
 * Loi discrète, deux `?` : la forme de `intervalle:` — « P(a ⩽ X ⩽ b) ≈ 0,962
 * ⩾ 0,95 pour a = 12 et b = 25 », puis la règle qui a choisi a et b.
 * `strict` (`P(? < X < ?)`) : a et b sont les points juste à l'extérieur
 * (décalés d'un cran par l'appelant), la règle s'écrit P(X ⩽ a), P(X ⩾ b).
 */
export function discreteBetweenLines(
	writing: QuantileWriting,
	result: BetweenQuantile,
	bounds: { readonly a: string; readonly b: string },
	strict: boolean,
	shownHalf: string
): QuantileLines {
	const { variable: v, shownP, locale } = writing;
	const write = chanceWriter([result.inside], writing);
	const event = betweenEvent(v, strict, 'a', 'b');
	const inside = `${event} ${write(result.inside)} ⩾ ${shownP}`;
	const { a, b } = bounds;
	const [below, above] = strict ? ['⩽', '⩾'] : ['<', '>'];
	const rule = `P(${v} ${below} a) ⩽ ${shownHalf}`;
	const ruleHigh = `P(${v} ${above} b) ⩽ ${shownHalf}`;
	return {
		lines:
			locale === 'en'
				? [`${inside} for a = ${a} and b = ${b}`, `a and b chosen so that ${rule} and ${ruleHigh}`]
				: [`${inside} pour a = ${a} et b = ${b}`, `a et b choisis pour que ${rule} et ${ruleHigh}`],
		values: [chanceValue(result.inside), null]
	};
}
