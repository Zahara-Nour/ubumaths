/**
 * Le bloc « Je vérifie que j'ai compris » d'un chapitre
 * ======================================================
 *
 * Chantier `bilan-chapitre` (phase 0 validée par David le 2026-12-01). Une série
 * qui a un TYPE (Cours, Méthodes…) quitte sa section et va dans ce bloc, en bas
 * du chapitre ; une série sans type reste à sa place.
 *
 * Rangement du bloc (PR 2, phase 0 validée le 2026-12-01) : `utils/chapter-check-block`,
 * pur et partagé avec l'éditeur du plan ; réexporté ici.
 *
 * Comme `buildChapterPlan`, rien n'est filtré ici : tout ce qui entre a déjà
 * passé la RLS (rattachements publiés seulement).
 *
 * @module server/chapter-check-block
 */

import type { ChapterSeries } from '#lib/types/chapters.ts';
import type { PlanSection } from '#lib/server/chapter-plan.ts';

// Le rangement lui-même est pur, partagé avec l'éditeur du plan.
export {
	buildCheckBlock,
	PART_REVIEW_TITLE,
	REVIEW_TITLE,
	SEVERAL_NOTIONS_TITLE
} from '#lib/utils/chapter-check-block.ts';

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
