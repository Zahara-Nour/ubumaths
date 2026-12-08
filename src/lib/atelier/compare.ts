/**
 * Atelier — `.comparer L M`, comparer de 2 à 5 séries de nombres
 *
 * Outils statistiques v2, lot 5, PR (a) (Q111-Q114, 2026-10-03 ; 2de `2-169` :
 * décrire les différences entre deux séries à l'aide d'indicateurs). Un tableau
 * d'indicateurs, une colonne par série, sous la ligne de l'historique. Les
 * listes ont des longueurs quelconques : pas d'individus appariés, contrairement
 * à `.croiser`.
 *
 * Chantier lois-post-bac, L3d (phase 0 du lot 3 § 5) : de 2 à 5 listes, et sous
 * le tableau leurs boîtes à moustaches empilées sur un même axe (le dessin du
 * bloc ```boite-a-moustaches, quartiles du programme de `describe.ts`).
 *
 * ⚠️ AUCUNE phrase de conclusion (Q112) : la comparaison écrite reste le
 * travail de l'élève.
 *
 * @module atelier/compare
 */

import type { CalcHolder } from '#lib/conduite/holder.ts';
import { isList, isQualitative, type ListObject } from './types';
import { summarizeList, type Summary } from '#lib/statistics/describe.ts';
import { buildComparisonScene } from '#lib/ubumark/utils/comparison-scene.ts';
import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { buildBoxPlotScene } from '#lib/ubumark/utils/boxplot-scene.ts';
import type { StatChartSpec } from '#lib/ubumark/types/stat-chart.ts';

// =============================================================================
// Types
// =============================================================================

export type CompareResult =
	| { readonly ok: true; readonly text: string; readonly chart: StatChartScene }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

const USAGE = 'Écris la commande ainsi : .comparer L M (de 2 à 5 listes)';

/** Au plus 5 séries : 5 colonnes et 5 boîtes restent lisibles sur un téléphone (§ 5) */
export const COMPARE_MAX_LISTS = 5;

// =============================================================================
// Fonctions
// =============================================================================

/** « 5 valeurs », « 1 valeur » */
function valuesCount(n: number): string {
	return `${n} ${n === 1 ? 'valeur' : 'valeurs'}`;
}

/**
 * Les indicateurs d'une liste comparable, ou pourquoi elle ne l'est pas — la
 * même raison pour la commande et pour le bouton désactivé.
 */
function summaryOf(list: ListObject): { summary: Summary } | { problem: string } {
	if (isQualitative(list)) {
		const because =
			list.qualitativeBecause === undefined ? '' : ` (à cause de « ${list.qualitativeBecause} »)`;
		return {
			problem: `${list.name} est une liste qualitative${because} : comparer demande des nombres.`
		};
	}
	// Une liste en erreur (plus de 200 valeurs, virgules en séparateur) garde des
	// valeurs, ou n'en a aucune : son message dit pourquoi (revue, comme `.croiser`)
	if (list.status !== 'ok' && list.message !== undefined) return { problem: list.message };
	const outcome = summarizeList(list.values);
	if (outcome === null) return { problem: `« ${list.name} » n’a pas encore de valeurs.` };
	if (list.status !== 'ok') {
		return { problem: `« ${list.name} » ne peut pas être comparée pour le moment.` };
	}
	if (!outcome.ok) return { problem: outcome.message };
	return { summary: outcome.value };
}

/** Pourquoi L et M ne se comparent pas, s'ils ne le peuvent pas. */
export function compareProblem(first: ListObject, second: ListObject): string | undefined {
	for (const list of [first, second]) {
		const read = summaryOf(list);
		if ('problem' in read) return read.problem;
	}
	return undefined;
}

/**
 * Les boîtes des séries, sur un même axe, dans l'ordre tapé. La spec est écrite
 * ici, sans passer par le parseur du bloc : le bloc s'arrête à 4 boîtes, la
 * commande va jusqu'à 5.
 */
function boxesOf(series: readonly { name: string; summary: Summary }[]) {
	const spec: StatChartSpec = {
		kind: 'boite-a-moustaches',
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
		frequencyTable: null,
		boxPlot: {
			boxes: series.map(({ name, summary }, i) => ({
				name,
				values: [summary.min, summary.q1, summary.median, summary.q3, summary.max],
				line: i + 1
			})),
			axis: null,
			axisTitle: null,
			showValues: false,
			fromData: true
		}
	};
	return buildBoxPlotScene(spec, 'fr');
}

/** « L (5 valeurs), M (6 valeurs) et N (3 valeurs) » */
function seriesList(series: readonly { name: string; summary: Summary }[]): string {
	const said = series.map((s) => `${s.name} (${valuesCount(s.summary.count)})`);
	return `${said.slice(0, -1).join(', ')} et ${said.at(-1)}`;
}

/** `.comparer L M`, jusqu'à `.comparer A B C D E` */
export function compareCommand(atelier: CalcHolder, argument: string): CompareResult {
	const parts = argument
		.trim()
		.split(/\s+/)
		.filter((part) => part !== '');
	if (parts.length < 2) return { ok: false, message: USAGE };
	if (parts.length > COMPARE_MAX_LISTS) {
		return {
			ok: false,
			message: `Compare au plus ${COMPARE_MAX_LISTS} listes à la fois : .comparer ${parts.slice(0, COMPARE_MAX_LISTS).join(' ')}.`
		};
	}
	if (new Set(parts).size !== parts.length) {
		return { ok: false, message: 'Compare des listes différentes : .comparer L M.' };
	}

	const lists: ListObject[] = [];
	for (const name of parts) {
		const object = atelier.get(name);
		if (object === undefined || !isList(object)) {
			return { ok: false, message: `« ${name} » n’est pas une liste de l’atelier.` };
		}
		lists.push(object);
	}

	const series: { name: string; summary: Summary }[] = [];
	for (const list of lists) {
		const read = summaryOf(list);
		if ('problem' in read) return { ok: false, message: read.problem };
		series.push({ name: list.name, summary: read.summary });
	}

	return {
		ok: true,
		text: `Comparaison de ${seriesList(series)}`,
		chart: { ...buildComparisonScene(series, 'fr'), boxes: boxesOf(series) }
	};
}
