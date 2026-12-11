/**
 * POST /api/grand-prix/[id]/start — donner le départ (son prof) : lignes d'arrivée figées, écuries vides retirées.
 * Réponse : { teams: [{ teamIndex, finishLine }] }.
 * Erreurs : 403 (pas prof), 404, 409 (déjà partie, moins de 2 cavaliers).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { startRace } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const POST: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });

	try {
		return json(
			await startRace(raceActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
