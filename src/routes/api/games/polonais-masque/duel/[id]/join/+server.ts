/**
 * POST /api/games/polonais-masque/duel/[id]/join — accepter un défi (élève de la
 * même école, consentement parental). La partie démarre ; le créateur commence.
 * Rejoindre deux fois rend la même partie.
 * Réponse : la vue du joueur (DuelView).
 * Erreurs : 403 (pas élève, sans consentement), 404 (inconnue OU autre école :
 * même message), 409 (déjà deux joueurs, 3 parties en cours), 410 (expiré), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { joinDuel } from '#lib/server/polonais-masque/duel.ts';
import {
	duelActors,
	duelErrorResponse,
	duelIdOf,
	duelNotFound
} from '#lib/server/polonais-masque/http.ts';

export const POST: RequestHandler = async ({ locals, params }) => {
	const { user } = await requireRole(locals, 'student');
	// Pas d'essai d'identifiants à la chaîne
	await rateLimit(`polonais-join:${user.id}`, 20, 60_000);
	const id = duelIdOf(params);
	if (!id) return duelNotFound();
	try {
		return json(await joinDuel(duelActors(user.id), id));
	} catch (e) {
		return duelErrorResponse(e);
	}
};
