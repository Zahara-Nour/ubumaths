/**
 * Les quantiles d'un bloc ```loi (`P(X ⩽ ?) = 0,95`, chantier lois-post-bac,
 * PR L1c ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 2 et § 6e) :
 * chaque loi du bloc vue comme le module statistique la lit (points d'un
 * support discret, ou quantile d'une loi à densité), les lignes de réponse, et
 * ce que le dessin montre (l'aire ou les bâtons de l'événement, la flèche vers
 * a ou k).
 *
 * Les lignes arrivent dans l'ordre écrit de `probabilités:` : la scène les
 * glisse parmi les autres probabilités (`mergeQuantileLines`).
 *
 * @module ubumark/utils/law-quantile-scene
 */

import type { ContentLocale } from '#lib/types/locale.ts';
import type { LawData, LawQuantile } from '../types/stat-chart';
import { Fraction } from '#lib/statistics/fraction.ts';
import { formatFraction } from '#lib/statistics/format.ts';
import { roundExact } from '#lib/statistics/rounding.ts';
import { binomialDistribution } from '#lib/statistics/binomial.ts';
import { binomialTailsFloat } from '#lib/statistics/binomial-float.ts';
import { geometricProbability } from '#lib/statistics/geometric.ts';
import { poissonTails } from '#lib/statistics/poisson.ts';
import {
	hypergeometricDistribution,
	hypergeometricMoments,
	hypergeometricTails
} from '#lib/statistics/hypergeometric.ts';
import { normalQuantile, normalQuantileOf, exponentialQuantile } from '#lib/statistics/density.ts';
import { studentQuantile } from '#lib/statistics/student.ts';
import { chiSquaredQuantile } from '#lib/statistics/chi-squared.ts';
import {
	twoParameterLawOf,
	twoParameterQuantile
} from '#lib/statistics/two-parameter-densities.ts';
import type { Tail, TailPair } from '#lib/statistics/tails.ts';
import {
	betweenQuantile,
	cumulativeRatios,
	oneSideQuantile,
	pointThreshold,
	chanceValue,
	type PointLaw,
	type Ratio
} from '#lib/statistics/law-quantile.ts';
import {
	continuousBetweenLines,
	continuousOneSideLines,
	discreteBetweenLines,
	chanceText,
	discreteOneSideLines,
	quantileValueText,
	type ContinuousValue,
	type QuantileWriting
} from '#lib/statistics/quantile-text.ts';
import { asWritten } from './scatter-lines';

// =============================================================================
// Types
// =============================================================================

/** Une valeur sans arrondi, ligne pour ligne (`LawScene.indicatorValues`) */
type LineValue = { fraction?: string; float: number } | null;

/**
 * Ce que le dessin montre d'un quantile : loi à densité, l'aire entre `low`
 * et `high` (null : pas de borne) et les flèches vers a (et b) ; loi discrète,
 * les bâtons de l'événement (valeurs de `low` à `high`) et la flèche sur k.
 */
export interface QuantileDrawing {
	readonly low: number | null;
	readonly high: number | null;
	/**
	 * Les valeurs pointées, et leur écriture (« a ≈ 1,645 », « k = 8 ») ;
	 * `level` : la hauteur F(a) d'où part la lecture sur la fonction de
	 * répartition (L1f, § 6e), absente quand F ne se lit pas ainsi
	 */
	readonly marks: readonly {
		readonly x: number;
		readonly text: string;
		readonly level?: CdfLevel;
	}[];
	/** La probabilité de l'aire, écrite (`0,95`) */
	readonly probability: string;
}

/** Une hauteur lue sur F (L1f) : sa valeur et son écriture (« 0,95 ») */
export interface CdfLevel {
	readonly value: number;
	readonly text: string;
}

/** Les lignes d'un quantile, leurs valeurs, et son dessin (null : rien à dessiner) */
export interface QuantileAnswer {
	readonly lines: string[];
	readonly values: LineValue[];
	readonly drawing: QuantileDrawing | null;
}

