/**
 * Garde commune des pages d'aperçu d'un modèle de chapitre
 * =========================================================
 *
 * Professeur, propriétaire du modèle. Un modèle inexistant ou d'un autre professeur rend 404
 * (rien ne dit qu'il existe). Le contenu rendu est le contenu NON RETIRÉ : les pages d'une
 * ressource s'en servent pour refuser ce qui n'est pas dans le modèle.
 *
 * @module server/template-preview-access
 */

import { error } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { getChapterTemplate } from '#lib/server/chapter-templates.ts';
import { listTemplateContent } from '#lib/server/template-content.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/template-preview-access');

export async function requireTemplatePreview(locals: App.Locals, rawTemplateId: string) {
	const { user } = await requireRole(locals, 'teacher');

	const idCheck = uuidSchema.safeParse(rawTemplateId);
	if (!idCheck.success) throw error(404, 'Modèle introuvable');
	const templateId = idCheck.data;

	const { data: template, error: templateError } = await getChapterTemplate(
		templateId,
		locals.supabase
	);
	if (templateError || !template || template.createdBy !== user.id) {
		throw error(404, 'Modèle introuvable');
	}

	// Une lecture en échec ne doit pas s'afficher « modèle vide ».
	const { data: content, error: contentError } = await listTemplateContent(
		templateId,
		locals.supabase
	);
	if (contentError || !content) {
		logger.error('Contenu du modèle illisible :', contentError);
		throw error(500, 'Impossible de charger le contenu du modèle');
	}

	return { user, templateId, template, content };
}
