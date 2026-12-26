/**
 * POST /api/games/polonais-masque/solo/win — Cache-cache : une partie solo gagnée (lot 6)
 * =======================================================================================
 *
 * AUTH : élève connecté, consentement parental (`play_games`).
 *
 * CORPS : `{ pack, level }` (Zod `soloWinSchema`). La partie vit dans le navigateur : le
 * serveur ne peut pas prouver la victoire (D40). Le plafond (1 gidouille par jour) et la
 * valeur bornée (D42, 4 au plus en solo) limitent la triche, comme pour 2048 et Mathémo.
 *
 * RÉPONSE : `{ reward: 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec' }`.
 *
 * ERREURS : 400 (corps invalide), 401, 403, 429 (plus de 5 victoires par minute).
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { soloRewardValue } from '#lib/games/polonais-masque/reward.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { creditCacheCacheWin } from '#lib/server/polonais-masque/reward.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { soloWinResponseSchema, soloWinSchema } from '#lib/server/validation/polonais-masque.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRole(locals, 'student');
	requireConsent(profile, 'play_games');
	// Une partie dure au moins quelques coups : 5 par minute laisse jouer et borne les rejeux
	// d'un même corps (chacun écrit une ligne de daily_game_rewards ; revue du lot 6)
	await rateLimit(`cache-cache-solo:${user.id}`, 5, 60_000);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps JSON invalide');
	}
	const validation = soloWinSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const reward = await creditCacheCacheWin({
		service: createServiceRoleClient(),
		studentId: user.id,
		schoolId: profile.school_id ?? null,
		gameId: crypto.randomUUID(),
		value: soloRewardValue(validation.data.pack, validation.data.level)
	});
	return json(
		validateJsonResponse(
			soloWinResponseSchema,
			{ reward },
			'POST /api/games/polonais-masque/solo/win'
		)
	);
};
