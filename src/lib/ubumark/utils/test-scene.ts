/**
 * Le dessin d'un test (chantier lois-post-bac, PR L2d ; phase 0 du lot 2 § 3,
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`) : la loi de la statistique sous H₀
 * (N(0 ; 1), T(ν) ou χ²(ν)), la valeur observée en trait plein, l'aire de la
 * p-valeur coloriée, et, avec un seuil, la région de rejet : bornes en
 * pointillé, zone hachurée légèrement. Pas de curseur (Q-L2-6) : la ligne
 * « Ouvrir la loi » définit la loi dans l'Atelier pour aller plus loin.
 *
 * Une scène `densite` comme celle d'une loi du lot 1, avec `test` en plus.
 */

import type { ContentLocale } from '#lib/types/locale.ts';
import { computeGridStep } from '#lib/geometry-core/viewport/grid.ts';
import { normalDensity } from '#lib/statistics/density.ts';
import { studentDensity, studentQuantile } from '#lib/statistics/student.ts';
import { chiSquaredDensity, chiSquaredQuantile } from '#lib/statistics/chi-squared.ts';
import type {
	Alternative,
	ExactBinomialRegion,
	NullLaw
} from '#lib/statistics/hypothesis-tests.ts';
import { binomialMassFloat, binomialTailsFloat } from '#lib/statistics/binomial-float.ts';
import { floatProbabilityText } from '#lib/statistics/probability-text.ts';
import type { StatChartSpec } from '#lib/ubumark/types/stat-chart.ts';
import type { MosaicScene } from './mosaic-scene';
import { COURBE_PIXEL_WIDTH, formatTick } from './courbe-scene';
import {
	probabilityBars,
	STAT_CHART_ASPECT_RATIO,
	type BarScene,
	type ChiSquaredTableScene,
	type DensityScene,
	type ScenePoint,
	type SceneTick,
	type TestMark
} from './stat-chart-scene';

// =============================================================================
// Types
// =============================================================================

export interface TestDrawingInput {
	readonly law: NullLaw;
	readonly alternative: Alternative;
	readonly statistic: number;
	/** « t ≈ 2,2 » */
	readonly observedText: string;
	/** « p-valeur ≈ 0,036 » */
	readonly pText: string;
	/**
	 * Avec un seuil : les bornes de la région de rejet, de gauche à droite (deux
	 * en bilatéral, −c puis c ; une sinon), et la légende de la zone
	 */
	readonly rejection: {
		readonly bounds: readonly { readonly x: number; readonly text: string }[];
		readonly text: string;
	} | null;
	/** « T(29) », pour le lecteur d'écran */
	readonly lawName: string;
	/** La variable de la loi : Z, T, K */
	readonly variable: string;
	/** La ligne de « Ouvrir la loi » */
	readonly openLine: string;
	/** Un test du khi-deux (L2e) : le tableau observé / attendu / contributions */
	readonly chiTable?: ChiSquaredTableScene;
	/** Un khi-deux d'indépendance (L2f) : la mosaïque */
	readonly mosaic?: MosaicScene;
}

/** Le test exact d'une proportion (L2d-bis) : X ~ B(n ; p₀), k réussites observées */
export interface ExactBinomialDrawingInput {
	readonly trials: number;
	readonly p0: number;
	/** p₀ tel qu'écrit par l'élève : « 0,1 » */
	readonly p0Written: string;
	readonly successes: number;
	readonly region: ExactBinomialRegion;
	/** « ≈ 0,445 » */
	readonly pValueText: string;
}

// =============================================================================
// Constantes
// =============================================================================

/** Points de la courbe */
const SAMPLES = 120;

/** Points du bord d'une aire */
const AREA_SAMPLES = 40;

/** Le cadre s'étire pour montrer une valeur, jusqu'à ce facteur au plus */
const MAX_STRETCH = 1.5;

