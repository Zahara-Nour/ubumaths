/**
 * GET /api/grand-prix/[id]/questions — après la course (son prof) : les questions
 * auxquelles un cavalier a répondu, avec leur correction et leur réussite
 * (justes / fausses, sans nom). Idée de David, question d'accès tranchée le
 * 2026-12-10 (docs/wip/course-chevaux-progress.md).
 * Réponse : { questions: RaceQuestionReview[] }.
 * Erreurs : 403 (pas prof), 404, 409 (course pas finie).
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { readRaceQuestions } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) return json({ error: 'Course introuvable' }, { status: 404 });

	try {
		const questions = await readRaceQuestions(
			raceActors(locals, { userId: user.id, role: profile.role }),
			id.data
		);
		return json({ questions });
	} catch (e) {
		return raceErrorResponse(e);
	}
};
