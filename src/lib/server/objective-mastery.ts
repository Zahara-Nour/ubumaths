/**
 * État calculé des objectifs d'un chapitre, côté prof
 * ===================================================
 *
 * Chantier `objectifs-chapitre`, étape 3 (phase 0 validée par David le
 * 2026-12-27). Un objectif qui a au moins un modèle « me tester » PUBLIÉ n'a
 * plus de case : son état se calcule, avec la règle des séries
 * (`server/series-mastery`), moins les réponses données coup de pouce ouvert.
 * Un modèle en brouillon ou disparu ne compte pas ; s'il n'en reste aucun,
 * l'objectif garde sa case.
 *
 * Accès : aucun nouveau. Le prof lit le statut des modèles et les réponses de
 * ses élèves avec son propre client (RLS).
 *
 * @module server/objective-mastery
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ChapterChecklistItem, ObjectiveMastery } from '#lib/types/chapters.ts';
import { readInBatches } from '#lib/server/evaluation-breakdown.ts';
import { readClassMastery, seriesMastery } from '#lib/server/series-mastery.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types
type ObjectiveTests = Pick<ChapterChecklistItem, 'id' | 'testTemplateIds'>;

// Constantes
const logger = createServerLogger('server/objective-mastery');

// Functions
/** Ceux de ces modèles qui sont publiés, ou `null` si la lecture échoue. */
async function readPublishedIds(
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
		{ ignoreHelped: true }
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
