/**
 * API — état pour la classe des exercices cités par les travaux à faire.
 *
 * POST /api/teacher/journal/cited-exercises
 * { classId, exerciseIds } → { states: { "<exerciseId>": "open" | "closed" | "public" | "unknown" } }
 *
 * L'éditeur du cahier de texte (mon-travail PR 8) montre, sous chaque ligne, si
 * chaque exercice cité est ouvert à la classe, et sinon propose « L'ouvrir à la
 * classe » (pas pour l'exercice public d'un autre, ouvert à tous). Rien n'est écrit.
 * POST : la liste peut être longue.
 *
 * Professeur ; exercices et affectations lus sous RLS.
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { citedExercisesSchema } from '#lib/server/validation/journal.ts';
import { readClassExerciseStates } from '#lib/server/journal-homework-exercises.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/cited-exercises/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = citedExercisesSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	try {
		const states = await readClassExerciseStates(
			locals.supabase,
			user.id,
			parsed.data.classId,
			parsed.data.exerciseIds
		);
		return Response.json({ states });
	} catch (e) {
		logger.error('[cahier] état des exercices cités illisible :', e);
		return Response.json({ error: 'État illisible' }, { status: 500 });
	}
};
