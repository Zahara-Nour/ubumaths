/**
 * API — « Ajouter au cahier de texte » depuis la page d'une série (mon-travail PR 10).
 *
 * GET  /api/teacher/journal/add-series?classId&seriesId&today[&entryDate]
 *      → AddSeriesForm (séance proposée, échéances, lignes qui citent déjà)
 * POST /api/teacher/journal/add-series
 *      { classId, seriesId, entryDate, dueDate, extraText }
 *      → { entryId, entryDate, dueDate, warning? }
 *
 * `today` (GET) : la date du jour chez le prof (le serveur est en UTC). Tout ou rien : un échec
 * n'écrit ni séance ni ligne. Rien à ouvrir : une série se lance par son lien.
 *
 * Professeur ; classe relue sous RLS, série du prof seulement (`server/journal-add-series`).
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { addSeriesFormSchema, addSeriesSchema } from '#lib/server/validation/journal.ts';
import {
	addSeriesToJournal,
	readAddSeriesForm,
	type AddSeriesForm
} from '#lib/server/journal-add-series.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/add-series/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	const { user } = await requireRole(locals, 'teacher');

	const parsed = addSeriesFormSchema.safeParse({
		classId: url.searchParams.get('classId'),
		seriesId: url.searchParams.get('seriesId'),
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
		logger.error('[raccourci série] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	let form: AddSeriesForm | null;
	try {
		form = await readAddSeriesForm(locals.supabase, user.id, parsed.data);
	} catch (e) {
		logger.error(
			'[raccourci série] formulaire illisible :',
			e instanceof Error ? e.message : String(e)
		);
		return Response.json({ error: 'Le cahier de cette classe est illisible' }, { status: 500 });
	}
	if (!form) return Response.json({ error: 'Série introuvable' }, { status: 404 });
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
	const parsed = addSeriesSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await addSeriesToJournal(locals.supabase, user.id, parsed.data);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	const { ok: _ok, ...payload } = result;
	return Response.json(payload);
};
