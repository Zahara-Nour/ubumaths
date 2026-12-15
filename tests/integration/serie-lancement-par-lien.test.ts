/**
 * Lancer une série par son lien (`/automaths/serie/<id>`) — tests d'intégration
 * ============================================================================
 *
 * Migration : 20261208194742_series_lancement_par_lien.sql
 *
 * Décision 17 du chantier `cahier-de-texte` (David, 2026-12-08) : toute série
 * se lance par son lien, d'où qu'elle vienne — élève, visiteur sans compte,
 * quiconque a l'identifiant. Accès nouveau : la COMPOSITION (`items`) d'une
 * série, lue par son identifiant.
 *
 * Ce que la fonction doit REFUSER compte autant : ni titre, ni description, ni
 * auteur dans la réponse ; et la table `series` reste fermée (pas de liste des
 * séries pour qui n'en a pas le droit).
 *
 * DOIT échouer sans la migration (la fonction n'existe pas).
 * `pnpm test:integration tests/integration/serie-lancement-par-lien.test.ts`
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERVICE_KEY =
	process.env.SUPABASE_TEST_SERVICE_ROLE_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImV4cCI6MTk4MzgxMjk5Nn0.EGIM96RAZx35lJzdJsyH-qQwv8Hdp7fsn3W0YpN81IU';
const ITEMS = [{ templateId: '22222222-2222-4222-8222-222222222222', quantity: 3, delay: 20 }];
const INCONNUE = '33333333-3333-4333-8333-333333333333';

// Variables
const service = createClient(SUPABASE_URL, SERVICE_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let seriesId: string;
let anon: SupabaseClient;
/** Élève inscrit dans AUCUNE classe : la série ne lui a jamais été montrée. */
let eleve: SupabaseClient;

// Functions
function client(): SupabaseClient {
	return createClient(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function signIn(email: string): Promise<SupabaseClient> {
	const c = client();
	const { error } = await c.auth.signInWithPassword({ email, password: DEFAULT_TEST_PASSWORD });
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return c;
}

async function lire(c: SupabaseClient, id: string) {
	return c.rpc('get_series_items_for_launch', { p_series_id: id });
}

describe('composition d’une série lue par son lien (20261208194742)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		const teacher = await TestData.profile().withRole('teacher').create();
		const student = await TestData.profile().withRole('student').create();
		anon = client();
		eleve = await signIn(student.email);

		const { data, error } = await service
			.from('series')
			.insert({
				title: 'Série jamais montrée',
				description: 'Note privée du professeur',
				grade: '5',
				items: ITEMS,
				created_by: teacher.id
			})
			.select('id')
			.single();
		expect(error, 'décor : série').toBeNull();
		seriesId = data!.id;
	}, 120_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('un visiteur sans compte lit la composition, et elle seule', async () => {
		const { data, error } = await lire(anon, seriesId);
		expect(error).toBeNull();
		// La composition telle quelle : ni titre, ni description, ni auteur.
		expect(data).toEqual(ITEMS);
	});

	it('un élève sans aucun lien avec la série la lit aussi', async () => {
		const { data, error } = await lire(eleve, seriesId);
		expect(error).toBeNull();
		expect(data).toEqual(ITEMS);
	});

	it('une série inconnue rend null, sans erreur', async () => {
		const { data, error } = await lire(anon, INCONNUE);
		expect(error).toBeNull();
		expect(data).toBeNull();
	});

	it('lit la version À JOUR : une composition modifiée est relue telle quelle', async () => {
		const nouvelle = [{ ...ITEMS[0], quantity: 5 }];
		const { error: majError } = await service
			.from('series')
			.update({ items: nouvelle })
			.eq('id', seriesId)
			.select('id');
		expect(majError).toBeNull();

		const { data } = await lire(anon, seriesId);
		expect(data).toEqual(nouvelle);

		const { data: remise } = await service
			.from('series')
			.update({ items: ITEMS })
			.eq('id', seriesId)
			.select('id');
		expect(remise, 'remise en état').toHaveLength(1);
	});

	it('ne rend que les clés d’une ligne de série : une clé posée à la main ne sort pas', async () => {
		const ligne = { ...ITEMS[0], variations: [0, 2], noteDuProf: 'Élève fictif à surveiller' };
		const { data: majData, error: majError } = await service
			.from('series')
			.update({ items: [ligne] })
			.eq('id', seriesId)
			.select('id');
		expect(majError).toBeNull();
		expect(majData).toHaveLength(1);

		const { data } = await lire(anon, seriesId);
		expect(data).toEqual([{ ...ITEMS[0], variations: [0, 2] }]);

		const { data: remise } = await service
			.from('series')
			.update({ items: ITEMS })
			.eq('id', seriesId)
			.select('id');
		expect(remise, 'remise en état').toHaveLength(1);
	});

	it('la table reste fermée : ni le visiteur ni l’élève ne listent les séries', async () => {
		for (const c of [anon, eleve]) {
			const { data } = await c.from('series').select('id, title').eq('id', seriesId);
			expect(data ?? []).toEqual([]);
		}
	});
});
