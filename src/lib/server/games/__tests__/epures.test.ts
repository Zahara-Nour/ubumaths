import { readFileSync } from 'node:fs';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { constructionShapes } from '#lib/questions/construction/positions.ts';
import { serializeConstructionAnswer } from '#lib/questions/construction/answer.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';
import { epuresConstructionSchema } from '#lib/server/validation/games.ts';
import { EpuresRefus, rendreEpure } from '../epures.ts';
import { lireEpure, MODELES_EPURES } from '../epures-modeles.ts';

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
