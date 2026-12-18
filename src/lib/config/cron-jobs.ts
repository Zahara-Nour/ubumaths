/**
 * Tâches planifiées connues de la page admin (/dashboard/admin/cron)
 *
 * Nom de la tâche (job_name de background_job_runs) → chemin de déclenchement
 * manuel, vérifié côté serveur par ALLOWED_JOB_PATHS (#lib/server/validation/cron.ts).
 * Sert aussi au menu « Job » : une tâche rare (cleanup_all, une fois par nuit)
 * y figure même quand les passages chargés n'en contiennent aucun.
 */

export const CRON_JOB_TRIGGER_PATHS: Readonly<Record<string, string>> = {
	auto_select_daily_riddle: '/api/cron/riddle-of-the-day',
	deleted_account_files: '/api/cron/deleted-account-files',
	carnet_de_liaison: '/api/cron/carnet-de-liaison',
	private_lesson_invitations_purge: '/api/cron/invitations-cours-particulier',
	// Tâches pg_cron (déclenchées par RPC, pas par HTTP)
	cleanup_all: 'rpc:run_cleanup_all',
	cleanup_stale_trades: 'rpc:cleanup_stale_trades',
	recalculate_minesweeper_ref_times: 'rpc:run_recalculate_minesweeper_ref_times',
	cleanup_stuck_job_runs: 'rpc:cleanup_stuck_job_runs',
	weekly_best_bonuses: 'rpc:run_weekly_best_bonuses',
	weekly_rewards: 'rpc:run_weekly_rewards',
	daily_summaries: 'rpc:run_daily_summaries'
};

/** Chemin de déclenchement manuel d'une tâche, '' si elle n'en a pas. */
export function getCronJobPath(jobName: string): string {
	return CRON_JOB_TRIGGER_PATHS[jobName] ?? '';
}

/** Noms du menu « Job » : tâches connues + celles vues dans les passages, triés. */
export function cronJobNames(seen: readonly string[]): string[] {
	return [...new Set([...Object.keys(CRON_JOB_TRIGGER_PATHS), ...seen])].sort();
}
