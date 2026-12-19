/**
 * GET /api/games/polonais-masque/duel — « Tes défis en cours » (élève, D20) :
 * l'invitation ouverte et les parties en cours, avec le prénom de l'autre.
 * Réponse : { duels: DuelSummary[] }.
 *
 * POST /api/games/polonais-masque/duel — défier un camarade (élève d'une école,
 * consentement parental) : une invitation d'une heure (D13). Un élève qui en a
 * déjà une ouverte la retrouve (`existing: true`).
 * Réponse : { duelId, existing }. Erreurs : 403 (pas élève, sans école, sans
 * consentement), 409 (3 parties en cours), 429.
 *
 * Chantier : docs/wip/qui-est-ce-progress.md ; serveur :
 * src/lib/server/polonais-masque/duel.ts.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createDuel, listMyDuels } from '#lib/server/polonais-masque/duel.ts';
import { duelActors, duelErrorResponse } from '#lib/server/polonais-masque/http.ts';

export const GET: RequestHandler = async ({ locals }) => {
	const { user } = await requireRole(locals, 'student');
	await rateLimit(`polonais-list:${user.id}`, 60, 60_000);
	try {
		return json({ duels: await listMyDuels(duelActors(user.id)) });
	} catch (e) {
		return duelErrorResponse(e);
	}
};

export const POST: RequestHandler = async ({ locals }) => {
	const { user } = await requireRole(locals, 'student');
	await rateLimit(`polonais-create:${user.id}`, 10, 60_000);
	try {
		return json(await createDuel(duelActors(user.id)));
	} catch (e) {
		return duelErrorResponse(e);
	}
};
