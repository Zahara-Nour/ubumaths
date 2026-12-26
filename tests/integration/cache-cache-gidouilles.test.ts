/**
 * Cache-cache — les gidouilles (lot 6 du chantier `qui-est-ce`)
 * =============================================================
 *
 * Migration `20261220112436_cache_cache_gidouilles.sql`. Décisions de David du 2026-12-20 :
 * docs/wip/qui-est-ce-progress.md (D40 à D44).
 *
 * Ce que le fichier prouve :
 *   1. Duel gagné en trouvant la carte : 1 gidouille au gagnant, une ligne `cache_cache` de
 *      valeur 4 (5 pour les figures) ; le gagnant lit « versée », le perdant rien.
 *   2. Devinette fausse : c'est l'AUTRE qui gagne, et lui qui reçoit la gidouille.
 *   3. Abandon : rien, pour personne (D41).
 *   4. Deuxième victoire du jour : « déjà gagnée », pas de seconde gidouille ; la meilleure
 *      valeur de la semaine est gardée.
 *   5. Solo : la valeur suit le pack et l'adversaire ; un élève sans école ne reçoit rien.
 *   6. Libellés du journal.
 *
 * Sans la migration, `record_game_reward` refuse le type `cache_cache` : tout est rouge.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import {
	createDuel,
	joinDuel,
	playMove,
	readDuel,
	type DuelActors,
	type DuelView
} from '#lib/server/polonais-masque/duel.ts';
import type { DuelAnnouncer } from '#lib/server/polonais-masque/announce.ts';
import { creditCacheCacheWin } from '#lib/server/polonais-masque/reward.ts';
import { soloRewardValue } from '#lib/games/polonais-masque/reward.ts';
import type { DuelPackId } from '#lib/games/polonais-masque/pack-id.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();
const TABLES_GAINS = ['daily_game_rewards', 'weekly_best_rewards', 'gidouilles_activity'];

// ============================================================================
// HELPERS
// ============================================================================

const announce: DuelAnnouncer = async () => {};

function actors(userId: string): DuelActors {
	return { service, userId, announce };
}

async function secretDe(duelId: string, player: 0 | 1): Promise<number> {
	const { data } = await service
		.from('polonais_duel_secrets')
		.select('card')
		.eq('duel_id', duelId)
		.eq('player', player)
		.single();
	return (data as { card: number }).card;
}

interface Gains {
	gidouilles: number;
	lignes: { game_id: string; theoretical_reward: number; actual_reward: number }[];
	semaine: number | null;
	journal: string[];
}

async function gainsDe(eleve: string): Promise<Gains> {
	const pg = await getPostgresClient();
	const profil = await pg.query<{ g: number }>(
		'select gidouilles::int as g from profiles where id = $1',
		[eleve]
	);
	const lignes = await pg.query<Gains['lignes'][number]>(
		`select game_id::text, theoretical_reward::float as theoretical_reward,
		        actual_reward::float as actual_reward
		   from daily_game_rewards where student_id = $1 and game_type = 'cache_cache'
		  order by created_at`,
		[eleve]
	);
	const semaine = await pg.query<{ v: number }>(
		`select best_theoretical_reward::float as v from weekly_best_rewards
		  where student_id = $1 and best_reward_game_type = 'cache_cache'`,
		[eleve]
	);
	const journal = await pg.query<{ reason: string }>(
		'select reason from gidouilles_activity where student_id = $1 order by created_at',
		[eleve]
	);
	return {
		gidouilles: profil.rows[0].g,
		lignes: lignes.rows,
		semaine: semaine.rows[0]?.v ?? null,
		journal: journal.rows.map((r) => r.reason)
	};
}

// ============================================================================
// TESTS
// ============================================================================

describe('Cache-cache — les gidouilles', () => {
	let ecoleId: string;
	const eleves: string[] = [];

	async function eleve(prenom: string, ecole: string | null = ecoleId): Promise<string> {
		const p = await TestData.profile().withRole('student').create();
		const maj = await service
			.from('profiles')
			.update({ school_id: ecole, firstname: prenom, lastname: 'Zed', gidouilles: 0 })
			.eq('id', p.id);
		expect(maj.error, `décor : profil ${maj.error?.message}`).toBeNull();
		eleves.push(p.id);
		return p.id;
	}

	/** Partie en cours entre `a` (joueur 0) et `b` (joueur 1) */
	async function duelEnCours(a: string, b: string, pack?: DuelPackId): Promise<string> {
		const { duelId } = await createDuel(actors(a), pack);
		await joinDuel(actors(b), duelId);
		return duelId;
	}

	/** `a` devine la carte de `b` (juste ou non) ; rend la vue de `a` */
	async function devine(a: string, duelId: string, juste: boolean): Promise<DuelView> {
		const vue = (await readDuel(actors(a), duelId)) as DuelView;
		const secretAutre = await secretDe(duelId, vue.me === 0 ? 1 : 0);
		const card = juste
			? secretAutre
			: (vue.grid.find((c) => c !== secretAutre && c !== vue.mySecret) as number);
		return playMove(actors(a), duelId, { type: 'guess', card, version: vue.version });
	}

	beforeAll(async () => {
		const { data, error } = await service
			.from('schools')
			.insert({ name: 'École ZZ Cache-cache gidouilles', city: 'Ville ZZ', country: 'France' })
			.select('id')
			.single();
		expect(error, `décor : école ${error?.message}`).toBeNull();
		ecoleId = (data as { id: string }).id;
	}, 60_000);

	afterAll(async () => {
		const pg = await getPostgresClient();
		const { data } = await service
			.from('polonais_duel_players')
			.select('duel_id')
			.in('student_id', eleves);
		const ids = (data ?? []).map((r) => r.duel_id);
		if (ids.length) await service.from('polonais_duels').delete().in('id', ids);
		for (const table of TABLES_GAINS) {
			await pg.query(`delete from ${table} where student_id = any($1)`, [eleves]);
		}
		await cleanupAllTestData();
		await service.from('schools').delete().eq('id', ecoleId);
	});

	describe('duel', () => {
		it('carte trouvée : 1 gidouille au gagnant, valeur 4 ; « versée » pour lui, rien pour l’autre', async () => {
			const lea = await eleve('Léa');
			const tom = await eleve('Tom');
			const duelId = await duelEnCours(lea, tom);

			const fin = await devine(lea, duelId, true);
			expect(fin.end).toMatchObject({ winner: 0, reason: 'found', reward: 'versee' });

			const gains = await gainsDe(lea);
			expect(gains.gidouilles).toBe(1);
			expect(gains.lignes).toEqual([{ game_id: duelId, theoretical_reward: 4, actual_reward: 1 }]);
			expect(gains.semaine).toBe(4);
			expect(gains.journal).toEqual(['daily_game_reward:cache_cache']);

			const vueTom = (await readDuel(actors(tom), duelId)) as DuelView;
			expect(vueTom.end?.reward).toBeNull();
			expect((await gainsDe(tom)).lignes).toEqual([]);
			// Relue plus tard, la partie dit toujours « versée » au gagnant
			expect(((await readDuel(actors(lea), duelId)) as DuelView).end?.reward).toBe('versee');
		});

		it('devinette fausse : l’autre gagne, et c’est lui qui reçoit la gidouille', async () => {
			const lea = await eleve('Léa');
			const tom = await eleve('Tom');
			const duelId = await duelEnCours(lea, tom);

			const fin = await devine(lea, duelId, false);
			expect(fin.end).toMatchObject({ winner: 1, reason: 'wrong_guess', reward: null });
			expect((await gainsDe(lea)).gidouilles).toBe(0);

			const gainsTom = await gainsDe(tom);
			expect(gainsTom.gidouilles).toBe(1);
			expect(gainsTom.lignes).toHaveLength(1);
			const vueTom = (await readDuel(actors(tom), duelId)) as DuelView;
			expect(vueTom.end?.reward).toBe('versee');
		});

		it('gagnant dont le consentement a été retiré en cours de partie : rien (audit)', async () => {
			const lea = await eleve('Léa');
			const tom = await eleve('Tom');
			const duelId = await duelEnCours(lea, tom);
			const retrait = await service
				.from('profiles')
				.update({
					consent_required: true,
					consent_granted_at: null,
					consent_grace_period_ends: new Date(Date.now() - 86_400_000).toISOString()
				})
				.eq('id', tom);
			expect(retrait.error).toBeNull();

			// Léa se trompe : Tom gagne, mais ne peut plus gagner de gidouilles
			const fin = await devine(lea, duelId, false);
			expect(fin.end).toMatchObject({ winner: 1, reason: 'wrong_guess' });
			expect(await gainsDe(tom)).toMatchObject({ gidouilles: 0, lignes: [] });
		});

		it('abandon : rien pour personne (D41)', async () => {
			const lea = await eleve('Léa');
			const tom = await eleve('Tom');
			const duelId = await duelEnCours(lea, tom);
			const vue = (await readDuel(actors(tom), duelId)) as DuelView;
			const fin = await playMove(actors(tom), duelId, { type: 'resign', version: vue.version });
			expect(fin.end).toMatchObject({ winner: 0, reason: 'resigned', reward: null });

			const vueLea = (await readDuel(actors(lea), duelId)) as DuelView;
			expect(vueLea.end?.reward).toBeNull();
			expect(await gainsDe(lea)).toMatchObject({ gidouilles: 0, lignes: [], semaine: null });
		});

		it('deuxième victoire du jour : « déjà gagnée », la meilleure valeur de la semaine gardée', async () => {
			const lea = await eleve('Léa');
			const tom = await eleve('Tom');
			const zoe = await eleve('Zoé');

			await devine(lea, await duelEnCours(lea, tom, 'figures'), true);
			const seconde = await devine(lea, await duelEnCours(lea, zoe), true);
			expect(seconde.end?.reward).toBe('deja_gagnee');

			const gains = await gainsDe(lea);
			expect(gains.gidouilles).toBe(1);
			expect(gains.lignes.map((l) => [l.theoretical_reward, l.actual_reward])).toEqual([
				[5, 1],
				[4, 0]
			]);
			expect(gains.semaine).toBe(5);
		});
	});

	describe('solo', () => {
		it('la valeur suit le pack et l’adversaire ; une gidouille par jour', async () => {
			const ines = await eleve('Inès');
			const gagne = (value: number) =>
				creditCacheCacheWin({
					service,
					studentId: ines,
					schoolId: ecoleId,
					gameId: crypto.randomUUID(),
					value
				});

			expect(await gagne(soloRewardValue('entiers-2-99', 'galopin'))).toBe('versee');
			expect(await gagne(soloRewardValue('figures', 'czar'))).toBe('deja_gagnee');

			const gains = await gainsDe(ines);
			expect(gains.gidouilles).toBe(1);
			expect(gains.lignes.map((l) => l.theoretical_reward)).toEqual([1, 4]);
			expect(gains.semaine).toBe(4);
		});

		it('un élève sans école : rien versé, aucune ligne', async () => {
			const ilan = await eleve('Ilan', null);
			const reward = await creditCacheCacheWin({
				service,
				studentId: ilan,
				schoolId: null,
				gameId: crypto.randomUUID(),
				value: 1
			});
			expect(reward).toBe('sans_ecole');
			expect(await gainsDe(ilan)).toMatchObject({ gidouilles: 0, lignes: [] });
		});
	});

	it('libellés du journal : quotidien et hebdomadaire', async () => {
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{ jour: string; semaine: string }>(
			`select generate_reward_event_description('gidouilles_activity', 'daily_game_reward:cache_cache') as jour,
			        generate_reward_event_description('gidouilles_activity', 'weekly_best_game_bonus:cache_cache') as semaine`
		);
		expect(rows[0]).toEqual({
			jour: 'Cache-cache : récompense quotidienne',
			semaine: 'Cache-cache : récompense hebdomadaire'
		});
	});
});
