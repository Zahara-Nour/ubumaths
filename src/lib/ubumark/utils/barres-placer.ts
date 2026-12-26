/**
 * Diagramme en barres à construire — calcul pur
 * ==============================================
 *
 * ` ```barres ` + `placer:` (chantier `docs/archive/wip/reponses-a-placer-progress.md`
 * § 17, 18) : l'élève monte chaque barre à construire ; la réponse de sa case
 * est la hauteur posée (`12`), `''` tant que la barre n'est pas construite.
 * Aimant à l'unité, même sur un axe gradué de 2 en 2 (lire l'échelle).
 *
 * `axe: à choisir` (§ 24, 25) : l'élève choisit d'abord ce que vaut une
 * graduation (`scaleStepsFor`, sur `SCALE_TICKS` graduations) ; sa case vient
 * avant celles des barres. Juste : la plus petite échelle où tout rentre.
 * Données au-delà de 100 (outil 36, CM1-135, CM2-121) : échelles 10 à 100,
 * barres aimantées au pas de l'échelle (`scaleSnap`), jusqu'à 1 000.
 *
 * @module ubumark/utils/barres-placer
 */

import type { StatChartAxis, StatChartSpec } from '../types/stat-chart';

// Constantes

/** Ce que peut valoir une graduation, données jusqu'à 100 (`axe: à choisir`, CE2) */
export const SMALL_SCALE_STEPS = [1, 2, 5, 10] as const;
/** Ce que peut valoir une graduation, une donnée au-delà de 100 (outil 36) */
export const LARGE_SCALE_STEPS = [10, 20, 25, 50, 100] as const;
/** Nombre de graduations de l'axe à choisir */
export const SCALE_TICKS = 10;
/** Plus grande donnée des petites échelles : au-delà, les grandes */
const SMALL_SCALE_MAX = 100;
/** Pas des barres (▲ ▼, aimant) par échelle ; absente : 1 (outil 36) */
const SNAP_OF_SCALE: Readonly<Record<number, number>> = { 20: 2, 25: 5, 50: 5, 100: 10 };

// Types

/** Une barre à construire : son rang dans les données, son nom, l'effectif attendu */
export interface BarToPlace {
	index: number;
	label: string;
	expected: number;
}

/** Les barres à construire, dans l'ordre des données (celui des cases) */
export function barsToPlace(spec: StatChartSpec): BarToPlace[] {
	return (spec.toPlace ?? []).map((index) => ({
		index,
		label: spec.data[index].label,
		expected: spec.data[index].value
	}));
}

/** Nombre de cases du diagramme : l'échelle (`axe: à choisir`), puis une par barre */
export function barsCaseCount(spec: StatChartSpec): number {
	return (spec.toPlace?.length ?? 0) + (spec.chooseScale ? 1 : 0);
}

/** Axe d'une échelle choisie : `SCALE_TICKS` graduations de `step` */
export function scaleAxis(step: number): StatChartAxis {
	return { max: SCALE_TICKS * step, step };
}

/** Les échelles proposées pour ces données : petites jusqu'à 100, grandes au-delà */
export function scaleStepsFor(values: readonly number[]): readonly number[] {
	return Math.max(0, ...values) <= SMALL_SCALE_MAX ? SMALL_SCALE_STEPS : LARGE_SCALE_STEPS;
}

/** Plus grande donnée qu'une échelle à choisir peut porter (1 000) */
export function largestChosenAxis(): number {
	return scaleAxis(LARGE_SCALE_STEPS[LARGE_SCALE_STEPS.length - 1]).max;
}

/** Pas des barres d'une échelle : 1 jusqu'à 10, puis 2, 5, 5, 10 */
export function scaleSnap(step: number): number {
	return SNAP_OF_SCALE[step] ?? 1;
}

/**
 * Pas des barres sur l'échelle choisie : le plus fin de son pas et de celui de
 * l'échelle juste (100 choisie au lieu de 50 : une barre à 345 reste atteignable)
 */
export function barSnap(values: readonly number[], chosen: number): number {
	const best = adaptedScale(values);
	return Math.min(scaleSnap(chosen), scaleSnap(best ?? chosen));
}

/** La plus petite échelle où toutes les barres rentrent ; null : aucune */
export function adaptedScale(values: readonly number[]): number | null {
	const highest = Math.max(0, ...values);
	return scaleStepsFor(values).find((step) => highest <= scaleAxis(step).max) ?? null;
}

/**
 * Le diagramme juste : toutes les barres dessinées ; échelle à choisir : à la
 * plus petite échelle où tout rentre
 */
export function solvedSpec(spec: StatChartSpec): StatChartSpec {
	const scale = spec.chooseScale ? adaptedScale(spec.data.map((d) => d.value)) : null;
	return {
		...spec,
		toPlace: null,
		chooseScale: false,
		axis: scale === null ? (spec.axis ?? null) : scaleAxis(scale)
	};
}

/**
 * Échelle lue dans la réponse de sa case ; null : pas choisie (ou hors des
 * choix proposés pour ces données)
 */
export function scaleOfAnswer(value: string, values: readonly number[]): number | null {
	const trimmed = value.trim();
	if (trimmed === '') return null;
	const step = Number(trimmed);
	return scaleStepsFor(values).includes(step) ? step : null;
}

/** Phrase de la correction pour l'échelle ; null quand elle est juste */
export function scaleMistake(
	data: readonly { label: string; value: number }[],
	chosen: number | null
): string | null {
	if (chosen === null) return 'Tu n’as pas choisi l’échelle.';
	const over = data.find((d) => d.value > scaleAxis(chosen).max);
	if (over)
		return `Avec ${chosen} par graduation, la barre ${over.label} (${over.value}) ne rentre pas.`;
	const best = adaptedScale(data.map((d) => d.value));
	if (best === null || best === chosen) return null;
	return `Avec ${chosen} par graduation, ton diagramme rentre, mais avec ${best} il serait plus grand et plus lisible.`;
}

/** Hauteur posée lue dans la réponse d'une case ; null : barre pas construite */
export function barValueOfAnswer(value: string): number | null {
	const trimmed = value.trim();
	return /^\d+$/.test(trimmed) ? Number(trimmed) : null;
}

/**
 * Hauteur sous le doigt : `ratio` = part de l'axe (0 en bas, 1 en haut),
 * aimantée au pas `snap` (l'unité par défaut), bornée à l'axe
 */
export function barValueAt(axis: StatChartAxis, ratio: number, snap = 1): number {
	return Math.min(axis.max, Math.max(0, Math.round((ratio * axis.max) / snap) * snap));
}

/** Phrase de la correction pour une barre ; null quand elle est juste */
export function barMistake(label: string, placed: number | null, expected: number): string | null {
	if (placed === null) return `Tu n’as pas construit la barre ${label}.`;
	if (placed === expected) return null;
	return `Ta barre ${label} monte à ${placed}.`;
}
