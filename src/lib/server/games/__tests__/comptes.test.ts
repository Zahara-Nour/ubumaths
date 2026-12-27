import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { ComptesRefus, rendreGrille } from '../comptes.ts';
import { MODELES_RAYER, modeleDeGrille } from '../comptes-modele.ts';
import { grilleDe, type GrilleComptes, type Partie } from '#lib/games/comptes/comptes.ts';
import { casesRayees } from '#lib/ubumark/utils/rayer-answer.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';

vi.mock('#lib/server/skill-attempts/record-attempt.ts', () => ({ recordStudentAttempt: vi.fn() }));
const enregistrer = vi.mocked(recordStudentAttempt);

beforeEach(() => {
	enregistrer.mockReset();
	enregistrer.mockResolvedValue({ ok: true, pointIds: [] });
});

// ============================================================================
// CONSTANTES
// ============================================================================

const ELEVE = '00000000-0000-4000-8000-0000000000e1';
const ECOLE = '00000000-0000-4000-8000-0000000000c1';
/** Client de l'élève : reconnu à l'appel, jamais interrogé ici */
const CLIENT_ELEVE = { eleve: true } as unknown as SupabaseClient<Database>;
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

describe('rendreGrille', () => {
	it('registre réussi : la gidouille du jour, avec la valeur du registre', async () => {
		const { client, rpc, from } = faux();
		const partie: Partie = { kind: 'registre', numero: 7 };
		const r = await rendreGrille(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				studentId: ELEVE,
				schoolId: ECOLE,
				maintenant: MAINTENANT
			},
			{ partie, rayees: solution(partie), renvoi: false }
		);
		expect(r).toEqual({ juste: true, recompense: 'versee', compte_du_jour_nouveau: null });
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
		const r = await rendreGrille(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				studentId: ELEVE,
				schoolId: ECOLE,
				maintenant: MAINTENANT
			},
			{ partie, rayees: solution(partie), renvoi: false }
		);
		expect(r).toEqual({ juste: true, recompense: 'versee', compte_du_jour_nouveau: true });
		expect(upsert).toHaveBeenCalledWith(
			{ student_id: ELEVE, played_on: '2026-12-19' },
			{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
		);
	});

	it('Compte du jour déjà réussi : rien de nouveau', async () => {
		const { client } = faux({ dejaReussi: true, premiere: false });
		const partie: Partie = { kind: 'jour', date: '2026-12-19' };
		const r = await rendreGrille(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				studentId: ELEVE,
				schoolId: ECOLE,
				maintenant: MAINTENANT
			},
			{ partie, rayees: solution(partie), renvoi: false }
		);
		expect(r).toEqual({ juste: true, recompense: 'deja_gagnee', compte_du_jour_nouveau: false });
	});

	it('Compte d’hier rendu après minuit : refusé, rien d’écrit', async () => {
		const { client, rpc, from } = faux();
		const partie: Partie = { kind: 'jour', date: '2026-12-18' };
		const code = await refus(
			rendreGrille(
				{
					service: client,
					eleve: CLIENT_ELEVE,
					studentId: ELEVE,
					schoolId: ECOLE,
					maintenant: MAINTENANT
				},
				{ partie, rayees: solution(partie), renvoi: false }
			)
		);
		expect(code).toBe('compte_perime');
		expect(rpc).not.toHaveBeenCalled();
		expect(from).not.toHaveBeenCalled();
	});

	it('grille fausse : acceptée comme réponse, rien versé', async () => {
		const { client, rpc, from } = faux();
		const partie: Partie = { kind: 'jour', date: '2026-12-19' };
		const r = await rendreGrille(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				studentId: ELEVE,
				schoolId: ECOLE,
				maintenant: MAINTENANT
			},
			{ partie, rayees: solution(partie).slice(1), renvoi: false }
		);
		expect(r).toEqual({ juste: false, recompense: null, compte_du_jour_nouveau: null });
		expect(rpc).not.toHaveBeenCalled();
		expect(from).not.toHaveBeenCalled();
	});

	it('grille inconnue (date impossible) : refusée', async () => {
		const { client } = faux();
		const code = await refus(
			rendreGrille(
				{
					service: client,
					eleve: CLIENT_ELEVE,
					studentId: ELEVE,
					schoolId: ECOLE,
					maintenant: MAINTENANT
				},
				{
					partie: { kind: 'jour', date: '2026-02-30' },
					rayees: [{ ligne: 1, col: 1 }],
					renvoi: false
				}
			)
		);
		expect(code).toBe('grille_inconnue');
	});

	it('élève sans école : rien versé (pas de fuseau pour compter le jour)', async () => {
		const { client, rpc } = faux();
		const partie: Partie = { kind: 'registre', numero: 1 };
		const r = await rendreGrille(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				studentId: ELEVE,
				schoolId: null,
				maintenant: MAINTENANT
			},
			{ partie, rayees: solution(partie), renvoi: false }
		);
		expect(r.recompense).toBe('sans_ecole');
		expect(rpc).not.toHaveBeenCalled();
	});

	it('récompense en panne : la réussite reste, gidouille non enregistrée', async () => {
		const { client } = faux({ rpcErreur: true });
		const partie: Partie = { kind: 'registre', numero: 1 };
		const r = await rendreGrille(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				studentId: ELEVE,
				schoolId: ECOLE,
				maintenant: MAINTENANT
			},
			{ partie, rayees: solution(partie), renvoi: false }
		);
		expect(r.recompense).toBe('echec');
	});
});

