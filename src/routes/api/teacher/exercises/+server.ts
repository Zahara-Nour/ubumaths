import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { parseExerciseFilters } from '#lib/exercises/filters.ts';
import { getTeacherExercises } from '#lib/server/exercises.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/exercises/+server');

/** Au-delà, l'écart (offset) déborderait en base : 500. */
const MAX_PAGE = 1000;

/**
 * GET /api/teacher/exercises
 *
 * Returns exercises for the authenticated teacher with filters and sorting
 *
 * Query params : les filtres de `#lib/exercises/filters.ts` (FILTER_PARAMS), plus
 * page, limit (max 100), sortBy ('title' | 'updated_at'), order ('asc' | 'desc').
 *
 * Security: Teacher role required
 */
export const GET: RequestHandler = async ({ locals, url }) => {
	const { user } = await requireRole(locals, 'teacher');
	const { supabase } = locals;

	try {
		// Filtres de l'adresse (ADR 0058 point 9) : une valeur invalide est ignorée.
		const filters = parseExerciseFilters(url.searchParams);
		const page = Math.min(
			MAX_PAGE,
			Math.max(1, parseInt(url.searchParams.get('page') || '1') || 1)
		);
		const limit = Math.min(100, Math.max(1, parseInt(url.searchParams.get('limit') || '50') || 50));

		// La bibliothèque écrit `sortBy` ; `sort` reste lu pour les anciens appels.
		const sortParam = url.searchParams.get('sortBy') ?? url.searchParams.get('sort');
		const sortBy: 'title' | 'updated_at' = sortParam === 'title' ? 'title' : 'updated_at';
		const sortOrder: 'asc' | 'desc' = url.searchParams.get('order') === 'asc' ? 'asc' : 'desc';

		// Fetch exercises
		const result = await getTeacherExercises(supabase, user.id, filters, {
			page,
			limit,
			sortBy,
			sortOrder
		});

		if (result.error) {
			logger.error('[API] Error fetching teacher exercises:', result.error);
			throw error(500, 'Failed to load exercises');
		}

		return Response.json({
			exercises: result.data || [],
			pagination: {
				page: result.page,
				limit: result.limit,
				total: result.count,
				totalPages: result.totalPages
			},
			sortBy,
			sortOrder
		});
	} catch (err) {
		logger.error('[API] Error in teacher exercises endpoint:', err);
		throw error(500, 'Failed to load exercises');
	}
};
