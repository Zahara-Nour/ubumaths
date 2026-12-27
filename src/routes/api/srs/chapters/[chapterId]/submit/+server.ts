/**
 * Paquet de révision d'un chapitre — réponse à une question
 * =========================================================
 *
 * POST /api/srs/chapters/[chapterId]/submit  { templateId, grade, timeSpent? }
 *
 * - Le paquet est RECALCULÉ au moment de l'envoi : un modèle hors du paquet
 *   (autre catégorie, brouillon, série retirée) est refusé (403) et aucune
 *   mémoire ne bouge. Chapitre masqué / d'une autre classe → 404.
 * - La mémoire est UNIQUE (Q165) : `srs_card_stats` (élève, `template`, modèle),
 *   par le même pipeline FSRS que le Programme (`applyFsrsReview`). Une question
 *   aussi présente dans le Programme y voit donc son échéance avancer.
 * - Chaque réponse replanifie la question, même plusieurs fois le même jour
 *   (ADR 0060).
 * - Trace `skill_attempts` identique à celle du Programme (Q169 a,
 *   `recordSrsReviewAttempt`), questions de cours comprises — Q113 ne porte que
 *   sur l'entrée dans le paquet Programme.
 * - Ce circuit n'ajoute RIEN au paquet Programme (pas d'`ensureProgrammeDeckCard`,
 *   L6 : une question de cours n'y entre jamais).
 * - Coup de pouce ouvert (`withHelp`, idée 5 du chantier `idees-format`) :
 *   « Réussi » devient « Difficile » (`helpedGrade`), trace « avec indice ».
 * - Répondu en QCM (`answeredAsChoice`, chantier `revision-qcm`) : de même,
 *   « Difficile », trace « répondu en QCM ».
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { FSRS } from '#lib/srs/fsrs.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { chapterDeckParamsSchema, chapterReviewSubmitSchema } from '#lib/server/validation/srs.ts';
import { loadChapterDeck, type ChapterDeck } from '#lib/server/srs/chapter-deck.ts';
import { applyFsrsReview } from '#lib/server/srs/fsrs-actions.ts';
import { fetchCourseCardTemplateIds } from '#lib/server/course-card-attempts.ts';
import { recordSrsReviewAttempt } from '#lib/server/srs/srs-attempt.ts';
import { helpedGrade } from '#lib/server/srs/answer-grade.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/srs/chapters/[chapterId]/submit/+server');

/**
 * Une carte de cours se juge toujours soi-même, quoi que dise le navigateur.
 * Nature illisible : la trace reste « déclaré », la révision est déjà enregistrée.
 */
async function isCorrectable(
	supabase: App.Locals['supabase'],
	templateId: string
): Promise<boolean> {
	try {
		return !(await fetchCourseCardTemplateIds(supabase, [templateId])).has(templateId);
	} catch (err) {
		logger.error('[srs/chapters/submit] Nature du modèle illisible :', err);
		return false;
	}
}

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRole(locals, 'student');
	requireConsent(profile, 'submit_exercise');

	const paramsValidation = chapterDeckParamsSchema.safeParse(params);
	if (!paramsValidation.success) {
		return Response.json({ error: paramsValidation.error.issues[0].message }, { status: 400 });
	}

	let bodyRaw: unknown;
	try {
		bodyRaw = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête illisible' }, { status: 400 });
	}
	const bodyValidation = chapterReviewSubmitSchema.safeParse(bodyRaw);
	if (!bodyValidation.success) {
		return Response.json({ error: bodyValidation.error.issues[0].message }, { status: 400 });
	}

	const { chapterId } = paramsValidation.data;
	const { templateId, timeSpent, withHelp, answeredAsChoice, corrected } = bodyValidation.data;
	// Coup de pouce ouvert ou QCM : demi-réussite (« Difficile »), jamais une note plus haute
	const grade = helpedGrade(bodyValidation.data.grade, withHelp || answeredAsChoice);
	const supabase = locals.supabase;
	const now = new Date();

	// Recontrôle : le modèle appartient-il au paquet calculé MAINTENANT ?
	let deck: ChapterDeck | null;
	try {
		deck = await loadChapterDeck(supabase, chapterId, now);
	} catch (err) {
		logger.error('[srs/chapters/submit] Paquet illisible :', err);
		throw error(500, 'Impossible de calculer le paquet du chapitre');
	}
	if (!deck) throw error(404, 'Chapitre introuvable');
	if (!deck.templateIds.includes(templateId)) {
		throw error(403, 'Cette question ne fait pas partie du paquet de ce chapitre');
	}

	let updated;
	try {
		updated = await applyFsrsReview(
			supabase,
			new FSRS(),
			user.id,
			'template',
			templateId,
			grade,
			timeSpent,
			{ verifyWrite: true }
		);
	} catch (err) {
		logger.error('[srs/chapters/submit] Mémoire non mise à jour :', err);
		throw error(500, 'Impossible d’enregistrer la révision');
	}

	const attemptRecorded = await recordSrsReviewAttempt(supabase, user.id, templateId, grade, {
		withHelp,
		answeredAsChoice,
		corrected: corrected && (await isCorrectable(supabase, templateId))
	});

	return Response.json({
		success: true,
		attemptRecorded,
		stats: updated
			? {
					state: updated.state,
					nextReview: updated.nextReview,
					totalReviews: updated.totalReviews
				}
			: null
	});
};
