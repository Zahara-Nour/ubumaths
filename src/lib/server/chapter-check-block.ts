/**
 * Le bloc « Je vérifie que j'ai compris » d'un chapitre
 * ======================================================
 *
 * Chantier `bilan-chapitre` (phase 0 validée par David le 2026-12-01). Une série
 * qui a un TYPE (Cours, Méthodes…) quitte sa section et va dans ce bloc, en bas
 * du chapitre ; une série sans type reste à sa place.
 *
 * Rangement du bloc :
 * - un groupe par notion, dans l'ordre où la première série de la notion
 *   apparaît dans le plan ; dans un groupe, l'ordre des types (Cours d'abord) ;
 * - puis « Plusieurs notions » : les séries typées sans notion ;
 * - puis « Bilan du chapitre » : les bilans sans notion.
 *
 * Comme `buildChapterPlan`, rien n'est filtré ici : tout ce qui entre a déjà
 * passé la RLS (rattachements publiés seulement).
 *
 * @module server/chapter-check-block
 */

import type { ChapterSeries, CheckGroup } from '#lib/types/chapters.ts';
import type { PlanSection } from '#lib/server/chapter-plan.ts';
import { seriesTypeRank } from '#lib/validation/series-type.ts';

// Constantes
export const SEVERAL_NOTIONS_TITLE = 'Plusieurs notions';
export const REVIEW_TITLE = 'Bilan du chapitre';

// Functions
function isCheckSeries(series: ChapterSeries): boolean {
	return series.seriesType !== null;
}

/**
 * Sort les séries typées du plan, dans l'ordre du plan. Une section qui n'avait
 * que des séries typées disparaît (règle du plan : pas de section vide).
 */
export function splitCheckSeries(plan: PlanSection[]): {
	plan: PlanSection[];
	checkSeries: ChapterSeries[];
} {
	const checkSeries: ChapterSeries[] = [];
	const rest: PlanSection[] = [];
	for (const section of plan) {
		const items = section.items.filter((item) => {
			if (item.kind === 'series' && isCheckSeries(item.series)) {
				checkSeries.push(item.series);
				return false;
			}
			return true;
		});
		if (items.length > 0) rest.push({ ...section, items });
	}
	return { plan: rest, checkSeries };
}

/** Range les séries typées en groupes (voir l'en-tête du module). */
export function buildCheckBlock(series: readonly ChapterSeries[]): CheckGroup[] {
	const notionGroups = new Map<string, CheckGroup>();
	const several: ChapterSeries[] = [];
	const review: ChapterSeries[] = [];

	for (const s of series) {
		if (s.seriesType === null) continue;
		if (s.notion) {
			let group = notionGroups.get(s.notion.id);
			if (!group) {
				group = { key: s.notion.id, title: s.notion.name, series: [] };
				notionGroups.set(s.notion.id, group);
			}
			group.series.push(s);
		} else if (s.seriesType === 'review') {
			review.push(s);
		} else {
			several.push(s);
		}
	}

	const groups: CheckGroup[] = [...notionGroups.values()].map((group) => ({
		...group,
		series: sortByType(group.series)
	}));
	if (several.length > 0) {
		groups.push({ key: 'several', title: SEVERAL_NOTIONS_TITLE, series: sortByType(several) });
	}
	if (review.length > 0) {
		groups.push({ key: 'review', title: REVIEW_TITLE, series: review });
	}
	return groups;
}

/** Tri stable par type : à type égal, l'ordre du plan est gardé. */
function sortByType(series: ChapterSeries[]): ChapterSeries[] {
	return [...series].sort(
		(a, b) => seriesTypeRank(a.seriesType ?? 'review') - seriesTypeRank(b.seriesType ?? 'review')
	);
}
