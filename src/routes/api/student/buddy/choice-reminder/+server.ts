/**
 * POST /api/student/buddy/choice-reminder
 * =======================================
 *
 * L'élève ferme le bandeau « choisis ton Palotin » du tableau de bord : il ne revient plus,
 * sur aucun appareil (chantier `palotin-par-defaut`, décision de David du 2026-12-08).
 *
 * AUTH : élève seulement. ENTRÉE : aucune (l'élève vient de la session). SORTIE :
 * `{ dismissed: true }` ; 404 si l'élève n'a pas de Palotin.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { dismissPalotinChoiceReminder } from '#lib/server/buddy-queries.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/student/buddy/choice-reminder/+server');

export const POST: RequestHandler = async ({ locals }) => {
	const { user } = await requireRole(locals, 'student');

	let found: boolean;
	try {
		found = await dismissPalotinChoiceReminder(user.id);
	} catch (err) {
		logger.error('Bandeau du Palotin non fermé :', err);
		throw error(500, 'Bandeau non fermé');
	}
	if (!found) throw error(404, 'Aucun Palotin');
	return Response.json({ dismissed: true });
};
