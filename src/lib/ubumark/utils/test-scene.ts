/**
 * Le dessin d'un test (chantier lois-post-bac, PR L2d ; phase 0 du lot 2 § 3,
 * `docs/wip/lois-post-bac-phase0-lot2.md`) : la loi de la statistique sous H₀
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
import type { Alternative, NullLaw } from '#lib/statistics/hypothesis-tests.ts';
import { COURBE_PIXEL_WIDTH, formatTick } from './courbe-scene';
import {
	STAT_CHART_ASPECT_RATIO,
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
			openLine: input.openLine
		}
	};
}
