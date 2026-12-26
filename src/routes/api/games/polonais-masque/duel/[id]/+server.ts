/**
 * GET /api/games/polonais-masque/duel/[id] — lire une partie (élève).
 *
 * Un joueur reçoit sa vue (`kind: 'duel'`) : grille, questions, réponses, SA
 * trappe, SON Polonais ; celui de l'autre seulement une fois la partie finie
 * (D8). Un élève de la même école qui n'y joue pas reçoit l'invitation
 * (`kind: 'invitation'`, prénom du créateur). Les 5 minutes sans coup sont
 * constatées d'abord (D12).
 * Erreurs : 403 (pas élève), 404 (inconnue OU autre école : même message),
 * 409 (déjà deux joueurs), 410 (invitation expirée), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { readDuel } from '#lib/server/polonais-masque/duel.ts';
import {
	duelActors,
	duelErrorResponse,
	duelIdOf,
	duelNotFound
} from '#lib/server/polonais-masque/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user } = await requireRole(locals, 'student');
	// La page relit la partie à chaque annonce, et toutes les 30 s en attendant (D21)
	await rateLimit(`polonais-read:${user.id}`, 120, 60_000);
	const id = duelIdOf(params);
	if (!id) return duelNotFound();
	try {
		return json(await readDuel(duelActors(user.id), id));
	} catch (e) {
		return duelErrorResponse(e);
	}
};
