/**
 * Atelier — `.confiance`, un intervalle de confiance d'une proportion ou d'une moyenne
 *
 * Chantier lois-post-bac, PR L2g (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 2). L'élève écrit le paramètre, puis les données après un `;`, comme pour
 * `.test` :
 *
 * - `.confiance p ; 58 sur 100 ; 95 %` : f ± z √(f(1 − f)/n) (Q-L2-5), bornes
 *   ramenées dans [0 ; 1] avec la mention, conditions rappelées ;
 * - `.confiance μ ; L ; 95 %` : x̄ ± t s/√n, t quantile de T(n − 1) (Student) ;
 * - `.confiance μ ; L ; σ = 1,2` : x̄ ± z σ/√n (σ connu) ;
 * - `.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30` : un résumé au lieu d'une liste.
 *
 * Le niveau est facultatif (95 % par défaut) : `95 %`, `niveau 99 %`, `0,9` (un
 * nombre seul n'est un niveau qu'entre 0 et 1).
 * Les bornes s'écrivent arrondies vers l'extérieur, à deux chiffres
 * significatifs de la marge : l'intervalle écrit contient toujours le calculé.
 * La lecture ne dit jamais « p a 95 % de chances d'être dans … » (p n'est pas
 * aléatoire) : elle parle des intervalles construits ainsi.
 *
 * Le calcul vient de `statistics/confidence.ts` (L2a) ; la lecture des données
 * est celle de `.test` (`test-command.ts`). Du texte seul, le même dans
 * l'Atelier et dans `pnpm math`.
 *
 * Cent intervalles (L2h, phase 0 § 6) : la VRAIE valeur écrite à la place des
 * données tire `count` échantillons et dessine leurs intervalles (seulement
 * dans l'Atelier ; `pnpm math` en a le texte) :
 *
 * - `.confiance p = 0,3 ; n 50 ; 95 % ; 100 fois` : échantillons de Bernoulli ;
 * - `.confiance X ; n 50 ; 100 fois` : échantillons de la loi retenue de X,
 *   intervalles de Student (`law-draw.ts`).
 *
 * 100 intervalles sans `… fois` ; de 10 à 1 000. Tirage à graine, écrite dans
 * la réponse, comme `.échantillons`.
 *
 * @module atelier/confidence-command
 */

import type { CalcHolder } from '#lib/conduite/holder.ts';
import {
	conditionText,
	countProblem,
	critical,
	meanConditions,
	meanData,
	percentText,
	plainLower,
	quantity,
	readCount,
	readNumber,
	TOO_LARGE,
	valuesText,
	written,
	type MeanData,
	type MeanWording,
	type Refusal
} from './test-command';
import {
	meanInterval,
	meanIntervalKnownSigma,
	proportionInterval,
	type ConfidenceInterval
} from '#lib/statistics/confidence.ts';
import { roundNumber } from '#lib/statistics/rounding.ts';
import {
	DRAWN_INTERVALS_LIMITS,
	drawMeanIntervals,
	drawProportionIntervals,
	type DrawnIntervals
} from '#lib/statistics/confidence-simulation.ts';
import { MIN_EXPECTED_COUNT, MIN_TRIALS } from '#lib/statistics/hypothesis-tests.ts';
import { formatStatNumber } from '#lib/statistics/format.ts';
import { createRandomSource } from '#lib/utils/random.ts';
import { groupNumberText } from '#lib/mathAST/digit-grouping.ts';
import { buildConfidenceIntervalsScene } from '#lib/ubumark/utils/confidence-intervals-scene.ts';
import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { lawDrawOf } from './law-draw';

// =============================================================================
// Types
// =============================================================================

export type ConfidenceCommandResult =
	{ readonly ok: true; readonly text: string; readonly chart?: StatChartScene } | Refusal;

/** Ce que les cent intervalles lisent après la vraie valeur */
interface DrawSettings {
	readonly level: number;
	readonly size: number;
	readonly count: number;
}

