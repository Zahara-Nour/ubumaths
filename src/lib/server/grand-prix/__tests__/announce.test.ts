import { describe, it, expect, vi } from 'vitest';
import { createRaceAnnouncer } from '../announce';

describe('Grand Prix : annonces', () => {
	it('diffuse sur le canal PRIVÉ de la course, avec la clé service', async () => {
		const fetcher = vi.fn(async () => new Response(null, { status: 202 }));
		const announce = createRaceAnnouncer({
			url: 'http://supabase.test',
			serviceKey: 'cle-service',
			fetcher
		});
		await announce('race-1', 'strides', { teamIndex: 1, strides: 18 });

		expect(fetcher).toHaveBeenCalledTimes(1);
		const [url, init] = fetcher.mock.calls[0] as unknown as [string, RequestInit];
		expect(url).toBe('http://supabase.test/realtime/v1/api/broadcast');
		expect((init.headers as Record<string, string>).Authorization).toBe('Bearer cle-service');
		expect(JSON.parse(String(init.body))).toEqual({
			messages: [
				{
					topic: 'grand-prix:race-1',
					event: 'strides',
					payload: { teamIndex: 1, strides: 18 },
					private: true
				}
			]
		});
	});

	it('ne lève jamais : une annonce perdue ne casse pas la course', async () => {
		const enPanne = createRaceAnnouncer({
			url: 'http://supabase.test',
			serviceKey: 'cle',
			fetcher: vi.fn(async () => {
				throw new Error('réseau');
			})
		});
		await expect(enPanne('r', 'abandoned', {})).resolves.toBeUndefined();

		const refusee = createRaceAnnouncer({
			url: 'http://supabase.test',
			serviceKey: 'cle',
			fetcher: vi.fn(async () => new Response('non', { status: 403 }))
		});
		await expect(refusee('r', 'abandoned', {})).resolves.toBeUndefined();
	});
});
