/**
 * Admin Backup Page - Server Load
 *
 * Fetches backup statistics for the admin backup UI
 */

import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { getBackupStats } from '#lib/server/admin/exercise-backup.ts';
import { requireBackupAdmin } from '#lib/server/admin/backup-access.ts';
import { getQuestionBackupStats } from '#lib/server/admin/question-backup.ts';
import { listBankImages } from '#lib/server/admin/backup-images.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/admin/backup/+page.server');

export const load: PageServerLoad = async ({ locals }) => {
	// Authorization check (admin login OR step-up elevation)
	const { supabase } = await requireBackupAdmin(locals);

	try {
		const [stats, questionStats, exerciseImages, questionImages] = await Promise.all([
			getBackupStats(supabase),
			getQuestionBackupStats(supabase),
			listBankImages(supabase, 'exercises'),
			listBankImages(supabase, 'questions')
		]);

		return {
			stats,
			questionStats,
			exerciseImageCount: exerciseImages.length,
			questionImageCount: questionImages.length,
			adminEmail: locals.profile?.email ?? 'admin'
		};
	} catch (err) {
		logger.error('Error loading backup stats:', err);
		throw error(500, 'Erreur lors du chargement des statistiques');
	}
};
