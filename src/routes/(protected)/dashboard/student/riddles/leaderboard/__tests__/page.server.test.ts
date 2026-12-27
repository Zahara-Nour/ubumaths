/**
 * Classement des énigmes : fermé à un élève sans consentement parental valide
 * (décision de David, 2026-12-27). Rien n'est lu, donc aucun prénom ne part au navigateur.
 */
import { describe, expect, it, vi } from 'vitest';
import { load } from '../+page.server.ts';

const ELEVE = '00000000-0000-4000-8000-0000000000e1';
const LIGNE = {
	rank: 1,
	student_id: ELEVE,
	firstname: 'Élève fictif',
	riddles_gidouilles: 10,
	riddles_completed: 1,
	is_me: true
};
const SANS_CONSENTEMENT = {
	role: 'student',
	consent_required: true,
	consent_granted_at: null,
	consent_grace_period_ends: null
};

async function charger(profile: Record<string, unknown> | null) {
	const rpc = vi.fn(async () => ({ data: [LIGNE], error: null }));
	const locals = {
		supabase: { rpc },
		profile,
		safeGetSession: async () => ({ user: { id: ELEVE }, session: {} })
	};
	const data = await load({ locals } as unknown as Parameters<typeof load>[0]);
	return { data, rpc };
}

describe('Classement des énigmes : chargement', () => {
	it.each<[string, Record<string, unknown> | null]>([
		['sans consentement', SANS_CONSENTEMENT],
		[
			'délai de grâce dépassé',
			{ ...SANS_CONSENTEMENT, consent_grace_period_ends: '2020-01-01T00:00:00Z' }
		],
		['profil illisible', null]
	])('%s : rien n’est lu', async (_nom, profile) => {
		const { data, rpc } = await charger(profile);
		expect(data).toEqual({ consentRequired: true, leaderboard: [], currentUserRank: null });
		expect(rpc).not.toHaveBeenCalled();
	});

	it.each([
		['consentement donné', { ...SANS_CONSENTEMENT, consent_granted_at: '2026-09-01T00:00:00Z' }],
		['consentement non requis', { ...SANS_CONSENTEMENT, consent_required: false }],
		[
			'délai de grâce en cours',
			{ ...SANS_CONSENTEMENT, consent_grace_period_ends: '2999-01-01T00:00:00Z' }
		],
		['prof', { ...SANS_CONSENTEMENT, role: 'teacher' }]
	])('%s : le classement, sans identifiant', async (_nom, profile) => {
		const { data } = await charger(profile);
		const { student_id: _id, ...sansIdentifiant } = LIGNE;
		expect(data).toEqual({
			consentRequired: false,
			leaderboard: [sansIdentifiant],
			currentUserRank: 1
		});
	});
});
