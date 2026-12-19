/**
 * API Route: /api/exercises/[id]/complete
 *
 * POST - Mark an exercise as completed (student)
 * DELETE - Mark an exercise as incomplete/unmark (student)
 */

import type { RequestHandler } from './$types';
import {
	completeExerciseForStudent,
	markExerciseAsIncomplete
} from '#lib/server/exercise-assignments.ts';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { requireConsent } from '#lib/server/middleware/consent.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/exercises/[id]/complete/+server');

/**
 * POST /api/exercises/[id]/complete
 *
 * Mark an exercise as completed by the current student.
 * Sets completed_at timestamp and updates view tracking.
 *
 * @returns Completion record with completed_at set
 */
export const POST: RequestHandler = async ({ params, locals }) => {
	const exerciseId = validateUuidParam(params.id);
	const { user, profile } = await requireAuth(locals);
	requireConsent(profile, 'submit_exercise');

	// Mark exercise as complete
	const { data: completion, error: completeError } = await completeExerciseForStudent(
		locals.supabase,
		exerciseId,
		user.id
	);

	if (completeError) {
		logger.error('Failed to mark exercise as complete:', completeError);
		return Response.json(
			{ error: 'Impossible de marquer l’exercice comme terminé' },
			{ status: 500 }
		);
	}

	return Response.json(completion);
};

/**
 * DELETE /api/exercises/[id]/complete
 *
 * Unmark an exercise as completed (student changed their mind).
 * Sets completed_at back to null while preserving view history.
 *
 * @returns Completion record with completed_at=null
 */
export const DELETE: RequestHandler = async ({ params, locals }) => {
	const exerciseId = validateUuidParam(params.id);
	const { user, profile } = await requireAuth(locals);
	requireConsent(profile, 'submit_exercise');

	// Unmark exercise as complete
	const { data: completion, error: incompleteError } = await markExerciseAsIncomplete(
		locals.supabase,
		exerciseId,
		user.id
	);

	if (incompleteError) {
		logger.error('Failed to mark exercise as incomplete:', incompleteError);
		return Response.json({ error: 'Impossible de retirer la marque « terminé »' }, { status: 500 });
	}

	return Response.json(completion);
};
