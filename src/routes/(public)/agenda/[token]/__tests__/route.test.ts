/**
 * Abonnement d'agenda : jeton faux → même 404 ; panne → jamais un agenda vide
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';

const readCalendar = vi.fn();
vi.mock('#lib/server/lesson-calendar.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/server/lesson-calendar.ts')>()),
	readCalendarByToken: (...a: unknown[]) => readCalendar(...a)
}));
const rateLimit = vi.fn();
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({
	rateLimit: (...a: unknown[]) => rateLimit(...a)
}));

const { GET } = await import('../+server');

const call = (token: string) =>
	GET({
		params: { token },
		getClientAddress: () => '198.51.100.7'
	} as unknown as Parameters<typeof GET>[0]);

const TOKEN = 'A'.repeat(43);

beforeEach(() => vi.resetAllMocks());

describe('GET /agenda/[token]', () => {
	it('jeton mal formé : 404, sans lire la base', async () => {
		await expect(call('court')).rejects.toMatchObject({ status: 404 });
		expect(readCalendar).not.toHaveBeenCalled();
	});

	it('lien inconnu ou remplacé : le même 404', async () => {
		readCalendar.mockResolvedValue(null);
		const [malformed, unknown] = await Promise.all(
			['court', TOKEN].map((token) => Promise.resolve(call(token)).catch((e: unknown) => e))
		);
		expect(unknown).toEqual(malformed);
		expect(rateLimit).toHaveBeenCalledTimes(1);
	});

	it('panne : une erreur, pas un agenda vide', async () => {
		readCalendar.mockRejectedValue(new Error('panne'));
		await expect(call(TOKEN)).rejects.toThrow('panne');
	});

	it('bon lien : un agenda, ni en cache ni indexé', async () => {
		readCalendar.mockResolvedValue([]);
		const response = await call(TOKEN);
		expect(response.headers.get('Content-Type')).toBe('text/calendar; charset=utf-8');
		expect(response.headers.get('Cache-Control')).toBe('private, no-store');
		expect(response.headers.get('X-Robots-Tag')).toContain('noindex');
		expect(await response.text()).toContain('BEGIN:VCALENDAR');
	});
});
