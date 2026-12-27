/**
 * L'exercice tel que la page élève l'affiche (hors fiche)
 * =======================================================
 *
 * Partagé par la page élève et par l'aperçu d'un modèle de chapitre. Lecture aux droits de
 * l'appelant ; l'accès (l'exercice est-il à lui ?) se vérifie AVANT, par l'appelant.
 *
 * @module server/student-exercise
 */

import { withLatestVersion } from '#lib/server/exercise-versions.ts';
import { toExercise } from '#lib/types/exercise-row.ts';
import { fetchResourceTagNames } from '#lib/server/resource-tags.ts';
import { fetchExerciseLevel } from '#lib/server/exercise-levels.ts';
import { fetchExerciseThemeRefs } from '#lib/server/exercise-themes.ts';

/** `null` : introuvable (ou illisible) pour l'appelant */
export async function loadStudentExercise(supabase: App.Locals['supabase'], exerciseId: string) {
	const { data: exerciseRow, error: exerciseError } = await supabase
		.from('exercises')
		// Les étiquettes ne sont pas une colonne d'`exercises` : elles vivent dans
		// `resource_tags`, lue juste après. La jointure PostgREST précédente visait
		// `exercise_tags`, supprimée depuis — et une jointure est une CHAÎNE, donc
		// invisible au typecheck.
		.select('*')
		.eq('id', exerciseId)
		.single();

	if (exerciseError || !exerciseRow) return null;
	// Contenu : la DERNIÈRE version (hors fiche, ADR 0044)
	const exercise = await withLatestVersion(supabase, exerciseRow);

	const [tags, level, themes] = await Promise.all([
		fetchResourceTagNames(supabase, 'exercise', exerciseId).catch(() => []),
		// Niveau calculé (ADR 0058)
		fetchExerciseLevel(supabase, exerciseId),
		// Thèmes choisis : ils décident du sens de `AB` (longueur ou produit)
		fetchExerciseThemeRefs(supabase, [exerciseId])
	]);

	return { ...toExercise(exercise, tags), level, themes: themes.get(exerciseId) ?? [] };
}
