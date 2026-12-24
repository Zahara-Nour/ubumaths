import { readFileSync } from 'node:fs';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { constructionShapes } from '#lib/questions/construction/positions.ts';
import { serializeConstructionAnswer } from '#lib/questions/construction/answer.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';
import { epuresConstructionSchema } from '#lib/server/validation/games.ts';
import { EpuresRefus, rendreEpure } from '../epures.ts';
import { lireEpure, lireEpureDuJour, MODELES_EPURES } from '../epures-modeles.ts';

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
const CLIENT_ELEVE = { eleve: true } as unknown as SupabaseClient<Database>;
const MEDIATRICE = JSON.parse(
	readFileSync('scripts/questions/epures-lot1/01-epure-mediatrice.json', 'utf8')
);

/** Client anonyme : la médiatrice seule est publiée */
const MODELES = {
	from: () => ({
		select: () => ({
			in: (_: string, ids: string[]) => ({
				eq: async () => ({ data: ids.includes(MEDIATRICE.id) ? [MEDIATRICE] : [], error: null })
			})
		})
	})
} as unknown as SupabaseClient<Database>;

const epure = (await lireEpure(MODELES, 1))!;
const traits = constructionShapes(epure.source).epure!.solution;
const GAGNANTE = serializeConstructionAnswer(traits);
const LONGUE = serializeConstructionAnswer([...traits, traits[0]]);
const FAUSSE = serializeConstructionAnswer(traits.slice(0, 1));

// ============================================================================
// FONCTIONS
// ============================================================================

function faux(options: { deja?: boolean; erreur?: boolean } = {}) {
	const rpc = vi.fn(async () =>
		options.erreur
			? { data: null, error: { message: 'panne' } }
			: { data: [{ actual_reward: options.deja ? 0 : 1 }], error: null }
	);
	return { rpc, client: { rpc } as unknown as SupabaseClient<Database> };
}

const rendre = (
	service: SupabaseClient<Database>,
	construction: string,
	plus: { numero?: number; renvoi?: boolean; schoolId?: string | null } = {}
) =>
	rendreEpure(
		{
			service,
			eleve: CLIENT_ELEVE,
			modeles: MODELES,
			studentId: ELEVE,
			schoolId: plus.schoolId === undefined ? ECOLE : plus.schoolId
		},
		{ numero: plus.numero ?? 1, construction, renvoi: plus.renvoi ?? false }
	);

const reponseEnregistree = (juste: boolean) =>
	expect(enregistrer).toHaveBeenCalledExactlyOnceWith(
		CLIENT_ELEVE,
		expect.objectContaining({
			studentId: ELEVE,
			templateId: MODELES_EPURES[0].id,
			success: juste,
			place: 'recreation',
			answerParts: null
		}),
		expect.anything()
	);

// ============================================================================
// TESTS
// ============================================================================

