/**
 * API — « Ajouter au cahier de texte » depuis la page d'un contrôle (mon-travail PR 6).
 *
 * GET  /api/teacher/journal/add-assessment?classId&assessmentId&today[&entryDate]
 *      → AddAssessmentForm (séance proposée, échéances, donné à la classe, lignes qui citent déjà)
 * POST /api/teacher/journal/add-assessment
 *      { classId, assessmentId, entryDate, dueDate, extraText, giveToClass }
 *      → { entryId, entryDate, dueDate, given, warning? }
 *
 * `today` (GET) : la date du jour chez le prof (le serveur est en UTC). Tout ou rien : un échec
 * n'écrit ni séance, ni ligne, ni assignation.
 *
 * Professeur ou admin (propriétaire du contrôle) ; classe et contrôle relus sous RLS
 * (`server/journal-add-assessment`). Quand le contrôle vient d'être donné, les élèves en sont
 * prévenus (comme sur la page d'assignation).
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { addAssessmentFormSchema, addAssessmentSchema } from '#lib/server/validation/journal.ts';
import {
	addAssessmentToJournal,
	readAddAssessmentForm
} from '#lib/server/journal-add-assessment.ts';
import { notifyNewAssessment } from '#lib/server/auto-notifications.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/add-assessment/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	const parsed = addAssessmentFormSchema.safeParse({
		classId: url.searchParams.get('classId'),
		assessmentId: url.searchParams.get('assessmentId'),
		today: url.searchParams.get('today'),
		entryDate: url.searchParams.get('entryDate') || undefined
	});
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const { data: classe, error: classError } = await locals.supabase
		.from('classes')
		.select('id')
		.eq('id', parsed.data.classId)
		.eq('is_active', true)
		.maybeSingle();
	if (classError) {
		logger.error('[raccourci contrôle] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	try {
		return Response.json(await readAddAssessmentForm(locals.supabase, parsed.data));
	} catch (e) {
		logger.error(
			'[raccourci contrôle] formulaire illisible :',
			e instanceof Error ? e.message : String(e)
		);
		return Response.json({ error: 'Le cahier de cette classe est illisible' }, { status: 500 });
	}
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = addAssessmentSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await addAssessmentToJournal(
		locals.supabase,
		{ id: user.id, isAdmin: profile.role === 'admin' },
		parsed.data
	);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	const { ok: _ok, title, ...payload } = result;
	// Prévenir les élèves ; un échec de notification n'annule rien
	if (result.given) {
		const teacherName =
			profile.firstname && profile.lastname
				? `${profile.firstname} ${profile.lastname}`
				: 'Votre professeur';
		await notifyNewAssessment({
			assessmentId: parsed.data.assessmentId,
			assessmentTitle: title,
			teacherName,
			classIds: [parsed.data.classId]
		});
	}
	return Response.json(payload);
};