/** Un peu de place au-delà de la valeur la plus éloignée */
const MARGIN = 1.1;

/** Comme les autres dessins de l'Atelier */
const TICK_TARGET_PX = 40;

/** Bâtons dessinés au plus, comme une loi approchée du lot 1 (L1d-bis) */
const MAX_BARS = 60;

/** Fenêtre des bâtons : l'espérance ± 4 écarts types, comme au lot 1 (L1d-bis) */
const WINDOW_SIGMAS = 4;

/** Probabilités des valeurs coupées, comme au lot 1 */
const TAIL_PLACES = 3;

/** La variable de la loi binomiale du test */
const BINOMIAL_VARIABLE = 'X';

// =============================================================================
// Fonctions
// =============================================================================

function clean(value: number): number {
	return Number(value.toPrecision(12));
}

/** La densité de la loi sous H₀ */
function densityOf(law: NullLaw): (x: number) => number {
	switch (law.kind) {
		case 'normal':
			return (x) => normalDensity(0, 1, x);
		case 'student':
			return (t) => studentDensity(law.df, t);
		case 'chi-squared':
			return (x) => (x < 0 ? 0 : chiSquaredDensity(law.df, x));
	}
}

/**
 * Le cadre de base, celui d'une loi du lot 1 (`densityChart`) : ±4 pour
 * N(0 ; 1), jusqu'à ±8 pour T(ν) à queues lourdes ; de 0 au quantile 99,9 % pour χ²(ν)
 */
function baseFrame(law: NullLaw): { xMin: number; xMax: number } {
	switch (law.kind) {
		case 'normal':
			return { xMin: -4, xMax: 4 };
		case 'student': {
			const half = Math.max(4, Math.min(studentQuantile(law.df, 'upper', 0.01), 8));
			return { xMin: -half, xMax: half };
		}
		case 'chi-squared': {
			const low = chiSquaredQuantile(law.df, 'lower', 1e-3);
			const xMax = chiSquaredQuantile(law.df, 'upper', 1e-3);
			return { xMin: low < xMax - low ? 0 : low, xMax };
		}
	}
}

/**
 * Le cadre étiré pour montrer la valeur observée et les bornes de rejet, sans
 * dépasser `MAX_STRETCH` fois le cadre de base : au-delà, une flèche au bord
 * (t = 40 : « t ≈ 40 → », phase 0 § 3)
 */
function frameFor(law: NullLaw, shown: readonly number[]): { xMin: number; xMax: number } {
	const base = baseFrame(law);
	// Une valeur trop loin pour le cadre étiré n'étire rien : elle sera au bord
	const reach = (limit: number) => (x: number) => x * MARGIN <= limit;
	if (law.kind === 'chi-squared') {
		const limit = base.xMax * MAX_STRETCH;
		const wanted = shown.map((x) => x * MARGIN).filter((x) => x <= limit);
		return { xMin: base.xMin, xMax: Math.max(base.xMax, ...wanted) };
	}
	const half = base.xMax;
	const fits = reach(half * MAX_STRETCH);
	const wanted = shown
		.map(Math.abs)
		.filter(fits)
		.map((x) => x * MARGIN);
	const stretched = Math.max(half, ...wanted);
	return { xMin: -stretched, xMax: stretched };
}

function markOf(x: number, text: string, xMin: number, xMax: number): TestMark {
	return { x, text, beyond: x < xMin ? 'left' : x > xMax ? 'right' : null };
}

/**
 * L'aire sous la courbe sur chaque intervalle, coupée au cadre ; les morceaux
 * reliés par l'axe (aire nulle entre eux) ; null si rien n'est dans le cadre
 */
