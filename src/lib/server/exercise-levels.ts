/**
 * Lecture du niveau calculé des exercices (vue `exercise_levels`, ADR 0058, PR 4).
 *
 * La vue est en `security_invoker` : elle ne rend que les exercices que le lecteur
 * peut lire. Un exercice absent de la réponse n'a pas de niveau lu : ses badges
 * retombent sur les niveaux cochés (`displayedGrades`).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { levelFromRow, type ExerciseLevel } from '#lib/exercises/level.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/exercise-levels');

const LEVEL_COLUMNS =
	'exercise_id, basis, computed_grades, extra_grades, unlinked_node_ids, off_programme';

/**
 * Niveau calculé de chaque exercice, en une requête. Illisible → carte vide et
 * erreur journalisée : le niveau n'est qu'affiché, la page reste utilisable.
 */
export async function fetchExerciseLevels(
	supabase: SupabaseClient<Database>,
	exerciseIds: readonly string[]
): Promise<Map<string, ExerciseLevel>> {
	const levels = new Map<string, ExerciseLevel>();
	if (exerciseIds.length === 0) return levels;

	const { data, error } = await supabase
		.from('exercise_levels')
		.select(LEVEL_COLUMNS)
		.in('exercise_id', [...exerciseIds]);

	if (error) {
		logger.error('[exercise-levels] lecture impossible', { message: error.message });
		return levels;
	}

	for (const row of data ?? []) {
		if (row.exercise_id) levels.set(row.exercise_id, levelFromRow(row));
	}
	return levels;
}

/** Niveau calculé d'un seul exercice ; `null` s'il n'est pas lisible. */
export async function fetchExerciseLevel(
	supabase: SupabaseClient<Database>,
	exerciseId: string
): Promise<ExerciseLevel | null> {
	const levels = await fetchExerciseLevels(supabase, [exerciseId]);
	return levels.get(exerciseId) ?? null;
}
