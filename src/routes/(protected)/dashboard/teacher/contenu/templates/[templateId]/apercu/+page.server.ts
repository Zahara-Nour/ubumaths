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
import { requireTemplatePreview } from '#lib/server/template-preview-access.ts';
import { loadTemplatePreview } from '#lib/server/template-preview.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const { templateId, template, content } = await requireTemplatePreview(locals, params.templateId);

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
