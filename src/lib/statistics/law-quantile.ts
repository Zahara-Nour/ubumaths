/**
 * Statistiques — les quantiles d'une loi discrète, tels que l'élève les
 * demande : `P(X ⩽ ?) = 0,95`, `P(X > ?) = 0,05`, `P(? ⩽ X ⩽ ?) = 0,95`
 * (chantier lois-post-bac, PR L1c ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 2).
 *
 * Une loi discrète y est vue par les points de son support, numérotés de
 * `low` à `high` (les entiers eux-mêmes pour B(n ; p), G(p), U(a ; b), P(λ) ;
 * le rang de la valeur pour une loi donnée par un tableau). En chaque point,
 * P(X ⩽ x) et P(X > x) : exactes (fractions) quand la loi l'est, sinon en
 * flottants. La recherche part des flottants (rapide, jusqu'à 10⁶), puis les
 * comparaisons exactes tranchent : « P(X ⩽ 1) = 0,5 » tombe pile, et le dit.
 *
 * Règles (celles de `seuil:` et de `intervalle:`) :
 * - `⩽` : le plus petit k tel que P(X ⩽ k) ⩾ p ; `<` : tel que P(X < k) ⩾ p ;
 * - `>` : le plus petit k tel que P(X > k) ⩽ p ; `⩾` : tel que P(X ⩾ k) ⩽ p ;
 * - deux `?` : a le plus grand tel que P(X < a) ⩽ (1 − p)/2, b le plus petit
 *   tel que P(X > b) ⩽ (1 − p)/2 — l'intervalle de fluctuation.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/law-quantile
 */

import { Fraction } from './fraction';
import type { FloatProbability } from './probability-text';
import { betweenTails, smallestInteger, type Tail, type TailPair } from './tails';

// =============================================================================
// Types
// =============================================================================

/** La forme d'un quantile : l'opérateur de `P(X ⩽ ?)`, ou deux `?` */
export type QuantileShape = '⩽' | '<' | '⩾' | '>' | 'between';

/** Une probabilité exacte (num/den, pas forcément réduite) */
export interface Ratio {
	readonly num: bigint;
	readonly den: bigint;
}

/** Une probabilité exacte, ou en flottants (avec son contraire, pour « ≈ 1 (…) ») */
export type QuantileChance = Ratio | FloatProbability;

/** Une loi discrète vue par les points de son support */
export interface PointLaw {
	/** Premier et dernier point (`high` : `Infinity` pour un support infini) */
	readonly low: number;
	readonly high: number;
	/** Départ de la recherche : un point proche du quantile `tail` de niveau p */
	readonly guess: (tail: Tail, p: number) => number;
	/** P(X ⩽ point i), P(X > point i), en flottants */
	readonly floatTails: (i: number) => TailPair;
	/** Les mêmes, exactes ; `null` : pas en ce point (ou jamais : loi en flottants) */
	readonly exactTails?: (i: number) => { lower: Ratio; upper: Ratio } | null;
}

/**
 * Un quantile d'un côté. `index` : le point trouvé (`k`) ; `index` au-delà de
 * `high` : aucun point ne convient (`P(X ⩾ ?)` sur une loi donnée par un
 * tableau). `at` : la probabilité qui le justifie (P(X ⩽ k), P(X < k),
 * P(X > k) ou P(X ⩾ k)), `before` : la même au point d'avant, `null` s'il
 * sort du support. `hit` : `at` vaut p exactement.
 */
export interface OneSideQuantile {
	readonly index: number;
	readonly at: QuantileChance;
	readonly before: QuantileChance | null;
	readonly hit: boolean;
}

/** Deux `?` : les points a et b, et P(a ⩽ X ⩽ b) */
export interface BetweenQuantile {
	readonly low: number;
	readonly high: number;
	readonly inside: QuantileChance;
}

// =============================================================================
// Fonctions
// =============================================================================

/** Une probabilité exacte ? */
export function isRatio(chance: QuantileChance): chance is Ratio {
	return 'num' in chance;
}

/** La valeur d'une probabilité en flottant */
export function chanceValue(chance: QuantileChance): number {
	if (!isRatio(chance)) return chance.value;
	const { num, den } = chance;
	if (Number.isFinite(Number(num)) && Number.isFinite(Number(den))) {
		return Number(num) / Number(den);
	}
	// B(1000 ; p) : des dénominateurs de 1 000 chiffres ; on retire les bits de trop aux deux
	const bits = Math.max(num.toString(16).length, den.toString(16).length) * 4;
	const shift = BigInt(Math.max(0, bits - 1000));
	return Number(num >> shift) / Number(den >> shift);
}