describe('rendreEpure', () => {
	it('gagnée : gidouille versée, valeur de l’épure, réponse juste', async () => {
		const { rpc, client } = faux();
		expect(await rendre(client, GAGNANTE)).toEqual({ verdict: 'gagnee', recompense: 'versee' });
		expect(rpc).toHaveBeenCalledExactlyOnceWith(
			'record_game_reward',
			expect.objectContaining({
				p_student_id: ELEVE,
				p_game_type: 'epures',
				p_theoretical_reward: 2,
				p_school_id: ECOLE
			})
		);
		reponseEnregistree(true);
	});

	it('juste mais trop longue : aucun gain, réponse JUSTE', async () => {
		const { rpc, client } = faux();
		expect(await rendre(client, LONGUE)).toEqual({ verdict: 'trop_longue', recompense: null });
		expect(rpc).not.toHaveBeenCalled();
		reponseEnregistree(true);
	});

	it('fausse : aucun gain, réponse fausse', async () => {
		const { rpc, client } = faux();
		expect(await rendre(client, FAUSSE)).toEqual({ verdict: 'fausse', recompense: null });
		expect(rpc).not.toHaveBeenCalled();
		reponseEnregistree(false);
	});

	it('déjà gagnée aujourd’hui, sans école, récompense en panne', async () => {
		expect((await rendre(faux({ deja: true }).client, GAGNANTE)).recompense).toBe('deja_gagnee');
		const sansEcole = faux();
		expect((await rendre(sansEcole.client, GAGNANTE, { schoolId: null })).recompense).toBe(
			'sans_ecole'
		);
		expect(sansEcole.rpc).not.toHaveBeenCalled();
		expect(enregistrer).toHaveBeenCalledTimes(2);
		expect((await rendre(faux({ erreur: true }).client, GAGNANTE)).recompense).toBe('echec');
	});

	it('renvoi : la gidouille seule, la réponse n’est pas recomptée', async () => {
		expect((await rendre(faux().client, GAGNANTE, { renvoi: true })).recompense).toBe('versee');
		expect(enregistrer).not.toHaveBeenCalled();
	});

	it('réponse non enregistrée : la gidouille est versée quand même', async () => {
		enregistrer.mockRejectedValue(new Error('panne'));
		expect((await rendre(faux().client, GAGNANTE)).recompense).toBe('versee');
	});

	it('modèle dépublié ou construction illisible : refus, rien d’écrit', async () => {
		const { rpc, client } = faux();
		const code = (p: Promise<unknown>) =>
			p.then(
				() => 'accepté',
				(e: unknown) => (e instanceof EpuresRefus ? e.code : e)
			);
		expect(await code(rendre(client, GAGNANTE, { numero: 4 }))).toBe('epure_indisponible');
		expect(await code(rendre(client, 'droite(1;2)'))).toBe('construction_illisible');
		expect(await code(rendre(client, '   '))).toBe('construction_illisible');
		expect(rpc).not.toHaveBeenCalled();
		expect(enregistrer).not.toHaveBeenCalled();
	});

	it('corps forgé : refusé par le schéma', () => {
		const ok = { numero: 1, construction: GAGNANTE };
		expect(epuresConstructionSchema.safeParse(ok).success).toBe(true);
		for (const mauvais of [
			{ ...ok, numero: 0 },
			{ ...ok, numero: 21 },
			{ ...ok, numero: 1.5 },
			{ ...ok, construction: '' },
			{ ...ok, construction: 'x'.repeat(2001) },
			{ ...ok, verdict: 'gagnee' }
		]) {
			expect(epuresConstructionSchema.safeParse(mauvais).success).toBe(false);
		}
	});
});

