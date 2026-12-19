import { describe, expect, it } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { fetchPublicConstructionPages } from '../sitemap-constructions.ts';

// ============================================================================
// HELPERS
// ============================================================================

/** Faux client : seule la fonction `get_public_constructions` est appelée. */
function fakeClient(answer: () => Promise<unknown>) {
	const calls: string[] = [];
	const client = {
		rpc: (name: string) => {
			calls.push(name);
			return answer();
		},
		from: () => {
			throw new Error('la table ne doit pas être lue');
		}
	};
	return { client: client as unknown as SupabaseClient<Database>, calls };
}

// ============================================================================
// TESTS
// ============================================================================

describe('fetchPublicConstructionPages', () => {
	it('rend une page par construction publiée, datée de sa dernière modification', async () => {
		const { client, calls } = fakeClient(async () => ({
			data: [
				{
					id: '22222222-2222-4222-8222-222222222222',
					title: 'zz',
					description: null,
					created_at: '2026-10-24T10:00:00+00:00',
					updated_at: '2026-11-28T09:00:00+00:00'
				},
				{
					id: '33333333-3333-4333-8333-333333333333',
					title: 'zz',
					description: null,
					created_at: '2026-10-24T10:00:00+00:00',
					updated_at: null
				},
				{
					id: '44444444-4444-4444-8444-444444444444',
					title: 'zz',
					description: null,
					created_at: null,
					updated_at: null
				}
			],
			error: null
		}));
		expect(await fetchPublicConstructionPages(client)).toEqual([
			{ path: '/constructions/22222222-2222-4222-8222-222222222222', lastmod: '2026-11-28' },
			{ path: '/constructions/33333333-3333-4333-8333-333333333333', lastmod: '2026-10-24' },
			{ path: '/constructions/44444444-4444-4444-8444-444444444444' }
		]);
		expect(calls).toEqual(['get_public_constructions']);
	});

	it('une erreur de la base rend une liste vide', async () => {
		const { client } = fakeClient(async () => ({
			data: null,
			error: { code: '42883', message: 'fonction absente' }
		}));
		expect(await fetchPublicConstructionPages(client)).toEqual([]);
	});

	it('une exception rend une liste vide, jamais une 500', async () => {
		const { client } = fakeClient(async () => {
			throw new Error('réseau');
		});
		expect(await fetchPublicConstructionPages(client)).toEqual([]);
	});
});