/** Signe de a/b − p (a/b positif, dénominateur positif) */
function compareRatio(ratio: Ratio, p: Fraction): number {
	const left = ratio.num * p.den;
	const right = p.num * ratio.den;
	return left === right ? 0 : left > right ? 1 : -1;
}

/** P(X ⩽ i) ou P(X > i) au point i, exacte quand la loi le permet */
function chanceAt(law: PointLaw, i: number, tail: Tail): QuantileChance {
	const exact = law.exactTails?.(i) ?? null;
	if (exact !== null) return tail === 'lower' ? exact.lower : exact.upper;
	const pair = law.floatTails(i);
	const [value, complement] =
		tail === 'lower' ? [pair.lower, pair.upper] : [pair.upper, pair.lower];
	return {
		value,
		complement,
		// P(X ⩽ i) rencontre toujours le support (i ⩾ low) ; son contraire, tant que i < high
		possible: tail === 'lower' || i < law.high,
		complementPossible: tail === 'upper' || i < law.high
	};
}

/** Signe de (la queue `tail` en i) − p : exact s'il le peut */
function compareAt(law: PointLaw, i: number, tail: Tail, p: Fraction): number {
	const chance = chanceAt(law, i, tail);
	if (isRatio(chance)) return compareRatio(chance, p);
	const target = p.toNumber();
	if (target <= 0.5) return Math.sign(chance.value - target);
	// p près de 1 : 1 − p et le contraire gardent leurs chiffres, p et la queue non
	// (G(10⁻⁵), p = 1 − 10⁻¹⁴ : P(X ⩽ k) ⩾ p ⟺ P(X > k) ⩽ 1 − p)
	return Math.sign(Fraction.ONE.sub(p).toNumber() - chance.complement);
}

/**
 * Le plus petit point i qui vérifie `holds` (croissante en i), cherché par les
 * flottants autour du départ, puis corrigé point par point par la règle
 * exacte (les flottants ne se trompent qu'à la frontière).
 */
function smallestPoint(law: PointLaw, guess: number, holds: (i: number) => boolean): number {
	let i = smallestInteger(holds, guess, law.low, law.high);
	while (i < law.high && !holds(i)) i++;
	while (i > law.low && holds(i - 1)) i--;
	return i;
}

/**
 * Le plus petit point i tel que la queue `tail` en i vérifie la comparaison :
 * `lower` : P(X ⩽ i) ⩾ p (`strict` : > p) ; `upper` : P(X > i) ⩽ p.
 */
function searchTail(law: PointLaw, tail: Tail, p: Fraction, strict = false): number {
	const holds =
		tail === 'lower'
			? (i: number) => {
					const sign = compareAt(law, i, 'lower', p);
					return strict ? sign > 0 : sign >= 0;
				}
			: (i: number) => compareAt(law, i, 'upper', p) <= 0;
	return smallestPoint(law, law.guess(tail, p.toNumber()), holds);
}

/**
 * Le quantile d'un côté (`⩽`, `<`, `>`, `⩾`), p strictement entre 0 et 1
 * (contrôlé par le parseur). `<` et `⩾` se ramènent à `⩽` et `>` au point
 * d'avant : P(X < k) = P(X ⩽ k − 1), P(X ⩾ k) = P(X > k − 1).
 */
export function oneSideQuantile(
	law: PointLaw,
	shape: Exclude<QuantileShape, 'between'>,
	p: Fraction
): OneSideQuantile {
	const tail: Tail = shape === '⩽' || shape === '<' ? 'lower' : 'upper';
	const j = searchTail(law, tail, p);
	const at = chanceAt(law, j, tail);
	const before = j > law.low ? chanceAt(law, j - 1, tail) : null;
	const hit = isRatio(at) && compareRatio(at, p) === 0;
	// `<`, `⩾` : k est le point d'après j
	const shift = shape === '<' || shape === '⩾' ? 1 : 0;
	return { index: j + shift, at, before, hit };
}

/**
 * Deux `?` (la règle de `intervalle:`) : a le plus petit point tel que
 * P(X ⩽ a) > α/2 (soit le plus grand tel que P(X < a) ⩽ α/2), b le plus petit
 * tel que P(X > b) ⩽ α/2, α = 1 − p.
 */
