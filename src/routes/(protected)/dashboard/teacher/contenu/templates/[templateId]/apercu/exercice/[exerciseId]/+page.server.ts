/**
 * Exercice ouvert depuis l'aperçu d'un modèle : le même écran que chez l'élève, avec la vue d'un
 * élève qui n'a rien fait et à qui rien n'est assigné. Aucune écriture (pas d'`actions`).
 */

import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { requireTemplatePreview } from '#lib/server/template-preview-access.ts';
import { loadStudentExercise } from '#lib/server/student-exercise.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const idCheck = uuidSchema.safeParse(params.exerciseId);
	if (!idCheck.success) throw error(404, 'Exercice non trouvé');
	const exerciseId = idCheck.data;

	const { user, templateId, content } = await requireTemplatePreview(locals, params.templateId);
	// Seulement un exercice de CE modèle, non retiré
	if (!content.exercises.some((e) => e.exerciseId === exerciseId)) {
		throw error(404, 'Exercice non trouvé');
	}

	const exercise = await loadStudentExercise(locals.supabase, exerciseId);
	if (!exercise) throw error(404, 'Exercice non trouvé');

	return {
		templateId,
		exercise,
		assignment: null,
		completion: null,
		// Aucune classe : le modèle tient lieu de groupe pour les valeurs « par groupe »
		classIds: [templateId],
		userId: user.id
	};
};
