/**
 * Atelier — le diagramme en points d'une liste de nombres (vue Données)
 *
 * Chantier lois-post-bac, L3c (phase 0 du lot 3 § 4, Q-L3-4 (a)) : chaque
 * individu est un point, empilé au-dessus de sa valeur, sur un axe gradué ;
 * moyenne et médiane marquées sous l'axe.
 *
 * Ici, le calcul seul (colonnes, axe, indicateurs) ; le dessin est dans
 * `ListDotPlot.svelte`. Un point = un individu : au-delà de 100 individus ou de
 * 40 valeurs distinctes, le diagramme n'est plus lisible, on propose
 * l'histogramme.
 *
 * @module atelier/dot-plot
 */

import type { Atelier } from './atelier.svelte';
import { isList, isQualitative } from './types';
import { describeList } from '#lib/statistics/describe.ts';
import { formatTick } from '#lib/ubumark/utils/courbe-scene.ts';

// =============================================================================
// Types
// =============================================================================

/** Une valeur de la liste et le nombre d'individus qui l'ont */
export interface DotColumn {
	readonly value: number;
	readonly count: number;
}

export type DotPlot =
	| {
			readonly ok: true;
			readonly name: string;
			/** Valeurs distinctes, croissantes */
			readonly columns: readonly DotColumn[];
			/** Nombre d'individus */
			readonly count: number;
			readonly mean: number;
			/** Médiane du programme */
			readonly median: number;
			/** Bornes de l'axe : la première et la dernière graduation */
			readonly axis: { readonly min: number; readonly max: number };
			readonly ticks: readonly { readonly value: number; readonly label: string }[];
	  }
	| {
			readonly ok: false;
			readonly message: string;
			/** Vrai quand l'histogramme dirait ce que le diagramme en points ne peut plus dire */
			readonly histogram: boolean;
	  };

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, un point par individu n'est plus lisible (Q-L3-4 (a)) */
export const DOT_PLOT_LIMITS = { individuals: 100, distinctValues: 40 } as const;

/** Nombre d'intervalles visé entre deux graduations extrêmes */
const TARGET_INTERVALS = 8;

/**
 * Le dessin le plus étroit (300 px, moins les marges) et le plus petit point :
 * deux colonnes plus proches se recouvriraient, des points disparaîtraient (revue)
 */
const NARROWEST_AXIS_PX = 244;
const SMALLEST_DOT_PX = 3;

/** Au-delà, l'axe n'est plus lisible ; à plus de 12 chiffres significatifs, il peut aussi se réduire à un point (revue) */
const MAX_TICKS = 50;

// =============================================================================
// Fonctions
// =============================================================================

/** Retire le bruit flottant : 0.30000000000000004 → 0.3 */
function clean(value: number): number {
	const rounded = Number(value.toPrecision(12));
	return Object.is(rounded, -0) ? 0 : rounded;
}

/** Le plus petit pas rond (1, 2 ou 5 × 10ᵏ) au moins égal à `raw` */
function roundStep(raw: number): number {
	const power = 10 ** Math.floor(Math.log10(raw));
	for (const factor of [1, 2, 5, 10]) {
		if (factor * power >= raw * (1 - 1e-9)) return clean(factor * power);
	}
	return clean(10 * power);
}

/** L'axe gradué qui couvre `min` à `max`, à un pas rond, bornes sur des graduations */
function axisFor(min: number, max: number): { min: number; max: number; step: number } {
	const span = max - min;
	// Une seule valeur : un pas à l'échelle de la valeur, une graduation de chaque côté
	const step = roundStep((span > 0 ? span : Math.max(Math.abs(min), 1)) / TARGET_INTERVALS);
	let low = Math.floor(min / step + 1e-9);
	let high = Math.ceil(max / step - 1e-9);
	if (low === high) {
		low -= 1;
		high += 1;
	}
	return { min: clean(low * step), max: clean(high * step), step };
}

/** Le diagramme en points de ces valeurs, ou pourquoi il n'y en a pas. */
export function dotPlotOf(name: string, values: readonly number[]): DotPlot {
	if (values.length === 0) {
		return { ok: false, message: `« ${name} » n’a pas encore de valeurs.`, histogram: false };
	}
	if (values.length > DOT_PLOT_LIMITS.individuals) {
		return {
			ok: false,
			message: `Trop d’individus pour un diagramme en points (${DOT_PLOT_LIMITS.individuals} au plus) : ${values.length} ici. Prends l’histogramme.`,
			histogram: true
		};
	}

	// Valeurs EXACTES : 12,1 et 12,15 restent deux colonnes (phase 0 § 4)
	const counts = new Map<number, number>();
	for (const value of values) counts.set(value, (counts.get(value) ?? 0) + 1);
	if (counts.size > DOT_PLOT_LIMITS.distinctValues) {
		return {
			ok: false,
			message: `Trop de valeurs distinctes pour un diagramme en points (${DOT_PLOT_LIMITS.distinctValues} au plus) : ${counts.size} ici. Prends l’histogramme.`,
			histogram: true
		};
	}

	const summary = describeList(values);
	const axis = axisFor(Math.min(...values), Math.max(...values));
	if (summary === null || !Number.isFinite(axis.max - axis.min)) {
		return {
			ok: false,
			message: `Les valeurs de ${name} sont trop écartées pour un diagramme en points.`,
			histogram: false
		};
	}

	const intervals = Math.round((axis.max - axis.min) / axis.step);
	if (!(intervals >= 1 && intervals <= MAX_TICKS)) {
		return {
			ok: false,
			message: `Les valeurs de ${name} sont trop écartées pour un diagramme en points.`,
			histogram: false
		};
	}

	const columns = [...counts]
		.map(([value, count]) => ({ value, count }))
		.sort((a, b) => a.value - b.value);
	// Deux colonnes qui se recouvriraient même au plus petit point : on le dit
	for (let i = 1; i < columns.length; i++) {
		const gap =
			((columns[i].value - columns[i - 1].value) / (axis.max - axis.min)) * NARROWEST_AXIS_PX;
		if (gap < SMALLEST_DOT_PX) {
			return {
				ok: false,
				message: `Des valeurs trop proches pour un diagramme en points : ${formatTick(columns[i - 1].value)} et ${formatTick(columns[i].value)}. Prends l’histogramme.`,
				histogram: true
			};
		}
	}

	const ticks: { value: number; label: string }[] = [];
	for (let k = 0; k <= intervals; k++) {
		const value = clean(axis.min + k * axis.step);
		ticks.push({ value, label: formatTick(value) });
	}

	return {
		ok: true,
		name,
		columns,
		count: values.length,
		mean: summary.mean,
		median: summary.median,
		axis: { min: axis.min, max: axis.max },
		ticks
	};
}

/** Le diagramme en points de la liste `name` de l'atelier, ou pourquoi il n'y en a pas. */
export function listDotPlot(atelier: Atelier, name: string): DotPlot {
	const list = atelier.get(name);
	if (list === undefined || !isList(list)) {
		return { ok: false, message: `« ${name} » n’est pas une liste.`, histogram: false };
	}
	if (isQualitative(list)) {
		return {
			ok: false,
			message: `${name} contient des mots : le diagramme en points demande des nombres.`,
			histogram: false
		};
	}
	// Une liste en erreur garde des valeurs, ou n'en a aucune : son message dit pourquoi
	if (list.status !== 'ok' && list.message !== undefined) {
		return { ok: false, message: list.message, histogram: false };
	}
	return dotPlotOf(name, list.values);
}
