/**
 * Presques évaluations : les règles du stockage des PDF (base locale requise)
 * ===========================================================================
 *
 * Écart L255 : les quatre règles d'accès du bucket `parody-evaluations` existaient
 * en prod, mais dans aucune migration active. Sur une base recréée depuis le dépôt,
 * le prof ne pouvait ni déposer un PDF, ni le retirer.
 *
 * Ce que le fichier prouve :
 *   1. le prof dépose un PDF, puis le retire ;
 *   2. l'admin, un élève, un visiteur ne déposent rien (la règle ne nomme que le prof) ;
 *   3. l'admin, un élève, un visiteur ne retirent ni ne remplacent le PDF
 *      (silence de la RLS au retrait : on vérifie que le fichier est resté) ;
 *   4. le prof ne retire ni ne remplace un PDF qu'il n'a pas déposé ;
 *   5. un visiteur lit le PDF par l'API du stockage.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

type Client = SupabaseClient<Database>;

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const BUCKET = 'parody-evaluations';
const PDF = new TextEncoder().encode('%PDF-1.4\n%%EOF\n');
const AUTRE_PDF = new TextEncoder().encode('%PDF-1.4\n% remplacé\n%%EOF\n');
const OPTIONS = { contentType: 'application/pdf' };

const service = createServiceRoleClient();

describe('Presques évaluations — stockage des PDF', () => {
	let prof: Client;
	let admin: Client;
	let eleve: Client;
	const visiteur: Client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const deposes: string[] = [];

	/** Chemin neuf, retiré à la fin quoi qu'il arrive. */
	function nouveauChemin(): string {
		const chemin = `zz-test-${crypto.randomUUID()}.pdf`;
		deposes.push(chemin);
		return chemin;
	}

	/** Dépôt par le prof lui-même : c'est lui que le stockage note propriétaire. */
	async function deposerParLeProf(): Promise<string> {
		const chemin = nouveauChemin();
		const { error } = await prof.storage.from(BUCKET).upload(chemin, PDF, OPTIONS);
		expect(error, 'le prof n’a pas pu déposer son PDF').toBeNull();
		return chemin;
	}

	/** Taille du fichier vue par le serveur, `null` s'il n'existe pas. */
	async function tailleAuStockage(chemin: string): Promise<number | null> {
		const { data } = await service.storage.from(BUCKET).download(chemin);
		return data?.size ?? null;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const profProfile = await TestData.profile().withRole('teacher').create();
		const adminProfile = await TestData.profile().withRole('admin').create();
		const eleveProfile = await TestData.profile().withRole('student').create();
		prof = await createAuthenticatedClient(profProfile.email);
		admin = await createAuthenticatedClient(adminProfile.email);
		eleve = await createAuthenticatedClient(eleveProfile.email);
	}, 120_000);

	afterAll(async () => {
		if (deposes.length > 0) await service.storage.from(BUCKET).remove(deposes);
		await cleanupAllTestData();
	});

	it('le prof dépose un PDF, puis le retire', async () => {
		const chemin = await deposerParLeProf();
		expect(await tailleAuStockage(chemin)).toBe(PDF.length);

		const { data, error } = await prof.storage.from(BUCKET).remove([chemin]);
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await tailleAuStockage(chemin)).toBeNull();
	});

	it('le prof remplace son propre PDF', async () => {
		const chemin = await deposerParLeProf();

		const { error } = await prof.storage.from(BUCKET).update(chemin, AUTRE_PDF, OPTIONS);
		expect(error).toBeNull();
		expect(await tailleAuStockage(chemin)).toBe(AUTRE_PDF.length);
	});

	it('un visiteur lit le PDF par l’API du stockage', async () => {
		const chemin = await deposerParLeProf();

		const { data, error } = await visiteur.storage.from(BUCKET).list('', { search: chemin });
		expect(error).toBeNull();
		expect(data?.map((fichier) => fichier.name)).toEqual([chemin]);
	});

	it.each([
		['l’admin', () => admin],
		['un élève', () => eleve],
		['un visiteur', () => visiteur]
	])('%s ne dépose rien', async (_qui, client) => {
		const chemin = nouveauChemin();

		const { error } = await client().storage.from(BUCKET).upload(chemin, PDF, OPTIONS);
		expect(error).not.toBeNull();
		expect(await tailleAuStockage(chemin)).toBeNull();
	});

	it.each([
		['l’admin', () => admin],
		['un élève', () => eleve],
		['un visiteur', () => visiteur]
	])('%s ne retire ni ne remplace le PDF du prof', async (_qui, client) => {
		const chemin = await deposerParLeProf();

		const retrait = await client().storage.from(BUCKET).remove([chemin]);
		expect(retrait.data ?? []).toEqual([]);

		const remplacement = await client().storage.from(BUCKET).update(chemin, AUTRE_PDF, OPTIONS);
		expect(remplacement.error).not.toBeNull();
		expect(await tailleAuStockage(chemin)).toBe(PDF.length);
	});

	/**
	 * La règle tient au PROPRIÉTAIRE du fichier, pas au rôle : la base n'admet qu'un
	 * prof, le fichier d'un autre est donc ici un fichier déposé par le serveur.
	 */
	it('le prof ne retire ni ne remplace un PDF qu’il n’a pas déposé', async () => {
		const chemin = nouveauChemin();
		const depot = await service.storage.from(BUCKET).upload(chemin, PDF, OPTIONS);
		expect(depot.error).toBeNull();

		const retrait = await prof.storage.from(BUCKET).remove([chemin]);
		expect(retrait.data ?? []).toEqual([]);

		const remplacement = await prof.storage.from(BUCKET).update(chemin, AUTRE_PDF, OPTIONS);
		expect(remplacement.error).not.toBeNull();
		expect(await tailleAuStockage(chemin)).toBe(PDF.length);
	});
});
