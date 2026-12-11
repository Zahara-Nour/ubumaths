/**
 * POST /api/grand-prix/[id]/answer — répondre à sa question en cours (cavalier).
 *
 * Corps (Zod) : { position, values? } (une valeur par case : le LaTeX tapé ;
 * case choix : positions affichées). Corrigée par le SERVEUR (ADR 0052).
 * Réponse : { outcome: 'recorded', isCorrect, missed, stumbledUntil, next,
 * finished, summary } ou { outcome: 'duplicate', state } (double envoi).
 * Erreurs : 400, 404, 409 (pas partie, terminée, trébuchement, mauvais rang :
 * `stumbledUntil` / `nextPosition` joints), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { answerRaceSchema } from '#lib/server/validation/grand-prix.ts';
import { answerQuestion } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireAuth(locals);
	// Une réponse par seconde en moyenne au plus : bien au-delà d'un vrai cavalier
	await rateLimit(`grand-prix-answer:${user.id}`, 60, 60_000);

	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });
	const body: unknown = await request.json().catch(() => null);
	const validation = answerRaceSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	try {
		return json(
			await answerQuestion(
				raceActors(locals, { userId: user.id, role: profile.role }),
				id.data,
				validation.data
			)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
