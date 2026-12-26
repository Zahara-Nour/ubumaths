import { describe, it, expect, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { withTradePartnerNames } from '../trade-partner-names';

const LEA = '11111111-1111-4111-8111-111111111111';

function fakeClient(result: { data: unknown; error: unknown }) {
	const inFilter = vi.fn().mockResolvedValue(result);
	const from = vi.fn(() => ({ select: () => ({ in: inFilter }) }));
	return { client: { from } as unknown as SupabaseClient<Database>, from, inFilter };
}

const zoe = {
	data: [{ id: LEA, firstname: 'Zoé', lastname: 'Fictive', full_name: null }],
	error: null
};
const ligne = (reason: string | null, counterpart_id: string | null) => ({
	reason,
	counterpart_id
});

describe('withTradePartnerNames', () => {
	it.each([
		['Donné à un élève (échange #ab12)', 'Donné à Zoé Fictive (échange #ab12)'],
		['Reçu d’un élève (échange #ab12)', 'Reçu de Zoé Fictive (échange #ab12)'],
		['Carte donnée à un élève (échange #ab12)', 'Carte donnée à Zoé Fictive (échange #ab12)'],
		['Carte reçue d’un élève (échange #ab12)', 'Carte reçue de Zoé Fictive (échange #ab12)']
	])('%s', async (stored, shown) => {
		const { client } = fakeClient(zoe);
		const [row] = await withTradePartnerNames([ligne(stored, LEA)], 'reason', client);
		expect(row.reason).toBe(shown);
	});

	it('compte supprimé : « Élève supprimé », sans lecture de profil', async () => {
		const { client, from } = fakeClient(zoe);
		const [row] = await withTradePartnerNames(
			[ligne('Reçu d’un élève (échange #ab12)', null)],
			'reason',
			client
		);
		expect(row.reason).toBe('Reçu de Élève supprimé (échange #ab12)');
		expect(from).not.toHaveBeenCalled();
	});

	it('laisse les autres lignes, un texte vide et un ancien texte nommé', async () => {
		const { client, from } = fakeClient(zoe);
		const rows = [
			ligne('Victoire au démineur', null),
			ligne(null, null),
			ligne('Reçu de Tom Inventé (échange #ab12)', null)
		];
		expect(await withTradePartnerNames(rows, 'reason', client)).toEqual(rows);
		expect(from).not.toHaveBeenCalled();
	});

	it('profils illisibles : garde « un élève », ne dit pas « supprimé »', async () => {
		const { client } = fakeClient({ data: null, error: { message: 'panne' } });
		const [row] = await withTradePartnerNames(
			[ligne('Donné à un élève (échange #ab12)', LEA)],
			'reason',
			client
		);
		expect(row.reason).toBe('Donné à un élève (échange #ab12)');
	});

	it('un nom qui contient $& est rendu tel quel, et chaque compte est lu une fois', async () => {
		const { client, inFilter } = fakeClient({
			data: [{ id: LEA, firstname: '$&', lastname: null, full_name: null }],
			error: null
		});
		const l = ligne('Donné à un élève (échange #ab12)', LEA);
		const rows = await withTradePartnerNames([l, l], 'reason', client);
		expect(rows[1].reason).toBe('Donné à $& (échange #ab12)');
		expect(inFilter).toHaveBeenCalledExactlyOnceWith('id', [LEA]);
	});
});
