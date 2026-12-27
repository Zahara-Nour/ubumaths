/** GET /api/teacher/busy-day : professeur seulement, date vérifiée, jamais en cache (S6). */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const { requireRoles, loadBusyDay } = vi.hoisted(() => ({
	requireRoles: vi.fn(),
	loadBusyDay: vi.fn()
}));
vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles }));
vi.mock('#lib/server/busy-calendars.ts', () => ({ loadBusyDay }));

import { GET } from '../+server.ts';

const DAY = { lessons: [], busy: [], allDay: 0, unavailable: [] };

function call(query: string) {
	const event = { locals: { supabase: {} }, url: new URL(`http://localhost/x${query}`) };
	return GET(event as unknown as Parameters<typeof GET>[0]);
}

beforeEach(() => {
	vi.clearAllMocks();
	requireRoles.mockResolvedValue({ user: { id: 'prof' } });
	loadBusyDay.mockResolvedValue(DAY);
});

describe('GET /api/teacher/busy-day', () => {
	it('lit la journée du compte connecté, sans cache', async () => {
		const response = await call('?date=2027-01-13&teacherId=autre');
		expect(await response.json()).toEqual(DAY);
		expect(response.headers.get('cache-control')).toBe('private, no-store');
		expect(loadBusyDay).toHaveBeenCalledWith(expect.anything(), 'prof', '2027-01-13');
		expect(requireRoles).toHaveBeenCalledWith(expect.anything(), ['teacher', 'admin']);
	});

	it.each(['', '?date=', '?date=2027-02-30', '?date=demain'])(
		'date refusée : « %s »',
		async (q) => {
			await expect(call(q)).rejects.toMatchObject({ status: 400 });
			expect(loadBusyDay).not.toHaveBeenCalled();
		}
	);

	it('élève ou visiteur : rien n’est lu', async () => {
		requireRoles.mockRejectedValue({ status: 403 });
		await expect(call('?date=2027-01-13')).rejects.toMatchObject({ status: 403 });
		expect(loadBusyDay).not.toHaveBeenCalled();
	});

	it('panne : erreur, jamais une journée vide', async () => {
		loadBusyDay.mockRejectedValue(new Error('panne'));
		await expect(call('?date=2027-01-13')).rejects.toMatchObject({ status: 500 });
	});
});
