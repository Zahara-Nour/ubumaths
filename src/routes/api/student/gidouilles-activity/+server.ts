/**
 * GET /api/student/gidouilles-activity
 * =====================================
 *
 * Returns the logged-in student's gidouilles activity (earned, spent, removed).
 *
 * AUTH: Student only (must be logged in)
 *
 * QUERY PARAMS:
 * - limit: number (1-100, default 50) - max entries to return
 *
 * RESPONSE:
 * {
 *   activity: GidouilleActivityEntry[]
 * }
 *
 * Each entry contains:
 * - id: string - unique identifier
 * - delta: number - positive for earned, negative for spent/removed
 * - reason: string | null - description of the gidouille change
 * - created_at: string - ISO timestamp
 * - created_by_name: string | null - name of teacher who made the change
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { withTradePartnerNames } from '#lib/server/trade-partner-names.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/student/gidouilles-activity/+server');

// Validation schema for query parameters
const getGidouillesActivitySchema = z.object({
	limit: z.coerce.number().int().positive().max(100).default(50)
});

export interface GidouilleActivityEntry {
	id: string;
	delta: number;
	reason: string | null;
	created_at: string;
	created_by_name: string | null;
}

export const GET: RequestHandler = async ({ locals, url }) => {
	const { user } = await requireRole(locals, 'student');
	const { supabase } = locals;

	// Validate query parameters
	const validation = getGidouillesActivitySchema.safeParse({
		limit: url.searchParams.get('limit') ?? 50
	});

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { limit } = validation.data;

	try {
		// Fetch gidouilles activity with creator's name
		// Using left join to get creator's display_name
		const { data: activityData, error: fetchError } = await supabase
			.from('gidouilles_activity')
			.select(
				`
				id,
				delta,
				reason,
				created_at,
				created_by,
				counterpart_id,
				creator:profiles!gidouilles_history_created_by_fkey(full_name)
			`
			)
			.eq('student_id', user.id)
			.order('created_at', { ascending: false })
			.limit(limit);

		if (fetchError) {
			logger.error('[API] Error fetching gidouilles activity:', fetchError);
			throw error(500, 'Impossible de charger l’historique des gidouilles');
		}

		// Transform data to include creator name
		// Note: Supabase returns the joined table as an array, take first element
		const namedActivity = await withTradePartnerNames(activityData ?? [], 'reason');
		const activity: GidouilleActivityEntry[] = namedActivity.map((entry) => {
			// Handle the joined creator data (Supabase returns array for joins)
			const creator = Array.isArray(entry.creator) ? entry.creator[0] : entry.creator;
			return {
				id: entry.id,
				delta: entry.delta,
				reason: entry.reason,
				created_at: entry.created_at,
				created_by_name: creator?.full_name ?? null
			};
		});

		return Response.json({ activity });
	} catch (err) {
		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error('[API] Unexpected error in GET /api/student/gidouilles-activity:', err);
		throw error(500, 'Une erreur inattendue s’est produite');
	}
};
