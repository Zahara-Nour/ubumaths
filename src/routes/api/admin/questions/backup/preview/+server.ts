/**
 * Aperçu d'une restauration de modèles de questions (admin) : combien de modèles du fichier
 * existent déjà, combien sont publiés, combien reviendront. N'écrit rien.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import { previewQuestionRestore } from '#lib/server/admin/question-backup.ts';
import { questionPreviewSchema } from '#lib/server/validation/question-backup.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/questions/backup/preview/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	const { supabase } = await requireBackupAdmin(locals);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête illisible');
	}
	const parsed = questionPreviewSchema.safeParse(body);
	if (!parsed.success) throw error(400, parsed.error.issues[0].message);

	try {
		return Response.json(await previewQuestionRestore(supabase, parsed.data.ids));
	} catch (err) {
		logger.error('Aperçu de restauration :', err);
		throw error(500, 'Impossible de comparer le fichier à la banque');
	}
};
