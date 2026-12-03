/**
 * Aperçu d'un modèle de chapitre — « Voir comme un élève »
 * =========================================================
 *
 * Le modèle rendu comme un élève lirait le chapitre d'une classe liée, en
 * lecture seule : aucune classe, aucun élève, aucune écriture (pas d'`actions`).
 *
 * Garde : professeur, propriétaire du modèle. Un modèle inexistant ou d'un autre
 * professeur rend 404 (rien ne dit qu'il existe) ; la page du modèle, elle, répond
 * 403 à un non-propriétaire.
 */

import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { getChapterTemplate } from '#lib/server/chapter-templates.ts';
import { listTemplateContent } from '#lib/server/template-content.ts';
import { loadTemplatePreview } from '#lib/server/template-preview.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('routes/teacher/contenu/templates/[templateId]/apercu');

export const load: PageServerLoad = async ({ locals, params }) => {
	const { user } = await requireRole(locals, 'teacher');

	const idCheck = uuidSchema.safeParse(params.templateId);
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

	const preview = await loadTemplatePreview(templateId, content, locals.supabase);

	return {
		template: {
			id: template.id,
			title: template.title,
			description: template.description,
			color: template.color
		},
		preview
	};
};