describe('la réponse enregistrée (ADR 0060)', () => {
	const deps = (client: SupabaseClient<Database>, schoolId: string | null = ECOLE) => ({
		service: client,
		eleve: CLIENT_ELEVE,
		studentId: ELEVE,
		schoolId,
		maintenant: MAINTENANT
	});
	const REGISTRE_1: Partie = { kind: 'registre', numero: 1 };

	it.each([
		['juste', 0, true],
		['fausse', 1, false]
	])('grille %s : une réponse au modèle, au client service', async (_nom, retirees, success) => {
		const { client } = faux();
		await rendreGrille(deps(client), {
			partie: REGISTRE_1,
			rayees: solution(REGISTRE_1).slice(retirees),
			renvoi: false
		});
		expect(enregistrer).toHaveBeenCalledTimes(1);
		expect(enregistrer).toHaveBeenCalledWith(
			CLIENT_ELEVE,
			{
				studentId: ELEVE,
				templateId: MODELES_RAYER.entiers.petite,
				success,
				withHelp: false,
				place: 'recreation',
				answerParts: null,
				partVerdicts: null
			},
			client
		);
	});

	it('élève sans école : la réponse compte aussi', async () => {
		const { client } = faux();
		await rendreGrille(deps(client, null), {
			partie: REGISTRE_1,
			rayees: solution(REGISTRE_1),
			renvoi: false
		});
		expect(enregistrer).toHaveBeenCalledTimes(1);
	});

	it('« Réessayer » la gidouille : la réponse n’est pas comptée deux fois', async () => {
		const { client, rpc } = faux();
		const r = await rendreGrille(deps(client), {
			partie: REGISTRE_1,
			rayees: solution(REGISTRE_1),
			renvoi: true
		});
		expect(r.recompense).toBe('versee');
		expect(rpc).toHaveBeenCalledTimes(1);
		expect(enregistrer).not.toHaveBeenCalled();
	});

	it.each([
		['refusé', () => enregistrer.mockResolvedValue({ ok: false, reason: 'insert_failed' })],
		['en exception', () => enregistrer.mockRejectedValue(new Error('panne'))]
	])('enregistrement %s : la grille reste réussie, la gidouille versée', async (_nom, panne) => {
		panne();
		const { client } = faux();
		const r = await rendreGrille(deps(client), {
			partie: REGISTRE_1,
			rayees: solution(REGISTRE_1),
			renvoi: false
		});
		expect(r).toEqual({ juste: true, recompense: 'versee', compte_du_jour_nouveau: null });
	});

	it('Compte d’hier : périmé, mais la réponse compte ; plus ancien ou à venir : rien', async () => {
		const { client } = faux();
		const rendre = (date: string) => {
			const partie: Partie = { kind: 'jour', date };
			return refus(rendreGrille(deps(client), { partie, rayees: solution(partie), renvoi: false }));
		};
		expect(await rendre('2026-12-17')).toBe('compte_perime');
		expect(await rendre('2026-12-20')).toBe('compte_perime');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(await rendre('2026-12-18')).toBe('compte_perime');
		expect(enregistrer).toHaveBeenCalledTimes(1);
	});

	it('« Réessayer » passé minuit : la réponse d’hier n’est pas comptée deux fois', async () => {
		const { client, rpc } = faux();
		const partie: Partie = { kind: 'jour', date: '2026-12-18' };
		const code = await refus(
			rendreGrille(deps(client), { partie, rayees: solution(partie), renvoi: true })
		);
		expect(code).toBe('compte_perime');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(rpc).not.toHaveBeenCalled();
	});

	it.each([
		['hors de la grille', [{ ligne: 4, col: 1 }]],
		[
			'en double',
			[
				{ ligne: 1, col: 1 },
				{ ligne: 1, col: 1 }
			]
		]
	])('grille forgée, case %s : refusée, rien d’enregistré', async (_nom, rayees) => {
		const { client, rpc } = faux();
		const code = await refus(
			rendreGrille(deps(client), { partie: REGISTRE_1, rayees, renvoi: false })
		);
		expect(code).toBe('cases_invalides');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(rpc).not.toHaveBeenCalled();
	});
});

describe('modeleDeGrille : le modèle de même sorte et de même taille', () => {
	const registres = (de: number, a: number): Partie[] =>
		Array.from({ length: a - de + 1 }, (_, i) => ({ kind: 'registre', numero: de + i }));
	it.each<[string, Partie[], string]>([
		['registres 1 à 3', registres(1, 3), MODELES_RAYER.entiers.petite],
		['registres 4 à 9', registres(4, 9), MODELES_RAYER.entiers.grande],
		['registres 10 à 12', registres(10, 12), MODELES_RAYER.decimaux.grande],
		['registres 13 à 15', registres(13, 15), MODELES_RAYER.relatifs.grande],
		['registre libre', [{ kind: 'libre', graine: 42 }], MODELES_RAYER.relatifs.grande],
		['Compte du jour', [{ kind: 'jour', date: '2026-12-19' }], MODELES_RAYER.entiers.grande]
	])('%s', (_nom, parties, modele) => {
		for (const p of parties) expect(modeleDeGrille(grilleDe(p) as GrilleComptes)).toBe(modele);
	});
});