// =============================================================================
// Constantes
// =============================================================================

const DEFAULT_LEVEL = 0.95;

const PARAMETER_USAGE =
	'Écris le paramètre puis les données : .confiance p ; 58 sur 100 (une proportion) ou .confiance μ ; L (une moyenne).';

const PROPORTION_USAGE =
	'Écris les données ainsi : .confiance p ; 58 sur 100 (58 réussites sur 100 tirages), le niveau ensuite si besoin (; 99 %).';

const MEAN_USAGE =
	'Écris les données ainsi : une liste (.confiance μ ; L, ou .confiance μ ; L ; σ = 1,2 si σ est connu) ou un résumé (.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30) ; le niveau s’écrit 95 % ou 0,95.';

const DEVIATION_MISSING =
	'Il manque l’écart type : s, celui de l’échantillon (.confiance μ ; moyenne 11,6 ; s 1,1 ; n 30), ou σ, celui de la population s’il est connu (… ; σ = 1,2).';

const LEVEL_RANGE = 'Le niveau est strictement entre 0 % et 100 %, par exemple 95 %.';

const ONE_LEVEL = 'Écris un seul niveau, par exemple 95 %.';

const DRAW_USAGE =
	'Écris la commande ainsi : .confiance p = 0,3 ; n 50 ; 100 fois (la vraie valeur, la taille des échantillons, le nombre d’intervalles), ou .confiance X ; n 50 ; 100 fois pour une moyenne (X une loi définie).';

const SIZE_MISSING =
	'Il manque la taille des échantillons : écris-la avec n, par exemple .confiance p = 0,3 ; n 50 ; 100 fois.';

const MEAN_TRUTH =
	'Pour tirer des intervalles d’une moyenne, écris la loi des tirages : .confiance X ; n 50 ; 100 fois, X une loi définie (par exemple .binomiale X 20 0,3).';

/** Le nombre d'intervalles sans `… fois` (phase 0 § 6) */
const DEFAULT_COUNT = 100;

/** `p = 0,3`, `p=30 %` : la vraie valeur, pour les cent intervalles */
const TRUE_PROPORTION = /^p\s*=\s*(.+?)\s*(%?)$/i;

/** `X` : une variable aléatoire (une majuscule, autre que P, qui est le paramètre) */
const LAW_VARIABLE = /^[A-OQ-Z]$/;

/** `n 50`, `n = 50`, `n=1 000` */
const SIZE = /^n\s*=?\s*(\d[\d\s]*)$/i;

/** `100 fois` */
const TIMES = /^(\d[\d\s]*)\s*fois$/i;

const MEAN_WORDING: MeanWording = {
	usage: MEAN_USAGE,
	listAlone: (name) => `.confiance μ ; ${name}`,
	purpose: 'un intervalle de confiance d’une moyenne demande'
};

/** `95 %`, `niveau 99 %`, `au niveau de 90 %`, `0,95` : une partie entière de la ligne */
const LEVEL = /^((?:au\s+)?niveau\s+(?:de\s+)?)?(-?[\d.,]+)\s*(%?)$/i;

/** Les graphies du paramètre */
const PARAMETERS: Readonly<Record<string, 'p' | 'μ'>> = { p: 'p', μ: 'μ', mu: 'μ' };

// =============================================================================
// Fonctions — lecture
// =============================================================================

/**
 * Le niveau retiré des données : une probabilité de ]0 ; 1[, 95 % sans niveau
 * écrit. `95` sans % se lit en pourcentage, comme le seuil de `.test`.
 */
