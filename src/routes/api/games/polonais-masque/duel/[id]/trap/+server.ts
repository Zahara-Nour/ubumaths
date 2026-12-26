/**
 * PUT /api/games/polonais-masque/duel/[id]/trap — ma trappe (joueur,
 * consentement parental) : l'ensemble des cartes passées à la trappe, tel que
 * l'écran le montre. Ce n'est pas un coup : ni version, ni annonce, ni délai.
 *
 * Corps (Zod) : { cards } (24 au plus, sans doublon, cartes de l'un des packs ;
 * le serveur les vérifie dans la grille de la partie).
 * Réponse : la vue du joueur (DuelView).
 * Erreurs : 400 (carte hors de la grille), 403, 404, 409 (pas commencée,
 * finie), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { duelTrapSchema } from '#lib/server/validation/polonais-masque.ts';
import { setTrap } from '#lib/server/polonais-masque/duel.ts';
import {
	duelActors,
	duelErrorResponse,
	duelIdOf,
	duelNotFound
} from '#lib/server/polonais-masque/http.ts';

export const PUT: RequestHandler = async ({ locals, params, request }) => {
	const { user } = await requireRole(locals, 'student');
	// Un toucher par carte : largement au-dessus d'un vrai élève
	await rateLimit(`polonais-trap:${user.id}`, 120, 60_000);
	const id = duelIdOf(params);
	if (!id) return duelNotFound();
	const body: unknown = await request.json().catch(() => null);
	const validation = duelTrapSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}
	try {
		return json(await setTrap(duelActors(user.id), id, validation.data.cards));
	} catch (e) {
		return duelErrorResponse(e);
	}
};
