/**
 * POST /api/czar/[id]/stop — arrêter la bataille (son prof) : comme un sablier
 * vide, défaite si le Czar a encore des PV (ADR 0056, point 6).
 * Réponse : { result, hp }. Erreurs : 403 (pas prof), 404, 409 (pas en cours).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { stopBattle } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const POST: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });

	try {
		return json(
			await stopBattle(czarActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
