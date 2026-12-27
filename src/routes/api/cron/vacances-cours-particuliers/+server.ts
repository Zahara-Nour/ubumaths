/**
 * GET|POST /api/cron/vacances-cours-particuliers
 * ==============================================
 * Reprend les vacances officielles de l'année scolaire suivante, dès leur publication, pour les
 * classes de cours particuliers réglées sur une académie (`importNewHolidayYears`,
 * `src/lib/server/class-holidays.ts`). Une année déjà reprise ne l'est jamais deux fois.
 *
 * Appelée chaque semaine par le cron Vercel (GET, `vercel.json`) et à la demande depuis
 * `/dashboard/admin/cron` (POST). AUTH : `Bearer CRON_SECRET` seulement.
 * Journal : `background_job_runs` (job `private_lesson_holidays`), avec des nombres seulement.
 */
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { verifyCronAuth } from '#lib/server/auth/cron.ts';
import { importNewHolidayYears } from '#lib/server/class-holidays.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/cron/vacances-cours-particuliers/+server');

const JOB_NAME = 'private_lesson_holidays';

const handler: RequestHandler = async ({ request }) => {
	verifyCronAuth(request);

	const serviceClient = createServiceRoleClient();
	const { data: runId, error: startError } = await serviceClient.rpc('start_job_run', {
		p_job_name: JOB_NAME
	});
	// Le journal sert à l'admin ; son absence ne doit pas empêcher la reprise.
	if (startError) logger.error('[CRON] Journal de la tâche non ouvert :', startError);

	async function close(status: 'success' | 'failed', metadata: object, message?: string) {
		if (!runId) return;
		const { error: completeError } = await serviceClient.rpc('complete_job_run', {
			p_run_id: runId,
			p_status: status,
			p_metadata: { ...metadata },
			...(message ? { p_error_message: message } : {})
		});
		if (completeError) logger.error('[CRON] Journal de la tâche non fermé :', completeError);
	}

	try {
		const report = await importNewHolidayYears(serviceClient);
		const success = report.failed === 0;
		await close(
			success ? 'success' : 'failed',
			report,
			success
				? undefined
				: `${report.failed} académie(s) non reprise(s), nouvel essai au prochain passage`
		);
		return Response.json({ success, report });
	} catch (err) {
		logger.error('[CRON] Vacances des cours particuliers :', err);
		await close('failed', {}, err instanceof Error ? err.message : 'Erreur inconnue');
		throw error(500, 'Reprise des vacances officielles impossible');
	}
};

export const GET = handler;
export const POST = handler;
