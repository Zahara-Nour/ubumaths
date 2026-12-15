/**
 * Les approximations du bloc ```loi (chantier lois-post-bac, PR L1d ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 4, § 6d, Q-L1-5 (a)) :
 *
 * - `approximation: N` / `P` (paramètres choisis), `B` pour une loi
 *   hypergéométrique (L4b-H), `N(30 ; 21)` (écrits),
 *   `Z ~ N(0 ; 1)` (la loi d'une variable de l'élève, `.approcher T par Z`) ;
 * - sous chaque probabilité, sa valeur avec la loi qui approche et l'écart ;
 *   d'une loi à valeurs entières vers une loi à densité, sans PUIS avec la
 *   correction de continuité ;
 * - les données du dessin (bâtons autour de l'espérance, courbe ou bâtons
 *   hachurés), que la scène met en forme.
 *
 * Calculs : `statistics/approximation.ts` ; la probabilité exacte est
 * recalculée en flottants par ses queues pour l'écart (la ligne exacte reste
 * celle de la loi, en fractions quand elle l'est).
 *
 * @module ubumark/utils/law-approximation
 */

import {
	approximatingTailLaw,
	chooseBinomial,
	chooseNormal,
	choosePoisson,
	continuousEvent,
	DENSITY_TO_DISCRETE,
	isDiscreteSource,
	sourceMoments,
	sourceTailLaw,
	type ApproximatingLaw,
	type SourceLaw
} from '#lib/statistics/approximation.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import { eventProbability, type LawEvent } from '#lib/statistics/law-events.ts';
import {
	floatProbabilityText,
	smallProbabilityText,
	type FloatProbability
} from '#lib/statistics/probability-text.ts';
import type { ContentLocale } from '#lib/types/locale.ts';
import type { DensityQuery, LawApproximation, LawData } from '../types/stat-chart';
import { asWritten } from './scatter-lines';

// =============================================================================
// Types
// =============================================================================

/** Les valeurs entières dessinées (L1d), ou leur nombre quand il y en a trop */
export type ApproximationWindow =
	{ drawn: true; first: number; last: number } | { drawn: false; count: number | null };

/** Les lignes d'une approximation : l'annonce, puis celles de chaque probabilité */
export interface ApproximationLines {
	header: string;
	/** Ligne pour ligne avec les probabilités de la loi (hors quantiles) */
	perQuery: string[][];
}

// =============================================================================
// Constantes
// =============================================================================

/** `N`, `P`, ou une loi écrite, précédée ou non de sa variable (`Z ~ N(0 ; 1)`) */
const WRITTEN_LAW =
	/^(?:([A-Z])\s*~\s*)?(N|P|Poisson|T|Student|χ\s*[²2]|[kK]hi\s*(?:2|²|-?deux))\s*\(\s*([^;()]+?)\s*(?:;\s*([^;()]+?)\s*)?\)$/;

/** λ et ν au plus, comme les lois du bloc (phase 0, § 1) */
const MAX_PARAMETER = 1_000_000;

const FORM = 'écrire N, P, ou une loi N(μ ; σ²), P(λ), T(ν), χ²(ν)';

/** Au-delà, pas de bâtons : le dessin serait illisible (les lignes restent) */
const MAX_BARS = 60;

/** Décimales des queues de la mention, celles des bâtons (L1d-bis) */
const TAIL_PLACES = 3;

// =============================================================================
// Fonctions — la loi exacte et celle qui approche
// =============================================================================

/** Un paramètre écrit (`0,3`, `30 %`, `1/3`) en fraction ; 0 s'il ne se lit pas (le parseur l'a vérifié) */
function read(text: string): Fraction {
	return Fraction.parse(text) ?? Fraction.ZERO;
}

