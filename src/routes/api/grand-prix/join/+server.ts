/**
 * POST /api/grand-prix/join — rejoindre un Grand Prix par son code (élève).
 *
 * Corps (Zod) : { code } (4 signes, majuscules ou non).
 * Réponse : { raceId, teamIndex, raceName, format } ; un cavalier déjà inscrit
 * retrouve sa place.
 * Erreurs : 400, 403 (autre classe, prof), 404 (code inconnu), 409 (course
 * partie, terminée, complète), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { joinRaceSchema } from '#lib/server/validation/grand-prix.ts';
import { joinRace } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user, profile } = await requireRole(locals, 'student');
	// Pas d'essai de codes à la chaîne
	await rateLimit(`grand-prix-join:${user.id}`, 20, 60_000);

	const body: unknown = await request.json().catch(() => null);
	const validation = joinRaceSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	try {
		return json(
			await joinRace(
				raceActors(locals, { userId: user.id, role: profile.role }),
				validation.data.code
			)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
