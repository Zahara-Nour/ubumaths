/**
 * CRON Jobs validation schemas
 * Schemas for admin CRON monitoring endpoints
 */

import { z } from 'zod';

// ============================================================================
// JOB STATUS ENUM
// ============================================================================

/**
 * Background job status values. `partial` : au moins une étape a échoué, au moins une a
 * réussi (purge du dimanche, conservation des signalements) ; compté avec les échecs.
 */
export const cronJobStatusSchema = z.enum(['running', 'success', 'partial', 'failed', 'timeout']);
export type CronJobStatus = z.infer<typeof cronJobStatusSchema>;

// Statuts comptés comme des échecs : isCronJobFailure (#lib/config/cron-jobs.ts, lu aussi
// par les pages).

// ============================================================================
// QUERY PARAMS - GET /api/admin/cron/jobs
// ============================================================================

/**
 * Query parameters for listing CRON job executions
 */
export const cronJobsQuerySchema = z.object({
	job_name: z
		.string()
		.max(100, 'Nom de tâche trop long (100 caractères au maximum)')
		.optional()
		.transform((val) => (val === '' ? undefined : val)),
	status: z.enum(['all', 'running', 'success', 'partial', 'failed', 'timeout']).default('all'),
	period: z.enum(['24h', '7d', '30d']).default('7d'),
	limit: z.coerce
		.number()
		.int('La limite doit être un nombre entier')
		.min(1, 'La limite doit valoir au moins 1')
		.max(100, 'Limite trop grande (100 au maximum)')
		.default(50),
	offset: z.coerce
		.number()
		.int('Le décalage doit être un nombre entier')
		.min(0, 'Le décalage ne peut pas être négatif')
		.default(0)
});

export type CronJobsQuery = z.infer<typeof cronJobsQuerySchema>;

// ============================================================================
// REQUEST BODY - POST /api/admin/cron/trigger
// ============================================================================

/**
 * Allowed CRON job paths that can be triggered manually
 * - HTTP paths: /api/cron/... (Vercel cron jobs)
 * - RPC paths: rpc:function_name (pg_cron database functions)
 */
const ALLOWED_JOB_PATHS = [
	// Énigme du jour (cron Vercel quotidien, vercel.json)
	'/api/cron/riddle-of-the-day',
	// Fichiers des comptes supprimés (cron Vercel hebdomadaire, vercel.json)
	'/api/cron/deleted-account-files',
	// Carnet de liaison : liens manquants, courriels d'exception, trimestriel (cron Vercel quotidien)
	'/api/cron/carnet-de-liaison',
	// Invitations de cours particulier finies depuis 30 jours (cron Vercel quotidien)
	'/api/cron/invitations-cours-particulier',
	// Signalements expirés et leurs captures (cron Vercel hebdomadaire, écart D48)
	'/api/cron/bug-reports-retention',
	// Vacances officielles de l'année suivante, cours particuliers (cron Vercel hebdomadaire)
	'/api/cron/vacances-cours-particuliers',
	// pg_cron jobs (database RPC functions)
	'rpc:cleanup_stale_trades',
	'rpc:run_recalculate_minesweeper_ref_times',
	'rpc:cleanup_stuck_job_runs',
	'rpc:run_weekly_best_bonuses',
	'rpc:run_weekly_rewards',
	'rpc:run_daily_summaries',
	'rpc:run_cleanup_all'
] as const;

/**
 * Typed-confirmation keyword the admin must echo to trigger a CRON job.
 * Global destructive op → fixed keyword (not a resource name).
 */
export const CRON_TRIGGER_CONFIRM_KEYWORD = 'LANCER';

/**
 * Request body for triggering a CRON job manually
 */
export const cronTriggerBodySchema = z.object({
	job_path: z
		.string()
		.min(1, 'Tâche requise')
		.refine(
			(path) => ALLOWED_JOB_PATHS.includes(path as (typeof ALLOWED_JOB_PATHS)[number]),
			`Tâche inconnue ; tâches possibles : ${ALLOWED_JOB_PATHS.join(', ')}`
		),
	// Typed-confirmation token; re-enforced server-side via assertTypedConfirmation.
	confirm: z.string()
});

export type CronTriggerBody = z.infer<typeof cronTriggerBodySchema>;

// ============================================================================
// RESPONSE TYPES
// ============================================================================

/**
 * Single job execution record
 */
export const cronJobRunSchema = z.object({
	id: z.string().uuid(),
	job_name: z.string(),
	status: cronJobStatusSchema,
	started_at: z.string().datetime(),
	completed_at: z.string().datetime().nullable(),
	execution_time_ms: z.number().int().nonnegative().nullable(),
	error_message: z.string().nullable(),
	metadata: z.record(z.string(), z.unknown()).nullable()
});

export type CronJobRun = z.infer<typeof cronJobRunSchema>;

/**
 * Statistics for the selected period
 */
export const cronJobsStatsSchema = z.object({
	total_runs_period: z.number().int().nonnegative(),
	success_count: z.number().int().nonnegative(),
	failed_count: z.number().int().nonnegative(),
	avg_execution_time_ms: z.number().int().nonnegative()
});

export type CronJobsStats = z.infer<typeof cronJobsStatsSchema>;

/**
 * Pagination info
 */
export const cronJobsPaginationSchema = z.object({
	total: z.number().int().nonnegative(),
	limit: z.number().int().positive(),
	offset: z.number().int().nonnegative()
});

export type CronJobsPagination = z.infer<typeof cronJobsPaginationSchema>;

/**
 * Full response for GET /api/admin/cron/jobs
 */
export const cronJobsResponseSchema = z.object({
	jobs: z.array(cronJobRunSchema),
	stats: cronJobsStatsSchema,
	pagination: cronJobsPaginationSchema
});

export type CronJobsResponse = z.infer<typeof cronJobsResponseSchema>;

/**
 * Response for POST /api/admin/cron/trigger
 */
export const cronTriggerResponseSchema = z.object({
	success: z.boolean(),
	message: z.string(),
	job_path: z.string(),
	triggered_at: z.string().datetime()
});

export type CronTriggerResponse = z.infer<typeof cronTriggerResponseSchema>;

// ============================================================================
// HELPER EXPORTS
// ============================================================================

export { ALLOWED_JOB_PATHS };