/** Une loi à densité : son quantile, et l'écriture exacte quand elle en a une simple */
interface ContinuousAdapter {
	readonly kind: 'continuous';
	readonly quantile: (tail: Tail, p: Fraction) => ContinuousValue;
}

/** Une loi discrète : ses points, leur écriture, leur valeur */
interface DiscreteAdapter {
	readonly kind: 'discrete';
	readonly law: PointLaw;
	/** L'écriture du point i, null hors du support */
	readonly label: (i: number) => string | null;
	readonly value: (i: number) => number;
	/**
	 * Le point juste à côté de i (`step` : −1 avant, +1 après), même hors du
	 * support : `P(? < X < ?)` écrit a et b à l'extérieur des valeurs retenues
	 */
	readonly neighbor: (i: number, step: -1 | 1) => { readonly text: string; readonly x: number };
	readonly letter: 'k' | 'x';
}

// =============================================================================
// Fonctions
// =============================================================================

/** Un décimal exact écrit selon la langue (`0,025`), sinon la fraction (`1/6`) */
function exactText(value: Fraction, locale: ContentLocale): { text: string; decimal: boolean } {
	if (!value.isDecimal()) return { text: formatFraction(value), decimal: false };
	let places = 0;
	while (places < 40 && (value.num * 10n ** BigInt(places)) % value.den !== 0n) places++;
	const magnitude = value.num < 0n ? -value.num : value.num;
	const { digits } = roundExact(magnitude, value.den, places);
	const text = locale === 'en' ? digits : digits.replace('.', ',');
	return { text: value.num < 0n ? `−${text}` : text, decimal: true };
}

/** Les entiers d'une loi à valeurs entières : `8`, `−2` */
function integerLabel(i: number): string {
	return i < 0 ? `−${-i}` : String(i);
}

/** Départ de la recherche par l'approximation normale (moyenne m, écart type s) */
function normalGuess(mean: number, deviation: number) {
	return (tail: Tail, p: number): number => {
		const z = tail === 'lower' ? normalQuantile(p) : -normalQuantile(p);
		return mean + z * deviation;
	};
}

/** Une loi à valeurs entières, exacte (fractions) ou en flottants */
function integerAdapter(law: PointLaw): DiscreteAdapter {
	return {
		kind: 'discrete',
		law,
		// Hors du support, pas de valeur de X (B(2 ; 0,5), `P(X ⩾ ?) = 0,2` : aucune)
		label: (i) => (Number.isFinite(i) && i >= law.low && i <= law.high ? integerLabel(i) : null),
		value: (i) => i,
		neighbor: (i, step) => ({ text: integerLabel(i + step), x: i + step }),
		letter: 'k'
	};
}

/** B(n ; p) jusqu'à n = 1 000 : P(X ⩽ k) exactes, cumulées une fois */
function binomialAdapter(binomial: NonNullable<LawData['binomial']>): DiscreteAdapter {
	const p = Fraction.parse(binomial.p) ?? Fraction.ZERO;
	const { numerators, denominator: den } = binomialDistribution(binomial.n, p);
	const below: bigint[] = [0n];
	for (const value of numerators) below.push(below[below.length - 1] + value);
	const total = below[below.length - 1];
	const n = binomial.n;
	const q = p.toNumber();
	return integerAdapter({
		low: 0,
		high: n,
		guess: normalGuess(n * q, Math.sqrt(n * q * (1 - q))),
		floatTails: (k) => binomialTailsFloat(n, q, k),
		exactTails: (k) => {
			const index = Math.min(Math.max(k + 1, 0), n + 1);
			return { lower: { num: below[index], den }, upper: { num: total - below[index], den } };
		}
	});
}

/** B(n ; p) au-delà de n = 1 000 : en flottants */
function binomialFloatAdapter(binomial: NonNullable<LawData['binomialFloat']>): DiscreteAdapter {
	const q = (Fraction.parse(binomial.p) ?? Fraction.ZERO).toNumber();
	const n = binomial.n;
	return integerAdapter({
		low: 0,
		high: n,
		guess: normalGuess(n * q, Math.sqrt(n * q * (1 - q))),
		floatTails: (k) => binomialTailsFloat(n, q, k)
	});
}

