/**
 * API Route: /api/python-exercises/[id]/my-submissions
 *
 * GET — list submissions on this exercise that the caller is allowed to see.
 *
 * Authorisation is enforced by RLS on `python_exercise_submissions`. The RLS
 * also lets a teacher read the submissions of their students, so the handler
 * keeps only the caller's own rows (`student_id`, V286): the page shows them
 * under « Mes tentatives précédentes ». It also filters by `exercise_id` and
 * applies pagination.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/python-exercises/[id]/my-submissions/+server');

const DEFAULT_LIMIT = 10;
const MAX_LIMIT = 50;

export const GET: RequestHandler = async ({ locals, params, url }) => {
	const exerciseId = validateUuidParam(params.id);
	const { user } = await requireAuth(locals);
	const { supabase } = locals;

	const rawLimit = parseInt(url.searchParams.get('limit') ?? '', 10);
	const limit = Number.isFinite(rawLimit)
		? Math.min(Math.max(rawLimit, 1), MAX_LIMIT)
		: DEFAULT_LIMIT;

	const { data, error: dbErr } = await supabase
		.from('python_exercise_submissions')
		.select(
			'id, code, validation_result, is_correct, attempt_number, execution_time_ms, created_at, assignment_id, student_id'
		)
		.eq('exercise_id', exerciseId)
		.eq('student_id', user.id)
		.order('created_at', { ascending: false })
		.limit(limit);

	if (dbErr) {
		logger.error('Failed to read submissions:', dbErr);
		throw error(500, 'Impossible de charger les solutions envoyées');
	}

	return Response.json({ submissions: data ?? [] });
};
