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
 * expirés avec TOUS les fichiers de leur dossier `<auteur>/<rapport>/` (ancienne capture
 * restée, fichier déposé par l'élève, écart T34), pas seulement `screenshot_path`. Les
 * fichiers partent d'abord, la ligne ensuite ; un fichier qui résiste garde la ligne, qui
 * revient dans la liste au passage suivant (hebdomadaire,
 * `src/routes/api/cron/bug-reports-retention`).
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { isOwnScreenshotPath } from '#lib/server/bug-report-screenshots.ts';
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

const BUCKET_NAME = 'bug-report-screenshots';

/** Noms retirés par appel à `remove()` (l'API du stockage plafonne un appel). */
const REMOVE_BATCH_SIZE = 1000;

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
		if (!(await removeReportFiles(serviceClient, row))) {
			result.failed += 1;
			logger.error('Signalement expiré gardé (fichier qui résiste), repris au passage suivant', {
				id: row.id
			});
			continue;
		}

		// La RLS et les erreurs muettes rendent zéro ligne : seule la ligne rendue prouve
		// l'effacement. Zéro ligne sans erreur : déjà effacé (par l'admin, entre-temps).
		const { error: deleteError } = await serviceClient
			.from('bug_reports')
			.delete()
			.eq('id', row.id)
			.select('id');
		if (deleteError) {
			result.failed += 1;
			logger.error('Signalement expiré non effacé', { id: row.id, error: deleteError });
			continue;
		}
		result.deleted += 1;
	}

	logger.info('Signalements expirés : passage terminé', result);
	return result;
}

/**
 * Retire tous les fichiers du signalement : ceux de son dossier (lus dans
 * `storage.objects`), plus `screenshot_path` s'il est bien rangé chez lui (un chemin
 * écrit par l'auteur hors de son dossier n'est jamais retiré, cf. `isOwnScreenshotPath`).
 * Rend `true` si tout a été retiré sans erreur.
 */
async function removeReportFiles(
	serviceClient: SupabaseClient<Database>,
	row: { id: string; user_id: string; screenshot_path: string | null; storage_paths: string[] }
): Promise<boolean> {
	const paths = new Set(row.storage_paths ?? []);
	if (row.screenshot_path && isOwnScreenshotPath(row.screenshot_path, row)) {
		paths.add(row.screenshot_path);
	}
	const all = [...paths];
	for (let start = 0; start < all.length; start += REMOVE_BATCH_SIZE) {
		const batch = all.slice(start, start + REMOVE_BATCH_SIZE);
		try {
			const { error: removeError } = await serviceClient.storage.from(BUCKET_NAME).remove(batch);
			if (removeError) {
				logger.error('Fichiers du signalement non retirés', { id: row.id, error: removeError });
				return false;
			}
		} catch (err) {
			logger.error('Fichiers du signalement non retirés', { id: row.id, error: err });
			return false;
		}
	}
	return true;
}