function areaOver(
	intervals: readonly (readonly [number, number])[],
	curve: (x: number) => number,
	xMin: number,
	xMax: number
): ScenePoint[] | null {
	const points: ScenePoint[] = [];
	for (const [low, high] of intervals) {
		const from = Math.max(low, xMin);
		const to = Math.min(high, xMax);
		if (!(to > from)) continue;
		points.push({ x: from, y: 0 });
		for (let i = 0; i <= AREA_SAMPLES; i++) {
			const x = from + ((to - from) * i) / AREA_SAMPLES;
			points.push({ x, y: curve(x) });
		}
		points.push({ x: to, y: 0 });
	}
	return points.length > 0 ? points : null;
}

/** Les intervalles au-delà de `value`, du côté de H₁ */
function tailsBeyond(
	alternative: Alternative,
	value: number
): readonly (readonly [number, number])[] {
	switch (alternative) {
		case 'greater':
			return [[value, Infinity]];
		case 'less':
			return [[-Infinity, value]];
		case 'two-sided':
			return [
				[-Infinity, -Math.abs(value)],
				[Math.abs(value), Infinity]
			];
	}
}

/** Les intervalles de la région de rejet, d'après ses bornes */
function rejectionIntervals(
	alternative: Alternative,
	bounds: readonly { readonly x: number }[]
): readonly (readonly [number, number])[] {
	if (alternative === 'two-sided') {
		return [
			[-Infinity, bounds[0].x],
			[bounds[bounds.length - 1].x, Infinity]
		];
	}
	return alternative === 'greater' ? [[bounds[0].x, Infinity]] : [[-Infinity, bounds[0].x]];
}

function ticksBetween(from: number, to: number, step: number, locale: ContentLocale): SceneTick[] {
	const ticks: SceneTick[] = [];
	for (let k = Math.ceil(from / step - 1e-9); k * step <= to + step * 1e-9; k++) {
		const value = clean(k * step);
		ticks.push({ value, label: formatTick(value, locale) });
	}
	return ticks;
}

/** Le dessin d'un test, sur la loi de sa statistique sous H₀ */
export function buildTestScene(input: TestDrawingInput): DensityScene {
	const locale: ContentLocale = 'fr';
	const width = COURBE_PIXEL_WIDTH.moyenne;
	const height = width * STAT_CHART_ASPECT_RATIO;
	const bounds = input.rejection?.bounds ?? [];
	const { xMin, xMax } = frameFor(input.law, [input.statistic, ...bounds.map((b) => b.x)]);
	const density = densityOf(input.law);

	// Le haut du cadre : le mode ; χ²(ν), ν < 2, part de l'infini : la hauteur à 5 % de l'axe
	const chiCut = input.law.kind === 'chi-squared' && input.law.df < 2;
	const top =
		input.law.kind === 'chi-squared'
			? chiCut
				? density(xMin + (xMax - xMin) / 20)
				: density(Math.max(input.law.df - 2, xMin))
			: density(0);
	const yStep = computeGridStep(height / top, { targetPx: TICK_TARGET_PX }).major || top;
	const yMax = clean(Math.ceil(top / yStep - 1e-9) * yStep);
	const curve = chiCut ? (x: number) => Math.min(density(x), yMax) : density;

	// χ²(ν), ν < 2 : la courbe part du point où elle vaut yMax (dichotomie)
	let start = xMin;
	if (chiCut) {
		let [left, right] = [xMin, xMax];
		for (let i = 0; i < 60; i++) {
			const middle = (left + right) / 2;
			if (density(middle) > yMax) left = middle;
			else right = middle;
		}
		start = right;
	}
	const points = Array.from({ length: SAMPLES + 1 }, (_, i) => {
		const x = start + ((xMax - start) * i) / SAMPLES;
		return { x, y: curve(x) };
	});

	const xStep = computeGridStep(width / (xMax - xMin), { targetPx: TICK_TARGET_PX }).major;
	const observed = markOf(input.statistic, input.observedText, xMin, xMax);
	const rejection =
		input.rejection === null
			? null
			: {
					area: areaOver(rejectionIntervals(input.alternative, bounds), curve, xMin, xMax),
					bounds: bounds.map((b) => markOf(b.x, b.text, xMin, xMax)),
					text: input.rejection.text
				};

	const pArea = areaOver(tailsBeyond(input.alternative, input.statistic), curve, xMin, xMax);
	const rejectionSaid = input.rejection === null ? '' : ` ; ${input.rejection.text}, hachurée`;
	const pSaid = pArea === null ? 'hors du dessin' : 'aire coloriée';
	return {
		kind: 'densite',
		title: null,
		accessibleTitle: `Loi de ${input.variable} sous H₀`,
		description: `Loi de ${input.variable} sous H₀, ${input.lawName} ; valeur observée ${input.observedText} ; ${input.pText}, ${pSaid}${rejectionSaid}.`,
		pixelSize: { width, height },
		indicators: [],
		xMin,
		xMax,
		yMax,
		points,
		area: null,
		xTicks: ticksBetween(xMin, xMax, xStep, locale),
		ticks: ticksBetween(0, yMax, yStep, locale),
		axisTitles: { x: null, y: 'Densité' },
		color: 'bleu',
		test: {
			observed,
			pArea,
			pText: input.pText,
			rejection,
			openLine: input.openLine,
			...(input.chiTable !== undefined && { chiTable: input.chiTable }),
			...(input.mosaic !== undefined && { mosaic: input.mosaic })
		}
	};
}

