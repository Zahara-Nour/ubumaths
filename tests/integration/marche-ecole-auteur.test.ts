/**
 * Écriture directe : en son nom, et dans son école (base locale requise)
 * ============================================================================
 *
 *   - une annonce du Marché se publie dans l'école de son auteur, jamais dans une autre ;
 *   - écrire au nom d'un autre est refusé partout par le même message, avant la garde de lecture
 *     seule ;
 *   - un échange direct ne vise qu'un ami de la même école, avec le même refus sinon ;
 *   - non-régression : en son nom, rien ne change, et un compte en lecture seule reste refusé.
 *
 * Vrais clients authentifiés, recomptage au client service.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import { getPostgresClient } from '../helpers/database/postgres-client';
import type { Database } from '#lib/types/database.ts';

const service = createServiceRoleClient();
type Eleve = { id: string; client: SupabaseClient<Database> };

/** Le refus unique de `guard_author_is_caller`. */
const REFUS = '42501 Ecriture interdite pour ce compte.';

let ecole: string;
let autreEcole: string;
let moi: Eleve;
/** Un autre élève, accès complet. */
let complet: Eleve;
/** Un autre élève, en lecture seule. */
let lectureSeule: Eleve;

async function creerEcole(): Promise<string> {
	const { data, error } = await service
		.from('schools')
		.insert({ name: `zz-école auteur ${crypto.randomUUID()}`, city: 'zz', country: 'France' })
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return data.id;
}

async function eleve(enLectureSeule = false): Promise<Eleve> {
	const profil = await TestData.profile().withRole('student').withGidouilles(50).create();
	const { error } = await service
		.from('profiles')
		.update({
			school_id: ecole,
			consent_required: enLectureSeule,
			consent_granted_at: null,
			consent_grace_period_ends: enLectureSeule
				? new Date(Date.now() - 86_400_000).toISOString()
				: null
		})
		.eq('id', profil.id);
	if (error) throw new Error(error.message);
	return { id: profil.id, client: await createAuthenticatedClient(profil.email) };
}

const annonce = (creator_id: string, school_id: string) => ({
	creator_id,
	school_id,
	listing_type: 'sell',
	status: 'active',
	offered_card_ids: [],
	offered_gidouilles: 5,
	wanted_card_template_ids: [],
	wanted_gidouilles: 1,
	expires_at: new Date(Date.now() + 7 * 86_400_000).toISOString()
});

/** Tables gardées par `guard_read_only_author`, relevées dans la base : une table neuve est testée. */
async function tablesGardees(): Promise<{ table: string; colonne: string }[]> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ table: string; args: string }>(
		`select c.relname as table, encode(t.tgargs, 'escape') as args
		   from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_proc p on p.oid = t.tgfoid
		  where p.proname = 'guard_read_only_author' order by 1`
	);
	return rows.map((r) => ({ table: r.table, colonne: r.args.split('\\000')[0] }));
}

describe('Écriture directe : en son nom, dans son école', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		ecole = await creerEcole();
		autreEcole = await creerEcole();
		moi = await eleve();
		complet = await eleve();
		lectureSeule = await eleve(true);
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
		await service.from('schools').delete().in('id', [ecole, autreEcole]);
	});

	describe('annonce du Marché', () => {
		const annoncesDans = async (school_id: string) => {
			const { data, error } = await service
				.from('marketplace_listings')
				.select('id')
				.eq('school_id', school_id);
			if (error) throw new Error(error.message);
			return data.length;
		};

		it('dans son école : publiée', async () => {
			const { error } = await moi.client
				.from('marketplace_listings')
				.insert(annonce(moi.id, ecole));
			expect(error).toBeNull();
			expect(await annoncesDans(ecole)).toBe(1);
		});

		it('dans une autre école : refusée, rien n’est créé', async () => {
			const { error } = await moi.client
				.from('marketplace_listings')
				.insert(annonce(moi.id, autreEcole));
			expect(error?.code).toBe('42501');
			expect(await annoncesDans(autreEcole)).toBe(0);
		});
	});

	describe('au nom d’un autre', () => {
		it('même refus sur chaque table, quel que soit l’autre élève', async () => {
			const tables = await tablesGardees();
			expect(tables.length).toBeGreaterThanOrEqual(14);
			const ecarts: string[] = [];
			for (const { table, colonne } of tables) {
				// Les contraintes NOT NULL passent APRÈS les triggers BEFORE : l'auteur suffit.
				const essai = async (autre: string) => {
					const { error } = await moi.client
						.from(table as 'messages')
						.insert({ [colonne]: autre } as never);
					return `${error?.code} ${error?.message}`;
				};
				const [a, b] = [await essai(complet.id), await essai(lectureSeule.id)];
				if (a !== REFUS || b !== REFUS) ecarts.push(`${table} : ${a} | ${b}`);
			}
			expect(ecarts).toEqual([]);
		});

		it('échange direct avec un élève qui n’est pas un ami : même refus', async () => {
			const essai = async (partner_id: string) => {
				const { error } = await moi.client
					.from('marketplace_trades')
					.insert({ initiator_id: moi.id, partner_id, trade_type: 'friend' });
				return `${error?.code} ${error?.message}`;
			};
			const a = await essai(complet.id);
			expect(a).toBe(REFUS);
			expect(await essai(lectureSeule.id)).toBe(a);
		});
	});

	describe('en son nom : rien ne change', () => {
		it('un échange avec un ami de la même école se crée', async () => {
			const { error: amitie } = await service.from('friendships').insert({
				requester_id: moi.id,
				addressee_id: complet.id,
				status: 'accepted',
				friendship_type: 'friend'
			});
			expect(amitie).toBeNull();
			const { error } = await moi.client
				.from('marketplace_trades')
				.insert({ initiator_id: moi.id, partner_id: complet.id, trade_type: 'friend' });
			expect(error).toBeNull();
		});

		it('un compte en lecture seule reste refusé, avec sa raison', async () => {
			const { error } = await lectureSeule.client
				.from('marketplace_listings')
				.insert(annonce(lectureSeule.id, ecole));
			expect(error?.code).toBe('42501');
			expect(error?.message).toContain('lecture seule');
		});
	});
});