describe('rendreEpure : l’épure du jour', () => {
	const MAINTENANT = new Date('2026-12-24T10:00:00Z');
	const AUJOURDHUI = '2026-12-24';
	const HIER = '2026-12-23';

	/** Service : la récompense et la table des épures du jour gagnées */
	function service(options: { panne?: boolean } = {}) {
		const { rpc } = faux();
		const upsert = vi.fn(async () => ({
			error: options.panne ? { message: 'panne' } : null
		}));
		const from = vi.fn(() => ({ upsert }));
		return { rpc, from, upsert, client: { rpc, from } as unknown as SupabaseClient<Database> };
	}

	async function traitsDu(date: string) {
		const source = (await lireEpureDuJour(MODELES, date))!.source;
		return constructionShapes(source).epure!.solution;
	}

	const empreinteDu = async (date: string) =>
		(await lireEpureDuJour(MODELES, date))?.empreinte ?? '0'.repeat(16);

	const rendreJour = async (
		client: SupabaseClient<Database>,
		date: string,
		construction: string,
		plus: { renvoi?: boolean; schoolId?: string | null; empreinte?: string } = {}
	) =>
		rendreEpure(
			{
				service: client,
				eleve: CLIENT_ELEVE,
				modeles: MODELES,
				studentId: ELEVE,
				schoolId: plus.schoolId === undefined ? ECOLE : plus.schoolId,
				maintenant: MAINTENANT
			},
			{
				date,
				empreinte: plus.empreinte ?? (await empreinteDu(date)),
				construction,
				renvoi: plus.renvoi ?? false
			}
		);
	const code = (p: Promise<unknown>) =>
		p.then(
			() => 'accepté',
			(e: unknown) => (e instanceof EpuresRefus ? e.code : e)
		);

	it('gagnée : gardée pour le classement, réponse juste, gidouille de valeur 4', async () => {
		const s = service();
		const gagnante = serializeConstructionAnswer(await traitsDu(AUJOURDHUI));
		expect(await rendreJour(s.client, AUJOURDHUI, gagnante)).toEqual({
			verdict: 'gagnee',
			recompense: 'versee'
		});
		expect(s.from).toHaveBeenCalledExactlyOnceWith('epures_daily_wins');
		expect(s.upsert).toHaveBeenCalledExactlyOnceWith(
			{ student_id: ELEVE, played_on: AUJOURDHUI },
			{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
		);
		expect(s.rpc).toHaveBeenCalledExactlyOnceWith(
			'record_game_reward',
			expect.objectContaining({ p_game_type: 'epures', p_theoretical_reward: 4 })
		);
		reponseEnregistree(true);
	});

	it('trop longue ou fausse : pas au classement, la réponse compte', async () => {
		const s = service();
		const solution = await traitsDu(AUJOURDHUI);
		const longue = serializeConstructionAnswer([...solution, solution[0]]);
		expect((await rendreJour(s.client, AUJOURDHUI, longue)).verdict).toBe('trop_longue');
		const fausse = serializeConstructionAnswer(solution.slice(0, 1));
		expect((await rendreJour(s.client, AUJOURDHUI, fausse)).verdict).toBe('fausse');
		expect(s.from).not.toHaveBeenCalled();
		expect(s.rpc).not.toHaveBeenCalled();
		expect(enregistrer.mock.calls.map(([, a]) => a.success)).toEqual([true, false]);
	});

	it('sans école : gardée, sans gidouille', async () => {
		const s = service();
		const gagnante = serializeConstructionAnswer(await traitsDu(AUJOURDHUI));
		const r = await rendreJour(s.client, AUJOURDHUI, gagnante, { schoolId: null });
		expect(r.recompense).toBe('sans_ecole');
		expect(s.upsert).toHaveBeenCalledOnce();
		expect(s.rpc).not.toHaveBeenCalled();
	});

	it('réussite non gardée : tout échoue, rien n’est compté, l’élève renvoie tout', async () => {
		const s = service({ panne: true });
		const gagnante = serializeConstructionAnswer(await traitsDu(AUJOURDHUI));
		await expect(rendreJour(s.client, AUJOURDHUI, gagnante)).rejects.toThrow(/panne/);
		expect(enregistrer).not.toHaveBeenCalled();
		expect(s.rpc).not.toHaveBeenCalled();
	});

	it('celle d’hier : refusée, mais la réponse compte (une seule fois)', async () => {
		const s = service();
		const gagnante = serializeConstructionAnswer(await traitsDu(HIER));
		expect(await code(rendreJour(s.client, HIER, gagnante))).toBe('epure_perimee');
		reponseEnregistree(true);
		expect(await code(rendreJour(s.client, HIER, gagnante, { renvoi: true }))).toBe(
			'epure_perimee'
		);
		expect(enregistrer).toHaveBeenCalledOnce();
		expect(s.from).not.toHaveBeenCalled();
		expect(s.rpc).not.toHaveBeenCalled();
	});

	it('plus ancienne : périmée sans rien écrire ; future ou impossible : refusée', async () => {
		const s = service();
		expect(await code(rendreJour(s.client, '2026-12-20', GAGNANTE))).toBe('epure_perimee');
		expect(await code(rendreJour(s.client, '2026-12-25', GAGNANTE))).toBe('date_invalide');
		expect(await code(rendreJour(s.client, '2026-02-30', GAGNANTE))).toBe('date_invalide');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(s.from).not.toHaveBeenCalled();
	});

	it('figure changée depuis l’ouverture de la page : refusée, rien n’est compté', async () => {
		const s = service();
		const gagnante = serializeConstructionAnswer(await traitsDu(AUJOURDHUI));
		const envoi = rendreJour(s.client, AUJOURDHUI, gagnante, {
			empreinte: await empreinteDu(HIER)
		});
		expect(await code(envoi)).toBe('epure_indisponible');
		expect(enregistrer).not.toHaveBeenCalled();
		expect(s.from).not.toHaveBeenCalled();
	});

	it('le jour est celui de Paris', async () => {
		const s = service();
		const gagnante = serializeConstructionAnswer(await traitsDu('2026-12-25'));
		const r = await rendreEpure(
			{
				service: s.client,
				eleve: CLIENT_ELEVE,
				modeles: MODELES,
				studentId: ELEVE,
				schoolId: ECOLE,
				maintenant: new Date('2026-12-24T23:30:00Z')
			},
			{
				date: '2026-12-25',
				empreinte: await empreinteDu('2026-12-25'),
				construction: gagnante,
				renvoi: false
			}
		);
		expect(r.verdict).toBe('gagnee');
	});

	it('schéma : un numéro ou une date, jamais les deux', () => {
		const lit = (corps: unknown) => epuresConstructionSchema.safeParse(corps).success;
		const jour = { date: AUJOURDHUI, empreinte: '0123456789abcdef', construction: GAGNANTE };
		expect(lit(jour)).toBe(true);
		expect(lit({ ...jour, numero: 1 })).toBe(false);
		expect(lit({ ...jour, empreinte: 'xyz' })).toBe(false);
		expect(lit({ construction: GAGNANTE })).toBe(false);
		expect(lit({ ...jour, date: '24/12/2026' })).toBe(false);
	});
});
