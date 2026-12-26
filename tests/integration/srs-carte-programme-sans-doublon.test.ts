/**
 * Carte du paquet Programme : posée une fois, sans insertion en échec (base locale requise)
 * ========================================================================================
 *
 * Avant : `ensureProgrammeDeckCard` insérait la carte à chaque réponse ; dès la
 * deuxième réponse sur un même modèle, l'index unique `uq_srs_cards_deck_template`
 * refusait l'insertion (une erreur écrite dans le journal de la base à chaque fois).
 *
 * Maintenant : la fonction en base `srs_ensure_programme_card` pose la carte
 * seulement si elle n'existe pas. Ce fichier prouve, avec de vrais comptes :
 *   - que deux appels laissent UNE carte, sans erreur (vrai puis faux) ;
 *   - que la fonction est réservée au serveur : ni un élève, ni un prof, ni un
 *     visiteur ne peuvent l'appeler ;
 *   - qu'elle refuse un paquet qui n'est pas un paquet Programme ;
 *   - que `ensureProgrammeDeckCard` passe par elle.
 *
 * ⚠️ La RLS refuse en silence : tout est relu avec le client service.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// Le module serveur prend son client service dans process.env (qui peut viser la
// prod via .env) : on le branche explicitement sur la base LOCALE de test.
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

import { ensureProgrammeDeck, ensureProgrammeDeckCard } from '#lib/server/srs/programme-deck.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

/** Modèles du décor (identifiants fixes, retirés avant et après). */
const T = {
	direct: 'c0ffee00-0000-4000-8000-00000000d001',
	refuse: 'c0ffee00-0000-4000-8000-00000000d002',
	autrePaquet: 'c0ffee00-0000-4000-8000-00000000d003',
	parLeCode: 'c0ffee00-0000-4000-8000-00000000d004'
} as const;

const service = createServiceRoleClient();

// ============================================================================
// FONCTIONS
// ============================================================================

function clientAnonyme(): Client {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<Client> {
	const client = clientAnonyme();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function insert(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(table as never)
		.insert(row as never)
		.select('id')
		.single();
	if (error) throw new Error(`décor ${table} : ${error.message}`);
	return (data as { id: string }).id;
}

/** Les cartes de ce modèle dans ce paquet, lues hors RLS. */
async function cartes(deckId: string, templateId: string) {
	const { data, error } = await service
		.from('srs_cards')
		.select('id, card_type')
		.eq('deck_id', deckId)
		.eq('template_id', templateId);
	if (error) throw new Error(error.message);
	return data;
}

async function removeDecor() {
	const ids = Object.values(T);
	await service.from('srs_cards').delete().in('template_id', ids);
	await service.from('question_templates').delete().in('id', ids);
}

// ============================================================================
// TESTS
// ============================================================================

describe('carte du paquet Programme : posée une fois, par le serveur seul', () => {
	let eleve: Client;
	let eleveId: string;
	let prof: Client;
	let profId: string;
	let paquetProgramme: string;
	let paquetPersonnel: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		await removeDecor();

		const profilEleve = await TestData.profile().withRole('student').create();
		eleveId = profilEleve.id;
		eleve = await clientFor(profilEleve.email);

		const profilProf = await TestData.profile().withRole('teacher').create();
		profId = profilProf.id;
		prof = await clientFor(profilProf.email);

		for (const id of Object.values(T)) {
			await insert('question_templates', {
				id,
				type: 'numerical_exact',
				title: `Carte sans doublon ${id.slice(-4)}`,
				level: 1,
				grades: ['6'],
				status: 'published',
				variations: [{}],
				created_by: profId
			});
		}

		paquetProgramme = await ensureProgrammeDeck(eleve, eleveId);
		paquetPersonnel = await insert('srs_decks', {
			owner_id: eleveId,
			name: 'Paquet personnel',
			deck_type: 'personal'
		});
	}, 120_000);

	afterAll(async () => {
		await removeDecor();
		await service.from('srs_decks').delete().in('owner_id', [eleveId, profId]);
		await cleanupAllTestData();
	});

	it('deux appels du serveur laissent une seule carte, sans erreur', async () => {
		const premier = await service.rpc('srs_ensure_programme_card', {
			p_deck_id: paquetProgramme,
			p_template_id: T.direct
		});
		expect(premier.error).toBeNull();
		expect(premier.data, 'premier appel : carte posée').toBe(true);

		const second = await service.rpc('srs_ensure_programme_card', {
			p_deck_id: paquetProgramme,
			p_template_id: T.direct
		});
		expect(second.error, 'second appel : aucune erreur, même pas un doublon').toBeNull();
		expect(second.data, 'second appel : rien de posé').toBe(false);

		expect(await cartes(paquetProgramme, T.direct)).toEqual([
			{ id: expect.any(String), card_type: 'template' }
		]);
	});

	it('ni l’élève, ni le prof, ni un visiteur ne peuvent appeler la fonction', async () => {
		for (const [qui, client] of [
			['élève', eleve],
			['prof', prof],
			['visiteur', clientAnonyme()]
		] as const) {
			const { data, error } = await client.rpc('srs_ensure_programme_card', {
				p_deck_id: paquetProgramme,
				p_template_id: T.refuse
			});
			expect(error?.code, `${qui} : refus de droits`).toBe('42501');
			expect(data).toBeNull();
		}
		expect(await cartes(paquetProgramme, T.refuse), 'aucune carte écrite').toEqual([]);
	});

	it('refuse un paquet qui n’est pas un paquet Programme', async () => {
		const { data, error } = await service.rpc('srs_ensure_programme_card', {
			p_deck_id: paquetPersonnel,
			p_template_id: T.autrePaquet
		});
		expect(error?.code).toBe('22023');
		expect(data).toBeNull();
		expect(await cartes(paquetPersonnel, T.autrePaquet)).toEqual([]);
	});

	it('`ensureProgrammeDeckCard` appelé deux fois pose une seule carte', async () => {
		await expect(ensureProgrammeDeckCard(eleve, eleveId, T.parLeCode)).resolves.toBeUndefined();
		await expect(ensureProgrammeDeckCard(eleve, eleveId, T.parLeCode)).resolves.toBeUndefined();

		expect(await cartes(paquetProgramme, T.parLeCode)).toHaveLength(1);
	});

	it('l’upsert de l’API ne sait pas viser l’index partiel (d’où la fonction)', async () => {
		const { error } = await service
			.from('srs_cards')
			.upsert(
				{ deck_id: paquetProgramme, card_type: 'template', template_id: T.direct },
				{ onConflict: 'deck_id,template_id', ignoreDuplicates: true }
			)
			.select('id');
		// 42P10 : aucune contrainte unique ne correspond à « on conflict (deck_id, template_id) »
		expect(error?.code).toBe('42P10');
	});
});
