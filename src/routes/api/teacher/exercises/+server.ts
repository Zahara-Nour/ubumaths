import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import type { GradeCode } from '#lib/types/grades.ts';
import { getTeacherExercises } from '#lib/server/exercises.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { exerciseSearchSchema } from '#lib/server/validation/exercises.ts';

const logger = createServerLogger('api/teacher/exercises/+server');

/**
 * GET /api/teacher/exercises
 *
 * Returns exercises for the authenticated teacher with filters and sorting
 *
 * Query params:
 * - search: string (full-text search)
 * - difficulty: 1 | 2 | 3
 * - tags: string (comma-separated)
 * - grades: string (comma-separated)
 * - non_rangees: '1' (seulement les exercices rangés sur aucune notion, D41)
 * - page: number (default: 1)
 * - limit: number (default: 50, max: 100)
 * - sort: 'title' | 'updated_at' (default: 'updated_at')
 * - order: 'asc' | 'desc' (default: 'desc')
 *
 * Security: Teacher role required
 */
export const GET: RequestHandler = async ({ locals, url }) => {
	const { user } = await requireRole(locals, 'teacher');
	const { supabase } = locals;

	// Hors du try : un 400 ne doit pas devenir un 500
	const searchParse = exerciseSearchSchema.safeParse(url.searchParams.get('search') ?? '');
	if (!searchParse.success) throw error(400, 'Recherche invalide');
	const search = searchParse.data;

	try {
		// Parse query parameters
		const difficulty = url.searchParams.get('difficulty');
		const tags = url.searchParams.get('tags')?.split(',').filter(Boolean);
		const grades = url.searchParams.get('grades')?.split(',').filter(Boolean);
		const unranked = url.searchParams.get('non_rangees') === '1';
		const page = parseInt(url.searchParams.get('page') || '1');
		const limit = parseInt(url.searchParams.get('limit') || '50');

		// Sort parameters
		const sortParam = url.searchParams.get('sort');
		const sortBy: 'title' | 'updated_at' = sortParam === 'title' ? 'title' : 'updated_at';
		const sortOrder: 'asc' | 'desc' = url.searchParams.get('order') === 'asc' ? 'asc' : 'desc';

		// Build filters
		const filters: {
			difficulty?: 1 | 2 | 3;
			tags?: string[];
			grades?: GradeCode[];
			search?: string;
			unranked?: boolean;
		} = {};

		if (difficulty && ['1', '2', '3'].includes(difficulty)) {
			filters.difficulty = parseInt(difficulty) as 1 | 2 | 3;
		}

		if (tags && tags.length > 0) {
			filters.tags = tags;
		}

		if (grades && grades.length > 0) {
			filters.grades = grades as GradeCode[];
		}

		if (search) {
			filters.search = search;
		}

		if (unranked) {
			filters.unranked = true;
		}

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