/** Au-delà, la loi géométrique passe aux flottants (les fractions auraient des milliers de chiffres) */
const GEOMETRIC_EXACT_MAX_K = 1000;

/** G(p) : valeurs à partir de 1 ; exacte jusqu'à k = 1 000 */
function geometricAdapter(geometric: NonNullable<LawData['geometric']>): DiscreteAdapter {
	const p = Fraction.parse(geometric.p) ?? Fraction.ONE;
	const logQ = Math.log1p(-p.toNumber());
	const floatTails = (k: number): TailPair =>
		k < 1 ? { lower: 0, upper: 1 } : { lower: -Math.expm1(k * logQ), upper: Math.exp(k * logQ) };
	return integerAdapter({
		low: 1,
		high: Infinity,
		guess: (tail, level) => {
			const k = Math.log(tail === 'lower' ? 1 - level : level) / logQ;
			return Number.isFinite(k) ? Math.max(1, Math.ceil(k)) : 1;
		},
		floatTails,
		exactTails: (k) =>
			k > GEOMETRIC_EXACT_MAX_K
				? null
				: { lower: geometricProbability(p, 1, k), upper: geometricProbability(p, k + 1, null) }
	});
}

/** U(a ; b) discrète : (k − a + 1)/(b − a + 1) */
function uniformAdapter(uniform: NonNullable<LawData['uniform']>): DiscreteAdapter {
	const { a, b } = uniform;
	const den = BigInt(b - a + 1);
	const count = (k: number) => BigInt(Math.min(Math.max(k - a + 1, 0), b - a + 1));
	const exactTails = (k: number) => ({
		lower: { num: count(k), den },
		upper: { num: den - count(k), den }
	});
	return integerAdapter({
		low: a,
		high: b,
		guess: (tail, level) => a + (tail === 'lower' ? level : 1 - level) * (b - a),
		floatTails: (k) => {
			const { lower } = exactTails(k);
			const value = Number(lower.num) / Number(den);
			return { lower: value, upper: 1 - value };
		},
		exactTails
	});
}

/** H(N ; K ; n) (L4b-H) : P(X ⩽ k) exactes, cumulées une fois, comme la loi binomiale */
function hypergeometricAdapter(hyper: NonNullable<LawData['hypergeometric']>): DiscreteAdapter {
	const distribution = hypergeometricDistribution(hyper.population, hyper.successes, hyper.draws);
	const { lowest, highest, numerators, denominator: den } = distribution;
	const below: bigint[] = [0n];
	for (const value of numerators) below.push(below[below.length - 1] + value);
	const total = below[below.length - 1];
	const moments = hypergeometricMoments(distribution);
	return integerAdapter({
		low: lowest,
		high: highest,
		guess: normalGuess(moments.expectation.toNumber(), moments.deviation),
		floatTails: hypergeometricTails(distribution),
		exactTails: (k) => {
			const index = Math.min(Math.max(k - lowest + 1, 0), highest - lowest + 1);
			return { lower: { num: below[index], den }, upper: { num: total - below[index], den } };
		}
	});
}

/** P(λ) : en flottants */
function poissonAdapter(poisson: NonNullable<LawData['poisson']>): DiscreteAdapter {
	const lambda = (Fraction.parse(poisson.lambda) ?? Fraction.ONE).toNumber();
	return integerAdapter({
		low: 0,
		high: Infinity,
		guess: (tail, level) => Math.max(0, normalGuess(lambda, Math.sqrt(lambda))(tail, level)),
		floatTails: (k) => poissonTails(lambda, k)
	});
}

