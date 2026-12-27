/**
 * État calculé des objectifs d'un chapitre, côté prof et côté élève
 * =================================================================
 *
 * Chantier `objectifs-chapitre`, étape 3 (phase 0 validée par David le
 * 2026-12-27). Un objectif qui a au moins un modèle « me tester » PUBLIÉ n'a
 * plus de case : son état se calcule, avec la règle des séries
 * (`server/series-mastery`), moins les réponses données coup de pouce ouvert et les auto-évaluées (flash-cards, révisions).
 * Un modèle en brouillon ou disparu ne compte pas ; s'il n'en reste aucun,
 * l'objectif garde sa case.
 *
 * Accès : aucun nouveau. Le prof lit le statut des modèles et les réponses de
 * ses élèves avec son propre client (RLS) ; l'élève, le statut des modèles publiés
 * et ses propres réponses avec le sien.
 *
 * @module server/objective-mastery
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type {
	ChapterChecklistItem,
	ObjectiveMastery,
	ObjectiveStudy
} from '#lib/types/chapters.ts';
import { readInBatches } from '#lib/server/evaluation-breakdown.ts';
import {
	readClassMastery,
	readStudentMastery,
	seriesMastery,
	type TemplateMastery
} from '#lib/server/series-mastery.ts';
import { fromStudentChapter } from '#lib/navigation/return-links.ts';
import { buildSeriesLink } from '#lib/validation/series.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types
type ObjectiveTests = Pick<ChapterChecklistItem, 'id' | 'testTemplateIds'>;
type ObjectiveLists = Pick<ChapterChecklistItem, 'practiceTemplateIds' | 'testTemplateIds'>;

// Constantes
const logger = createServerLogger('server/objective-mastery');
/** « M'entraîner » pose au moins ce nombre de questions, réparties entre ses modèles. */
const MIN_PRACTICE_QUESTIONS = 5;

// Functions
/** Ceux de ces modèles qui sont publiés, ou `null` si la lecture échoue. */
export async function readPublishedIds(
	supabase: SupabaseClient<Database>,
	templateIds: readonly string[]
): Promise<Set<string> | null> {
	try {
		const rows = await readInBatches<{ id: string }>(
			'Modèles des objectifs',
			templateIds,
			(batch, from, to) =>
				supabase
					.from('question_templates')
					.select('id')
					.eq('status', 'published')
					.in('id', batch)
					.order('id')
					.range(from, to)
		);
		return new Set(rows.map((r) => r.id));
	} catch (err) {
		logger.error('Modèles des objectifs illisibles', err);
		return null;
	}
}

/** L'état de chaque élève sur chaque objectif calculé du chapitre. */
export async function loadObjectiveMastery(
	supabase: SupabaseClient<Database>,
	input: { items: readonly ObjectiveTests[]; studentIds: readonly string[] }
): Promise<ObjectiveMastery> {
	const withTests = input.items.filter((item) => item.testTemplateIds.length > 0);
	if (withTests.length === 0) return { computedIds: [], byStudent: {}, unavailable: false };

	const published = await readPublishedIds(supabase, [
		...new Set(withTests.flatMap((item) => item.testTemplateIds))
	]);
	// Statuts illisibles : « indisponible », jamais « case non cochée »
	if (published === null) {
		return { computedIds: withTests.map((i) => i.id), byStudent: {}, unavailable: true };
	}

	const computed = withTests
		.map((item) => ({
			id: item.id,
			templateIds: item.testTemplateIds.filter((id) => published.has(id))
		}))
		.filter((item) => item.templateIds.length > 0);
	const computedIds = computed.map((item) => item.id);

	const mastery = await readClassMastery(
		supabase,
		input.studentIds,
		computed.flatMap((item) => item.templateIds),
		{ provenOnly: true }
	);
	if (mastery === null) return { computedIds, byStudent: {}, unavailable: true };

	return {
		computedIds,
		byStudent: Object.fromEntries(
			[...mastery].map(([studentId, m]) => [
				studentId,
				Object.fromEntries(computed.map((i) => [i.id, seriesMastery(i.templateIds, m)]))
			])
		),
		unavailable: false
	};
}

/** Lien d'une série en Saisie sur ces modèles, `null` s'il n'y en a aucun. */
function typingLink(
	templateIds: readonly string[],
	quantity: number,
	noHint: boolean
): string | null {
	if (templateIds.length === 0) return null;
	const lines = templateIds.map((templateId) => ({ templateId, quantity, delay: 0 }));
	return buildSeriesLink('', lines, { mode: 'typing', noHint });
}

/**
 * Boutons et état d'un objectif. `published` ou `mastery` à `null` = illisible :
 * l'état est indisponible, les boutons restent (un brouillon ne se lance pas,
 * la page de la série ne lit que les modèles publiés).
 */
export function objectiveStudy(
	lists: ObjectiveLists,
	published: ReadonlySet<string> | null,
	mastery: TemplateMastery | null,
	withReturn: (launchHref: string) => string
): ObjectiveStudy {
	const visible = (ids: readonly string[]) => ids.filter((id) => !published || published.has(id));
	const practice = visible(lists.practiceTemplateIds);
	const test = visible(lists.testTemplateIds);
	const practiceHref = typingLink(
		practice,
		Math.ceil(MIN_PRACTICE_QUESTIONS / Math.max(1, practice.length)),
		false
	);
	const testHref = typingLink(test, 1, true);

	let state: ObjectiveStudy['mastery'] = null;
	if (test.length > 0) {
		state = published && mastery ? seriesMastery(test, mastery) : 'unavailable';
	}
	return {
		practiceHref: practiceHref && withReturn(practiceHref),
		testHref: testHref && withReturn(testHref),
		mastery: state
	};
}

/**
 * Les objectifs du chapitre de l'élève, avec leurs boutons et leur état. Les
 * brouillons et les disparus sont retirés des deux listes.
 */
export async function loadStudentObjectives<T extends ObjectiveLists>(
	supabase: SupabaseClient<Database>,
	input: { items: readonly T[]; studentId: string; chapterId: string }
): Promise<(T & { study: ObjectiveStudy })[]> {
	const published = await readPublishedIds(supabase, [
		...new Set(input.items.flatMap((i) => [...i.practiceTemplateIds, ...i.testTemplateIds]))
	]);
	const visible = (ids: string[]) => ids.filter((id) => published?.has(id));
	const mastery = published
		? await readStudentMastery(
				supabase,
				input.studentId,
				input.items.flatMap((i) => visible(i.testTemplateIds)),
				{ provenOnly: true }
			)
		: null;
	return input.items.map((item) => ({
		...item,
		practiceTemplateIds: visible(item.practiceTemplateIds),
		testTemplateIds: visible(item.testTemplateIds),
		study: objectiveStudy(item, published, mastery, (href) =>
			fromStudentChapter(href, input.chapterId)
		)
	}));
}
