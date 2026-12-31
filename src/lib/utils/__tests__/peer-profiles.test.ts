import { describe, it, expect, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { fetchPeerProfiles, peerDisplayName } from '../peer-profiles';
import { fillPeerProfiles } from '#lib/server/marketplace/helpers.ts';

const LEA = {
	id: 'lea',
	firstname: 'Léa',
	lastname: 'Fictive',
	full_name: 'Léa Fictive',
	avatar_url: null,
	role: 'student'
};

function client(result: { data: unknown; error: unknown }) {
	const rpc = vi.fn().mockResolvedValue(result);
	return { rpc, supabase: { rpc } as unknown as SupabaseClient<Database> };
}

describe('fetchPeerProfiles', () => {
	it('ignore doublons et vides, et n’appelle rien sans identifiant', async () => {
		const { rpc, supabase } = client({ data: [LEA], error: null });
		expect(await fetchPeerProfiles(supabase, [null, undefined])).toEqual({ data: [], error: null });
		expect(rpc).not.toHaveBeenCalled();
		await fetchPeerProfiles(supabase, ['lea', null, 'lea']);
		expect(rpc).toHaveBeenCalledWith('get_peer_profiles', { p_user_ids: ['lea'] });
	});

	it('rend l’erreur, jamais une liste vide trompeuse', async () => {
		const panne = { message: 'panne' };
		const { supabase } = client({ data: null, error: panne });
		expect(await fetchPeerProfiles(supabase, ['lea'])).toEqual({ data: null, error: panne });
	});
});

describe('peerDisplayName', () => {
	it('prénom et nom, sinon le repli', () => {
		expect(peerDisplayName(LEA, 'Un élève')).toBe('Léa Fictive');
		expect(peerDisplayName({ firstname: 'Léa', lastname: null }, 'Un élève')).toBe('Léa');
		expect(peerDisplayName(undefined, 'Un élève')).toBe('Un élève');
	});
});

describe('fillPeerProfiles', () => {
	it('ne remplit que les fiches manquantes, sans rien rendre de plus que l’affichage', async () => {
		const { rpc, supabase } = client({ data: [LEA], error: null });
		const moi = { id: 'moi', firstname: 'Tom' };
		const [trade] = await fillPeerProfiles<Record<string, unknown>>(supabase, [
			{ initiator_id: 'moi', initiator: moi, partner_id: 'lea', partner: null }
		]);
		expect(rpc).toHaveBeenCalledWith('get_peer_profiles', { p_user_ids: ['lea'] });
		expect(trade.initiator).toBe(moi);
		expect(trade.partner).toEqual({
			id: 'lea',
			firstname: 'Léa',
			lastname: 'Fictive',
			avatar_url: null
		});
	});

	it('en panne, garde les lignes telles quelles', async () => {
		const { supabase } = client({ data: null, error: { message: 'panne' } });
		const lignes: Record<string, unknown>[] = [{ partner_id: 'lea', partner: null }];
		expect(await fillPeerProfiles(supabase, lignes)).toEqual(lignes);
	});
});
