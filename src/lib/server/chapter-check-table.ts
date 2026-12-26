/**
 * Le tableau du prof du bloc « Je vérifie que j'ai compris »
 * ===========================================================
 *
 * Chantier `bilan-chapitre`, PR 4 (phase 0 validée par David le 2026-12-01) :
 * une ligne par élève actif, une colonne par série PUBLIÉE du bloc, dans
 * l'ordre du bloc de l'élève ; chaque case porte la maîtrise de l'élève sur la
 * série (même règle que chez lui, `server/series-mastery`).
 *
 * Le prof lit tous les rattachements (publiés ou non) : le filtre « publiée »
 * que la RLS fait pour l'élève se refait ici, avec les mêmes conditions
 * (`published_at <= now()`, pas masquée). Une série d'une section masquée est
 * dépubliée par la base (`section_masquee_propage`).
 *
 * @module server/chapter-check-table
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type {
	ChapterSection,
	ChapterSeries,
	CheckPart,
	CheckTable,
	CheckTableGroup,
	SeriesMastery
} from '#lib/types/chapters.ts';
import { buildChapterPlan } from '#lib/server/chapter-plan.ts';
import { buildCheckBlock, splitCheckSeries } from '#lib/server/chapter-check-block.ts';
import {
	readClassMastery,
	seriesMastery,
	type TemplateMastery
} from '#lib/server/series-mastery.ts';

// Types
/** Un élève de la classe, tel que la page du chapitre le lit. */
export interface CheckTableStudent {
	id: string;
	name: string;
}

// Functions
/** Publiée et visible des élèves à cet instant (mêmes conditions que la RLS élève). */
function isPublished(series: ChapterSeries, now: Date): boolean {
	return (
		!series.hidden && series.publishedAt !== null && Date.parse(series.publishedAt) <= now.getTime()
	);
}

/**
 * Les séries publiées du bloc, dans l'ordre du plan de l'élève : le même plan,
 * construit sur les seules séries publiées, puis le même tri du bloc.
 */
export function publishedCheckSeries(
	series: readonly ChapterSeries[],
	sections: ChapterSection[],
	now: Date
): ChapterSeries[] {
	const plan = buildChapterPlan({
		sections,
		documents: [],
		exercises: [],
		checklistItems: [],
		worksheets: [],
		exerciseTitles: {},
		worksheetPlacements: {},
		series: series.filter((s) => s.seriesType !== null && isPublished(s, now))
	});
	return splitCheckSeries(plan).checkSeries;
}

/** Colonnes du tableau, groupe par groupe, dans l'ordre du bloc. */
export function checkTableGroups(parts: readonly CheckPart<ChapterSeries>[]): CheckTableGroup[] {
	return parts.flatMap((part) =>
		part.groups.map((group) => ({
			key: group.key,
			partTitle: part.title,
			title: group.title,
			columns: group.series.flatMap((s) =>
				s.seriesType === null ? [] : [{ id: s.id, title: s.title, seriesType: s.seriesType }]
			)
		}))
	);
}

/** Assemble le tableau ; `mastery` à `null` = réponses illisibles (X1). */
export function buildCheckTable(
	series: readonly ChapterSeries[],
	students: readonly CheckTableStudent[],
	mastery: Map<string, TemplateMastery> | null
): CheckTable {
	const groups = checkTableGroups(buildCheckBlock(series));
	const collator = new Intl.Collator('fr', { sensitivity: 'base' });
	const rows = [...students]
		.sort((a, b) => collator.compare(a.name, b.name))
		.map((student) => {
			const m = mastery?.get(student.id);
			let cells: Record<string, SeriesMastery> | null = null;
			if (m) {
				cells = Object.fromEntries(series.map((s) => [s.id, seriesMastery(s.templateIds, m)]));
			}
			return { studentId: student.id, name: student.name, cells };
		});
	return { groups, rows, unavailable: mastery === null };
}

/**
 * Le tableau du chapitre, ou `null` s'il n'y a aucune série publiée dans le
 * bloc (la section ne s'affiche pas, L1).
 */
export async function loadCheckTable(
	supabase: SupabaseClient<Database>,
	input: {
		series: readonly ChapterSeries[];
		sections: ChapterSection[];
		students: readonly CheckTableStudent[];
		now?: Date;
	}
): Promise<CheckTable | null> {
	const series = publishedCheckSeries(input.series, input.sections, input.now ?? new Date());
	if (series.length === 0) return null;
	const mastery = await readClassMastery(
		supabase,
		input.students.map((s) => s.id),
		series.flatMap((s) => s.templateIds)
	);
	return buildCheckTable(series, input.students, mastery);
}
