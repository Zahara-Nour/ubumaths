/**
 * Page admin des tâches planifiées — les filtres vont jusqu'à la base
 * ===================================================================
 *
 * Le chargement prenait toujours les 50 derniers passages des 7 derniers jours,
 * sans lire l'adresse : « Appliquer » ne faisait que trier ces 50 lignes. Une
 * tâche fréquente (cleanup_stale_trades) repoussait le passage nocturne de
 * cleanup_all hors de la fenêtre, et le menu « Job », bâti sur ces lignes, ne
 * le proposait même plus.
 *
 * @vitest-environment node
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { isHttpError } from '@sveltejs/kit';
import { createMockLocals } from '#tests/helpers/index.ts';

// Constructeur de requête factice : retient les filtres posés, rend `rows`.
interface Call {
	method: string;
	args: unknown[];
}
let calls: Call[] = [];
let rows: Array<Record<string, unknown>> = [];

function fakeQuery() {
	const builder: Record<string, unknown> = {};
	for (const method of ['select', 'gte', 'eq', 'order', 'limit', 'range']) {
		builder[method] = (...args: unknown[]) => {
			calls.push({ method, args });
			return builder;
		};
	}
	// oxlint-disable-next-line unicorn/no-thenable
	builder.then = (resolve: (value: unknown) => unknown) => resolve({ data: rows, error: null });
	return builder;
}

vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAdmin: vi.fn(async () => ({ supabase: { from: () => fakeQuery() } }))
}));

const { load } = await import('../+page.server');

function run(search: string) {
	return load({
		locals: createMockLocals(),
		url: new URL(`http://localhost/dashboard/admin/cron${search}`)
	} as never) as Promise<{
		jobNames: string[];
		filters: { job_name: string | null; status: string; period: string };
	}>;
}

function staleTradesRun(i: number) {
	return {
		id: `00000000-0000-4000-8000-${String(i).padStart(12, '0')}`,
		job_name: 'cleanup_stale_trades',
		status: 'success',
		started_at: '2026-12-18T10:50:00Z',
		completed_at: '2026-12-18T10:50:00Z',
		execution_time_ms: 0,
		error_message: null,
		metadata: null
	};
}

beforeEach(() => {
	calls = [];
	rows = [];
});

describe('chargement de la page admin des tâches planifiées', () => {
	it('filtre en base par tâche, statut et période', async () => {
		const before = Date.now();
		const data = await run('?job_name=cleanup_all&status=success&period=30d');

		expect(calls).toContainEqual({ method: 'eq', args: ['job_name', 'cleanup_all'] });
		expect(calls).toContainEqual({ method: 'eq', args: ['status', 'success'] });

		const gte = calls.find((c) => c.method === 'gte');
		const start = Date.parse(String(gte?.args[1]));
		const thirtyDays = 30 * 24 * 60 * 60 * 1000;
		expect(before - start).toBeGreaterThanOrEqual(thirtyDays - 1000);
		expect(before - start).toBeLessThan(thirtyDays + 60_000);

		expect(data.filters).toEqual({ job_name: 'cleanup_all', status: 'success', period: '30d' });
	});

	it('sans filtre, ne pose ni tâche ni statut et garde 7 jours', async () => {
		const data = await run('');

		expect(calls.filter((c) => c.method === 'eq')).toEqual([]);
		expect(data.filters).toEqual({ job_name: null, status: 'all', period: '7d' });
	});

	it('propose cleanup_all dans le menu même absent des passages chargés', async () => {
		rows = Array.from({ length: 50 }, (_, i) => staleTradesRun(i));
		const data = await run('');

		expect(data.jobNames).toContain('cleanup_all');
		expect(data.jobNames).toContain('cleanup_stale_trades');
	});

	it('filtre les passages « partial » et les compte avec les échecs (écart D51)', async () => {
		rows = [
			{ ...staleTradesRun(1), job_name: 'retention_cleanup', status: 'partial' },
			{ ...staleTradesRun(2), status: 'failed' },
			staleTradesRun(3)
		];
		const data = (await run('?status=partial')) as unknown as {
			stats: { failed_count: number; success_count: number };
		};

		expect(calls).toContainEqual({ method: 'eq', args: ['status', 'partial'] });
		expect(data.stats.failed_count).toBe(2);
		expect(data.stats.success_count).toBe(1);
	});

	it('refuse une période inconnue (400)', async () => {
		let outcome: unknown;
		try {
			await run('?period=1an');
		} catch (err) {
			outcome = err;
		}
		expect(isHttpError(outcome)).toBe(true);
		if (!isHttpError(outcome)) return;
		expect(outcome.status).toBe(400);
	});
});

describe('table des tâches de la page', () => {
	it('chaque chemin de déclenchement est accepté par la route de lancement', async () => {
		const { CRON_JOB_TRIGGER_PATHS } = await import('#lib/config/cron-jobs.ts');
		const { ALLOWED_JOB_PATHS } = await import('#lib/server/validation/cron.ts');
		const allowed: readonly string[] = ALLOWED_JOB_PATHS;
		for (const path of Object.values(CRON_JOB_TRIGGER_PATHS)) {
			expect(allowed).toContain(path);
		}
	});

	it('la conservation des signalements est déclenchable et planifiée chaque semaine', async () => {
		const { CRON_JOB_TRIGGER_PATHS } = await import('#lib/config/cron-jobs.ts');
		const { readFileSync } = await import('node:fs');
		const vercel = JSON.parse(readFileSync('vercel.json', 'utf8')) as {
			crons: { path: string; schedule: string }[];
		};
		expect(CRON_JOB_TRIGGER_PATHS.bug_reports_retention).toBe('/api/cron/bug-reports-retention');
		expect(vercel.crons).toContainEqual({
			path: '/api/cron/bug-reports-retention',
			schedule: '15 4 * * 0'
		});
	});
});

describe('isCronJobFailure', () => {
	it('compte failed, timeout et partial ; ni success ni running', async () => {
		const { isCronJobFailure } = await import('#lib/config/cron-jobs.ts');
		expect(['failed', 'timeout', 'partial'].map(isCronJobFailure)).toEqual([true, true, true]);
		expect(['success', 'running'].map(isCronJobFailure)).toEqual([false, false]);
	});
});