/** Une loi donnée par un tableau : ses valeurs rangées dans l'ordre, exactes */
function tableAdapter(law: LawData, locale: ContentLocale): DiscreteAdapter {
	const rows = law.values
		.map((written, i) => ({
			written,
			value: Fraction.parse(written) ?? Fraction.ZERO,
			probability:
				// La loi calculée d'une somme (L1e) : fractions sans plafond de chiffres
				Fraction.parse(law.probabilities[i] ?? '') ??
				Fraction.parseComputed(law.probabilities[i] ?? '') ??
				Fraction.ZERO
		}))
		.sort((left, right) => (left.value.greaterThan(right.value) ? 1 : -1));
	const cumulative = cumulativeRatios(rows.map((row) => row.probability));
	const total = cumulative[cumulative.length - 1] ?? { num: 1n, den: 1n };
	const last = rows.length - 1;
	const at = (i: number): Ratio => (i < 0 ? { num: 0n, den: 1n } : cumulative[Math.min(i, last)]);
	const exactTails = (i: number) => {
		const lower = at(i);
		return {
			lower,
			upper: { num: total.num * lower.den - lower.num * total.den, den: total.den * lower.den }
		};
	};
	return {
		kind: 'discrete',
		law: {
			low: 0,
			high: last,
			guess: () => 0,
			floatTails: (i) => {
				const { lower } = exactTails(i);
				const value = Number(lower.num) / Number(lower.den);
				return { lower: value, upper: 1 - value };
			},
			exactTails
		},
		label: (i) => (i >= 0 && i <= last ? asWritten(rows[i].written, locale) : null),
		value: (i) => rows[Math.min(Math.max(i, 0), last)].value.toNumber(),
		neighbor: (i, step) => {
			const j = i + step;
			if (j >= 0 && j <= last)
				return { text: asWritten(rows[j].written, locale), x: rows[j].value.toNumber() };
			// Avant la première valeur, après la dernière : une unité plus loin
			const beyond = rows[i].value.add(new Fraction(BigInt(step), 1n));
			return { text: exactText(beyond, locale).text, x: beyond.toNumber() };
		},
		letter: 'x'
	};
}

/** μ écrit exact : P(X ⩽ μ) = 1/2 pour une loi symétrique */
const HALF = new Fraction(1n, 2n);

/** Une loi à densité : son quantile, exact quand la loi en a une forme simple */
function densityAdapter(
	density: NonNullable<LawData['density']>,
	locale: ContentLocale
): ContinuousAdapter {
	const law = density.law;
	const quantile = (tail: Tail, p: Fraction): ContinuousValue => {
		const level = p.toNumber();
		switch (law.family) {
			case 'normal': {
				const mu = Fraction.parse(law.mu) ?? Fraction.ZERO;
				const sigma = Math.sqrt((Fraction.parse(law.variance) ?? Fraction.ONE).toNumber());
				if (p.equals(HALF)) return { value: mu.toNumber(), exact: exactText(mu, locale) };
				return { value: normalQuantileOf(mu.toNumber(), sigma, tail, level) };
			}
			case 'student': {
				const nu = (Fraction.parse(law.nu) ?? Fraction.ONE).toNumber();
				if (p.equals(HALF)) return { value: 0, exact: { text: '0', decimal: true } };
				return { value: studentQuantile(nu, tail, level) };
			}
			case 'chi-squared': {
				const nu = (Fraction.parse(law.nu) ?? Fraction.ONE).toNumber();
				return { value: chiSquaredQuantile(nu, tail, level) };
			}
			// F(d₁ ; d₂), Γ(k ; λ), Bêta(a ; b) (L4b) ; Bêta(a ; a) est symétrique : la médiane vaut 1/2
			case 'fisher':
			case 'gamma':
			case 'beta': {
				const shaped = twoParameterLawOf(law);
				if (law.family === 'beta' && p.equals(HALF) && shaped.first.equals(shaped.second)) {
					return { value: 0.5, exact: exactText(HALF, locale) };
				}
				return { value: twoParameterQuantile(shaped, tail, level) };
			}
			case 'exponential': {
				const lambda = Fraction.parse(law.lambda) ?? Fraction.ONE;
				return {
					value: exponentialQuantile(lambda.toNumber(), tail, level),
					exact: { text: exponentialExact(tail, p, law.lambda, locale), decimal: false }
				};
			}
			case 'uniform': {
				const a = Fraction.parse(law.a) ?? Fraction.ZERO;
				const b = Fraction.parse(law.b) ?? Fraction.ONE;
				// P(X ⩽ x) = (x − a)/(b − a) : x = a + p(b − a) ; P(X > x) = p : x = b − p(b − a)
				const shift = p.mul(b.sub(a));
				const value = tail === 'lower' ? a.add(shift) : b.sub(shift);
				return { value: value.toNumber(), exact: exactText(value, locale) };
			}
		}
	};
	return { kind: 'continuous', quantile };
}

