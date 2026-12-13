/**
 * POST /api/czar/join — rejoindre une Bataille contre le Czar par son code (élève).
 *
 * Corps (Zod) : { code } (4 signes, majuscules ou non).
 * Réponse : { battleId, status } ; un élève déjà inscrit retrouve sa place ; une
 * bataille commencée s'ouvre encore (PV inchangés).
 * Erreurs : 400, 403 (autre classe, prof), 404 (code inconnu), 409 (bataille
 * terminée), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { joinBattleSchema } from '#lib/server/validation/czar.ts';
import { joinBattle } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user, profile } = await requireRole(locals, 'student');
	// Pas d'essai de codes à la chaîne
	await rateLimit(`czar-join:${user.id}`, 20, 60_000);

	const body: unknown = await request.json().catch(() => null);
	const validation = joinBattleSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	try {
		return json(
			await joinBattle(
				czarActors(locals, { userId: user.id, role: profile.role }),
				validation.data.code
			)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
