/**
 * Ce qu'un élève lit de la fiche d'un autre (base locale requise)
 * ===============================================================
 *
 * Règle de David (2026-12-31) : un élève ne lit d'un autre que ce qu'un écran utilise.
 *   - camarade actif, ami, demandeur d'amitié : prénom, nom, avatar, rôle ;
 *   - co-participant d'un tournoi : prénom et rôle seulement ;
 *   - recherche d'amis : même école ET même niveau, sans rendre ni l'un ni l'autre ;
 *   - échange en cours : les cartes que l'AUTRE a mises dans son offre, pas sa collection.
 *
 * Sans la migration `fiches_entre_eleves_lectures_bornees`, tout est rouge (fonctions absentes).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { sansReglesEntreEleves } from '../helpers/database/profils-fermes';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type Client = SupabaseClient<Database>;
type Qui = 'moi' | 'camarade' | 'ancien' | 'ami' | 'demandeur' | 'sollicite' | 'rival' | 'inconnu';

const COLONNES = ['avatar_url', 'firstname', 'full_name', 'id', 'lastname', 'role'];
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const service = createServiceRoleClient();

async function insert(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`${table} : ${error.message}`);
	return (data as { id: string }).id;
}

describe('fiches entre élèves', () => {
	const ids = {} as Record<Qui, string>;
	const emails = {} as Record<Qui, string>;
	let moi: Client;
	let prof: Client;
	let echange: string;

	const fiches = async (client: Client, qui: string[]) => {
		const { data, error } = await client.rpc('get_peer_profiles', { p_user_ids: qui });
		expect(error).toBeNull();
		return data ?? [];
	};
	const cherche = async (client: Client, texte: string) => {
		const { data, error } = await client.rpc('search_peer_profiles', { p_query: texte });
		expect(error).toBeNull();
		return data ?? [];
	};
	const cartes = async (client: Client) => {
		const { data, error } = await client.rpc('get_trade_offered_cards', { p_trade_id: echange });
		expect(error).toBeNull();
		return data ?? [];
	};

	beforeAll(async () => {
		await cleanupAllTestData();
		const enseignant = await TestData.profile().withRole('teacher').create();
		prof = await createAuthenticatedClient(enseignant.email);

		const jour = (n: number) => new Date(Date.now() + n * 86_400_000).toISOString().slice(0, 10);
		const ecole = await insert('schools', {
			name: 'zz-école fiches',
			city: 'Testville',
			country: 'France'
		});
		const annee = await insert('school_years', {
			school_id: ecole,
			name: 'zz-année fiches',
			start_date: jour(-30),
			end_date: jour(300),
			is_active: true
		});
		const classe = await insert('classes', {
			name: 'zz-classe fiches',
			school_id: ecole,
			school_year_id: annee,
			join_code: 'ZZFE01',
			is_active: true
		});

		const adhesions: Record<Qui, 'active' | 'archived' | null> = {
			moi: 'active',
			camarade: 'active',
			ancien: 'archived',
			ami: null,
			demandeur: null,
			sollicite: null,
			rival: null,
			inconnu: null
		};
		for (const [qui, statut] of Object.entries(adhesions) as [Qui, string | null][]) {
			const p = await TestData.profile().withRole('student').create();
			ids[qui] = p.id;
			emails[qui] = p.email;
			const { error } = await service
				.from('profiles')
				.update({
					firstname: `Zed${qui}`,
					lastname: `Fiche${qui}`,
					full_name: `Zed${qui} Fiche${qui}`,
					school_id: ecole,
					// L'ami est d'un autre niveau : lisible, mais hors de la recherche.
					grade: qui === 'ami' ? '5' : '6',
					consent_required: false
				})
				.eq('id', p.id);
			if (error) throw new Error(error.message);
			if (statut) {
				const { error: e } = await service
					.from('class_members')
					.insert({ class_id: classe, student_id: p.id, status: statut });
				if (e) throw new Error(e.message);
			}
		}
		const amitie = (de: Qui, vers: Qui, status: string) =>
			insert('friendships', {
				requester_id: ids[de],
				addressee_id: ids[vers],
				status,
				friendship_type: 'friend'
			});
		await amitie('moi', 'ami', 'accepted');
		await amitie('demandeur', 'moi', 'pending');
		await amitie('moi', 'sollicite', 'pending');

		const tournoi = await insert('minesweeper_tournaments', {
			creator_id: enseignant.id,
			creator_role: 'teacher',
			scope: 'classes',
			name: 'zz-tournoi fiches',
			difficulty: 'beginner',
			start_date: new Date(Date.now() - 86_400_000).toISOString(),
			end_date: new Date(Date.now() + 86_400_000).toISOString(),
			status: 'active'
		});
		for (const qui of ['moi', 'rival'] as const) {
			await insert('minesweeper_tournament_games', {
				tournament_id: tournoi,
				student_id: ids[qui],
				game_number: 1,
				seed: `tournament-${tournoi}-game-1`,
				status: 'won',
				time_seconds: 30,
				grid_3bv: 20,
				score: 100,
				completed_at: new Date().toISOString()
			});
		}

		const carte = (cardId: string, usedAt: string | null = null) => ({
			cardId,
			earnedAt: '2026-12-01T00:00:00Z',
			usedAt
		});
		const { error: eAmi } = await service
			.from('profiles')
			.update({
				vip_cards: {
					'zz-a1': carte('modele-1'),
					'zz-a2': carte('modele-2'),
					'zz-a3': carte('modele-3', '2026-12-02T00:00:00Z')
				}
			})
			.eq('id', ids.ami);
		if (eAmi) throw new Error(eAmi.message);
		const { error: eMoi } = await service
			.from('profiles')
			.update({ vip_cards: { 'zz-m1': carte('modele-9') } })
			.eq('id', ids.moi);
		if (eMoi) throw new Error(eMoi.message);

		echange = await insert('marketplace_trades', {
			initiator_id: ids.moi,
			partner_id: ids.ami,
			trade_type: 'friend',
			status: 'negotiating',
			current_offer: {
				from_initiator: { cards: ['zz-m1'], gidouilles: 0 },
				from_partner: { cards: ['zz-a1', 'zz-a3', 'zz-inexistante'], gidouilles: 0 }
			}
		});
		moi = await createAuthenticatedClient(emails.moi);
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	describe('get_peer_profiles', () => {
		it('rend soi, camarade actif, ami, demandeur, rival ; ni ancien, ni sollicité, ni inconnu', async () => {
			const vus = (await fiches(moi, Object.values(ids))).map((f) => f.id).sort();
			expect(vus).toEqual([ids.moi, ids.camarade, ids.ami, ids.demandeur, ids.rival].sort());
		});

		it('ne rend que les colonnes d’affichage', async () => {
			const [fiche] = await fiches(moi, [ids.ami]);
			expect(Object.keys(fiche).sort()).toEqual(COLONNES);
			expect(fiche.firstname).toBe('Zedami');
			expect(fiche.lastname).toBe('Ficheami');
		});

		/** Sa fiche est rendue quand même : sans elle, une demande envoyée disparaît de l'écran. */
		it('d’un co-participant de tournoi, le prénom et le rôle seulement', async () => {
			expect(await fiches(moi, [ids.rival])).toEqual([
				{
					id: ids.rival,
					firstname: 'Zedrival',
					lastname: null,
					full_name: null,
					avatar_url: null,
					role: 'student'
				}
			]);
		});

		it('la demande d’ami n’ouvre pas la fiche dans l’autre sens', async () => {
			const demandeur = await createAuthenticatedClient(emails.demandeur);
			expect(await fiches(demandeur, [ids.moi])).toEqual([]);
		});

		it('le prof lit tous les élèves', async () => {
			expect(await fiches(prof, Object.values(ids))).toHaveLength(8);
		});

		it('un visiteur est refusé', async () => {
			const { error } = await createClient<Database>(SUPABASE_URL, ANON_KEY).rpc(
				'get_peer_profiles',
				{
					p_user_ids: [ids.ami]
				}
			);
			expect(error?.code).toBe('42501');
		});
	});

	describe('search_peer_profiles', () => {
		it('trouve les élèves lisibles de mon école et de mon niveau, sans moi', async () => {
			const vus = (await cherche(moi, 'zed')).map((f) => f.id).sort();
			expect(vus).toEqual([ids.camarade, ids.demandeur, ids.rival].sort());
		});

		it('ne rend que les colonnes d’affichage : ni école, ni niveau', async () => {
			const [fiche] = await cherche(moi, 'Zedcamarade');
			expect(Object.keys(fiche).sort()).toEqual(COLONNES);
		});

		it('un co-participant se trouve par son prénom, jamais par son nom', async () => {
			expect((await cherche(moi, 'zedrival')).map((f) => f.id)).toEqual([ids.rival]);
			expect(await cherche(moi, 'ficherival')).toEqual([]);
			expect((await cherche(moi, 'fichecamarade')).map((f) => f.id)).toEqual([ids.camarade]);
		});

		it('un « % » est un caractère, pas un joker ; un seul caractère ne cherche rien', async () => {
			expect(await cherche(moi, '%%')).toEqual([]);
			expect(await cherche(moi, 'z')).toEqual([]);
		});
	});

	describe('get_trade_offered_cards', () => {
		it('rend les cartes offertes par l’autre, pas sa collection ni une carte utilisée', async () => {
			expect(await cartes(moi)).toEqual([{ instance_id: 'zz-a1', card_id: 'modele-1' }]);
		});

		it('vaut dans les deux sens', async () => {
			const ami = await createAuthenticatedClient(emails.ami);
			expect(await cartes(ami)).toEqual([{ instance_id: 'zz-m1', card_id: 'modele-9' }]);
		});

		it('ne rend rien à un tiers', async () => {
			const tiers = await createAuthenticatedClient(emails.camarade);
			expect(await cartes(tiers)).toEqual([]);
		});
	});

	/** Les écrans ne doivent plus dépendre des règles qui ouvrent la ligne entière. */
	describe('sans les règles de `profiles` entre élèves', () => {
		it('la fiche d’un ami n’est plus lisible en direct, sa fiche d’affichage le reste', async () => {
			const vus = await sansReglesEntreEleves(ids.moi, async (pg) => ({
				direct: (await pg.query('select id from profiles')).rows.map((r) => r.id),
				fiches: (await pg.query('select id from get_peer_profiles($1)', [Object.values(ids)])).rows
					.length,
				recherche: (await pg.query(`select id from search_peer_profiles('zed')`)).rows.length
			}));
			expect(vus).toEqual({ direct: [ids.moi], fiches: 5, recherche: 3 });
		});

		it('un échange se crée toujours avec un ami, jamais avec un camarade', async () => {
			const creer = (partenaire: string) =>
				sansReglesEntreEleves(ids.moi, (pg) =>
					pg.query(
						`insert into marketplace_trades (initiator_id, partner_id, trade_type, status)
						 values ($1, $2, 'friend', 'negotiating') returning id`,
						[ids.moi, partenaire]
					)
				);
			expect((await creer(ids.ami)).rows).toHaveLength(1);
			await expect(creer(ids.camarade)).rejects.toMatchObject({ code: '42501' });
		});
	});

	describe('is_student_friend', () => {
		it('vrai pour un ami élève seulement', async () => {
			const lire = async (id: string) =>
				(await moi.rpc('is_student_friend', { p_user_id: id })).data;
			expect(await lire(ids.ami)).toBe(true);
			expect(await lire(ids.camarade)).toBe(false);
			expect(await lire(ids.demandeur)).toBe(false);
		});
	});
});
