/**
 * API — « Le donner à la classe » : donner un contrôle cité à la classe.
 *
 * POST /api/teacher/journal/give-assessment
 * { classId, assessmentId } → { state: "given" }
 *
 * Depuis l'éditeur du cahier de texte (mon-travail PR 6, Q31) : assignation du contrôle à la
 * classe (`assignEvaluation`), comme sur la page d'assignation ; les élèves en sont prévenus.
 * Idempotent : déjà donné à la classe → rien n'est ajouté, pas de nouvelle notification.
 *
 * Refus : classe absente ou inactive, contrôle introuvable (404), contrôle d'un autre professeur
 * (403), brouillon (400), archivé (409). Professeur ou admin ; tout passe sous sa RLS.
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { giveAssessmentSchema } from '#lib/server/validation/journal.ts';
import { giveAssessmentToClass } from '#lib/server/journal-homework-assessments.ts';
import { notifyNewAssessment } from '#lib/server/auto-notifications.ts';

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = giveAssessmentSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await giveAssessmentToClass(
		locals.supabase,
		{ id: user.id, isAdmin: profile.role === 'admin' },
		parsed.data.classId,
		parsed.data.assessmentId
	);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	// Prévenir les élèves ; un échec de notification n'annule pas l'assignation
	if (result.created) {
		const teacherName =
			profile.firstname && profile.lastname
				? `${profile.firstname} ${profile.lastname}`
				: 'Votre professeur';
		await notifyNewAssessment({
			assessmentId: parsed.data.assessmentId,
			assessmentTitle: result.title,
			teacherName,
			classIds: [parsed.data.classId]
		});
	}
	return Response.json({ state: 'given' });
};
