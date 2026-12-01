/**
 * Le bloc « Je vérifie que j'ai compris » d'un chapitre
 * ======================================================
 *
 * Chantier `bilan-chapitre` (phase 0 validée par David le 2026-12-01). Une série
 * qui a un TYPE (Cours, Méthodes…) quitte sa section et va dans ce bloc, en bas
 * du chapitre ; une série sans type reste à sa place.
 *
 * Rangement du bloc (PR 2, phase 0 validée le 2026-12-01) :
 * - partie d'une série = sa partie écrite, sinon sa notion (niveau notion),
 *   sinon aucune (N2) ; groupe = son nom de groupe, sinon sa notion ou
 *   sous-notion, sinon « Plusieurs notions » (N1) ; deux noms identiques à la
 *   casse ou aux espaces près vont ensemble (L1) ;
 * - parties, puis groupes dans une partie, dans l'ordre où leur première
 *   série apparaît dans le plan ; dans un groupe, l'ordre des types (Cours
 *   d'abord) ; « Plusieurs notions » en dernier groupe ; le bilan d'une
 *   partie à sa fin (N3) ;
 * - puis les séries sans partie, et tout au bout « Bilan du chapitre » : les
 *   bilans sans partie (N3) ;
 * - titres de partie affichés seulement à partir de deux parties (N4).
 *
 * Comme `buildChapterPlan`, rien n'est filtré ici : tout ce qui entre a déjà
 * passé la RLS (rattachements publiés seulement).
 *
 * @module server/chapter-check-block
 */

import type { ChapterSeries, CheckGroup, CheckPart, CheckSeries } from '#lib/types/chapters.ts';
import type { PlanSection } from '#lib/server/chapter-plan.ts';
import { placementKey, seriesTypeRank } from '#lib/validation/series-type.ts';

// Types
/** Une partie en construction : ses groupes, « Plusieurs notions » et ses bilans à part. */
interface PartDraft<S extends CheckSeries> {
	key: string;
	title: string | null;
	groups: Map<string, CheckGroup<S>>;
	several: S[];
	reviews: S[];
}

// Constantes
export const SEVERAL_NOTIONS_TITLE = 'Plusieurs notions';
export const REVIEW_TITLE = 'Bilan du chapitre';
/** Le bilan d'une partie, sous le titre de sa partie. */
export const PART_REVIEW_TITLE = 'Bilan';
/** Clé du morceau « sans partie » (jamais celle d'une partie : leurs clés commencent par `part:`). */
const NO_PART_KEY = 'no-part';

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

/**
 * Range les séries typées en parties et en groupes (voir l'en-tête du module).
 * Sert le chapitre de l'élève et le lien de consultation sans compte.
 */
export function buildCheckBlock<S extends CheckSeries>(series: readonly S[]): CheckPart<S>[] {
	const parts = new Map<string, PartDraft<S>>();
	const noPart: PartDraft<S> = emptyPart<S>(NO_PART_KEY, null);

	for (const s of series) {
		if (s.seriesType === null) continue;
		const partTitle = s.partName?.trim() || s.notionPart?.name || null;
		let part = noPart;
		if (partTitle) {
			const key = `part:${placementKey(partTitle)}`;
			part = parts.get(key) ?? emptyPart<S>(key, partTitle);
			parts.set(key, part);
		}

		if (s.seriesType === 'review') {
			part.reviews.push(s);
			continue;
		}
		const groupTitle = s.groupName?.trim() || s.notion?.name || null;
		if (!groupTitle) {
			part.several.push(s);
			continue;
		}
		const key = `${part.key}/group:${placementKey(groupTitle)}`;
		let group = part.groups.get(key);
		if (!group) {
			group = { key, title: groupTitle, series: [] };
			part.groups.set(key, group);
		}
		group.series.push(s);
	}

	const showPartTitles = parts.size >= 2;
	const result = [...parts.values()].map((part) =>
		finishPart(part, showPartTitles ? part.title : null, PART_REVIEW_TITLE)
	);
	const rest = finishPart(noPart, null, REVIEW_TITLE);
	if (rest.groups.length > 0) result.push(rest);
	return result;
}

function emptyPart<S extends CheckSeries>(key: string, title: string | null): PartDraft<S> {
	return { key, title, groups: new Map(), several: [], reviews: [] };
}

/** Groupes triés par type, puis « Plusieurs notions », puis le bilan. */
function finishPart<S extends CheckSeries>(
	part: PartDraft<S>,
	title: string | null,
	reviewTitle: string
): CheckPart<S> {
	const groups: CheckGroup<S>[] = [...part.groups.values()].map((group) => ({
		...group,
		series: sortByType(group.series)
	}));
	if (part.several.length > 0) {
		groups.push({
			key: `${part.key}/several`,
			title: SEVERAL_NOTIONS_TITLE,
			series: sortByType(part.several)
		});
	}
	if (part.reviews.length > 0) {
		groups.push({ key: `${part.key}/review`, title: reviewTitle, series: part.reviews });
	}
	return { key: part.key, title, groups };
}

/** Tri stable par type : à type égal, l'ordre du plan est gardé. */
function sortByType<S extends CheckSeries>(series: S[]): S[] {
	return [...series].sort(
		(a, b) => seriesTypeRank(a.seriesType ?? 'review') - seriesTypeRank(b.seriesType ?? 'review')
	);
}
