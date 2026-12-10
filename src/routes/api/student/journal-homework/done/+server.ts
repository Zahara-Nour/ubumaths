/**
 * POST /api/student/journal-homework/done
 * =======================================
 *
 * Coche ou décoche « Fait » sur un travail à faire du cahier de texte, pour
 * l'élève connecté (ADR 0053, mon-travail PR 1).
 *
 * Corps : `{ homeworkId: uuid, done: boolean }`.
 *
 * Accès : la RLS de `journal_homework_completions` fait foi — l'élève n'écrit
 * que SA coche (`student_id = auth.uid()`), sur une ligne de son « Mon
 * travail » (classe active, membre actif, séance du jour ou passée). Le client
 * Supabase de la requête porte la session de l'élève : aucun client service.
 *
 * ⚠️ La RLS échoue en silence sur un DELETE : on vérifie les lignes rendues,
 * puis on relit la coche pour distinguer « déjà décochée » de « refusée ».
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { homeworkDoneSchema } from '#lib/server/validation/journal.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/student/journal-homework/done/+server');

/** Codes PostgreSQL lus dans la réponse de PostgREST. */
const UNIQUE_VIOLATION = '23505';
const INSUFFICIENT_PRIVILEGE = '42501';

export const POST: RequestHandler = async ({ request, locals }) => {
	const { user } = await requireRole(locals, 'student');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête invalide');
	}
	const validation = homeworkDoneSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0]?.message ?? 'Corps de requête invalide');
	}
	const { homeworkId, done } = validation.data;

	if (done) {
		const { data, error: insertError } = await locals.supabase
			.from('journal_homework_completions')
			.insert({ homework_id: homeworkId, student_id: user.id })
			.select('homework_id');

		// Déjà cochée (double clic, deux onglets) : l'état voulu est atteint.
		if (insertError?.code === UNIQUE_VIOLATION) return json({ done: true });
		if (insertError?.code === INSUFFICIENT_PRIVILEGE) {
			throw error(403, 'Ce travail ne fait pas partie de ton travail');
		}
		if (insertError) {
			logger.error('[journal-homework/done] Coche impossible :', insertError.message);
			throw error(500, 'La coche n’a pas été enregistrée');
		}
		if (!data?.length) throw error(403, 'Ce travail ne fait pas partie de ton travail');
		return json({ done: true });
	}

	const { data: deleted, error: deleteError } = await locals.supabase
		.from('journal_homework_completions')
		.delete()
		.eq('homework_id', homeworkId)
		.eq('student_id', user.id)
		.select('homework_id');

	if (deleteError) {
		logger.error('[journal-homework/done] Décoche impossible :', deleteError.message);
		throw error(500, 'La coche n’a pas été enregistrée');
	}
	if (deleted?.length) return json({ done: false });

	// Zéro ligne : coche absente (rien à faire) ou suppression refusée par la RLS
	// (ligne qui n'est plus dans son « Mon travail »). L'élève lit toujours SA
	// coche : si elle est encore là, c'est un refus.
	const { data: remaining, error: readError } = await locals.supabase
		.from('journal_homework_completions')
		.select('homework_id')
		.eq('homework_id', homeworkId)
		.eq('student_id', user.id);

	if (readError) {
		logger.error('[journal-homework/done] Relecture impossible :', readError.message);
		throw error(500, 'La coche n’a pas été enregistrée');
	}
	if (remaining?.length) throw error(403, 'Ce travail ne fait pas partie de ton travail');
	return json({ done: false });
};