/** La loi du bloc, pour le calcul ; null pour une loi donnée par un tableau */
export function sourceOfLaw(law: LawData): SourceLaw | null {
	if (law.binomial !== null)
		return { family: 'binomial', n: law.binomial.n, p: read(law.binomial.p) };
	if (law.binomialFloat != null) {
		return { family: 'binomial', n: law.binomialFloat.n, p: read(law.binomialFloat.p) };
	}
	if (law.geometric !== null) return { family: 'geometric', p: read(law.geometric.p) };
	if (law.poisson != null) return { family: 'poisson', lambda: read(law.poisson.lambda) };
	if (law.hypergeometric != null) {
		const { population, successes, draws } = law.hypergeometric;
		return { family: 'hypergeometric', population, successes, draws };
	}
	if (law.uniform !== null) return { family: 'uniform', a: law.uniform.a, b: law.uniform.b };
	if (law.density === null) return null;
	const density = law.density.law;
	switch (density.family) {
		case 'uniform':
			return { family: 'uniform-density', a: read(density.a), b: read(density.b) };
		case 'exponential':
			return { family: 'exponential', lambda: read(density.lambda) };
		case 'normal':
			return { family: 'normal', mu: read(density.mu), variance: read(density.variance) };
		case 'student':
			return { family: 'student', nu: read(density.nu) };
		case 'chi-squared':
			return { family: 'chi-squared', nu: read(density.nu) };
		case 'fisher':
		case 'gamma':
		case 'beta':
			return { family: density.family, first: read(density.first), second: read(density.second) };
	}
}

/** Les paramètres écrits de la loi du bloc : l'un est-il décimal (`0,3`, `30 %`) ? */
function writtenDecimal(law: LawData): boolean {
	const written = [
		law.binomial?.p,
		law.binomialFloat?.p,
		law.geometric?.p,
		law.poisson?.lambda,
		...(law.density === null ? [] : Object.values(law.density.law))
	];
	return written.some((text) => typeof text === 'string' && /[.,%]/.test(text));
}

/** Un paramètre choisi, écrit pour le bloc : entier, décimal (`2,5`) si la loi l'est, sinon fraction */
function parameterText(value: Fraction, decimal: boolean): string {
	if (value.den === 1n) return value.num.toString();
	if (decimal && value.isDecimal()) {
		let places = 0;
		// Jusqu'à 40 décimales, comme σ² de `.normale` : une valeur tronquée servirait au calcul
		while (places < 40 && (value.num * 10n ** BigInt(places)) % value.den !== 0n) places++;
		const scaled = (value.num * 10n ** BigInt(places)) / value.den;
		const negative = scaled < 0n;
		const digits = (negative ? -scaled : scaled).toString().padStart(places + 1, '0');
		return `${negative ? '-' : ''}${digits.slice(0, -places)},${digits.slice(-places)}`;
	}
	return value.toString();
}

/** Un paramètre écrit par l'auteur, strictement positif (et au plus 1 000 000 pour λ et ν) */
function positive(text: string, name: string, law: string, bounded: boolean): Fraction | string {
	const value = Fraction.parse(text);
	if (value === null || value.isNegative() || value.equals(Fraction.ZERO)) {
		return `${law} : ${name} est un nombre strictement positif`;
	}
	if (bounded && value.toNumber() > MAX_PARAMETER) {
		return `${law} : ${name} au plus 1 000 000`;
	}
	return value;
}

/** La loi écrite (`N(30 ; 21)`, `T(10)`…) ; un message si elle ne se lit pas */
function writtenApproximation(
	family: string,
	first: string,
	second: string | undefined
): LawApproximation['law'] | string {
	if (family === 'N') {
		if (second === undefined) return FORM;
		if (Fraction.parse(first) === null) return 'N(μ ; σ²) : μ est un nombre';
		const variance = positive(second, 'σ²', 'N(μ ; σ²)', false);
		return typeof variance === 'string'
			? variance
			: { family: 'normal', mu: first, variance: second };
	}
	if (second !== undefined) return FORM;
	if (family === 'P' || family === 'Poisson') {
		const lambda = positive(first, 'λ', 'P(λ)', true);
		return typeof lambda === 'string' ? lambda : { family: 'poisson', lambda: first };
	}
	const name = family === 'T' || family === 'Student' ? 'T(ν)' : 'χ²(ν)';
	const nu = positive(first, 'ν', name, true);
	if (typeof nu === 'string') return nu;
	return name === 'T(ν)' ? { family: 'student', nu: first } : { family: 'chi-squared', nu: first };
}

