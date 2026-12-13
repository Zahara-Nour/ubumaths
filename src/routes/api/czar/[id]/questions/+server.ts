/**
 * GET /api/czar/[id]/questions — après la bataille (son prof) : les questions
 * auxquelles un élève a répondu, avec leur correction et leur réussite
 * (justes / fausses, sans nom) — ADR 0056, question d'accès.
 * Réponse : { questions: BattleQuestionReview[] }.
 * Erreurs : 403 (pas prof), 404, 409 (bataille pas finie).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { readBattleQuestions } from '#lib/server/czar/battle.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Bataille introuvable' }, { status: 404 });

	try {
		const questions = await readBattleQuestions(
			czarActors(locals, { userId: user.id, role: profile.role }),
			id.data
		);
		return json({ questions });
	} catch (e) {
		return czarErrorResponse(e);
	}
};