function readLevel(
	data: readonly string[]
): { readonly level: number; readonly rest: readonly string[] } | Refusal {
	let level: number | null = null;
	const rest: string[] = [];
	for (const part of data) {
		const match = LEVEL.exec(part);
		const number = match === null ? null : readNumber(match[2]);
		// Un nombre seul n'est un niveau qu'en probabilité (0,95) : `12` seul n'en est pas
		// un, il reste dans les données (et le refus dit quoi écrire)
		const named = match !== null && (match[1] !== undefined || match[3] === '%');
		if (match === null || (!named && !(number !== null && number.value > 0 && number.value < 1))) {
			rest.push(part);
			continue;
		}
		if (level !== null) return { ok: false, message: ONE_LEVEL };
		if (number === null) return { ok: false, message: LEVEL_RANGE };
		const value = match[3] === '%' || number.value >= 1 ? number.value / 100 : number.value;
		// Un niveau qui s'écrirait « 0 % » ou « 100 % » (0,000000001, 99,9999999999 %) : refusé
		// (revue : « 100 % des intervalles contiennent p » serait faux)
		const shown = roundNumber(value * 100, 6);
		if (!(shown > 0 && shown < 100)) return { ok: false, message: LEVEL_RANGE };
		level = value;
	}
	return { level: level ?? DEFAULT_LEVEL, rest };
}

// =============================================================================
// Fonctions — écriture
// =============================================================================

/**
 * Au-delà de 10⁹ unités du dernier chiffre écrit, l'arrondi ne tient plus :
 * `roundNumber` garde 12 chiffres significatifs, il en faut 3 après la virgule
 */
const MAX_SCALED_BOUND = 1e9;

/** Au plus 20 décimales écrites (`toFixed` en accepte 100) */
const MAX_PLACES = 20;

/**
 * Les bornes arrondies vers l'extérieur, à deux chiffres significatifs de la
 * marge (au moins l'unité) : [0,4833 ; 0,6767] → [0,483 ; 0,677]. null quand
 * la moyenne est trop grande devant la marge (10¹² ± 0,4, revue) : l'arrondi
 * ne contiendrait plus l'intervalle calculé.
 */
function boundsText(low: number, high: number, margin: number, unitEnds = false): string | null {
	const places =
		margin > 0 ? Math.min(MAX_PLACES, Math.max(0, 1 - Math.floor(Math.log10(margin)))) : 0;
	const factor = 10 ** places;
	if (Math.max(Math.abs(low), Math.abs(high)) * factor > MAX_SCALED_BOUND) return null;
	// Le flottant de la borne (0,483 × 1000 = 482,99999…) ne doit pas reculer d'un cran
	const down = Math.floor(roundNumber(low * factor, 9)) / factor;
	const up = Math.ceil(roundNumber(high * factor, 9)) / factor;
	// Une borne ramenée à 0 ou 1 (proportion) s'écrit sans décimales : [0 ; 0,36]
	const text = (value: number) =>
		unitEnds && (value === 0 || value === 1) ? String(value) : fixed(value, places);
	return `[${text(down)} ; ${text(up)}]`;
}

/** Un nombre à `places` décimales, zéros gardés : 12,10 ; vrai signe moins */
function fixed(value: number, places: number): string {
	// −0,00 n'existe pas
	const text = (Math.abs(value) < 0.5 / 10 ** places ? 0 : value).toFixed(places);
	return text.replace('.', ',').replace('-', '−');
}

/** « Intervalle de confiance de μ au niveau 95 % » */
function titleText(parameter: 'p' | 'μ', level: number, method: string | null): string {
	const head = `Intervalle de confiance de ${parameter} au niveau ${percentText(level)}`;
	return method === null ? head : `${head} (${method})`;
}

/** La lecture, toujours sur les intervalles, jamais sur le paramètre (D2) */
function readingText(parameter: 'p' | 'μ', level: number): string {
	return `Lecture : ${percentText(level)} des intervalles construits ainsi contiennent ${parameter}.`;
}

/** « marge d'erreur 1,96 × 0,0494 ≈ 0,0967 » */
function marginText(interval: ConfidenceInterval): string {
	return `marge d’erreur ${critical(interval.critical)} × ${quantity(interval.standardError).slice(2)} ${quantity(interval.margin)}`;
}

// =============================================================================
// Fonctions — les intervalles
// =============================================================================

