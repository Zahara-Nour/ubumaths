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
import { listBankImages, type ImageBank } from '#lib/server/admin/backup-images.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/admin/backup/+page.server');

/** Un nombre pour l'affichage : un stockage illisible ne fait pas tomber la page */
async function countImages(
	supabase: Parameters<typeof listBankImages>[0],
	bank: ImageBank
): Promise<number | null> {
	try {
		return (await listBankImages(supabase, bank)).length;
	} catch (err) {
		logger.error(`Images de la banque ${bank} illisibles :`, err);
		return null;
	}
}

export const load: PageServerLoad = async ({ locals }) => {
	// Authorization check (admin login OR step-up elevation)
	const { supabase } = await requireBackupAdmin(locals);

	try {
		const [stats, questionStats, exerciseImages, questionImages] = await Promise.all([
			getBackupStats(supabase),
			getQuestionBackupStats(supabase),
			countImages(supabase, 'exercises'),
			countImages(supabase, 'questions')
		]);

		return {
			stats,
			questionStats,
			exerciseImageCount: exerciseImages,
			questionImageCount: questionImages,
			adminEmail: locals.profile?.email ?? 'admin'
		};
	} catch (err) {
		logger.error('Error loading backup stats:', err);
		throw error(500, 'Erreur lors du chargement des statistiques');
	}
};
