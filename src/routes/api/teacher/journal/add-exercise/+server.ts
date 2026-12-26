/**
 * API — « Ajouter au cahier de texte » depuis la page d'un exercice (mon-travail PR 8).
 *
 * GET  /api/teacher/journal/add-exercise?classId&exerciseId&today[&entryDate]
 *      → AddExerciseForm (séance proposée, échéances, ouvert à la classe, lignes qui citent déjà)
 * POST /api/teacher/journal/add-exercise
 *      { classId, exerciseId, entryDate, dueDate, extraText, openToClass }
 *      → { entryId, entryDate, dueDate, opened, warning? }
 *
 * `today` (GET) : la date du jour chez le prof (le serveur est en UTC). Tout ou rien : un échec
 * n'écrit ni séance, ni ligne, ni affectation.
 *
 * Professeur (seul à pouvoir donner un exercice) ; classe et exercice relus sous RLS
 * (`server/journal-add-exercise`).
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { addExerciseFormSchema, addExerciseSchema } from '#lib/server/validation/journal.ts';
import { addExerciseToJournal, readAddExerciseForm } from '#lib/server/journal-add-exercise.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/add-exercise/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	const parsed = addExerciseFormSchema.safeParse({
		classId: url.searchParams.get('classId'),
		exerciseId: url.searchParams.get('exerciseId'),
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
		logger.error('[raccourci exercice] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	try {
		return Response.json(
			await readAddExerciseForm(locals.supabase, { ...parsed.data, teacherId: user.id })
		);
	} catch (e) {
		logger.error(
			'[raccourci exercice] formulaire illisible :',
			e instanceof Error ? e.message : String(e)
		);
		return Response.json({ error: 'Le cahier de cette classe est illisible' }, { status: 500 });
	}
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = addExerciseSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await addExerciseToJournal(locals.supabase, user.id, parsed.data);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	const { ok: _ok, ...payload } = result;
	return Response.json(payload);
};