function proportion(data: readonly string[], level: number): string | Refusal {
	if (data.length !== 1) return { ok: false, message: PROPORTION_USAGE };
	const count = readCount(data[0]);
	if (count === null) return { ok: false, message: PROPORTION_USAGE };
	const problem = countProblem(count);
	if (problem !== null) return { ok: false, message: problem };

	// f = 0 ou 1 (cas que la phase 0 ne prévoit pas) : l'erreur-type est nulle, la formule rend un point
	if (count.successes === 0 || count.successes === count.trials) {
		const f = count.successes === 0 ? '0' : '1';
		return {
			ok: false,
			message: `f = ${f} (${count.successes === 0 ? 'aucune réussite' : 'que des réussites'}) : l’erreur-type √(f(1 − f)/n) est nulle et la formule rend l’intervalle [${f} ; ${f}], qui n’a pas de sens. Il faut plus de tirages, ou une autre méthode (hors programme).`
		};
	}
	const interval = proportionInterval(count.successes, count.trials, level);
	const unmet = interval.conditions.filter((c) => !c.met);
	const bounds = boundsText(interval.low, interval.high, interval.margin, interval.clamped);
	if (bounds === null) return { ok: false, message: TOO_LARGE };
	return [
		...(unmet.length === 0
			? []
			: [
					`Attention : ${unmet.map(conditionText).join(' ; ')} : la loi normale approche mal la fréquence, l’intervalle est peu fiable.`
				]),
		titleText('p', level, null),
		`f ${quantity(interval.estimate)}   erreur-type √(f(1 − f)/n) ${quantity(interval.standardError)}   ${marginText(interval)}`,
		interval.clamped ? `${bounds} (borne ramenée dans [0 ; 1])` : bounds,
		`Conditions : ${interval.conditions.map(conditionText).join(' ; ')} : ${unmet.length === 0 ? 'remplies' : 'non remplies'}.`,
		readingText('p', level)
	].join('\n');
}

function mean(atelier: CalcHolder, data: readonly string[], level: number): string | Refusal {
	if (data.length === 0) return { ok: false, message: MEAN_USAGE };
	const read = meanData(atelier, data, MEAN_WORDING);
	if ('ok' in read) return read;
	const conditions = meanConditions(
		read.summary.count,
		valuesText(read.summary.count),
		'l’intervalle suppose une population de loi normale, ou un échantillon assez grand (n ⩾ 30).'
	);
	return read.sigma === null
		? meanStudent(read, level, conditions)
		: meanKnownSigma(read, level, conditions);
}

/** σ connu : x̄ ± z σ/√n */
function meanKnownSigma(read: MeanData, level: number, conditions: string): string | Refusal {
	const sigma = read.sigma as NonNullable<MeanData['sigma']>;
	if (!(sigma.value > 0)) {
		return {
			ok: false,
			message: `σ = ${sigma.written} : l’écart type σ doit être strictement positif.`
		};
	}
	const { count, mean } = read.summary;
	const interval = meanIntervalKnownSigma({ count, mean }, sigma.value, level);
	const bounds = boundsText(interval.low, interval.high, interval.margin);
	if (bounds === null) return { ok: false, message: TOO_LARGE };
	return [
		titleText('μ', level, 'σ connu'),
		`x̄ ${quantity(mean)}   σ ${quantity(sigma.value)}   erreur-type σ/√n ${quantity(interval.standardError)}`,
		`z ≈ ${critical(interval.critical)}, quantile de N(0 ; 1)   ${marginText(interval)}`,
		bounds,
		conditions,
		readingText('μ', level)
	].join('\n');
}

