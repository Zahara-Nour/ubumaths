/**
 * Teacher Templates Gallery - Server Load & Actions
 * ===================================================
 *
 * Lists the teacher's own templates.
 * Supports filtering, search, and pagination.
 */

import type { PageServerLoad } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { listChapterTemplates } from '#lib/server/chapter-templates.ts';
import { listTemplatesQuerySchema } from '#lib/server/validation/chapter-templates.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { isGradeCode } from '#lib/types/grades.ts';

const logger = createServerLogger('dashboard/teacher/contenu/templates/+page.server');

export const load: PageServerLoad = async ({ locals, url }) => {
	// Only teachers can access templates
	const { user } = await requireRole(locals, 'teacher');

	// Parse query parameters
	const queryParams = {
		page: url.searchParams.get('page') || '1',
		limit: url.searchParams.get('limit') || '20',
		grades: url.searchParams.get('grades') || undefined,
		search: url.searchParams.get('search') || undefined,
		status: url.searchParams.get('status') || undefined,
		sortBy: url.searchParams.get('sortBy') || 'updatedAt',
		sortDir: url.searchParams.get('sortDir') || 'desc'
	};

	// Validate query parameters
	const validation = listTemplatesQuerySchema.safeParse(queryParams);
	if (!validation.success) {
		logger.error('Invalid query:', validation.error);
		// Use defaults if validation fails
	}

	// Filtres réellement appliqués, pour que la page les montre ; un niveau inconnu est ignoré
	const filters = {
		grades: (validation.data?.grades ?? []).filter(isGradeCode),
		search: validation.data?.search ?? ''
	};

	const query = {
		...(validation.success ? validation.data : { page: 1, limit: 20 }),
		grades: filters.grades.length > 0 ? filters.grades : undefined
	};

	// Fetch templates
	const {
		data: templates,
		error,
		count
	} = await listChapterTemplates(query, user.id, locals.supabase);

	if (error) {
		logger.error('Error loading templates:', error);
		return {
			templates: [],
			total: 0,
			page: query.page ?? 1,
			limit: query.limit ?? 20,
			filters,
			error: 'Erreur lors du chargement des templates'
		};
	}

	return {
		templates,
		total: count,
		page: query.page ?? 1,
		limit: query.limit ?? 20,
		filters
	};
};
