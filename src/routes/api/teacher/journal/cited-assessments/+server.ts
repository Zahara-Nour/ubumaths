/**
 * API — état pour la classe des contrôles cités par les travaux à faire.
 *
 * POST /api/teacher/journal/cited-assessments
 * { classId, assessmentIds } → { states: { "<id>": "given" | "not_given" | "archived" | "draft" | "unknown" } }
 *
 * L'éditeur du cahier de texte (mon-travail PR 6) montre, sous chaque ligne, si chaque contrôle
 * cité est donné à la classe, et sinon propose « Le donner à la classe » (publié) ou demande de le
 * publier d'abord (brouillon). Rien n'est écrit. POST : la liste peut être longue.
 *
 * Professeur ou admin ; contrôles et assignations lus sous RLS (un contrôle d'un autre
 * professeur est « unknown »).
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { citedAssessmentsSchema } from '#lib/server/validation/journal.ts';
import { readClassAssessmentStates } from '#lib/server/journal-homework-assessments.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/cited-assessments/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = citedAssessmentsSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	try {
		const states = await readClassAssessmentStates(
			locals.supabase,
			parsed.data.classId,
			parsed.data.assessmentIds
		);
		return Response.json({ states });
	} catch (e) {
		logger.error('[cahier] état des contrôles cités illisible :', e);
		return Response.json({ error: 'État illisible' }, { status: 500 });
	}
};
