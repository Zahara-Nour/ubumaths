import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { PeagesRefus, rendrePeage } from '../peages.ts';
import { MODELES_TRAVERSER } from '../peages-modele.ts';
import {
	grilleDe,
	type Campagne,
	type GrillePeages,
	type Partie
} from '#lib/games/peages/peages.ts';
import { cheminsDeLaGrille, caseDuRang } from '#lib/ubumark/utils/traverser-moteur.ts';
import { ecrireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';
import { peagesGrilleSchema } from '#lib/server/validation/games.ts';
import type { Case } from '#lib/ubumark/types/traverser.ts';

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
/** Midi à Paris, le 27 décembre 2026 */
const MAINTENANT = new Date('2026-12-27T11:00:00Z');
const PEAGE_4: Partie = { kind: 'grille', campagne: 'peages', numero: 4 };
const JOUR: Partie = { kind: 'jour', campagne: 'ecluses', date: '2026-12-27' };

// ============================================================================
// FONCTIONS
// ============================================================================

const solution = (p: Partie) => (grilleDe(p) as GrillePeages).chemin;

/** Un chemin complet, de l'entrée à la sortie, qui n'est pas le bon */
function mauvais(p: Partie): Case[] {
	const g = grilleDe(p) as GrillePeages;
	const bon = ecrireChemin(g.chemin);
	const autre = cheminsDeLaGrille(g.colonnes, g.lignes)
		.map((rangs) => rangs.map((r) => caseDuRang(r, g.colonnes)))
		.find((c) => ecrireChemin(c) !== bon);
	if (!autre) throw new Error('un seul chemin');
	return autre;
}

/** Faux client service : `record_game_reward` et l'écriture des jours réussis */
function faux(options: { premiere?: boolean; rpcErreur?: boolean; jourErreur?: boolean } = {}) {
	const rpc = vi.fn(async () =>
		options.rpcErreur
			? { data: null, error: { message: 'panne' } }
			: { data: [{ actual_reward: options.premiere === false ? 0 : 1 }], error: null }
	);
	const upsert = vi.fn(async () => ({ error: options.jourErreur ? { message: 'panne' } : null }));
	const from = vi.fn(() => ({ upsert }));
	return { client: { rpc, from } as unknown as SupabaseClient<Database>, rpc, from, upsert };
}

const rendre = (
	client: SupabaseClient<Database>,
	partie: Partie,
	chemin: Case[] = solution(partie),
	extra: { renvoi?: boolean; schoolId?: string | null } = {}
) =>
	rendrePeage(
		{
			service: client,
			eleve: CLIENT_ELEVE,
			studentId: ELEVE,
			schoolId: extra.schoolId === undefined ? ECOLE : extra.schoolId,
			maintenant: MAINTENANT
		},
		{ partie, chemin, renvoi: extra.renvoi ?? false }
	);

async function refus(promesse: Promise<unknown>) {
	try {
		await promesse;
	} catch (e) {
		return e instanceof PeagesRefus ? e.code : e;
	}
	return 'accepté';
}

// ============================================================================
// TESTS
// ============================================================================

describe('rendrePeage : gains', () => {
	it('grille de campagne : la gidouille du jour, avec sa valeur', async () => {
		const { client, rpc, from } = faux();
		expect(await rendre(client, PEAGE_4)).toEqual({ juste: true, recompense: 'versee' });
		expect(rpc).toHaveBeenCalledWith(
			'record_game_reward',
			expect.objectContaining({
				p_student_id: ELEVE,
				p_game_type: 'peages',
				p_theoretical_reward: 2,
				p_school_id: ECOLE
			})
		);
		expect(from).not.toHaveBeenCalled();
	});

	it('Écluse du jour : le jour est gardé une fois, sans dire laquelle', async () => {
		const { client, from, upsert } = faux({ premiere: false });
		expect(await rendre(client, JOUR)).toEqual({ juste: true, recompense: 'deja_gagnee' });
		expect(from).toHaveBeenCalledWith('peages_daily_wins');
		expect(upsert).toHaveBeenCalledWith(
			{ student_id: ELEVE, played_on: '2026-12-27' },
			{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
		);
	});

	it('chemin faux : une réponse, rien versé ni gardé', async () => {
		const { client, rpc, from } = faux();
		expect(await rendre(client, JOUR, mauvais(JOUR))).toEqual({ juste: false, recompense: null });
		expect(rpc).not.toHaveBeenCalled();
		expect(from).not.toHaveBeenCalled();
		expect(enregistrer).toHaveBeenCalledTimes(1);
		expect(enregistrer.mock.calls[0][1]).toMatchObject({ success: false });
	});

	it('élève sans école : la réponse compte, rien versé', async () => {
		const { client, rpc } = faux();
		const r = await rendre(client, PEAGE_4, undefined, { schoolId: null });
		expect(r).toEqual({ juste: true, recompense: 'sans_ecole' });
		expect(rpc).not.toHaveBeenCalled();
		expect(enregistrer).toHaveBeenCalledTimes(1);
	});

	it('récompense en panne : la réussite reste', async () => {
		const { client } = faux({ rpcErreur: true });
		expect(await rendre(client, PEAGE_4)).toEqual({ juste: true, recompense: 'echec' });
	});

	it('jour non gardé : erreur, avant d’avoir compté la réponse', async () => {
		const { client, rpc } = faux({ jourErreur: true });
		expect(await refus(rendre(client, JOUR))).toBeInstanceOf(Error);
		expect(enregistrer).not.toHaveBeenCalled();
		expect(rpc).not.toHaveBeenCalled();
	});
});

describe('la réponse enregistrée (ADR 0060)', () => {
	it('au modèle de même sorte, au client service', async () => {
		const { client } = faux();
		await rendre(client, PEAGE_4);
		expect(enregistrer).toHaveBeenCalledWith(
			CLIENT_ELEVE,
			{
				studentId: ELEVE,
				templateId: MODELES_TRAVERSER['sommes-grande'],
				success: true,
				withHelp: false,
				place: 'recreation',
				answerParts: null,
				partVerdicts: null
			},
			client
		);
	});

	it('« Réessayer » la gidouille : la réponse n’est pas comptée deux fois', async () => {
		const { client, rpc } = faux();
		expect((await rendre(client, PEAGE_4, undefined, { renvoi: true })).recompense).toBe('versee');
		expect(rpc).toHaveBeenCalledTimes(1);
		expect(enregistrer).not.toHaveBeenCalled();
	});

	it.each([
		['refusé', () => enregistrer.mockResolvedValue({ ok: false, reason: 'insert_failed' })],
		['en exception', () => enregistrer.mockRejectedValue(new Error('panne'))]
	])('enregistrement %s : la gidouille est versée quand même', async (_nom, panne) => {
		panne();
		const { client } = faux();
		expect(await rendre(client, PEAGE_4)).toEqual({ juste: true, recompense: 'versee' });
	});

	it.each<[string, Campagne, number[], keyof typeof MODELES_TRAVERSER]>([
		['Péage 3', 'peages', [3], 'sommes-petite'],
		['Péages 4 à 6', 'peages', [4, 5, 6], 'sommes-grande'],
		['Péages 7 à 9', 'peages', [7, 8, 9], 'produits-petite'],
		['Péages 10 à 12', 'peages', [10, 11, 12], 'produits-grande'],
		['Écluses 3 à 5', 'ecluses', [3, 4, 5], 'distances-petite'],
		['Écluses 6 à 9', 'ecluses', [6, 7, 8, 9], 'distances-grande']
	])('%s', async (_nom, campagne, numeros, sorte) => {
		for (const numero of numeros) {
			await rendre(faux().client, { kind: 'grille', campagne, numero });
			expect(enregistrer.mock.lastCall?.[1].templateId).toBe(MODELES_TRAVERSER[sorte]);
		}
	});
});

describe('rendrePeage : refus', () => {
	it('grille d’hier : périmée, mais la réponse compte ; plus ancienne ou à venir : rien', async () => {
		const { client, rpc, from } = faux();
		const jour = (date: string) => refus(rendre(client, { ...JOUR, date }));
		expect(await jour('2026-12-25')).toBe('grille_perimee');
		expect(await jour('2026-12-28')).toBe('grille_perimee');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(await jour('2026-12-26')).toBe('grille_perimee');
		expect(enregistrer).toHaveBeenCalledTimes(1);
		// « Réessayer » passé minuit : la réponse est déjà enregistrée
		const hier: Partie = { ...JOUR, date: '2026-12-26' };
		expect(await refus(rendre(client, hier, undefined, { renvoi: true }))).toBe('grille_perimee');
		expect(enregistrer).toHaveBeenCalledTimes(1);
		expect(rpc).not.toHaveBeenCalled();
		expect(from).not.toHaveBeenCalled();
	});

	it('apprentissage et parties inconnues : refusés, rien d’enregistré', async () => {
		const { client } = faux();
		const un = [{ ligne: 1, col: 1 }];
		expect(await refus(rendre(client, { ...PEAGE_4, numero: 2 }))).toBe('grille_apprentissage');
		expect(await refus(rendre(client, { ...PEAGE_4, campagne: 'ecluses', numero: 10 }, un))).toBe(
			'grille_inconnue'
		);
		expect(await refus(rendre(client, { ...JOUR, date: '2026-02-30' }, un))).toBe(
			'grille_inconnue'
		);
		expect(enregistrer).not.toHaveBeenCalled();
	});

	it.each<[string, (bon: Case[]) => Case[]]>([
		['sans la sortie', (b) => b.slice(0, -1)],
		['sans l’entrée', (b) => b.slice(1)],
		['avec un saut', (b) => [b[0], b[b.length - 1]]],
		['deux fois la même case', (b) => [b[0], b[1], b[0], ...b.slice(1)]],
		['hors de la grille', (b) => [b[0], { ligne: 1, col: 5 }, ...b.slice(1)]]
	])('chemin forgé, %s : refusé, rien d’enregistré', async (_nom, forger) => {
		const { client, rpc } = faux();
		expect(await refus(rendre(client, PEAGE_4, forger(solution(PEAGE_4))))).toBe('chemin_invalide');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(rpc).not.toHaveBeenCalled();
	});
});

describe('peagesGrilleSchema', () => {
	const chemin = [{ ligne: 1, col: 1 }];
	it.each<[string, unknown, boolean]>([
		['une grille', { partie: PEAGE_4, chemin }, true],
		['numéro 13', { partie: { ...PEAGE_4, numero: 13 }, chemin }, false],
		['campagne inconnue', { partie: { ...PEAGE_4, campagne: 'ponts' }, chemin }, false],
		['chemin vide', { partie: PEAGE_4, chemin: [] }, false],
		['17 cases', { partie: PEAGE_4, chemin: Array(17).fill(chemin[0]) }, false],
		['une clé en trop', { partie: PEAGE_4, chemin, juste: true }, false]
	])('%s', (_nom, corps, attendu) => {
		expect(peagesGrilleSchema.safeParse(corps).success).toBe(attendu);
	});
});
