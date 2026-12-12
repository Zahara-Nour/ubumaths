/**
 * API — « Ajouter au cahier de texte » depuis la page d'une fiche (ADR 0053, Q5 et Q5 bis).
 *
 * GET  /api/teacher/journal/add-worksheet?classId&worksheetId&today[&entryDate]
 *      → AddWorksheetForm (séance proposée, échéances, distributions, lignes qui citent déjà)
 * POST /api/teacher/journal/add-worksheet
 *      { classId, worksheetId, entryDate, dueDate, extraText, assignmentId, openToClass }
 *      → { entryId, entryDate, dueDate, opened, warning? }
 *
 * `today` (GET) : la date du jour chez le prof (le serveur est en UTC). Tout ou rien : un échec
 * n'écrit ni séance, ni ligne, ni distribution (mon-travail PR 3, point 13).
 *
 * Professeur ou admin ; classe et fiche relues sous RLS (`server/journal-add-worksheet`).
 */

import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { addWorksheetFormSchema, addWorksheetSchema } from '#lib/server/validation/journal.ts';
import { addWorksheetToJournal, readAddWorksheetForm } from '#lib/server/journal-add-worksheet.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/add-worksheet/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	const parsed = addWorksheetFormSchema.safeParse({
		classId: url.searchParams.get('classId'),
		worksheetId: url.searchParams.get('worksheetId'),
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
		logger.error('[raccourci] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	try {
		return Response.json(await readAddWorksheetForm(locals.supabase, parsed.data));
	} catch (e) {
		logger.error('[raccourci] formulaire illisible :', e instanceof Error ? e.message : String(e));
		return Response.json({ error: 'Le cahier de cette classe est illisible' }, { status: 500 });
	}
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = addWorksheetSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await addWorksheetToJournal(locals.supabase, user.id, parsed.data);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	const { ok: _ok, ...payload } = result;
	return Response.json(payload);
};