// =============================================================================
// Fonctions — le test exact d'une proportion (L2d-bis)
// =============================================================================

/** `X ⩽ 0`, `X ⩾ 3` : les morceaux de la région, de gauche à droite */
function regionEvents(region: ExactBinomialRegion): string[] {
	const x = BINOMIAL_VARIABLE;
	return [
		...(region.below === null ? [] : [`${x} ⩽ ${region.below}`]),
		...(region.above === null ? [] : [`${x} ⩾ ${region.above}`])
	];
}

/**
 * Les valeurs dessinées : l'espérance ± 4 écarts types dans [0 ; n], étendues
 * jusqu'à la valeur observée si le tout tient en `MAX_BARS` bâtons
 */
function binomialWindow(input: ExactBinomialDrawingInput): { first: number; last: number } {
	const { trials: n, p0, successes: k } = input;
	const mu = n * p0;
	const sigma = Math.sqrt(n * p0 * (1 - p0));
	let first = Math.max(0, Math.floor(mu - WINDOW_SIGMAS * sigma));
	let last = Math.min(n, Math.ceil(mu + WINDOW_SIGMAS * sigma));
	if (k < first && last - k + 1 <= MAX_BARS) first = k;
	if (k > last && k - first + 1 <= MAX_BARS) last = k;
	return { first, last };
}

/** « ≈ 0,006 », « ≈ 3,1 × 10⁻⁹ » : la probabilité d'un côté coupé */
function tailText(value: number): string {
	return floatProbabilityText(
		{ value, complement: 1 - value, possible: true, complementPossible: true },
		TAIL_PLACES,
		'fr'
	);
}

/** La mention sous le dessin : côtés coupés (comme L1d-bis), valeur observée hors du dessin */
function windowNote(input: ExactBinomialDrawingInput, first: number, last: number): string | null {
	const { trials: n, p0, successes: k } = input;
	const x = BINOMIAL_VARIABLE;
	const notes: string[] = [];
	if (first > 0) {
		const p = binomialTailsFloat(n, p0, first - 1).lower;
		notes.push(`valeurs en deçà de ${first} non représentées (P(${x} < ${first}) ${tailText(p)})`);
	}
	if (last < n) {
		const p = binomialTailsFloat(n, p0, last).upper;
		notes.push(`valeurs au-delà de ${last} non représentées (P(${x} > ${last}) ${tailText(p)})`);
	}
	if (k < first || k > last) notes.push(`valeur observée k = ${k}, hors du dessin`);
	return notes.length === 0 ? null : notes.join(' ; ');
}

