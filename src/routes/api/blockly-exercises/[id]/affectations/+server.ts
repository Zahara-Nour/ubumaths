/**
 * /api/blockly-exercises/[id]/affectations — donner un exercice Blocs
 *
 * GET  : le prof lit à qui l'exercice est donné (classe ou élève, date limite, essais).
 * POST : le prof donne l'exercice (le sien, ou un public) à une classe ou à un élève inscrit ;
 *        un exercice archivé ne se donne plus (409).
 *
 * Tout passe sous la RLS du prof (migration `20261209183516_blocs_affectations_essais.sql`) :
 * l'API n'élargit rien, elle traduit les refus en messages.
 */
import { error } from '@sveltejs/kit';

import { affectationSchema } from '#lib/server/blockly-exercise-assignments.ts';
import { lireCorpsJson, messageZod } from '#lib/server/blockly-exercises.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/affectations/+server');

/** Un corps d'affectation : deux identifiants, une date, un nombre. */
const CORPS_AFFECTATION_MAX = 2_000;

const COLONNES_AFFECTATION =
	'id, class_id, student_id, due_date, max_attempts, created_at, classes(name), profiles!blockly_exercise_assignments_student_id_fkey(firstname, lastname)';

// ============================================================================
// HANDLERS
// ============================================================================

export const GET: RequestHandler = async ({ locals, params }) => {
	const exerciceId = validateUuidParam(params.id);
	await requireRole(locals, 'teacher');

	const { data, error: erreur } = await locals.supabase
		.from('blockly_exercise_assignments')
		.select(COLONNES_AFFECTATION)
		.eq('exercise_id', exerciceId)
		.order('created_at', { ascending: true })
		.order('id', { ascending: true });
	if (erreur) {
		logger.error('Lecture des affectations d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de charger les affectations');
	}

	return Response.json({
		affectations: (data ?? []).map((ligne) => ({
			id: ligne.id,
			classId: ligne.class_id,
			classe: ligne.classes?.name ?? null,
			studentId: ligne.student_id,
			eleve: ligne.profiles
				? `${ligne.profiles.firstname ?? ''} ${ligne.profiles.lastname ?? ''}`.trim()
				: null,
			dueDate: ligne.due_date,
			maxAttempts: ligne.max_attempts,
			le: ligne.created_at
		}))
	});
};

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const exerciceId = validateUuidParam(params.id);
	const { user } = await requireRole(locals, 'teacher');
	const corps = affectationSchema.safeParse(await lireCorpsJson(request, CORPS_AFFECTATION_MAX));
	if (!corps.success) throw error(400, messageZod(corps.error.issues));

	// L'exercice, sous la RLS du prof : le sien, ou un public. Sinon 404.
	const { data: exercice, error: erreurExercice } = await locals.supabase
		.from('blockly_exercises')
		.select('id, author_id, is_public, archived_at')
		.eq('id', exerciceId)
		.maybeSingle();
	if (erreurExercice) {
		logger.error('Lecture d’un exercice Blocs impossible :', erreurExercice);
		throw error(500, 'Impossible de donner l’exercice');
	}
	if (!exercice || (exercice.author_id !== user.id && !exercice.is_public)) {
		throw error(404, 'Exercice introuvable');
	}
	// La RLS refuse aussi (policy d'écriture) ; ici, pour un message clair.
	if (exercice.archived_at !== null) {
		throw error(
			409,
			exercice.author_id === user.id
				? 'Cet exercice est archivé : désarchive-le pour le donner.'
				: 'Cet exercice est archivé par son auteur : il ne se donne plus.'
		);
	}

	const { data, error: erreur } = await locals.supabase
		.from('blockly_exercise_assignments')
		.insert({
			exercise_id: exerciceId,
			class_id: corps.data.classId ?? null,
			student_id: corps.data.studentId ?? null,
			assigned_by: user.id,
			due_date: corps.data.dueDate ?? null,
			max_attempts: corps.data.maxAttempts ?? null
		})
		.select('id')
		.single();
	if (erreur) {
		if (erreur.code === '23505') {
			throw error(
				409,
				corps.data.classId
					? 'L’exercice est déjà donné à cette classe.'
					: 'L’exercice est déjà donné à cet élève.'
			);
		}
		// Classe absente (clé étrangère) ; élève qui n'est pas un élève inscrit (RLS).
		if (erreur.code === '23503' || erreur.code === '42501') {
			throw error(404, corps.data.classId ? 'Classe introuvable' : 'Élève introuvable');
		}
		logger.error('Affectation d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de donner l’exercice');
	}
	return Response.json({ affectation: { id: data.id } }, { status: 201 });
};
