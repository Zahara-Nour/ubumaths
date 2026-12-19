/**
 * POST /api/games/polonais-masque/duel/[id]/move — jouer un coup (joueur,
 * consentement parental). L'arbitre du lot 1 décide.
 *
 * Corps (Zod) : { type: 'ask', question (clé de la liste), version }
 *   | { type: 'answer', value, version } | { type: 'end_turn', version }
 *   | { type: 'guess', card, version } | { type: 'resign', version }.
 * `version` : celle que la page a lue ; une partie qui a bougé refuse le coup.
 * Réponse : la vue du joueur (DuelView) ; l'autre reçoit `moved` { version }.
 * Erreurs : 400, 403, 404, 409 (`code` : not_your_turn, wrong_phase, stale,
 * waiting, game_over), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { duelMoveSchema } from '#lib/server/validation/polonais-masque.ts';
import { playMove } from '#lib/server/polonais-masque/duel.ts';
import {
	duelActors,
	duelErrorResponse,
	duelIdOf,
	duelNotFound
} from '#lib/server/polonais-masque/http.ts';

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user } = await requireRole(locals, 'student');
	await rateLimit(`polonais-move:${user.id}`, 60, 60_000);
	const id = duelIdOf(params);
	if (!id) return duelNotFound();
	const body: unknown = await request.json().catch(() => null);
	const validation = duelMoveSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}
	try {
		return json(await playMove(duelActors(user.id), id, validation.data));
	} catch (e) {
		return duelErrorResponse(e);
	}
};
