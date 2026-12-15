/**
 * API — « L'ouvrir à la classe » : donner un exercice cité à la classe.
 *
 * POST /api/teacher/journal/open-exercise
 * { classId, exerciseId } → { state: "open" }
 *
 * Depuis l'éditeur du cahier de texte (mon-travail PR 8, Q35) : affectation à la classe,
 * sans date limite ; elle ouvre l'exercice sans le mettre dans « Mon travail » (Q36).
 * Idempotent ; une affectation de la classe désactivée est réactivée.
 *
 * Refus : classe absente ou inactive, exercice privé d'un autre ou illisible (404).
 * Professeur ; tout passe sous sa RLS.
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { openExerciseSchema } from '#lib/server/validation/journal.ts';
import { openExerciseToClass } from '#lib/server/journal-homework-exercises.ts';

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = openExerciseSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await openExerciseToClass(
		locals.supabase,
		user.id,
		parsed.data.classId,
		parsed.data.exerciseId
	);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });
	return Response.json({ state: 'open' });
};