/** σ inconnu : x̄ ± t s/√n, t quantile de T(n − 1) */
function meanStudent(read: MeanData, level: number, conditions: string): string | Refusal {
	const { summary } = read;
	const name = read.listName;
	if (name === null) {
		const s = read.s;
		if (s === null) return { ok: false, message: DEVIATION_MISSING };
		if (s.value < 0) return { ok: false, message: `s = ${s.written} : un écart type est positif.` };
	}
	if (summary.count < 2) {
		return {
			ok: false,
			message:
				name === null
					? 'Il faut au moins deux valeurs (n ⩾ 2) pour un écart type s.'
					: `${name} n’a qu’une valeur : il en faut au moins deux pour calculer l’écart type s.`
		};
	}
	if (!(summary.deviation > 0)) {
		return {
			ok: false,
			message:
				name === null
					? 's = 0 : l’intervalle n’a pas de sens.'
					: `Les valeurs de ${name} sont toutes égales (s = 0) : l’intervalle n’a pas de sens.`
		};
	}
	const outcome = meanInterval(summary, level);
	if (!outcome.ok) return outcome;
	const interval = outcome.value;
	const bounds = boundsText(interval.low, interval.high, interval.margin);
	if (bounds === null) return { ok: false, message: TOO_LARGE };
	return [
		titleText('μ', level, 'Student, σ inconnu'),
		`x̄ ${quantity(summary.mean)}   s ${quantity(summary.deviation)}   erreur-type s/√n ${quantity(interval.standardError)}`,
		`t ≈ ${critical(interval.critical)}, quantile de T(${written(interval.df ?? NaN)})   ${marginText(interval)}`,
		bounds,
		conditions,
		readingText('μ', level)
	].join('\n');
}

// =============================================================================
// Fonctions — cent intervalles (L2h)
// =============================================================================

function grouped(value: number): string {
	return groupNumberText(String(value), ' ');
}

/** Un entier écrit `1 000` ou `1000` ; null sinon */
function wholeNumber(text: string): number | null {
	const value = Number(text.replace(/\s+/g, ''));
	return Number.isSafeInteger(value) ? value : null;
}

/** La taille, le nombre d'intervalles et le niveau, lus après la vraie valeur */
function readDrawSettings(data: readonly string[]): DrawSettings | Refusal {
	const level = readLevel(data);
	if ('ok' in level) return level;
	let size: number | null = null;
	let count: number | null = null;
	for (const part of level.rest) {
		const sizeMatch = SIZE.exec(part);
		const timesMatch = TIMES.exec(part);
		if (sizeMatch !== null && size === null) size = wholeNumber(sizeMatch[1]);
		else if (timesMatch !== null && count === null) count = wholeNumber(timesMatch[1]);
		else return { ok: false, message: DRAW_USAGE };
		if ((sizeMatch !== null && size === null) || (timesMatch !== null && count === null)) {
			return { ok: false, message: DRAW_USAGE };
		}
	}
	if (size === null) return { ok: false, message: SIZE_MISSING };
	const { minCount, maxCount, maxSize } = DRAWN_INTERVALS_LIMITS;
	count ??= DEFAULT_COUNT;
	if (count < minCount || count > maxCount) {
		return {
			ok: false,
			message: `On tire de ${minCount} à ${grouped(maxCount)} intervalles : ${grouped(count)}, c’est ${count < minCount ? 'trop peu pour voir la proportion' : 'trop pour les dessiner'}.`
		};
	}
	if (size > maxSize) {
		return {
			ok: false,
			message: `Des échantillons de taille ${grouped(maxSize)} au plus : n = ${grouped(size)}, c’est trop pour un tirage instantané.`
		};
	}
	return { level: level.level, size, count };
}

/** La graine des tirages, et l'en-tête qui les dit */
function drawTitle(parameter: 'p' | 'μ', settings: DrawSettings, seed: number, law = ''): string {
	return `${grouped(settings.count)} intervalles de confiance de ${parameter} au niveau ${percentText(settings.level)}, chacun d’un échantillon de taille ${grouped(settings.size)}${law} (graine ${seed})`;
}

