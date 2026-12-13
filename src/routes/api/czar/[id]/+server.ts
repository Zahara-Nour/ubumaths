/**
 * GET /api/czar/[id] — le tableau projeté (son prof) : état, code, PV, sablier,
 * NOMBRE d'inscrits et de signalements — jamais un nom ni un identifiant d'élève.
 * Termine d'abord la bataille au sablier vide.
 * Erreurs : 403 (pas prof), 404.
 *
 * DELETE /api/czar/[id] — abandonner une bataille (son prof), au lobby comme en
 * bataille : les inscrits sont prévenus, la bataille est effacée, les traces
 * des réponses restent.
 * Réponse : { ok: true }. Erreurs : 403 (pas prof), 404.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { abandonBattle, readBattleBoard } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });

	try {
		return json(
			await readBattleBoard(czarActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};

export const DELETE: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });

	try {
		await abandonBattle(czarActors(locals, { userId: user.id, role: profile.role }), id.data);
		return json({ ok: true });
	} catch (e) {
		return czarErrorResponse(e);
	}
};
