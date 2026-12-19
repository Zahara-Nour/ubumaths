/**
 * Conservation des signalements (écart D48)
 * =========================================
 *
 * Décision de David (2026-12-19) : un signalement (`bug_reports`) est effacé 90 jours
 * après son traitement (`resolved_at` : résolu, ne sera pas corrigé, doublon ; effacé à
 * la réouverture) et au plus tard 1 an après son envoi, avec sa capture d'écran.
 *
 * Le SQL ne peut pas retirer un fichier du stockage (déclencheur `protect_objects_delete`
 * de Supabase) : `list_expired_bug_reports` (serveur seul) liste les signalements
 * expirés, et chacun passe par `deleteBugReportWithScreenshot` (capture d'abord, ligne
 * ensuite ; une capture qui résiste garde la ligne). Le signalement gardé revient dans la
 * liste au passage suivant (hebdomadaire, `src/routes/api/cron/bug-reports-retention`).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { deleteBugReportWithScreenshot } from '#lib/server/bug-report-screenshots.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface BugReportsRetentionResult {
	/** Signalements expirés lus pour ce passage. */
	listed: number;
	/** Effacés (capture comprise), ou déjà absents. */
	deleted: number;
	/** Gardés : capture qui résiste, ou ligne qui résiste ; repris au passage suivant. */
	failed: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/bug-reports-retention');

/** Signalements traités par passage ; le reste attend le passage suivant. */
export const RETENTION_BATCH_LIMIT = 500;

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Efface les signalements expirés et leurs captures. Une liste illisible lève : elle ne
 * doit pas passer pour « rien à effacer ».
 */
export async function purgeExpiredBugReports(
	serviceClient: SupabaseClient<Database>
): Promise<BugReportsRetentionResult> {
	const { data: rows, error: listError } = await serviceClient.rpc('list_expired_bug_reports', {
		p_limit: RETENTION_BATCH_LIMIT
	});
	if (listError) {
		throw new Error(`Signalements expirés illisibles : ${listError.message}`);
	}

	const result: BugReportsRetentionResult = { listed: 0, deleted: 0, failed: 0 };
	for (const row of rows ?? []) {
		result.listed += 1;
		// Relit le rapport, retire sa capture (si elle est bien la sienne), puis efface la
		// ligne en comptant la ligne rendue (RLS et erreurs muettes : zéro ligne).
		const outcome = await deleteBugReportWithScreenshot(serviceClient, row.id);
		if (outcome === 'deleted' || outcome === 'not_found') {
			result.deleted += 1;
		} else {
			result.failed += 1;
			logger.error('Signalement expiré gardé, repris au passage suivant', {
				id: row.id,
				outcome
			});
		}
	}

	logger.info('Signalements expirés : passage terminé', result);
	return result;
}