/**
 * `approximation:` lue et vérifiée contre la loi du bloc : la loi qui approche,
 * ou le refus (sans « Ligne N : »). `drawn` : `diagramme: oui`.
 */
export function parseApproximation(
	written: string,
	law: LawData,
	drawn: boolean
): LawApproximation | string {
	const source = sourceOfLaw(law);
	if (source === null) {
		// La loi d'une somme calculée (L1e) : l'élève n'a écrit aucun tableau
		return law.sum === undefined
			? 'pas encore pour une loi donnée par un tableau'
			: `pas encore pour la loi de ${law.variable} = ${law.sum.left} + ${law.sum.right} : seules les sommes binomiales, de Poisson, normales ou du khi-deux s’approchent`;
	}
	const text = written.trim();
	const decimal = writtenDecimal(law);
	const variable = law.variable;
	if (text === 'N') {
		const chosen = chooseNormal(source, variable);
		if (!chosen.ok) return chosen.message;
		return {
			law: {
				family: 'normal',
				mu: parameterText(chosen.law.mu, decimal),
				variance: parameterText(chosen.law.variance, decimal)
			},
			variable: null,
			chosen: 'moments',
			drawn
		};
	}
	if (text === 'P') {
		const chosen = choosePoisson(source, variable, (value) =>
			asWritten(parameterText(value, decimal), 'fr')
		);
		if (!chosen.ok) return chosen.message;
		return {
			law: { family: 'poisson', lambda: parameterText(chosen.law.lambda, decimal) },
			variable: null,
			chosen: 'expectation',
			drawn
		};
	}
	if (text === 'B') {
		const chosen = chooseBinomial(source, variable);
		if (!chosen.ok) return chosen.message;
		return {
			// p = K/N en décimal quand il tombe juste (0,125), sinon en fraction (4/30 → 2/15)
			law: { family: 'binomial', n: chosen.law.n, p: parameterText(chosen.law.p, true) },
			variable: null,
			chosen: 'with-replacement',
			drawn
		};
	}
	const match = WRITTEN_LAW.exec(text);
	if (match === null) return FORM;
	const [, name, family, first, second] = match;
	if (name === variable)
		return `${variable} ne s’approche pas par elle-même : choisis une autre lettre`;
	const approximating = writtenApproximation(family, first, second);
	if (typeof approximating === 'string') return approximating;
	if (approximating.family === 'poisson' && !isDiscreteSource(source)) return DENSITY_TO_DISCRETE;
	return { law: approximating, variable: name ?? null, chosen: null, drawn };
}

/** La loi qui approche, en fractions */
export function approximatingOf(approximation: LawApproximation): ApproximatingLaw {
	const law = approximation.law;
	switch (law.family) {
		case 'normal':
			return { family: 'normal', mu: read(law.mu), variance: read(law.variance) };
		case 'poisson':
			return { family: 'poisson', lambda: read(law.lambda) };
		case 'binomial':
			return { family: 'binomial', n: law.n, p: read(law.p) };
		case 'student':
			return { family: 'student', nu: read(law.nu) };
		case 'chi-squared':
			return { family: 'chi-squared', nu: read(law.nu) };
	}
}

