/**
 * Scène des cent intervalles de confiance (atelier, `.confiance p = 0,3 ; n 50 ;
 * 100 fois`, chantier lois-post-bac, L2h ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 6)
 *
 * Les intervalles l'un sous l'autre, la vraie valeur en trait vertical, ceux qui
 * la manquent en rouge ; sous le dessin, la phrase « 94 intervalles sur 100
 * contiennent p = 0,3 (on en attend 95 % en moyenne). ». Le dessin est celui de
 * `ConfidenceIntervalsChart.svelte` ; ici, le cadre, les graduations et les mots.
 *
 * @module ubumark/utils/confidence-intervals-scene
 */

import type { DrawnInterval } from '#lib/statistics/confidence-simulation.ts';
import { computeGridStep } from '#lib/geometry-core/viewport/grid.ts';
import { groupNumberText } from '#lib/mathAST/digit-grouping.ts';
import { ticksBetween } from './simulation-scene';
import type { ConfidenceIntervalsScene } from './stat-chart-scene';

// =============================================================================
// Types
// =============================================================================

export interface ConfidenceIntervalsInput {
	readonly intervals: readonly DrawnInterval[];
	readonly hits: number;
	/** La vraie valeur, et son étiquette (`p = 0,3`) */
	readonly truth: { readonly value: number; readonly label: string };
	/** Le paramètre (titre de l'axe) */
	readonly parameter: 'p' | 'μ';
	/** Le niveau, écrit (`95 %`) */
	readonly levelText: string;
	/** Une proportion : l'axe reste dans [0 ; 1] */
	readonly unit: boolean;
	readonly redrawLine: string;
}

// =============================================================================
// Constantes
// =============================================================================

/** Largeur du cadre, en px à l'écran */
const WIDTH = 600;

/** Hauteur d'une rangée sous 200 intervalles, et bornes de la hauteur du dessin */
const ROW_PX = 4;
const MIN_HEIGHT = 120;
const MAX_HEIGHT = 600;

/** Au-delà, les intervalles sont des traits fins sans espace (phase 0 § 6) */
export const DENSE_FROM = 200;

/** Au plus, les rangs des intervalles en rouge dits au lecteur d'écran */
const MAX_LISTED_MISSES = 20;

/** Écart visé entre deux graduations, en px */
const TICK_TARGET_PX = 60;

// =============================================================================
// Fonctions
// =============================================================================

function grouped(value: number): string {
	return groupNumberText(String(value), ' ');
}

/** « 94 intervalles sur 100 contiennent p = 0,3 (on en attend 95 % en moyenne). » */
export function readingSentence(
	hits: number,
	count: number,
	truthLabel: string,
	levelText: string
): string {
	const plural = hits > 1;
	return `${grouped(hits)} ${plural ? 'intervalles' : 'intervalle'} sur ${grouped(count)} ${plural ? 'contiennent' : 'contient'} ${truthLabel} (on en attend ${levelText} en moyenne).`;
}

/** Le cadre : tous les intervalles et la vraie valeur, un peu d'air autour */
function frame(input: ConfidenceIntervalsInput): { xMin: number; xMax: number } {
	let low = input.truth.value;
	let high = input.truth.value;
	for (const interval of input.intervals) {
		low = Math.min(low, interval.low);
		high = Math.max(high, interval.high);
	}
	// Tous réduits à la vraie valeur (s = 0) : une unité autour
	const span = high - low || Math.max(1, Math.abs(low));
	let xMin = low - span * 0.05;
	let xMax = high + span * 0.05;
	if (input.unit) {
		xMin = Math.max(0, xMin);
		xMax = Math.min(1, xMax);
	}
	return { xMin, xMax };
}

export function buildConfidenceIntervalsScene(
	input: ConfidenceIntervalsInput
): ConfidenceIntervalsScene {
	const count = input.intervals.length;
	const dense = count > DENSE_FROM;
	const height = Math.min(MAX_HEIGHT, Math.max(MIN_HEIGHT, count * ROW_PX));
	const { xMin, xMax } = frame(input);
	const step = computeGridStep(WIDTH / (xMax - xMin), { targetPx: TICK_TARGET_PX }).major;
	const misses = input.intervals.flatMap((interval, i) => (interval.contains ? [] : [i + 1]));
	const listed =
		misses.length === 0
			? 'tous la contiennent'
			: `${grouped(misses.length)} ne la ${misses.length > 1 ? 'contiennent' : 'contient'} pas, en rouge${
					misses.length <= MAX_LISTED_MISSES
						? ` (${misses.length > 1 ? 'les numéros' : 'le numéro'} ${misses.join(', ')})`
						: ''
				}`;
	return {
		kind: 'intervalles',
		title: null,
		accessibleTitle: 'Intervalles de confiance',
		description: `${grouped(count)} intervalles de confiance au niveau ${input.levelText}, l’un sous l’autre ; trait vertical à ${input.truth.label} ; ${listed}.`,
		pixelSize: { width: WIDTH, height },
		indicators: [],
		xMin,
		xMax,
		xTicks: step > 0 ? ticksBetween(xMin, xMax, step, 'fr') : [],
		truth: { ...input.truth },
		intervals: input.intervals.map((interval) => ({ ...interval })),
		dense,
		reading: readingSentence(input.hits, count, input.truth.label, input.levelText),
		redrawLine: input.redrawLine,
		axisTitle: input.parameter === 'p' ? 'Valeur de p' : 'Valeur de μ'
	};
}
