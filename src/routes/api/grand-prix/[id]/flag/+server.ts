/**
 * POST /api/grand-prix/[id]/flag — signaler une question (cavalier).
 *
 * Corps (Zod) : { position } seulement ; le SERVEUR compose le rapport de bug
 * (modèle, graine, énoncé, réponse attendue), au nom du prof de la course.
 * La question en cours est sautée (ni juste ni fausse) ; une question passée
 * est signalée sans rien sauter.
 * Réponse : { skipped, next }.
 * Erreurs : 400 (rang non atteint), 404, 409 (pas partie, terminée,
 * trébuchement : `stumbledUntil` joint), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { flagRaceSchema } from '#lib/server/validation/grand-prix.ts';
import { flagQuestion } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireAuth(locals);
	// Un signalement toutes les 3 secondes en moyenne au plus
	await rateLimit(`grand-prix-flag:${user.id}`, 20, 60_000);

	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });
	const body: unknown = await request.json().catch(() => null);
	const validation = flagRaceSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	try {
		return json(
			await flagQuestion(
				raceActors(locals, { userId: user.id, role: profile.role }),
				id.data,
				validation.data.position
			)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
