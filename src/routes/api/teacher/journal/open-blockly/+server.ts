/**
 * API — « L'ouvrir à la classe » : donner un exercice Blocs cité à la classe.
 *
 * POST /api/teacher/journal/open-blockly
 * { classId, exerciseId } → { state: "open" }
 *
 * Depuis l'éditeur du cahier de texte (mon-travail PR 4, Q19) : affectation à la
 * classe, sans date limite ni nombre d'essais (Q21) ; elle ouvre l'exercice et
 * enregistre les essais, sans le mettre dans « Mon travail » (Q20). Idempotent.
 *
 * Refus : classe absente ou inactive, exercice ni au prof ni public (404), exercice
 * archivé (409). Professeur ; tout passe sous sa RLS.
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { openBlocklySchema } from '#lib/server/validation/journal.ts';
import { openBlocklyToClass } from '#lib/server/journal-homework-blockly.ts';

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = openBlocklySchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await openBlocklyToClass(
		locals.supabase,
		user.id,
		parsed.data.classId,
		parsed.data.exerciseId
	);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });
	return Response.json({ state: 'open' });
};