/** « N(30 ; 21) », « Z ~ N(0 ; 1) » */
export function approximationName(approximation: LawApproximation, locale: ContentLocale): string {
	const law = approximation.law;
	const w = (text: string) => asWritten(text, locale);
	const name =
		law.family === 'normal'
			? `N(${w(law.mu)} ; ${w(law.variance)})`
			: law.family === 'poisson'
				? `P(${w(law.lambda)})`
				: law.family === 'binomial'
					? locale === 'en'
						? `B(${law.n}, ${w(law.p)})`
						: `B(${law.n} ; ${w(law.p)})`
					: law.family === 'student'
						? `T(${w(law.nu)})`
						: `χ²(${w(law.nu)})`;
	return approximation.variable === null ? name : `${approximation.variable} ~ ${name}`;
}

// =============================================================================
// Fonctions — les lignes
// =============================================================================

/** Un nombre de borne : « 25,5 », « −0,5 » */
function boundText(value: number, locale: ContentLocale): string {
	const text = String(Number(value.toPrecision(15)));
	return asWritten(text, locale);
}

/** Un côté d'événement en bornes numériques : « X ⩽ 25,5 », « 24,5 ⩽ X ⩽ 25,5 », « X = 30 » */
function sideText(
	variable: string,
	low: number | null,
	high: number | null,
	locale: ContentLocale
) {
	const b = (value: number) => boundText(value, locale);
	if (low === null && high === null) return variable;
	if (low === null) return `${variable} ⩽ ${b(high!)}`;
	if (high === null) return `${variable} ⩾ ${b(low)}`;
	if (low === high) return `${variable} = ${b(low)}`;
	return `${b(low)} ⩽ ${variable} ⩽ ${b(high)}`;
}

/** L'événement écrit : « P(X ⩽ 24) », « P(X ⩽ 24,5 ou X ⩾ 35,5) », « P(X ⩾ 35 | X ⩾ 30) » */
function eventText(variable: string, event: LawEvent, locale: ContentLocale): string {
	let main: string;
	if (event.complement === true) {
		const sides = [
			...(event.low === null ? [] : [`${variable} ⩽ ${boundText(event.low, locale)}`]),
			...(event.high === null ? [] : [`${variable} ⩾ ${boundText(event.high, locale)}`])
		];
		main = sides.join(locale === 'en' ? ' or ' : ' ou ');
	} else {
		main = sideText(variable, event.low, event.high, locale);
	}
	// Une condition qui couvre tout le support (P(X ⩽ 25 | X ⩾ 0)) ne dit rien : pas écrite
	const condition = event.condition;
	if (condition === undefined || (condition.low === null && condition.high === null)) {
		return `P(${main})`;
	}
	const given = sideText(variable, condition.low, condition.high, locale);
	return `P(${main} | ${given})`;
}

/** L'écriture d'un événement du bloc, comme la ligne exacte la montre (vrai signe moins) */
function shownDisplay(display: string, locale: ContentLocale): string {
	const marked = locale === 'en' ? display.replace(/,/g, '.') : display.replace(/\./g, ',');
	return marked.replace(/-/g, '−');
}

/** Une requête de loi à valeurs entières en événement (bornes entières, null : pas de borne) */
function discreteEvent(query: {
	low: number;
	high: number | null;
	complement?: boolean;
	condition?: { low: number; high: number | null };
	given?: number | null;
}): LawEvent {
	const bound = (value: number | null) => (value === null || value === Infinity ? null : value);
	const condition =
		query.condition !== undefined
			? { low: query.condition.low, high: bound(query.condition.high) }
			: query.given !== undefined && query.given !== null
				? { low: query.given, high: null }
				: undefined;
	return {
		low: query.low,
		high: bound(query.high),
		...(condition !== undefined && { condition }),
		...(query.complement === true && { complement: true })
	};
}

/** Une probabilité de loi à densité en événement ; null pour P(X = x), qui vaut 0 */
function densityEvent(query: DensityQuery): LawEvent | null {
	if (query.point) return null;
	const value = (text: string | null) =>
		text === null ? null : (Fraction.parse(text)?.toNumber() ?? null);
	if (query.given !== null) {
		return {
			low: value(query.low),
			high: null,
			condition: { low: value(query.given), high: null }
		};
	}
	return {
		low: value(query.low),
		high: value(query.high),
		...(query.complement === true && { complement: true })
	};
}

