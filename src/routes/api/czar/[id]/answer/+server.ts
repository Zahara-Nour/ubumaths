/**
 * POST /api/czar/[id]/answer — répondre à sa question en cours (élève inscrit).
 *
 * Corps (Zod) : { position, values? } (une valeur par case : le LaTeX tapé ;
 * case choix : positions affichées). Corrigée par le SERVEUR (ADR 0056).
 * Réponse : { outcome: 'recorded', isCorrect, missed, waitingUntil, next,
 * finished, summary } ou { outcome: 'duplicate', state } (double envoi).
 * Aucune barre de vie : les PV ne sont pas dans la réponse (ADR 0056, point 9).
 * Erreurs : 400, 404, 409 (pas commencée, finie : `result` joint ; attente :
 * `waitingUntil` joint ; mauvais rang : `nextPosition` joint), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { answerBattleSchema } from '#lib/server/validation/czar.ts';
import { answerBattleQuestion } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireAuth(locals);
	// Une réponse par seconde en moyenne au plus : bien au-delà d'un vrai élève
	await rateLimit(`czar-answer:${user.id}`, 60, 60_000);

	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });
	const body: unknown = await request.json().catch(() => null);
	const validation = answerBattleSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	try {
		return json(
			await answerBattleQuestion(
				czarActors(locals, { userId: user.id, role: profile.role }),
				id.data,
				validation.data
			)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
