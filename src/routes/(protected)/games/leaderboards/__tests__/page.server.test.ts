/**
 * Classements 2048, Mathémo et Démineur : fermés à un élève sans consentement parental valide
 * (décision de David, 2026-12-27). Rien n'est lu, donc aucun prénom ne part au navigateur.
 */
import { describe, expect, it, vi } from 'vitest';
import { load } from '../+page.server.ts';

const LIGNE = { rank: 1, user_id: 'u1', firstname: 'Élève fictif', is_me: false };
const SANS_CONSENTEMENT = {
	role: 'student',
	consent_required: true,
	consent_granted_at: null,
	consent_grace_period_ends: null
};

async function charger(profile: Record<string, unknown> | null, requete = 'game=minesweeper') {
	const rpc = vi.fn(async (_nom: string, _args: unknown) => ({ data: [LIGNE], error: null }));
	const data = await load({
		url: new URL(`http://localhost/games/leaderboards?${requete}`),
		locals: { supabase: { rpc }, profile },
		parent: async () => ({})
	} as unknown as Parameters<typeof load>[0]);
	return { data, rpc };
}

describe('Classements des jeux : chargement', () => {
	it.each<[string, Record<string, unknown> | null]>([
		['sans consentement', SANS_CONSENTEMENT],
		[
			'délai de grâce dépassé',
			{ ...SANS_CONSENTEMENT, consent_grace_period_ends: '2020-01-01T00:00:00Z' }
		],
		['profil illisible', null]
	])('%s : rien n’est lu', async (_nom, profile) => {
		const { data, rpc } = await charger(profile);
		expect(data).toMatchObject({ consentRequired: true, rows: [], minesweeperDetail: null });
		expect(rpc).not.toHaveBeenCalled();
	});

	it.each([
		['consentement donné', { ...SANS_CONSENTEMENT, consent_granted_at: '2026-09-01T00:00:00Z' }],
		['consentement non requis', { ...SANS_CONSENTEMENT, consent_required: false }],
		['prof', { ...SANS_CONSENTEMENT, role: 'teacher' }]
	])('%s : les deux classements du démineur', async (_nom, profile) => {
		const { data, rpc } = await charger(profile);
		expect(data).toMatchObject({
			consentRequired: false,
			rows: [LIGNE],
			minesweeperDetail: [LIGNE]
		});
		expect(rpc.mock.calls.map(([nom]) => nom)).toEqual([
			'game_leaderboard',
			'minesweeper_scoped_leaderboard'
		]);
	});
});
