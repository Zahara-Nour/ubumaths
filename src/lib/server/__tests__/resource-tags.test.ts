/**
 * `syncResourceTags` : un échec se voit, et n'efface rien (L251).
 *
 * Faux client en mémoire : les liens d'UNE ressource, pour affirmer ce qui
 * reste en base et non les appels faits.
 *
 * @vitest-environment node
 */
import { describe, it, expect } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { syncResourceTags } from '#lib/server/resource-tags.ts';

const RESOURCE_ID = '00000000-0000-4000-8000-000000000001';
const RPC_ERROR = { message: 'panne', code: '57014', details: '', hint: '' };

/** Catalogue simulé : le tag « x » a l'identifiant « id-x ». */
function fakeClient(initialLinks: string[], { rpcFails = false } = {}) {
	let links = [...initialLinks];

	const client = {
		rpc: async (_name: string, { p_names }: { p_names: string[] }) =>
			rpcFails
				? { data: null, error: RPC_ERROR }
				: { data: p_names.map((name) => ({ id: `id-${name}`, name })), error: null },
		from: () => ({
			delete: () => ({
				eq: () => ({
					eq: async () => {
						links = [];
						return { error: null };
					}
				})
			}),
			upsert: async (rows: { tag_id: string }[]) => {
				links.push(...rows.map((row) => row.tag_id));
				return { error: null };
			}
		})
	} as unknown as SupabaseClient<Database>;

	return { client, links: () => links };
}

describe('syncResourceTags', () => {
	it('remplace les tags de la ressource', async () => {
		const fake = fakeClient(['id-ancien']);
		await syncResourceTags(fake.client, 'exercise', RESOURCE_ID, ['suites', 'limites']);
		expect(fake.links()).toEqual(['id-suites', 'id-limites']);
	});

	it('une liste vide efface les tags', async () => {
		const fake = fakeClient(['id-ancien']);
		await syncResourceTags(fake.client, 'exercise', RESOURCE_ID, []);
		expect(fake.links()).toEqual([]);
	});

	it('resolve_tag_ids en échec : erreur levée, tags en place gardés', async () => {
		const fake = fakeClient(['id-ancien'], { rpcFails: true });
		const outcome = await syncResourceTags(fake.client, 'exercise', RESOURCE_ID, ['suites']).then(
			() => 'réussi',
			(error: unknown) => error
		);
		expect({ outcome, links: fake.links() }).toEqual({
			outcome: RPC_ERROR,
			links: ['id-ancien']
		});
	});
});
