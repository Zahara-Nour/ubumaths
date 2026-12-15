/**
 * GET /api/grand-prix/[id] — le tableau projeté (son prof) : état, code, écuries,
 * cavaliers (écurie et nom de course, jamais un identifiant d'élève).
 * Erreurs : 403 (pas prof), 404.
 *
 * DELETE /api/grand-prix/[id] — abandonner une course (son prof), au lobby
 * comme en course : les cavaliers sont prévenus, la course est effacée, les
 * traces des réponses restent.
 * Réponse : { ok: true }. Erreurs : 403 (pas prof), 404.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { abandonRace, readRaceBoard } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });

	try {
		return json(
			await readRaceBoard(raceActors(locals, { userId: user.id, role: profile.role }), id.data)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};

export const DELETE: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });

	try {
		await abandonRace(raceActors(locals, { userId: user.id, role: profile.role }), id.data);
		return json({ ok: true });
	} catch (e) {
		return raceErrorResponse(e);
	}
};
