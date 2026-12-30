/**
 * Sauvegarde de la banque de modèles de questions (admin)
 *
 * - GET : une page de la banque (`after` = dernier identifiant de la page précédente)
 * - POST : restaure un lot, avec le mot de confirmation
 *
 * La page assemble les pages en un fichier et découpe le fichier en lots : l'hébergeur plafonne
 * la taille d'une requête et d'une réponse.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { z } from 'zod';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import { assertTypedConfirmation } from '#lib/server/confirmAction.ts';
import { exportQuestionPage, restoreQuestionBatch } from '#lib/server/admin/question-backup.ts';
import { isBackupSizeValid, getMaxFileSizeDisplay } from '#lib/server/validation/backup.ts';
import { questionRestoreOptionsSchema } from '#lib/server/validation/question-backup.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/questions/backup/+server');

/** Le même mot que pour les exercices */
const RESTORE_CONFIRM_KEYWORD = 'RESTAURER';

const pageQuerySchema = z.object({
	after: z.string().uuid('Curseur invalide').nullable()
});

const restoreBodySchema = z.object({
	confirm: z.string().max(50),
	backup: z.unknown(),
	options: questionRestoreOptionsSchema
});

export const GET: RequestHandler = async ({ url, locals }) => {
	const { supabase } = await requireBackupAdmin(locals);

	const query = pageQuerySchema.safeParse({ after: url.searchParams.get('after') });
	if (!query.success) throw error(400, query.error.issues[0].message);

	try {
		const page = await exportQuestionPage(supabase, query.data.after);
		// En flux : une page peut dépasser ce que l'hébergeur accepte d'un bloc
		return new Response(new Blob([JSON.stringify(page)]).stream(), {
			headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' }
		});
	} catch (err) {
		logger.error('Lecture de la banque de modèles :', err);
		throw error(500, 'Impossible de lire la banque de modèles');
	}
};

export const POST: RequestHandler = async ({ request, locals }) => {
	const { supabase } = await requireBackupAdmin(locals);

	const contentLength = request.headers.get('content-length');
	if (contentLength && !isBackupSizeValid(parseInt(contentLength, 10))) {
		throw error(413, `Fichier trop volumineux (${getMaxFileSizeDisplay()} au maximum)`);
	}

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête illisible');
	}
	const parsed = restoreBodySchema.safeParse(body);
	if (!parsed.success) throw error(400, parsed.error.issues[0].message);

	assertTypedConfirmation(parsed.data.confirm, RESTORE_CONFIRM_KEYWORD);

	try {
		const result = await restoreQuestionBatch(supabase, parsed.data.backup, parsed.data.options);
		return Response.json(result, { status: result.success ? 200 : 207 });
	} catch (err) {
		logger.error('Restauration de modèles :', err);
		throw error(500, 'Impossible de restaurer ce lot de modèles');
	}
};
