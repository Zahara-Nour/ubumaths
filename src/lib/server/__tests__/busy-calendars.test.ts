/** Lecture d'un lien « Calendrier public » d'iCloud : adresse, redirections, limites (S6). */
import { describe, expect, it, vi } from 'vitest';
import { fetchCalendar, publicCalendarUrl } from '../busy-calendars.ts';

const LINK = 'https://p52-caldav.icloud.com/published/2/exemple';

describe('publicCalendarUrl', () => {
	it('accepte le lien d’iCloud, `webcal://` compris', () => {
		expect(publicCalendarUrl(` webcal://p52-caldav.icloud.com/published/2/exemple `)).toBe(LINK);
		expect(publicCalendarUrl(LINK)).toBe(LINK);
	});

	it.each([
		'',
		'bonjour',
		'http://p52-caldav.icloud.com/published/2/a',
		'https://www.icloud.com/calendar',
		'https://p52-caldav.icloud.com/autre/2/a',
		'https://exemple.fr/published/2/a',
		'https://p52-caldav.icloud.com.exemple.fr/published/2/a',
		'https://p52-caldav.icloud.com@exemple.fr/published/2/a', // garde-donnees:ok (adresse inventée)
		'https://moi:mdp@p52-caldav.icloud.com/published/2/a', // garde-donnees:ok (adresse inventée)
		'https://p52-caldav.icloud.com:8080/published/2/a',
		'https://p52-caldav.icloud.com/published/../interne',
		'https://127.0.0.1/published/2/a'
	])('refuse %s', (text) => {
		expect(publicCalendarUrl(text)).toBeNull();
	});
});

describe('fetchCalendar', () => {
	const redirect = (location: string) => new Response(null, { status: 302, headers: { location } });

	it('suit une redirection restée chez iCloud', async () => {
		const fetcher = vi
			.fn<typeof fetch>()
			.mockResolvedValueOnce(redirect('https://p07-caldav.icloud.com/published/2/exemple'))
			.mockResolvedValueOnce(new Response('BEGIN:VCALENDAR'));
		expect(await fetchCalendar(LINK, fetcher)).toBe('BEGIN:VCALENDAR');
		expect(fetcher.mock.calls[1][0]).toBe('https://p07-caldav.icloud.com/published/2/exemple');
		expect(fetcher.mock.calls[0][1]?.redirect).toBe('manual');
	});

	it.each(['https://exemple.fr/a', 'http://p07-caldav.icloud.com/a', 'http://127.0.0.1/'])(
		'ne suit pas une redirection vers %s',
		async (location) => {
			const fetcher = vi.fn<typeof fetch>().mockResolvedValue(redirect(location));
			await expect(fetchCalendar(LINK, fetcher)).rejects.toThrow();
			expect(fetcher).toHaveBeenCalledTimes(1);
		}
	);

	it('s’arrête : redirections sans fin, refus, réponse trop lourde', async () => {
		const loop = vi.fn<typeof fetch>().mockImplementation(async () => redirect(LINK));
		await expect(fetchCalendar(LINK, loop)).rejects.toThrow();
		expect(loop.mock.calls.length).toBeLessThanOrEqual(4);

		const gone = vi.fn<typeof fetch>().mockResolvedValue(new Response('', { status: 404 }));
		await expect(fetchCalendar(LINK, gone)).rejects.toThrow();

		const heavy = vi
			.fn<typeof fetch>()
			.mockResolvedValue(new Response(new Uint8Array(6 * 1024 * 1024)));
		await expect(fetchCalendar(LINK, heavy)).rejects.toThrow();
	});

	it('l’erreur ne porte jamais l’adresse', async () => {
		const fetcher = vi.fn<typeof fetch>().mockRejectedValue(new TypeError(`échec ${LINK}`));
		const error = await fetchCalendar(LINK, fetcher).catch((e: Error) => e);
		expect(String(error)).not.toContain('icloud');
		expect((error as Error).cause).toBeUndefined();
	});
});
