/**
 * POST /api/grand-prix/[id]/stop — arrêter la course (son prof) : arrivée immédiate,
 * gagne la plus grande part de piste parcourue.
 * Réponse : { winnerTeam, standings }. Erreurs : 403 (pas prof), 404, 409 (pas en cours).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { stopRace } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const POST: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });

	try {
		return json(
			await stopRace(raceActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
