/**
 * Fiche ouverte depuis l'aperçu d'un modèle : la page élève de la fiche « comme distribuée sans
 * rien régler » (`preview-worksheet.ts`). Aucune écriture (pas d'`actions`).
 */

import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { requireTemplatePreview } from '#lib/server/template-preview-access.ts';
import { loadPreviewWorksheet } from '#lib/server/worksheets/preview-worksheet.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import type { TextSize } from '#lib/typst/text-size.ts';

export const load: PageServerLoad = async ({ locals, params }) => {
	const idCheck = uuidSchema.safeParse(params.worksheetId);
	if (!idCheck.success) throw error(404, 'Fiche non trouvée');
	const worksheetId = idCheck.data;

	const { templateId, content } = await requireTemplatePreview(locals, params.templateId);
	// Seulement une fiche de CE modèle, non retirée
	if (!content.worksheets.some((w) => w.worksheetId === worksheetId)) {
		throw error(404, 'Fiche non trouvée');
	}

	const worksheet = await loadPreviewWorksheet(locals.supabase, worksheetId);
	if (!worksheet) throw error(404, 'Fiche non trouvée');

	// Réglages de PDF d'un élève qui n'a rien choisi
	const textSize: TextSize = 'normal';
	return { templateId, worksheet, textSize, easyReading: false };
};
