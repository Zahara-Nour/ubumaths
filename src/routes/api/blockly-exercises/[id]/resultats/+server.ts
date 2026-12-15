/**
 * GET /api/blockly-exercises/[id]/resultats — tableau des élèves d'un exercice Blocs donné
 *
 * Le prof, sous sa RLS : par élève, « Réussi » / « Pas encore » / « Pas commencé », nombre
 * d'essais, date du dernier (`lireResultats`). Le détail d'un élève : `essais?eleve=`.
 */
import { error } from '@sveltejs/kit';

import { lireResultats } from '#lib/server/blockly-exercise-assignments.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/resultats/+server');

// ============================================================================
// HANDLERS
// ============================================================================

export const GET: RequestHandler = async ({ locals, params }) => {
	const exerciceId = validateUuidParam(params.id);
	await requireRole(locals, 'teacher');

	const { lignes, erreur } = await lireResultats(locals.supabase, exerciceId);
	if (erreur) {
		logger.error('Lecture des résultats Blocs impossible :', erreur);
		throw error(500, 'Impossible de charger les résultats');
	}
	return Response.json({ eleves: lignes });
};
