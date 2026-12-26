/**
 * GET /api/czar/[id]/me — l'état de l'élève inscrit (page rechargée) : question
 * en cours et fin de l'attente (bataille en cours), bilan personnel (bataille
 * finie : ses coups, ses erreurs). Jamais l'état d'un autre élève. Termine
 * d'abord la bataille au sablier vide.
 * Erreurs : 404 (bataille inconnue ou pas inscrit).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { readFighterState } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireAuth(locals);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });

	try {
		return json(
			await readFighterState(czarActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