/**
 * Le quantile exact de E(λ) : P(X ⩽ a) = p donne a = −ln(1 − p)/λ, P(X > a) = p
 * donne a = −ln(p)/λ ; ln(1/q) quand 1/q est entier (« ln(20)/0,5 »).
 */
function exponentialExact(tail: Tail, p: Fraction, lambdaText: string, locale: ContentLocale) {
	const q = tail === 'lower' ? Fraction.ONE.sub(p) : p;
	const logarithm = q.num === 1n ? `ln(${q.den})` : `−ln(${exactText(q, locale).text})`;
	const lambda = Fraction.parse(lambdaText) ?? Fraction.ONE;
	if (lambda.equals(Fraction.ONE)) return logarithm;
	const shown = asWritten(lambdaText, locale);
	return `${logarithm}/${shown.includes('/') ? `(${shown})` : shown}`;
}

/** La loi du bloc vue par le calcul des quantiles */
function adapterOf(law: LawData, locale: ContentLocale): ContinuousAdapter | DiscreteAdapter {
	if (law.binomial !== null) return binomialAdapter(law.binomial);
	if (law.binomialFloat != null) return binomialFloatAdapter(law.binomialFloat);
	if (law.geometric !== null) return geometricAdapter(law.geometric);
	if (law.poisson != null) return poissonAdapter(law.poisson);
	if (law.hypergeometric != null) return hypergeometricAdapter(law.hypergeometric);
	if (law.uniform !== null) return uniformAdapter(law.uniform);
	if (law.density !== null) return densityAdapter(law.density, locale);
	return tableAdapter(law, locale);
}

/** Les décimales de la loi (`arrondi:`, 3 par défaut) */
function placesOf(law: LawData): number {
	return (
		law.binomial?.places ??
		law.binomialFloat?.places ??
		law.geometric?.places ??
		law.poisson?.places ??
		law.hypergeometric?.places ??
		law.uniform?.places ??
		law.density?.places ??
		3
	);
}

/** Le nombre de lignes `probabilités:` qu'écrit la loi elle-même (les quantiles ôtés) */
export function lawQueryCount(law: LawData): number {
	return (
		law.binomial?.queries.length ??
		law.binomialFloat?.queries.length ??
		law.geometric?.queries.length ??
		law.poisson?.queries.length ??
		law.hypergeometric?.queries.length ??
		law.uniform?.queries.length ??
		law.density?.queries.length ??
		law.tableQueries?.length ??
		0
	);
}

/** L'écriture d'une valeur pointée sur le dessin : « a ≈ 1,645 », « a = 0 » */
function markText(name: string, value: ContinuousValue, writing: QuantileWriting): string {
	if (value.exact?.decimal === true) return `${name} = ${value.exact.text}`;
	return `${name} ≈ ${quantileValueText(value.value, writing.places, writing.locale)}`;
}

