/**
 * DELETE /api/blockly-exercises/[id]/affectations/[affectationId] — retirer une affectation
 *
 * Le prof qui l'a faite la retire, sous sa RLS. Les essais des élèves restent (leur
 * `assignment_id` passe à NULL, migration `20261209183516_blocs_affectations_essais.sql`).
 */
import { error } from '@sveltejs/kit';

import { requireRole } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger(
	'api/blockly-exercises/[id]/affectations/[affectationId]/+server'
);

// ============================================================================
// HANDLERS
// ============================================================================

export const DELETE: RequestHandler = async ({ locals, params }) => {
	const exerciceId = validateUuidParam(params.id);
	const affectationId = validateUuidParam(params.affectationId);
	const { user } = await requireRole(locals, 'teacher');

	// Refus RLS = zéro ligne, sans erreur : `.select()` pour le voir.
	const { data, error: erreur } = await locals.supabase
		.from('blockly_exercise_assignments')
		.delete()
		.eq('id', affectationId)
		.eq('exercise_id', exerciceId)
		.eq('assigned_by', user.id)
		.select('id');
	if (erreur) {
		logger.error('Retrait d’une affectation Blocs impossible :', erreur);
		throw error(500, 'Impossible de retirer l’affectation');
	}
	if (!data || data.length === 0) throw error(404, 'Affectation introuvable');
	return new Response(null, { status: 204 });
};
