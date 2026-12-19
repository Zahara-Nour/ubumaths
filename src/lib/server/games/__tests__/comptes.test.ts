import { describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { ComptesRefus, enregistrerReussite } from '../comptes.ts';
import { grilleDe, type GrilleComptes, type Partie } from '#lib/games/comptes/comptes.ts';
import { casesRayees } from '#lib/ubumark/utils/rayer-answer.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const ELEVE = '00000000-0000-4000-8000-0000000000e1';
const ECOLE = '00000000-0000-4000-8000-0000000000c1';
/** Midi à Paris, le 19 décembre 2026 */
const MAINTENANT = new Date('2026-12-19T11:00:00Z');

// ============================================================================
// FONCTIONS
// ============================================================================

function solution(partie: Partie) {
	return casesRayees((grilleDe(partie) as GrilleComptes).rayees);
}

/** Faux client service : `record_game_reward` et l'écriture des Comptes du jour */
function faux(options: { premiere?: boolean; dejaReussi?: boolean; rpcErreur?: boolean } = {}) {
	const rpc = vi.fn(async () =>
		options.rpcErreur
			? { data: null, error: { message: 'panne' } }
			: {
					data: [
						{
							actual_reward: options.premiere === false ? 0 : 1,
							is_first_win: true,
							week_best_reward: 4
						}
					],
					error: null
				}
	);
	const select = vi.fn(async () => ({
		data: options.dejaReussi ? [] : [{ played_on: '2026-12-19' }],
		error: null
	}));
	const upsert = vi.fn(() => ({ select }));
	const from = vi.fn(() => ({ upsert }));
	return { client: { rpc, from } as unknown as SupabaseClient<Database>, rpc, from, upsert };
}

async function refus(promesse: Promise<unknown>) {
	try {
		await promesse;
	} catch (e) {
		return e instanceof ComptesRefus ? e.code : e;
	}
	return 'accepté';
}

// ============================================================================
// TESTS
// ============================================================================

describe('enregistrerReussite', () => {
	it('registre réussi : la gidouille du jour, avec la valeur du registre', async () => {
		const { client, rpc, from } = faux();
		const partie: Partie = { kind: 'registre', numero: 7 };
		const r = await enregistrerReussite(
			{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
			{ partie, rayees: solution(partie) }
		);
		expect(r).toEqual({ recompense: 'versee', compte_du_jour_nouveau: null });
		expect(rpc).toHaveBeenCalledWith(
			'record_game_reward',
			expect.objectContaining({
				p_student_id: ELEVE,
				p_game_type: 'comptes',
				p_theoretical_reward: 4,
				p_school_id: ECOLE
			})
		);
		expect(from).not.toHaveBeenCalled();
	});

	it('Compte du jour réussi : enregistré une fois, gidouille versée', async () => {
		const { client, upsert } = faux();
		const partie: Partie = { kind: 'jour', date: '2026-12-19' };
		const r = await enregistrerReussite(
			{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
			{ partie, rayees: solution(partie) }
		);
		expect(r).toEqual({ recompense: 'versee', compte_du_jour_nouveau: true });
		expect(upsert).toHaveBeenCalledWith(
			{ student_id: ELEVE, played_on: '2026-12-19' },
			{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
		);
	});

	it('Compte du jour déjà réussi : rien de nouveau', async () => {
		const { client } = faux({ dejaReussi: true, premiere: false });
		const partie: Partie = { kind: 'jour', date: '2026-12-19' };
		const r = await enregistrerReussite(
			{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
			{ partie, rayees: solution(partie) }
		);
		expect(r).toEqual({ recompense: 'deja_gagnee', compte_du_jour_nouveau: false });
	});

	it('Compte d’hier rendu après minuit : refusé, rien d’écrit', async () => {
		const { client, rpc, from } = faux();
		const partie: Partie = { kind: 'jour', date: '2026-12-18' };
		const code = await refus(
			enregistrerReussite(
				{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
				{ partie, rayees: solution(partie) }
			)
		);
		expect(code).toBe('compte_perime');
		expect(rpc).not.toHaveBeenCalled();
		expect(from).not.toHaveBeenCalled();
	});

	it('grille fausse : refusée, rien versé', async () => {
		const { client, rpc } = faux();
		const partie: Partie = { kind: 'registre', numero: 1 };
		const code = await refus(
			enregistrerReussite(
				{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
				{ partie, rayees: solution(partie).slice(1) }
			)
		);
		expect(code).toBe('grille_fausse');
		expect(rpc).not.toHaveBeenCalled();
	});

	it('grille inconnue (date impossible) : refusée', async () => {
		const { client } = faux();
		const code = await refus(
			enregistrerReussite(
				{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
				{ partie: { kind: 'jour', date: '2026-02-30' }, rayees: [{ ligne: 1, col: 1 }] }
			)
		);
		expect(code).toBe('grille_inconnue');
	});

	it('élève sans école : rien versé (pas de fuseau pour compter le jour)', async () => {
		const { client, rpc } = faux();
		const partie: Partie = { kind: 'registre', numero: 1 };
		const r = await enregistrerReussite(
			{ service: client, studentId: ELEVE, schoolId: null, maintenant: MAINTENANT },
			{ partie, rayees: solution(partie) }
		);
		expect(r.recompense).toBe('sans_ecole');
		expect(rpc).not.toHaveBeenCalled();
	});

	it('récompense en panne : la réussite reste, gidouille non enregistrée', async () => {
		const { client } = faux({ rpcErreur: true });
		const partie: Partie = { kind: 'registre', numero: 1 };
		const r = await enregistrerReussite(
			{ service: client, studentId: ELEVE, schoolId: ECOLE, maintenant: MAINTENANT },
			{ partie, rayees: solution(partie) }
		);
		expect(r.recompense).toBe('echec');
	});
});
