/**
 * POST /api/czar/[id]/flag — signaler une question (élève inscrit).
 *
 * Corps (Zod) : { position } seulement ; le SERVEUR compose le rapport de bug
 * (modèle, graine, énoncé, réponse attendue), au nom du prof de la bataille.
 * La question en cours est sautée (ni coup ni erreur) ; une question passée
 * est signalée sans rien sauter.
 * Réponse : { skipped, next }.
 * Erreurs : 400 (rang non atteint), 404, 409 (pas commencée, finie, attente :
 * `waitingUntil` joint, déjà signalée), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { flagBattleSchema } from '#lib/server/validation/czar.ts';
import { flagBattleQuestion } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireAuth(locals);
	// Un signalement toutes les 3 secondes en moyenne au plus
	await rateLimit(`czar-flag:${user.id}`, 20, 60_000);

	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });
	const body: unknown = await request.json().catch(() => null);
	const validation = flagBattleSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	try {
		return json(
			await flagBattleQuestion(
				czarActors(locals, { userId: user.id, role: profile.role }),
				id.data,
				validation.data.position
			)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