/** La réponse des cent intervalles : le texte, et le dessin */
function drawnAnswer(
	parameter: 'p' | 'μ',
	lines: readonly string[],
	drawn: DrawnIntervals,
	truth: { readonly value: number; readonly label: string },
	settings: DrawSettings,
	redrawLine: string
): { readonly ok: true; readonly text: string; readonly chart: StatChartScene } {
	const chart = buildConfidenceIntervalsScene({
		intervals: drawn.intervals,
		hits: drawn.hits,
		truth,
		parameter,
		levelText: percentText(settings.level),
		unit: parameter === 'p',
		redrawLine
	});
	return { ok: true, text: [...lines, chart.reading].join('\n'), chart };
}

/** `.confiance p = 0,3 ; n 50 ; 100 fois` */
function drawnProportions(
	truthText: string,
	percent: boolean,
	data: readonly string[],
	seed: number,
	redrawLine: string
): ConfidenceCommandResult {
	const read = readNumber(truthText);
	const p = read === null ? null : percent ? read.value / 100 : read.value;
	if (read === null || p === null || !(p >= 0 && p <= 1)) {
		return {
			ok: false,
			message: `p = ${truthText}${percent ? ' %' : ''} : la vraie valeur de p est une probabilité, entre 0 et 1 (0,3 ou 30 %).`
		};
	}
	const settings = readDrawSettings(data);
	if ('ok' in settings) return settings;
	const n = settings.size;
	const conditions = [
		{ label: 'n', value: n, minimum: MIN_TRIALS, met: n >= MIN_TRIALS },
		{ label: 'n × p', value: n * p, minimum: MIN_EXPECTED_COUNT, met: n * p >= MIN_EXPECTED_COUNT },
		{
			label: 'n × (1 − p)',
			value: n * (1 - p),
			minimum: MIN_EXPECTED_COUNT,
			met: n * (1 - p) >= MIN_EXPECTED_COUNT
		}
	];
	if (conditions.some((condition) => !condition.met)) {
		return {
			ok: false,
			message: `Échantillons trop petits pour la formule f ± z √(f(1 − f)/n) : ${conditions.map(conditionText).join(' ; ')}. Prends un n plus grand.`
		};
	}
	const label = `p = ${percent ? written(p) : read.written}`;
	const drawn = drawProportionIntervals(
		p,
		n,
		settings.count,
		settings.level,
		createRandomSource(seed)
	);
	return drawnAnswer(
		'p',
		[
			drawTitle('p', settings, seed),
			`Chaque intervalle : f ± ${critical(drawn.critical)} × √(f(1 − f)/n), f la fréquence de son échantillon.`
		],
		drawn,
		{ value: p, label },
		settings,
		redrawLine
	);
}

/** μ écrit pour la phrase : `μ = 6`, `μ ≈ 2,333` */
function meanLabel(mu: number): string {
	const shown = roundNumber(mu, 3);
	const exact = Math.abs(shown - mu) <= 1e-9 * Math.max(1, Math.abs(mu));
	return `μ ${exact ? '=' : '≈'} ${formatStatNumber(shown, 'fr')}`;
}

/** `.confiance X ; n 50 ; 100 fois` */
function drawnMeans(
	atelier: CalcHolder,
	variable: string,
	data: readonly string[],
	seed: number,
	redrawLine: string
): ConfidenceCommandResult {
	const head = atelier.lawOf(variable);
	if (head === undefined) {
		return {
			ok: false,
			message: `${variable} n’a pas de loi : écris d’abord sa loi (par exemple .binomiale ${variable} 20 0,3), puis .confiance ${variable} ; n 50 ; 100 fois.`
		};
	}
	const law = lawDrawOf(variable, head);
	if (typeof law === 'string') return { ok: false, message: law };
	if (!Number.isFinite(law.mean) || Math.abs(law.mean) > 1e12) {
		return { ok: false, message: TOO_LARGE };
	}
	const settings = readDrawSettings(data);
	if ('ok' in settings) return settings;
	const n = settings.size;
	if (n < 2) {
		return {
			ok: false,
			message: 'Il faut des échantillons d’au moins deux valeurs (n ⩾ 2) pour l’écart type s.'
		};
	}
	// Student demande une population normale, ou un échantillon assez grand (§ 2)
	if (!law.normal && n < MIN_TRIALS) {
		return {
			ok: false,
			message: `n = ${n} < ${MIN_TRIALS} : ${variable} ne suit pas une loi normale, l’intervalle x̄ ± t × s/√n demande alors un échantillon assez grand (n ⩾ ${MIN_TRIALS}).`
		};
	}
	const label = meanLabel(law.mean);
	const drawn = drawMeanIntervals(
		law.draw,
		law.mean,
		n,
		settings.count,
		settings.level,
		createRandomSource(seed)
	);
	return drawnAnswer(
		'μ',
		[
			drawTitle('μ', settings, seed, ` de ${variable}`),
			`${label.replace('μ', `μ = E(${variable})`)}`,
			`Chaque intervalle : x̄ ± t × s/√n, t ≈ ${critical(drawn.critical)}, quantile de T(${grouped(drawn.df ?? n - 1)}).`
		],
		drawn,
		{ value: law.mean, label },
		settings,
		redrawLine
	);
}

