/**
 * GET /api/grand-prix/[id]/me — l'état du cavalier connecté (page rechargée) :
 * écurie, nom de course, question en cours et fin du trébuchement (course
 * partie), bilan personnel (course finie). Jamais l'état d'un autre cavalier.
 * Erreurs : 404 (course inconnue ou pas cavalier).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { readRiderState } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireAuth(locals);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });

	try {
		return json(
			await readRiderState(raceActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
