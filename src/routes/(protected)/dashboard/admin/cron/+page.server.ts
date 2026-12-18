/**
 * Admin CRON Monitoring - Server Load
 * Loads initial job data for the CRON monitoring page
 */

import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import {
	cronJobsQuerySchema,
	type CronJobRun,
	type CronJobsStats
} from '#lib/server/validation/cron.ts';
import { cronJobNames } from '#lib/config/cron-jobs.ts';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/admin/cron/+page.server');

const PERIOD_MS: Record<'24h' | '7d' | '30d', number> = {
	'24h': 24 * 60 * 60 * 1000,
	'7d': 7 * 24 * 60 * 60 * 1000,
	'30d': 30 * 24 * 60 * 60 * 1000
};

// Type for background_job_runs table (not in generated types)
interface BackgroundJobRunRow {
	id: string;
	job_name: string;
	status: string;
	started_at: string;
	completed_at: string | null;
	execution_time_ms: number | null;
	error_message: string | null;
	metadata: Record<string, unknown> | null;
}

export const load: PageServerLoad = async ({ locals, url }) => {
	// Admin gate (admin login OR step-up elevation)
	const { supabase } = await requireAdmin(locals);

	// Filtres de l'adresse (« Appliquer ») : appliqués en base, pour qu'une tâche
	// rare ne soit pas repoussée hors des 50 lignes par une tâche fréquente.
	const parsed = cronJobsQuerySchema
		.pick({ job_name: true, status: true, period: true })
		.safeParse(Object.fromEntries(url.searchParams.entries()));
	if (!parsed.success) {
		throw error(400, parsed.error.issues[0].message);
	}
	const { job_name, status, period } = parsed.data;
	const periodStart = new Date(Date.now() - PERIOD_MS[period]).toISOString();

	let query = supabase
		.from('background_job_runs')
		.select(
			'id, job_name, status, started_at, completed_at, execution_time_ms, error_message, metadata'
		)
		.gte('started_at', periodStart);
	if (job_name) query = query.eq('job_name', job_name);
	if (status !== 'all') query = query.eq('status', status);

	// Most recent first
	const { data: jobsData, error: jobsError } = await query
		.order('started_at', { ascending: false })
		.limit(50);

	if (jobsError) {
		logger.error('[CRON Page] Failed to fetch jobs:', jobsError);
		throw error(500, 'Failed to load job data');
	}

	const jobs: CronJobRun[] = ((jobsData as BackgroundJobRunRow[]) ?? []).map((job) => ({
		id: job.id,
		job_name: job.job_name,
		status: job.status as 'running' | 'success' | 'failed' | 'timeout',
		started_at: job.started_at,
		completed_at: job.completed_at,
		execution_time_ms: job.execution_time_ms,
		error_message: job.error_message,
		metadata: job.metadata
	}));

	// Calculate stats
	const totalRuns = jobs.length;
	const successCount = jobs.filter((j) => j.status === 'success').length;
	const failedCount = jobs.filter((j) => j.status === 'failed' || j.status === 'timeout').length;

	const executionTimes = jobs
		.filter((j) => j.execution_time_ms !== null)
		.map((j) => j.execution_time_ms as number);

	const avgExecutionTime =
		executionTimes.length > 0
			? Math.round(executionTimes.reduce((a, b) => a + b, 0) / executionTimes.length)
			: 0;

	const stats: CronJobsStats = {
		total_runs_period: totalRuns,
		success_count: successCount,
		failed_count: failedCount,
		avg_execution_time_ms: avgExecutionTime
	};

	// Menu « Job » : tâches connues + celles vues dans les passages chargés
	const jobNames = cronJobNames(jobs.map((j) => j.job_name));

	return {
		jobs,
		stats,
		jobNames,
		filters: {
			job_name: job_name ?? null,
			status,
			period
		}
	};
};
