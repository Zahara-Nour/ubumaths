/**
 * Cron des vacances officielles : jeton exigé, journal tenu, échec noté.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { GET, POST } from '../+server';
import { importNewHolidayYears } from '#lib/server/class-holidays.ts';
import { getEnv } from '#lib/server/env.ts';

vi.mock('#lib/server/env.ts', () => ({ getEnv: vi.fn() }));
vi.mock('#lib/server/class-holidays.ts', () => ({ importNewHolidayYears: vi.fn() }));

const rpc = vi.fn();
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({ rpc })
}));

const SECRET = 'test-secret-12345678901234567890';

function event(headers: Record<string, string>) {
	return {
		request: new Request('https://example.com/api/cron/vacances-cours-particuliers', { headers })
	} as never;
}

beforeEach(() => {
	vi.clearAllMocks();
	vi.mocked(getEnv).mockReturnValue({ CRON_SECRET: SECRET } as ReturnType<typeof getEnv>);
	rpc.mockResolvedValue({ data: 'run-1', error: null });
});

describe('api/cron/vacances-cours-particuliers', () => {
	it('sans jeton : 401, rien n’est repris', async () => {
		await expect(GET(event({ 'x-vercel-cron': '1' }))).rejects.toMatchObject({ status: 401 });
		expect(importNewHolidayYears).not.toHaveBeenCalled();
	});

	it.each([
		[0, 'success'],
		[1, 'failed']
	])('%i académie en échec : passage noté « %s »', async (failed, status) => {
		const report = { classes: 2, added: 1, failed };
		vi.mocked(importNewHolidayYears).mockResolvedValue(report);
		const response = await POST(event({ authorization: `Bearer ${SECRET}` }));
		expect(await response.json()).toEqual({ success: failed === 0, report });
		expect(rpc).toHaveBeenCalledWith(
			'complete_job_run',
			expect.objectContaining({ p_status: status, p_metadata: report })
		);
	});

	it('panne : 500 et passage noté en échec', async () => {
		vi.mocked(importNewHolidayYears).mockRejectedValue(new Error('boum'));
		await expect(GET(event({ authorization: `Bearer ${SECRET}` }))).rejects.toMatchObject({
			status: 500
		});
		expect(rpc).toHaveBeenCalledWith(
			'complete_job_run',
			expect.objectContaining({ p_status: 'failed', p_error_message: 'boum' })
		);
	});
});
