/**
 * Admin Exercise Backup Stats API
 * ================================
 *
 * Endpoints:
 * - GET: Get record counts for all exercise tables
 *
 * Security: Admin only
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import { getBackupStats } from '#lib/server/admin/exercise-backup.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/exercises/backup-stats/+server');

/**
 * GET /api/admin/exercises/backup-stats
 *
 * Get statistics for exercise tables (for backup UI)
 *
 * Response: {
 *   exercises: number,
 *   exercise_templates: number,
 *   exercise_favorites: number,
 *   exercise_share_tokens: number,
 *   total: number
 * }
 */
export const GET: RequestHandler = async ({ locals }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged reads run via the
	// service client (RLS hides the teacher's private exercises from the admin).
	const { supabase } = await requireBackupAdmin(locals);

	try {
		const stats = await getBackupStats(supabase);
		return Response.json(stats);
	} catch (err) {
		logger.error('Error fetching backup stats:', err);
		throw error(500, 'Impossible de charger les statistiques');
	}
};