/** Un quantile : ses lignes, ses valeurs, son dessin */
function answer(
	law: LawData,
	quantile: LawQuantile,
	adapter: ContinuousAdapter | DiscreteAdapter,
	locale: ContentLocale
): QuantileAnswer {
	const p = Fraction.parse(quantile.probability) ?? HALF;
	const writing: QuantileWriting = {
		variable: law.variable,
		shape: quantile.shape,
		shownP: asWritten(quantile.probability, locale),
		p,
		places: placesOf(law),
		locale
	};
	const half = Fraction.ONE.sub(p).mul(HALF);
	const shownHalf = exactText(half, locale).text;
	const shownP = writing.shownP;
	const toValues = (values: (number | null)[]): LineValue[] =>
		values.map((value) => (value === null ? null : { float: value }));
	/** La hauteur F(a) = q, écrite exactement (« 0,025 ») */
	const level = (q: Fraction): CdfLevel => ({
		value: q.toNumber(),
		text: exactText(q, locale).text
	});

	if (adapter.kind === 'continuous') {
		if (quantile.shape === 'between') {
			const low = adapter.quantile('lower', half);
			const high = adapter.quantile('upper', half);
			const written = continuousBetweenLines(
				writing,
				low,
				high,
				quantile.strict === true,
				shownHalf
			);
			return {
				lines: written.lines,
				values: toValues(written.values),
				drawing: {
					low: low.value,
					high: high.value,
					marks: [
						{ x: low.value, text: markText('a', low, writing), level: level(half) },
						{
							x: high.value,
							text: markText('b', high, writing),
							level: level(Fraction.ONE.sub(half))
						}
					],
					probability: shownP
				}
			};
		}
		const tail: Tail = quantile.shape === '⩽' || quantile.shape === '<' ? 'lower' : 'upper';
		const value = adapter.quantile(tail, p);
		const written = continuousOneSideLines(writing, value);
		return {
			lines: written.lines,
			values: toValues(written.values),
			drawing: Number.isFinite(value.value)
				? {
						low: tail === 'lower' ? null : value.value,
						high: tail === 'lower' ? value.value : null,
						marks: [
							{
								x: value.value,
								text: markText('a', value, writing),
								// P(X ⩾ a) = p : F(a) = 1 − p
								level: level(tail === 'lower' ? p : Fraction.ONE.sub(p))
							}
						],
						probability: shownP
					}
				: null
		};
	}

	if (quantile.shape === 'between') {
		const result = betweenQuantile(adapter.law, p);
		const strict = quantile.strict === true;
		// `<` : a et b juste à l'extérieur des valeurs retenues, P(a < X < b) = P(low ⩽ X ⩽ high)
		const at = (i: number) => ({ text: adapter.label(i) ?? integerLabel(i), x: adapter.value(i) });
		const a = strict ? adapter.neighbor(result.low, -1) : at(result.low);
		const b = strict ? adapter.neighbor(result.high, 1) : at(result.high);
		const written = discreteBetweenLines(
			writing,
			result,
			{ a: a.text, b: b.text },
			strict,
			shownHalf
		);
		return {
			lines: written.lines,
			values: toValues(written.values),
			drawing: {
				// Les bâtons coloriés : les valeurs retenues, bornes comprises
				low: adapter.value(result.low),
				high: adapter.value(result.high),
				marks: [
					{ x: a.x, text: `a = ${a.text}` },
					{ x: b.x, text: `b = ${b.text}` }
				],
				probability: shownP
			}
		};
	}
	const result = oneSideQuantile(adapter.law, quantile.shape, p);
	const written = discreteOneSideLines(
		writing,
		result,
		adapter.label,
		adapter.letter,
		adapter.value
	);
	const found = adapter.label(result.index) !== null;
	const k = adapter.value(result.index);
	// Les valeurs de l'événement : X ⩽ k, X < k, X ⩾ k, X > k
	const bounds: Record<typeof quantile.shape, { low: number | null; high: number | null }> = {
		'⩽': { low: null, high: k },
		'<': { low: null, high: k - 1e-9 },
		'⩾': { low: k, high: null },
		'>': { low: k + 1e-9, high: null }
	};
	return {
		lines: written.lines,
		values: toValues(written.values),
		drawing: found
			? {
					...bounds[quantile.shape],
					marks: [
						{
							x: k,
							text: `${adapter.letter} = ${adapter.label(result.index)}`,
							// `⩽` seulement : le saut de F en k franchit p ; les autres formes
							// ne se lisent pas d'un trait sur l'escalier
							...(quantile.shape === '⩽' && { level: level(p) })
						}
					],
					probability: shownP
				}
			: null
	};
}

/** Les réponses de tous les quantiles de la loi, dans l'ordre de `law.quantiles` */
export function quantileAnswers(law: LawData, locale: ContentLocale): QuantileAnswer[] {
	const quantiles = law.quantiles ?? [];
	if (quantiles.length === 0) return [];
	const adapter = adapterOf(law, locale);
	return quantiles.map((quantile) => answer(law, quantile, adapter, locale));
}

