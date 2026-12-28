/**
 * Classement d'un tournoi : fermé à un élève sans consentement parental valide (décision de David,
 * 2026-12-28). Le classement n'est pas lu, donc aucun prénom ne part au navigateur.
 */
import { describe, expect, it, vi } from 'vitest';

const session = vi.hoisted(() => ({ profile: {} as Record<string, unknown> }));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: async () => ({ user: { id: ELEVE }, profile: session.profile })
}));

import { GET } from '../+server.ts';

const ELEVE = '00000000-0000-4000-8000-0000000000e1';
const TOURNOI = '00000000-0000-4000-8000-0000000000a1';
const LIGNE = {
	tournament_id: TOURNOI,
	student_id: ELEVE,
	firstname: 'Élève fictif',
	lastname: null,
	games_won: 1,
	average_score: 100,
	average_3bvs: 0.5,
	position: 1
};
const SANS_CONSENTEMENT = {
	role: 'student',
	consent_required: true,
	consent_granted_at: null,
	consent_grace_period_ends: null
};

/** Requête PostgREST factice : tous les filtres se chaînent, l'attente rend `data` */
function requete(data: unknown): object {
	const reponse = Promise.resolve({ data, count: 1, error: null });
	const chaine: object = new Proxy(reponse, {
		get: (cible, nom) => (nom === 'then' ? cible.then.bind(cible) : () => chaine)
	});
	return chaine;
}

async function appeler(profile: Record<string, unknown>) {
	session.profile = profile;
	const from = vi.fn((table: string) =>
		requete(
			table === 'minesweeper_tournaments' ? { id: TOURNOI, name: 'zz', status: 'active' } : [LIGNE]
		)
	);
	const reponse = await GET({
		params: { id: TOURNOI },
		url: new URL('http://localhost/api'),
		locals: { supabase: { from } }
	} as unknown as Parameters<typeof GET>[0]);
	return { corps: await reponse.json(), tables: from.mock.calls.map(([t]) => t) };
}

describe('Classement d’un tournoi : route', () => {
	it('sans consentement : le tournoi, pas le classement', async () => {
		const { corps, tables } = await appeler(SANS_CONSENTEMENT);
		expect(corps).toEqual({
			consentRequired: true,
			tournament: { id: TOURNOI, name: 'zz', status: 'active' },
			standings: [],
			user_standing: null,
			total_participants: 0
		});
		expect(tables).toEqual(['minesweeper_tournaments']);
	});

	it.each([
		['consentement donné', { ...SANS_CONSENTEMENT, consent_granted_at: '2026-09-01T00:00:00Z' }],
		['prof', { ...SANS_CONSENTEMENT, role: 'teacher' }]
	])('%s : le classement', async (_nom, profile) => {
		const { corps } = await appeler(profile);
		expect(corps).toMatchObject({
			consentRequired: false,
			standings: [LIGNE],
			user_standing: { position: 1 }
		});
	});
});
