/**
 * GET /api/games/polonais-masque/duel — « Tes défis en cours » (élève, D20) :
 * l'invitation ouverte et les parties en cours, avec le prénom de l'autre.
 * Réponse : { duels: DuelSummary[] }.
 *
 * POST /api/games/polonais-masque/duel — défier un camarade (élève d'une école,
 * consentement parental) : une invitation d'une heure (D13). Un élève qui en a
 * déjà une ouverte la retrouve (`existing: true`), avec son pack.
 * Corps (Zod, facultatif) : { pack } (D29), les entiers de 2 à 99 par défaut.
 * Réponse : { duelId, existing, pack } (le pack du défi rendu, qui peut différer
 * du pack demandé quand l'invitation existait déjà). Erreurs : 400 (pack inconnu), 403 (pas élève,
 * sans école, sans consentement), 409 (3 parties en cours), 429.
 *
 * Chantier : docs/archive/wip/qui-est-ce-progress.md ; serveur :
 * src/lib/server/polonais-masque/duel.ts.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createDuel, listMyDuels } from '#lib/server/polonais-masque/duel.ts';
import { duelCreateSchema } from '#lib/server/validation/polonais-masque.ts';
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

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user } = await requireRole(locals, 'student');
	await rateLimit(`polonais-create:${user.id}`, 10, 60_000);
	// Corps vide (avant les packs) : le pack par défaut
	const text = await request.text();
	let body: unknown = {};
	if (text.trim()) {
		try {
			body = JSON.parse(text);
		} catch {
			return json({ error: 'Corps de requête illisible' }, { status: 400 });
		}
	}
	const validation = duelCreateSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}
	try {
		return json(await createDuel(duelActors(user.id), validation.data.pack));
	} catch (e) {
		return duelErrorResponse(e);
	}
};