/**
 * La ligne de « Ouvrir la loi » : B(n ; p₀) et les morceaux de la p-valeur
 * exacte, celui de la valeur observée d'abord : la loi ouverte ne colorie que
 * le premier événement, ses poignées partent ainsi de k
 */
function binomialOpenLine(input: ExactBinomialDrawingInput): string {
	const law = `.binomiale ${BINOMIAL_VARIABLE} ${input.trials} ${input.p0Written}`;
	const { below, above } = input.region;
	// Toutes les valeurs (p-valeur = 1) : la loi seule
	if (below === input.trials) return law;
	const x = BINOMIAL_VARIABLE;
	const low = below === null ? null : `P(${x} ⩽ ${below})`;
	const high = above === null ? null : `P(${x} ⩾ ${above})`;
	const events = above === input.successes ? [high, low] : [low, high];
	return `${law} ${events.filter((event) => event !== null).join(' ; ')}`;
}

/** Un bâton dans la région de la p-valeur exacte */
function inRegion(region: ExactBinomialRegion, k: number): boolean {
	return (
		(region.below !== null && k <= region.below) || (region.above !== null && k >= region.above)
	);
}

/** Un diagramme en bâtons de probabilités, sans bloc écrit : la spec minimale */
function barsSpec(): StatChartSpec {
	return {
		kind: 'barres',
		data: [],
		unit: 'effectifs',
		title: null,
		axes: { x: null, y: null },
		description: null,
		size: 'moyenne',
		showValues: false,
		color: 'bleu',
		labels: 'effectifs',
		areaLegend: null,
		direction: 'croissantes',
		reading: 'aucune',
		indicators: [],
		table: null,
		law: null,
		simulation: null,
		rawValues: null,
		series: null,
		twoSeries: null,
		scatter: null,
		frequencyTable: null
	};
}

/**
 * Le dessin du test exact d'une proportion (L2d-bis, Q-L2d-1) : les bâtons de
 * B(n ; p₀), ceux de la p-valeur exacte en couleur, les autres en gris (comme
 * `intervalle:` au lot 1), la flèche sur la valeur observée ; pas de région de
 * rejet (la décision se lit sur la p-valeur exacte)
 */
export function buildExactBinomialTestScene(input: ExactBinomialDrawingInput): BarScene {
	const { trials: n, p0, successes: k, region } = input;
	const x = BINOMIAL_VARIABLE;
	const { first, last } = binomialWindow(input);
	const values = Array.from({ length: last - first + 1 }, (_, i) => first + i);
	const built = probabilityBars(
		barsSpec(),
		values.map(String),
		values.map((value) => ({ value: binomialMassFloat(n, p0, value), shown: '' })),
		x,
		'fr'
	);
	const events = regionEvents(region);
	const all = region.below === n;
	const pText = all
		? `p-valeur exacte ${input.pValueText} : toutes les valeurs`
		: `p-valeur exacte ${input.pValueText} : ${events.map((e) => `P(${e})`).join(' + ')}`;
	const law = `B(${n} ; ${input.p0Written})`;
	return {
		...built,
		accessibleTitle: `Loi de ${x} sous H₀`,
		// Les bâtons un à un (jusqu'à 60) noieraient l'essentiel : la région et la p-valeur
		description: `Loi de ${x} sous H₀, ${law}, bâtons de ${first} à ${last} ; valeur observée k = ${k} ; ${pText}, ${all ? 'tous les bâtons' : `bâtons de ${events.join(' et ')}`} en couleur.`,
		bars: built.bars.map((bar, i) => ({
			...bar,
			highlighted: inRegion(region, values[i]),
			...(values[i] === k && { mark: `k = ${k}` })
		})),
		test: { pText, note: windowNote(input, first, last), openLine: binomialOpenLine(input) }
	};
}