/**
 * Les lignes de la loi, les quantiles glissés parmi ses probabilités dans
 * l'ordre écrit. Les probabilités de la loi sont ses `count` dernières lignes.
 */
export function mergeQuantileLines<T>(
	lines: readonly T[],
	count: number,
	quantiles: readonly LawQuantile[],
	answers: readonly T[][]
): T[] {
	const base = lines.length - count;
	const merged: T[] = lines.slice(0, base);
	let next = base;
	let quantile = 0;
	for (let position = 0; position < count + quantiles.length; position++) {
		if (quantile < quantiles.length && quantiles[quantile].position === position) {
			merged.push(...answers[quantile]);
			quantile++;
		} else if (next < lines.length) {
			merged.push(lines[next++]);
		}
	}
	return merged;
}

/**
 * `intervalle:` et `seuil:` de B(n ; p) au-delà de n = 1 000 (L1c) : les mêmes
 * lignes que jusqu'à n = 1 000 (`intervalLines`, `thresholdLine` de la scène),
 * les probabilités approchées. L'intervalle d'abord, puis le seuil.
 */
export function binomialFloatRuleLines(
	binomial: NonNullable<LawData['binomialFloat']>,
	variable: string,
	locale: ContentLocale
): { lines: string[]; values: LineValue[] } {
	const adapter = binomialFloatAdapter(binomial);
	const lines: string[] = [];
	const values: LineValue[] = [];
	const level = binomial.interval == null ? null : Fraction.parse(binomial.interval);
	if (level !== null) {
		const { low, high, inside } = betweenQuantile(adapter.law, level);
		const shownLevel = exactText(level, locale).text;
		const shownHalf = exactText(Fraction.ONE.sub(level).mul(HALF), locale).text;
		// Au moins les décimales du niveau, comme jusqu'à n = 1 000
		const places = Math.max(binomial.places, shownLevel.split(/[.,]/)[1]?.length ?? 0);
		const probability = chanceText(inside, places, locale);
		lines.push(
			locale === 'en'
				? `I = [${low}, ${high}]: P(${variable} ∈ I) ${probability} ⩾ ${shownLevel}`
				: `I = [${low} ; ${high}] : P(${variable} ∈ I) ${probability} ⩾ ${shownLevel}`,
			locale === 'en'
				? `a and b chosen so that P(${variable} < a) ⩽ ${shownHalf} and P(${variable} > b) ⩽ ${shownHalf}`
				: `a et b choisis pour que P(${variable} < a) ⩽ ${shownHalf} et P(${variable} > b) ⩽ ${shownHalf}`
		);
		values.push({ float: chanceValue(inside) }, null);
	}
	const threshold = binomial.threshold ?? null;
	if (threshold !== null) {
		const alpha = Fraction.parse(threshold.alpha) ?? HALF;
		const result = pointThreshold(adapter.law, threshold.event, threshold.comparison, alpha);
		const shownAlpha = asWritten(threshold.alpha, locale);
		const condition = `P(${variable} ${threshold.event} k) ${threshold.comparison} ${shownAlpha}`;
		const last = String(binomial.n);
		if (result.k === null || result.chance === null) {
			lines.push(
				locale === 'en'
					? `no k from 0 to ${last} satisfies ${condition}`
					: `aucun k de 0 à ${last} ne vérifie ${condition}`
			);
			values.push(null);
		} else {
			const reached = `P(${variable} ${threshold.event} ${result.k}) ${chanceText(result.chance, binomial.places, locale)}`;
			const which = result.smallest
				? locale === 'en'
					? 'smallest'
					: 'petit'
				: locale === 'en'
					? 'largest'
					: 'grand';
			lines.push(
				locale === 'en'
					? `${which} k such that ${condition}: k = ${result.k} (${reached})`
					: `plus ${which} k tel que ${condition} : k = ${result.k} (${reached})`
			);
			values.push({ float: chanceValue(result.chance) });
		}
	}
	return { lines, values };
}