/** Les probabilités de la loi, dans l'ordre : leur écriture et leur événement */
function queriesOf(law: LawData): { display: string; event: LawEvent | null }[] {
	const discrete =
		law.binomial?.queries ??
		law.binomialFloat?.queries ??
		law.geometric?.queries ??
		law.poisson?.queries ??
		law.hypergeometric?.queries ??
		law.uniform?.queries;
	if (discrete !== undefined) {
		return discrete.map((query) => ({ display: query.display, event: discreteEvent(query) }));
	}
	return (law.density?.queries ?? []).map((query) => ({
		display: query.display,
		event: densityEvent(query)
	}));
}

/**
 * L'écart entre la probabilité exacte et l'approchée, à deux chiffres
 * significatifs ; près de 1, lu sur les événements contraires (qui gardent
 * leurs chiffres)
 */
function gapText(exact: FloatProbability, approximate: FloatProbability, locale: ContentLocale) {
	const gap =
		exact.value > 0.5
			? Math.abs(exact.complement - approximate.complement)
			: Math.abs(exact.value - approximate.value);
	const text = gap <= 0 ? '< 10⁻³⁰⁰' : `≈ ${smallProbabilityText(gap, locale)}`;
	return locale === 'en' ? `difference ${text}` : `écart ${text}`;
}

/**
 * La condition usuelle de l'approximation de H(N ; K ; n) par B(n ; K/N),
 * n ⩽ N/10 (phase 0 du lot 4, § 1) : rappelée, et dite non remplie
 */
function withReplacementCondition(law: LawData, locale: ContentLocale): string {
	const { population, draws } = law.hypergeometric!;
	const tenth = asWritten(parameterText(new Fraction(BigInt(population), 10n), true), locale);
	const met = draws * 10 <= population;
	if (locale === 'en') {
		return met
			? ` (n ⩽ N/10: ${draws} ⩽ ${tenth})`
			: `; usual condition n ⩽ N/10 not met (${draws} > ${tenth})`;
	}
	return met
		? ` (n ⩽ N/10 : ${draws} ⩽ ${tenth})`
		: ` ; condition usuelle n ⩽ N/10 non remplie (${draws} > ${tenth})`;
}

/** L'annonce : « Approximation : N(30 ; 21), même espérance et même variance que X » */
function headerText(law: LawData, locale: ContentLocale) {
	const approximation = law.approximation!;
	const variable = law.variable;
	const name = approximationName(approximation, locale);
	const condition =
		approximation.chosen === 'with-replacement' ? withReplacementCondition(law, locale) : '';
	if (locale === 'en') {
		const why =
			approximation.chosen === 'moments'
				? `, same mean and variance as ${variable}`
				: approximation.chosen === 'expectation'
					? `, same mean as ${variable}`
					: approximation.chosen === 'with-replacement'
						? ', the same draws with replacement'
						: '';
		return `Approximation: ${name}${why}${condition}`;
	}
	const why =
		approximation.chosen === 'moments'
			? `, même espérance et même variance que ${variable}`
			: approximation.chosen === 'expectation'
				? `, même espérance que ${variable}`
				: approximation.chosen === 'with-replacement'
					? ', les mêmes tirages avec remise'
					: '';
	return `Approximation : ${name}${why}${condition}`;
}

/**
 * Les lignes d'une approximation : l'annonce, et sous chaque probabilité sa
 * valeur avec la loi qui approche (et l'écart) ; d'une loi à valeurs entières
 * vers une loi à densité, la même avec la correction de continuité (Q-L1-5 (a)).
 * Un événement impossible ou certain n'en a pas (rien à approcher), sauf sous H
 * approchée par B quand B ne le dit pas aussi (L4b-H-bis).
 */