/** `.confiance …` */
export function confidenceCommand(
	atelier: CalcHolder,
	argument: string,
	seed = 1
): ConfidenceCommandResult {
	const parts = argument
		.split(';')
		.map((part) => part.trim())
		.filter((part) => part !== '');
	if (parts.length === 0) return { ok: false, message: PARAMETER_USAGE };

	// Cent intervalles (L2h) : la vraie valeur, ou la loi des tirages, à la place du paramètre
	const redrawLine = `.confiance ${parts.join(' ; ')}`;
	try {
		const proportionTruth = TRUE_PROPORTION.exec(parts[0]);
		if (proportionTruth !== null) {
			return drawnProportions(
				proportionTruth[1],
				proportionTruth[2] === '%',
				parts.slice(1),
				seed,
				redrawLine
			);
		}
		if (LAW_VARIABLE.test(parts[0])) {
			return drawnMeans(atelier, parts[0], parts.slice(1), seed, redrawLine);
		}
	} catch (thrown) {
		if (thrown instanceof RangeError) return { ok: false, message: TOO_LARGE };
		throw thrown;
	}

	const key = plainLower(parts[0]).replace(/\s+/g, '');
	const parameter = PARAMETERS[key];
	if (parameter === undefined) {
		// `.confiance μ = 3 ; …` : la vraie valeur d'une moyenne ne suffit pas à tirer
		if (/^(μ|mu)\s*=/i.test(parts[0])) return { ok: false, message: MEAN_TRUTH };
		// `.confiance p > 0,5 ; …` : un test écrit au mauvais endroit
		if (/[<>≠=]/.test(parts[0])) {
			return {
				ok: false,
				message: `${PARAMETER_USAGE} Pour tester une hypothèse : .test p > 0,5 ; 58 sur 100.`
			};
		}
		return { ok: false, message: PARAMETER_USAGE };
	}
	// `.confiance p ; n 50 ; 100 fois` : des intervalles à tirer, sans la vraie valeur ; `n 30`
	// est aussi une partie du résumé d'une moyenne, seul `… fois` le dit alors
	const toDraw = (part: string) => TIMES.test(part) || (parameter === 'p' && SIZE.test(part));
	if (parts.slice(1).some(toDraw)) {
		return {
			ok: false,
			message:
				parameter === 'p'
					? `Pour tirer des intervalles, écris la vraie valeur de p : .confiance p = 0,3 ; n 50 ; 100 fois.`
					: MEAN_TRUTH
		};
	}
	const level = readLevel(parts.slice(1));
	if ('ok' in level) return level;

	// Un calcul impossible qui aurait échappé aux refus devient un refus, jamais une exception
	try {
		const text =
			parameter === 'p'
				? proportion(level.rest, level.level)
				: mean(atelier, level.rest, level.level);
		return typeof text === 'string' ? { ok: true, text } : text;
	} catch (thrown) {
		if (thrown instanceof RangeError) return { ok: false, message: TOO_LARGE };
		throw thrown;
	}
}
