/**
 * Statistiques du démineur : sans consentement parental valide, l'élève garde ses statistiques
 * mais ne reçoit pas le classement de l'école (décision de David, 2026-12-27)
 */
import { describe, expect, it, vi } from 'vitest';
import { load } from '../+page.server.ts';

const ELEVE = '00000000-0000-4000-8000-0000000000e1';
const MOI = {
	rank: 1,
	user_id: ELEVE,
	firstname: 'Élève fictif',
	avg_top_10: 50,
	top_games_count: 10,
	is_me: true,
	is_teacher: false
};
const PARTIE = {
	id: 'g1',
	difficulty: 'beginner',
	time_seconds: 60,
	status: 'won',
	created_at: '2026-12-01T10:00:00Z',
	gidouilles_awarded: 0,
	points_earned: 10
};
const SANS_CONSENTEMENT = {
	role: 'student',
	consent_required: true,
	consent_granted_at: null,
	consent_grace_period_ends: null
};

/** Requête PostgREST factice : tous les filtres se chaînent, l'attente rend `data` */
function requete(data: unknown) {
	const reponse = Promise.resolve({ data, error: null });
	const chaine: object = new Proxy(reponse, {
		get: (cible, nom) =>
			nom === 'then'
				? cible.then.bind(cible)
				: nom === 'single'
					? () => requete(null)
					: () => chaine
	});
	return chaine;
}

async function charger(profile: Record<string, unknown>) {
	const rpc = vi.fn(async () => ({ data: [MOI], error: null }));
	const from = (table: string) => requete(table === 'minesweeper_games' ? [PARTIE] : []);
	const locals = { user: { id: ELEVE }, profile, supabase: { rpc, from } };
	const data = await load({ locals } as unknown as Parameters<typeof load>[0]);
	return { data: data!, rpc };
}

describe('Statistiques du démineur : chargement', () => {
	it('sans consentement : ses statistiques, pas le classement', async () => {
		const { data, rpc } = await charger(SANS_CONSENTEMENT);
		expect(rpc).not.toHaveBeenCalled();
		expect(data).toMatchObject({ consentRequired: true, leaderboard: [], leaderboardRank: null });
		expect(data).toMatchObject({
			statistics: expect.arrayContaining([
				expect.objectContaining({ difficulty: 'beginner', gamesWon: 1 })
			])
		});
	});

	it('avec consentement : ses statistiques et le classement', async () => {
		const { data } = await charger({
			...SANS_CONSENTEMENT,
			consent_granted_at: '2026-09-01T00:00:00Z'
		});
		expect(data).toMatchObject({
			consentRequired: false,
			leaderboardRank: 1,
			leaderboard: [{ student_id: ELEVE }]
		});
	});
});
