/**
 * API — « Ajouter au cahier de texte » depuis la page d'un exercice Blocs (mon-travail PR 4).
 *
 * GET  /api/teacher/journal/add-blockly?classId&exerciseId&today[&entryDate]
 *      → AddBlocklyForm (séance proposée, échéances, ouvert à la classe, lignes qui citent déjà)
 * POST /api/teacher/journal/add-blockly
 *      { classId, exerciseId, entryDate, dueDate, extraText, openToClass }
 *      → { entryId, entryDate, dueDate, opened, warning? }
 *
 * `today` (GET) : la date du jour chez le prof (le serveur est en UTC). Tout ou rien : un échec
 * n'écrit ni séance, ni ligne, ni affectation.
 *
 * Professeur (seul à pouvoir donner un exercice Blocs) ; classe et exercice relus sous RLS
 * (`server/journal-add-blockly`).
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { addBlocklyFormSchema, addBlocklySchema } from '#lib/server/validation/journal.ts';
import { addBlocklyToJournal, readAddBlocklyForm } from '#lib/server/journal-add-blockly.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/add-blockly/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRole(locals, 'teacher');

	const parsed = addBlocklyFormSchema.safeParse({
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
		logger.error('[raccourci Blocs] classe illisible :', classError.message);
		return Response.json({ error: 'Classe illisible' }, { status: 500 });
	}
	if (!classe) return Response.json({ error: 'Classe introuvable' }, { status: 404 });

	try {
		return Response.json(await readAddBlocklyForm(locals.supabase, parsed.data));
	} catch (e) {
		logger.error(
			'[raccourci Blocs] formulaire illisible :',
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
	const parsed = addBlocklySchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const result = await addBlocklyToJournal(locals.supabase, user.id, parsed.data);
	if (!result.ok) return Response.json({ error: result.error }, { status: result.status });

	const { ok: _ok, ...payload } = result;
	return Response.json(payload);
};
