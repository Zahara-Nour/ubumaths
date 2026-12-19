/**
 * GET|POST /api/cron/bug-reports-retention
 * ========================================
 * Efface les signalements expirés et leurs captures d'écran (écart D48, décision de David
 * du 2026-12-19) : 90 jours après leur traitement, 1 an au plus après leur envoi. Voir
 * `src/lib/server/bug-reports-retention.ts`.
 *
 * Appelée chaque semaine par le cron Vercel (GET, `vercel.json`) et à la demande depuis
 * `/dashboard/admin/cron` (POST). AUTH : `Bearer CRON_SECRET` seulement.
 * Journal : `background_job_runs` (job `bug_reports_retention`), « partial » quand une
 * partie des signalements résiste (repris au passage suivant).
 */
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { verifyCronAuth } from '#lib/server/auth/cron.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { purgeExpiredBugReports } from '#lib/server/bug-reports-retention.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/cron/bug-reports-retention/+server');

const JOB_NAME = 'bug_reports_retention';

const handler: RequestHandler = async ({ request }) => {
	verifyCronAuth(request);

	const serviceClient = createServiceRoleClient();
	const { data: runId, error: startError } = await serviceClient.rpc('start_job_run', {
		p_job_name: JOB_NAME
	});
	// Le journal sert à l'admin ; son absence ne doit pas empêcher la purge.
	if (startError) logger.error('[CRON] Journal de la tâche non ouvert :', startError);

	try {
		const result = await purgeExpiredBugReports(serviceClient);
		const status = result.failed === 0 ? 'success' : result.deleted > 0 ? 'partial' : 'failed';
		if (runId) {
			const { error: completeError } = await serviceClient.rpc('complete_job_run', {
				p_run_id: runId,
				p_status: status,
				p_error_message:
					status === 'success'
						? undefined
						: `${result.failed} signalement(s) gardé(s) (capture ou ligne qui résiste), reprise au prochain passage`,
				p_metadata: { ...result }
			});
			// Journal resté « running » : l'admin ne verrait pas le résultat du passage.
			if (completeError) logger.error('[CRON] Journal de la tâche non fermé :', completeError);
		}
		return Response.json({ success: status === 'success', status, ...result });
	} catch (err) {
		const message = err instanceof Error ? err.message : 'Erreur inconnue';
		if (runId) {
			const { error: completeError } = await serviceClient.rpc('complete_job_run', {
				p_run_id: runId,
				p_status: 'failed',
				p_error_message: message
			});
			if (completeError) logger.error('[CRON] Journal de la tâche non fermé :', completeError);
		}
		logger.error('[CRON] Conservation des signalements :', err);
		throw error(500, 'Purge des signalements expirés impossible');
	}
};

export const GET = handler;
export const POST = handler;
