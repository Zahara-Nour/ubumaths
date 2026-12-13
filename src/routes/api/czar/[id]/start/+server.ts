/**
 * POST /api/czar/[id]/start — départ de la bataille (son prof) : PV = inscrits ×
 * longueur, fixés ; le sablier part. Un inscrit suffit.
 * Réponse : { maxHp, endsAt }. Erreurs : 403 (pas prof), 404, 409 (déjà
 * commencée, aucun inscrit).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { startBattle } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const POST: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });

	try {
		return json(
			await startBattle(czarActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
