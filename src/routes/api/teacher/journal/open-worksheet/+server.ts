/**
 * API — « L'ouvrir à la classe » : distribuer une fiche citée à la classe.
 *
 * POST /api/teacher/journal/open-worksheet
 * { classId, worksheetId } → { distributions: [{ id, title, openedAt }] }
 *
 * Depuis l'éditeur du cahier de texte (ADR 0053, « Fiche citée », point 2) : crée
 * la distribution seule, avec les réglages de la publication (dernière version
 * prête, déclinaison principale, sans groupe), SANS publier dans un chapitre.
 * Idempotent : une fiche déjà ouverte à la classe n'est pas redistribuée.
 *
 * Rend les distributions de la fiche à la classe, la plus récente d'abord : la
 * ligne retient la première. Échec → 500, la ligne reste écrite (point 14).
 *
 * Professeur ou admin ; la classe est relue sous RLS (inactive ou absente : 404).
 * Sujet d'un encadré Évaluation pas encore passé (toutes classes) : 400, rien
 * n'est distribué (L188).
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { openWorksheetSchema } from '#lib/server/validation/journal.ts';
import { distributeWorksheetToClass } from '#lib/server/chapters-publication.ts';
import { readClassDistributions } from '#lib/server/journal-homework-worksheets.ts';
import {
	isUnreleasedAssessmentWorksheet,
	UNRELEASED_ASSESSMENT_REFUSAL
} from '#lib/server/journal-assessments.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/open-worksheet/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = openWorksheetSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}
	const { classId, worksheetId } = parsed.data;

	const { data: classe, error: classError } = await locals.supabase
		.from('classes')
		.select('id')
		.eq('id', classId)
		.eq('is_active', true)
		.maybeSingle();
	if (classError) {
		logger.error('[cahier] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	// Le refus par type ne voit pas une fiche ordinaire désignée comme sujet :
	// l'ouvrir à une autre classe la montrerait avant l'évaluation (L188).
	try {
		if (await isUnreleasedAssessmentWorksheet(locals.supabase, worksheetId)) {
			return Response.json({ error: UNRELEASED_ASSESSMENT_REFUSAL }, { status: 400 });
		}
	} catch {
		return Response.json(
			{ error: 'La fiche n’a pas pu être ouverte à la classe' },
			{ status: 500 }
		);
	}

	const { error } = await distributeWorksheetToClass(
		worksheetId,
		classId,
		user.id,
		locals.supabase
	);
	if (error) {
		return Response.json(
			{ error: 'La fiche n’a pas pu être ouverte à la classe' },
			{ status: 500 }
		);
	}

	try {
		const distributions = await readClassDistributions(locals.supabase, classId, [worksheetId]);
		return Response.json({ distributions: distributions.get(worksheetId) ?? [] });
	} catch (e) {
		logger.error('[cahier] distributions illisibles après ouverture :', e);
		return Response.json(
			{ error: 'La fiche n’a pas pu être ouverte à la classe' },
			{ status: 500 }
		);
	}
};