export function approximationLines(law: LawData, locale: ContentLocale): ApproximationLines {
	const approximation = law.approximation!;
	const source = sourceOfLaw(law)!;
	const exactLaw = sourceTailLaw(source);
	const approximating = approximatingOf(approximation);
	const approxLaw = approximatingTailLaw(approximating);
	const name = approximationName(approximation, locale);
	const variable = law.variable;
	const places =
		law.binomial?.places ??
		law.binomialFloat?.places ??
		law.geometric?.places ??
		law.poisson?.places ??
		law.hypergeometric?.places ??
		law.uniform?.places ??
		law.density?.places ??
		3;
	const en = locale === 'en';
	const continuous = exactLaw.discrete && !approxLaw.discrete;
	const withoutReplacement =
		source.family === 'hypergeometric' && approximating.family === 'binomial';
	const perQuery = queriesOf(law).map(({ display, event }) => {
		if (event === null) return [];
		const exact = eventProbability(exactLaw, event);
		if (exact.conditionTooSmall === true) return [];
		// Un événement impossible ou certain n'a rien à approcher — sauf H par B (David,
		// 2026-12-09) : P(X ⩽ 2) = 0 sous H(10 ; 8 ; 5), ≈ 0,058 sous B(5 ; 0,8), c'est ce
		// que les tirages avec remise changent ; sauf aussi quand B le dit aussi (P(X > 5))
		if (!exact.possible || !exact.complementPossible) {
			if (!withoutReplacement) return [];
			const approximate = eventProbability(approxLaw, event);
			const same = exact.possible ? !approximate.complementPossible : !approximate.possible;
			if (same) return [];
		}
		const valued = (target: LawEvent) => {
			const approximate = eventProbability(approxLaw, target);
			if (approximate.conditionTooSmall === true) {
				return floatProbabilityText(approximate, places, locale);
			}
			return `${floatProbabilityText(approximate, places, locale)}, ${gapText(exact, approximate, locale)}`;
		};
		if (!continuous) return [`${en ? 'with' : 'avec'} ${name}${en ? ':' : ' :'} ${valued(event)}`];
		const plain = continuousEvent(event, exactLaw.support, 0);
		const plainText = eventText(variable, plain, locale);
		const point =
			// P(X = 30), P(X = 30 | X ⩾ 25) : 0 sous une loi à densité
			plain.complement !== true && plain.low !== null && plain.low === plain.high;
		const first = point
			? `${plainText} = 0 (${en ? 'continuous distribution' : 'loi à densité'})`
			: plainText === shownDisplay(display, locale)
				? valued(plain)
				: `${plainText} ${valued(plain)}`;
		const fixed = continuousEvent(event, exactLaw.support, 0.5);
		return [
			`${en ? 'with' : 'avec'} ${name}${en ? ':' : ' :'} ${first}`,
			`${en ? 'with' : 'avec'} ${name} ${en ? 'and the continuity correction:' : 'et la correction de continuité :'} ${eventText(variable, fixed, locale)} ${valued(fixed)}`
		];
	});
	return { header: headerText(law, locale), perQuery };
}

// =============================================================================
// Fonctions — le dessin
// =============================================================================

/**
 * Les valeurs entières dessinées : l'espérance ± 4 écarts types (de la loi
 * exacte, et de celle qui approche si ses paramètres sont écrits), dans le
 * support ; pas de dessin s'il y en aurait plus de 60 (`count` : leur nombre)
 */
