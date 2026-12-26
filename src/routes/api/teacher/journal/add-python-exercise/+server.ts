/**
 * API — « Ajouter au cahier de texte » depuis la page d'un exercice Python (mon-travail PR 9).
 *
 * GET  /api/teacher/journal/add-python-exercise?classId&exerciseId&today[&entryDate]
 *      → AddPythonExerciseForm (séance proposée, échéances, ouvert à la classe, lignes qui
 *        citent déjà)
 * POST /api/teacher/journal/add-python-exercise
 *      { classId, exerciseId, entryDate, dueDate, extraText }
 *      → { entryId, entryDate, dueDate, warning? }
 *
 * `today` (GET) : la date du jour chez le prof (le serveur est en UTC). Tout ou rien : un échec
 * n'écrit ni séance ni ligne. Pas d'« ouvrir à la classe » (Q40).
 *
 * Professeur ; classe et exercice relus sous RLS (`server/journal-add-python`).
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import {
	addPythonExerciseFormSchema,
	addPythonExerciseSchema
} from '#lib/server/validation/journal.ts';
import {
	addPythonExerciseToJournal,
	readAddPythonExerciseForm,
	type AddPythonExerciseForm
} from '#lib/server/journal-add-python.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/add-python-exercise/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRole(locals, 'teacher');

	const parsed = addPythonExerciseFormSchema.safeParse({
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
		logger.error('[raccourci python] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	let form: AddPythonExerciseForm | null;
	try {
		form = await readAddPythonExerciseForm(locals.supabase, parsed.data);
	} catch (e) {
		logger.error(
			'[raccourci python] formulaire illisible :',
			e instanceof Error ? e.message : String(e)
		);
		return Response.json({ error: 'Le cahier de cette classe est illisible' }, { status: 500 });
	}
	if (!form) return Response.json({ error: 'Exercice introuvable' }, { status: 404 });
	return Response.json(form);
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = addPythonExerciseSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await addPythonExerciseToJournal(locals.supabase, user.id, parsed.data);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	const { ok: _ok, ...payload } = result;
	return Response.json(payload);
};
