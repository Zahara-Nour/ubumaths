/**
 * Marché : une annonce ou une proposition n'offre que les cartes de son auteur (base locale requise)
 * ============================================================================
 *
 * Les routes le vérifient déjà (`validateCardOwnership`) ; la base aussi, par le trigger
 * `guard_marketplace_offered_cards`. Vrais clients authentifiés, recomptage au client service.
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
import type { Database } from '#lib/types/database.ts';

const service = createServiceRoleClient();
const MODELE = 'carte-test-possedee';
let ecole: string;
let auteur: { id: string; client: SupabaseClient<Database> };
let vendeur: { id: string; client: SupabaseClient<Database> };

async function eleve(cartes: Record<string, { usedAt?: string | null }>) {
	const profil = await TestData.profile().withRole('student').withGidouilles(50).create();
	const { error } = await service
		.from('profiles')
		.update({
			school_id: ecole,
			vip_cards: Object.fromEntries(
				Object.entries(cartes).map(([id, carte]) => [
					id,
					{ cardId: MODELE, earnedAt: '2026-12-01T00:00:00Z', ...carte }
				])
			)
		})
		.eq('id', profil.id);
	if (error) throw new Error(error.message);
	return { id: profil.id, client: await createAuthenticatedClient(profil.email) };
}

function ligneAnnonce(creator: string, cartes: string[]) {
	return {
		creator_id: creator,
		school_id: ecole,
		listing_type: 'sell',
		status: 'active',
		offered_card_ids: cartes,
		offered_gidouilles: 0,
		wanted_card_template_ids: [],
		wanted_gidouilles: 5,
		expires_at: new Date(Date.now() + 7 * 86_400_000).toISOString()
	};
}

async function annonceDuVendeur(): Promise<string> {
	const { data, error } = await service
		.from('marketplace_listings')
		.insert(ligneAnnonce(vendeur.id, ['zz-v1']))
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return data.id;
}

/** Chaque table, par la même porte : l'élève écrit en direct, sans passer par la route. */
const TABLES = {
	proposition: async (cartes: string[]) => {
		const listing_id = await annonceDuVendeur();
		const { error } = await auteur.client
			.from('marketplace_proposals')
			.insert({ listing_id, proposer_id: auteur.id, offered_card_ids: cartes });
		const { count } = await service
			.from('marketplace_proposals')
			.select('id', { count: 'exact', head: true })
			.eq('listing_id', listing_id);
		return { error, creees: count };
	},
	annonce: async (cartes: string[]) => {
		const compter = async () => {
			const { count } = await service
				.from('marketplace_listings')
				.select('id', { count: 'exact', head: true })
				.eq('creator_id', auteur.id);
			return count ?? 0;
		};
		const avant = await compter();
		const { error } = await auteur.client
			.from('marketplace_listings')
			.insert(ligneAnnonce(auteur.id, cartes));
		return { error, creees: (await compter()) - avant };
	}
};

describe('Cartes offertes au Marché', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		const { data, error } = await service
			.from('schools')
			.insert({
				name: `Collège cartes possédées ${crypto.randomUUID()}`,
				city: 'zz',
				country: 'France'
			})
			.select('id')
			.single();
		if (error) throw new Error(error.message);
		ecole = data.id;
		auteur = await eleve({
			'zz-a1': {},
			'zz-a2': { usedAt: null },
			'zz-a-utilisee': { usedAt: '2026-12-02T00:00:00Z' }
		});
		vendeur = await eleve({ 'zz-v1': {} });
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	describe.each(Object.keys(TABLES) as (keyof typeof TABLES)[])('%s', (table) => {
		it('ses cartes : acceptées', async () => {
			const { error, creees } = await TABLES[table](['zz-a1', 'zz-a2']);
			expect(error).toBeNull();
			expect(creees).toBe(1);
		});

		it.each([
			['la carte d’un autre élève', ['zz-v1']],
			['une carte à soi et une d’un autre', ['zz-a1', 'zz-v1']],
			['une carte qui n’existe pas', ['zz-inexistante']],
			['une carte déjà utilisée', ['zz-a-utilisee']]
		])('%s : refusée, rien n’est créé', async (_cas, cartes) => {
			const { error, creees } = await TABLES[table](cartes);
			expect(error?.code).toBe('42501');
			expect(creees).toBe(0);
		});
	});

	it('une proposition sans carte (gidouilles seules) passe', async () => {
		const listing_id = await annonceDuVendeur();
		const { error } = await auteur.client
			.from('marketplace_proposals')
			.insert({ listing_id, proposer_id: auteur.id, offered_card_ids: [], offered_gidouilles: 5 });
		expect(error).toBeNull();
	});

	it('au nom d’un autre : même refus, que la carte citée soit à lui ou non', async () => {
		const listing_id = await annonceDuVendeur();
		const essai = (carte: string) =>
			auteur.client
				.from('marketplace_proposals')
				.insert({ listing_id, proposer_id: vendeur.id, offered_card_ids: [carte] });
		const [aLui, aPersonne] = [await essai('zz-v1'), await essai('zz-inexistante')];
		expect(aLui.error?.code).toBe('42501');
		expect(aLui.error?.message).toBe(aPersonne.error?.message);
	});
});