export function approximationWindow(law: LawData): ApproximationWindow {
	const source = sourceOfLaw(law)!;
	const support = sourceTailLaw(source).support;
	const { expectation, variance } = sourceMoments(source);
	const spans: [number, number][] = [];
	if (expectation !== null && variance !== null) {
		const mu = expectation.toNumber();
		const sigma = Math.sqrt(variance.toNumber());
		spans.push([mu - 4 * sigma, mu + 4 * sigma]);
	}
	const approximating = approximatingOf(law.approximation!);
	if (approximating.family === 'normal' || approximating.family === 'poisson') {
		const mu = (
			approximating.family === 'normal' ? approximating.mu : approximating.lambda
		).toNumber();
		const sigma = Math.sqrt(
			(approximating.family === 'normal' ? approximating.variance : approximating.lambda).toNumber()
		);
		spans.push([mu - 4 * sigma, mu + 4 * sigma]);
	}
	if (approximating.family === 'binomial') {
		const p = approximating.p.toNumber();
		const mu = approximating.n * p;
		const sigma = Math.sqrt(mu * (1 - p));
		spans.push([Math.max(0, mu - 4 * sigma), Math.min(approximating.n, mu + 4 * sigma)]);
	}
	// La loi de Poisson ou binomiale qui approche commence à 0, même quand la loi
	// exacte commence plus haut (G ; H(10 ; 8 ; 5) commence à 3)
	const low =
		approximating.family === 'poisson' || approximating.family === 'binomial'
			? Math.min(support.low, 0)
			: support.low;
	// …et B(n ; K/N) va jusqu'à n, quand H(N ; K ; n) s'arrête à K
	const high =
		approximating.family === 'binomial' ? Math.max(support.high, approximating.n) : support.high;
	const first = Math.max(low, Math.floor(Math.min(...spans.map(([low]) => low))));
	const last = Math.min(high, Math.ceil(Math.max(...spans.map(([, top]) => top))));
	const count = last - first + 1;
	if (!Number.isFinite(count) || count < 1) return { drawn: false, count: null };
	if (count > MAX_BARS) return { drawn: false, count };
	return { drawn: true, first, last };
}

/**
 * La mention sous le dessin (L1d-bis, David, 2026-12-06) : dessin coupé →
 * « valeurs au-delà de 23 non représentées (P(X > 23) ≈ 0,006) », de chaque
 * côté coupé ; aucun dessin → « trop de valeurs à dessiner (63) : seules les
 * probabilités sont données » ; tout le support dessiné → rien.
 */
export function approximationWindowNote(
	law: LawData,
	window: ApproximationWindow,
	locale: ContentLocale
): string | undefined {
	const en = locale === 'en';
	if (!window.drawn) {
		// Fenêtre vide (sans doute inatteignable) : rien à dire plutôt que « trop de valeurs »
		if (window.count === null) return undefined;
		return en
			? `too many values to draw (${window.count}): only the probabilities are given`
			: `trop de valeurs à dessiner (${window.count}) : seules les probabilités sont données`;
	}
	const exactLaw = sourceTailLaw(sourceOfLaw(law)!);
	const { support } = exactLaw;
	const variable = law.variable;
	const tail = (event: LawEvent) =>
		floatProbabilityText(eventProbability(exactLaw, event), TAIL_PLACES, locale);
	const notes: string[] = [];
	if (window.first > support.low) {
		const k = boundText(window.first, locale);
		const p = tail({ low: null, high: window.first - 1 });
		notes.push(
			en
				? `values below ${k} not shown (P(${variable} < ${k}) ${p})`
				: `valeurs en deçà de ${k} non représentées (P(${variable} < ${k}) ${p})`
		);
	}
	if (window.last < support.high) {
		const k = boundText(window.last, locale);
		const p = tail({ low: window.last + 1, high: null });
		notes.push(
			en
				? `values beyond ${k} not shown (P(${variable} > ${k}) ${p})`
				: `valeurs au-delà de ${k} non représentées (P(${variable} > ${k}) ${p})`
		);
	}
	return notes.length === 0 ? undefined : notes.join(' ; ');
}

/** P(X = k) de la loi exacte, en flottants */
export function sourceMass(law: LawData, k: number): number {
	return eventProbability(sourceTailLaw(sourceOfLaw(law)!), { low: k, high: k }).value;
}

/** Le nom de la loi exacte pour la légende : « B(100 ; 0,3) », d'après le titre du bloc */
export function sourceName(accessibleTitle: string): string {
	return accessibleTitle.replace(/^(?:Loi de|Distribution of) [A-Z] ?: /, '');
}