export function betweenQuantile(law: PointLaw, p: Fraction): BetweenQuantile {
	const half = Fraction.ONE.sub(p).mul(new Fraction(1n, 2n));
	const low = searchTail(law, 'lower', half, true);
	const high = searchTail(law, 'upper', half);
	return { low, high, inside: insideChance(law, low, high) };
}

/** P(point a ⩽ X ⩽ point b), exacte quand la loi l'est */
function insideChance(law: PointLaw, a: number, b: number): QuantileChance {
	const atB = law.exactTails?.(b) ?? null;
	const belowA = a > law.low ? (law.exactTails?.(a - 1) ?? null) : null;
	if (atB !== null && (a === law.low || belowA !== null)) {
		if (belowA === null) return atB.lower;
		// P(X ⩽ b) − P(X ⩽ a − 1), au même dénominateur
		return {
			num: atB.lower.num * belowA.lower.den - belowA.lower.num * atB.lower.den,
			den: atB.lower.den * belowA.lower.den
		};
	}
	const pairB = law.floatTails(b);
	const value = a === law.low ? pairB.lower : betweenTails(law.floatTails(a - 1), pairB);
	const outside = (a === law.low ? 0 : law.floatTails(a - 1).lower) + pairB.upper;
	return { value, complement: outside, possible: true, complementPossible: outside > 0 };
}

/** Le dénominateur commun d'une liste de probabilités exactes : P(X ⩽ x) d'un tableau */
export function cumulativeRatios(probabilities: readonly Fraction[]): Ratio[] {
	let sum = Fraction.ZERO;
	return probabilities.map((probability) => {
		sum = sum.add(probability);
		return { num: sum.num, den: sum.den };
	});
}

/** L'événement d'un seuil : P(X > k), P(X ⩾ k), P(X < k), P(X ⩽ k) */
export type ThresholdEvent = '>' | '⩾' | '<' | '⩽';

/** Le k d'un seuil (null : aucun ne convient), et P(X ⋄ k) */
export interface PointThreshold {
	readonly k: number | null;
	readonly smallest: boolean;
	readonly chance: QuantileChance | null;
}

/** P(X ⋄ k) au point k : P(X ⩾ k) = P(X > k − 1), P(X < k) = P(X ⩽ k − 1) */
function eventChance(law: PointLaw, event: ThresholdEvent, k: number): QuantileChance {
	switch (event) {
		case '>':
			return chanceAt(law, k, 'upper');
		case '⩽':
			return chanceAt(law, k, 'lower');
		case '⩾':
			return k <= law.low
				? { value: 1, complement: 0, possible: true, complementPossible: false }
				: chanceAt(law, k - 1, 'upper');
		case '<':
			return k <= law.low
				? { value: 0, complement: 1, possible: false, complementPossible: true }
				: chanceAt(law, k - 1, 'lower');
	}
}

/**
 * `seuil: P(X > k) ⩽ 0,05` sur une loi vue par ses points (B(n ; p) au-delà
 * de n = 1 000, L1c) : la règle de `statistics/threshold` — une probabilité qui
 * décroît avec k (P(X > k), P(X ⩾ k)) donne le plus petit k pour ⩽, le plus
 * grand pour ⩾ ; une probabilité qui croît, l'inverse. Support fini seulement.
 */
export function pointThreshold(
	law: PointLaw,
	event: ThresholdEvent,
	comparison: '⩽' | '⩾',
	alpha: Fraction
): PointThreshold {
	const decreasing = event === '>' || event === '⩾';
	const smallest = decreasing === (comparison === '⩽');
	const fits = (k: number) => {
		const chance = eventChance(law, event, k);
		const sign = isRatio(chance)
			? compareRatio(chance, alpha)
			: Math.sign(chance.value - alpha.toNumber());
		return comparison === '⩽' ? sign <= 0 : sign >= 0;
	};
	let k: number | null;
	if (smallest) {
		let [low, high] = [law.low, law.high + 1];
		while (low < high) {
			const middle = Math.floor((low + high) / 2);
			if (fits(middle)) high = middle;
			else low = middle + 1;
		}
		k = low <= law.high ? low : null;
	} else {
		let [low, high] = [law.low - 1, law.high];
		while (low < high) {
			const middle = Math.ceil((low + high) / 2);
			if (fits(middle)) low = middle;
			else high = middle - 1;
		}
		k = low >= law.low ? low : null;
	}
	return { k, smallest, chance: k === null ? null : eventChance(law, event, k) };
}
