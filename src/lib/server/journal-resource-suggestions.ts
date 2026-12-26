/**
 * Suggestions du sélecteur `[[` pour une séance du cahier de texte
 * ================================================================
 *
 * Lit, aux droits du professeur (RLS), ce que l'éditeur propose avant toute
 * frappe : les chapitres de la classe avec leurs fiches, exercices et séries, et les
 * ressources citées dans les dernières séances. Voir `#lib/resources/suggestions.ts`.
 *
 * TOLÉRANT AUX PANNES : ces suggestions sont un confort. Une lecture en échec
 * laisse une liste vide et une trace dans les journaux ; elle ne ferme jamais
 * la page de la séance.
 *
 * @module server/journal-resource-suggestions
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	recentReferences,
	type ChapterSuggestions,
	type ResourceSuggestions,
	type SuggestedResource
} from '#lib/resources/suggestions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

interface ChapterRow {
	id: string;
	title: string;
}

interface ExerciseLinkRow {
	chapter_id: string | null;
	exercise_id: string;
	exercise: { title: string | null; slug: string | null } | null;
}

interface SeriesLinkRow {
	chapter_id: string | null;
	series_id: string;
	series: { title: string | null } | null;
}

interface WorksheetLinkRow {
	chapter_id: string | null;
	worksheet_id: string;
	worksheet: { title: string | null } | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/journal-resource-suggestions');

/** Séances relues pour les références récentes. */
const RECENT_ENTRIES = 10;

const EMPTY: ResourceSuggestions = { chapters: [], recent: [] };

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * Range exercices et fiches sous leur chapitre, dans l'ordre du cours.
 *
 * Les fiches d'abord : c'est ce qu'on distribue et ce qu'on cite le plus ; puis
 * les exercices ; puis les séries, nombreuses dans un chapitre (bloc « Je
 * vérifie que j'ai compris ») et qui noieraient le reste en tête. Un
 * élément sans titre lisible garde une ligne (« Sans titre ») plutôt que de
 * disparaître.
 */
export function buildChapterSuggestions(
	chapters: readonly ChapterRow[],
	exerciseLinks: readonly ExerciseLinkRow[],
	worksheetLinks: readonly WorksheetLinkRow[],
	seriesLinks: readonly SeriesLinkRow[] = []
): ChapterSuggestions[] {
	return chapters.map((chapter) => {
		const worksheets: SuggestedResource[] = worksheetLinks
			.filter((link) => link.chapter_id === chapter.id)
			.map((link) => ({
				kind: 'worksheet',
				id: link.worksheet_id,
				title: link.worksheet?.title?.trim() || 'Sans titre',
				subtitle: null
			}));
		const exercises: SuggestedResource[] = exerciseLinks
			.filter((link) => link.chapter_id === chapter.id)
			.map((link) => ({
				kind: 'exercise',
				id: link.exercise_id,
				title: link.exercise?.title?.trim() || link.exercise?.slug || 'Sans titre',
				subtitle: null
			}));
		const series: SuggestedResource[] = seriesLinks
			.filter((link) => link.chapter_id === chapter.id)
			.map((link) => ({
				kind: 'series',
				id: link.series_id,
				title: link.series?.title?.trim() || 'Sans titre',
				subtitle: null
			}));
		return {
			chapterId: chapter.id,
			title: chapter.title,
			items: dedupe([...worksheets, ...exercises, ...series])
		};
	});
}

function dedupe(items: SuggestedResource[]): SuggestedResource[] {
	const seen = new Set<string>();
	return items.filter((item) => {
		const key = `${item.kind}:${item.id}`;
		if (seen.has(key)) return false;
		seen.add(key);
		return true;
	});
}

/**
 * Charge les suggestions d'une séance.
 *
 * Les éléments MASQUÉS ou RETIRÉS d'un chapitre ne sont pas proposés : le
 * professeur les a sortis de ce chapitre. Les séances relues sont celles de la
 * classe, hors la séance en cours (ses références sont déjà sous les yeux).
 */
export async function loadJournalResourceSuggestions(
	supabase: SupabaseClient<Database>,
	classId: string,
	entryDate: string
): Promise<ResourceSuggestions> {
	try {
		const [chaptersResult, entriesResult] = await Promise.all([
			supabase
				.from('class_chapters')
				.select('id, title')
				.eq('class_id', classId)
				.order('display_order', { ascending: true }),
			supabase
				.from('class_journal_entries')
				.select('lesson_content, entry_date')
				.eq('class_id', classId)
				.neq('entry_date', entryDate)
				.order('entry_date', { ascending: false })
				.limit(RECENT_ENTRIES)
		]);

		if (chaptersResult.error) logger.error('Chapitres illisibles :', chaptersResult.error);
		if (entriesResult.error) logger.error('Séances récentes illisibles :', entriesResult.error);

		const chapters = asArray<ChapterRow>(chaptersResult.data);
		const entries = asArray<{ lesson_content: string | null }>(entriesResult.data);
		const recent = recentReferences(entries.map((entry) => entry.lesson_content));

		if (chapters.length === 0) return { chapters: [], recent };

		const chapterIds = chapters.map((chapter) => chapter.id);
		const [exercisesResult, worksheetsResult, seriesResult] = await Promise.all([
			supabase
				.from('chapter_exercises')
				.select('chapter_id, exercise_id, exercise:exercises(title, slug)')
				.in('chapter_id', chapterIds)
				.eq('hidden', false)
				.is('retired_at', null)
				.order('display_order', { ascending: true }),
			supabase
				.from('chapter_worksheets')
				.select('chapter_id, worksheet_id, worksheet:worksheets(title)')
				.in('chapter_id', chapterIds)
				.eq('hidden', false)
				.is('retired_at', null)
				.order('display_order', { ascending: true }),
			supabase
				.from('chapter_series')
				.select('chapter_id, series_id, series:series(title)')
				.in('chapter_id', chapterIds)
				.eq('hidden', false)
				.is('retired_at', null)
				.order('display_order', { ascending: true })
		]);

		if (exercisesResult.error) logger.error('Exercices illisibles :', exercisesResult.error);
		if (worksheetsResult.error) logger.error('Fiches illisibles :', worksheetsResult.error);
		if (seriesResult.error) logger.error('Séries illisibles :', seriesResult.error);

		return {
			chapters: buildChapterSuggestions(
				chapters,
				asArray<ExerciseLinkRow>(exercisesResult.data),
				asArray<WorksheetLinkRow>(worksheetsResult.data),
				asArray<SeriesLinkRow>(seriesResult.data)
			),
			recent
		};
	} catch (e) {
		logger.error('Suggestions illisibles :', e);
		return EMPTY;
	}
}

/** Une lecture qui ne rend pas un tableau (panne, `null`) vaut une liste vide. */
function asArray<T>(data: unknown): T[] {
	return Array.isArray(data) ? (data as T[]) : [];
}
