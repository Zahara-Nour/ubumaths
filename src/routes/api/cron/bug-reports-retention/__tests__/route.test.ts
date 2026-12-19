/**
 * Route du cron « conservation des signalements » (écart D48) : jeton exigé, journal tenu,
 * passage « partial » quand une partie des signalements résiste.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { GET, POST } from '../+server';
import { purgeExpiredBugReports } from '#lib/server/bug-reports-retention.ts';
import { getEnv } from '#lib/server/env.ts';

vi.mock('#lib/server/env.ts', () => ({ getEnv: vi.fn() }));
vi.mock('#lib/server/bug-reports-retention.ts', () => ({ purgeExpiredBugReports: vi.fn() }));

const logError = vi.hoisted(() => vi.fn());
vi.mock('#lib/utils/logger.ts', () => ({
	createServerLogger: () => ({ error: logError, warn: vi.fn(), info: vi.fn(), debug: vi.fn() })
}));

const rpc = vi.fn();
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({ rpc })
}));

const SECRET = 'test-secret-12345678901234567890';

function event(headers: Record<string, string>) {
	return {
		request: new Request('https://example.com/api/cron/bug-reports-retention', { headers })
	} as never;
}

function autorise() {
	return event({ authorization: `Bearer ${SECRET}` });
}

beforeEach(() => {
	vi.clearAllMocks();
	vi.mocked(getEnv).mockReturnValue({ CRON_SECRET: SECRET } as ReturnType<typeof getEnv>);
	rpc.mockResolvedValue({ data: 'run-1', error: null });
});

describe('api/cron/bug-reports-retention', () => {
	it('sans jeton : 401, rien n’est effacé', async () => {
		await expect(GET(event({ 'x-vercel-cron': '1' }))).rejects.toMatchObject({ status: 401 });
		expect(purgeExpiredBugReports).not.toHaveBeenCalled();
	});

	it('avec le jeton, GET (cron Vercel) et POST (admin) lancent la purge, journal « success »', async () => {
		vi.mocked(purgeExpiredBugReports).mockResolvedValue({ listed: 2, deleted: 2, failed: 0 });

		for (const handler of [GET, POST]) {
			const response = await handler(autorise());
			expect(await response.json()).toEqual({
				success: true,
				status: 'success',
				listed: 2,
				deleted: 2,
				failed: 0
			});
		}
		expect(rpc).toHaveBeenCalledWith('start_job_run', { p_job_name: 'bug_reports_retention' });
		expect(rpc).toHaveBeenCalledWith(
			'complete_job_run',
			expect.objectContaining({ p_run_id: 'run-1', p_status: 'success' })
		);
	});

	it('une partie qui résiste : journal « partial », avec un message', async () => {
		vi.mocked(purgeExpiredBugReports).mockResolvedValue({ listed: 3, deleted: 2, failed: 1 });

		const response = await GET(autorise());

		expect(await response.json()).toMatchObject({ success: false, status: 'partial' });
		expect(rpc).toHaveBeenCalledWith(
			'complete_job_run',
			expect.objectContaining({
				p_status: 'partial',
				p_error_message: expect.stringContaining('1 signalement')
			})
		);
	});

	it('tout résiste : journal « failed »', async () => {
		vi.mocked(purgeExpiredBugReports).mockResolvedValue({ listed: 2, deleted: 0, failed: 2 });

		const response = await GET(autorise());

		expect(await response.json()).toMatchObject({ success: false, status: 'failed' });
		expect(rpc).toHaveBeenCalledWith(
			'complete_job_run',
			expect.objectContaining({ p_status: 'failed' })
		);
	});

	it('un journal non fermé est consigné, sans changer la réponse', async () => {
		vi.mocked(purgeExpiredBugReports).mockResolvedValue({ listed: 1, deleted: 1, failed: 0 });
		rpc.mockImplementation(async (name: string) =>
			name === 'complete_job_run'
				? { data: null, error: { message: 'panne du journal' } }
				: { data: 'run-1', error: null }
		);

		const response = await GET(autorise());

		expect(await response.json()).toMatchObject({ success: true, status: 'success' });
		expect(logError).toHaveBeenCalledWith(
			expect.stringContaining('Journal de la tâche non fermé'),
			expect.objectContaining({ message: 'panne du journal' })
		);
	});

	it('une panne de lecture rend 500 et ferme le journal en échec', async () => {
		vi.mocked(purgeExpiredBugReports).mockRejectedValue(new Error('panne'));

		await expect(GET(autorise())).rejects.toMatchObject({ status: 500 });
		expect(rpc).toHaveBeenCalledWith(
			'complete_job_run',
			expect.objectContaining({ p_status: 'failed', p_error_message: 'panne' })
		);
	});
});
