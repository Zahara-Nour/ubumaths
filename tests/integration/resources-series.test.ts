/**
 * La vue `resources` lit les SÉRIES (chantier cahier-de-texte, PR 1)
 * ==================================================================
 *
 * Migration `20261208180909_resources_series.sql` : une branche
 * `kind = 'series'` qui lit `series`. Question d'accès tranchée par David
 * (2026-12-08) : AUCUN accès nouveau. Vue `security_invoker` : le prof voit ses
 * séries, l'admin toutes, l'élève celles qu'il lisait déjà (ici : la série d'un
 * contrôle publié qui lui est assigné), anon rien. Mono-professeur : la série
 * d'un AUTRE auteur est celle de l'admin, que le prof ne voit pas.
 *
 * DOIVENT échouer sans la migration (« le prof voit sa série »).
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

// Types
type Person = { id: string; client: SupabaseClient };
type ResourceRow = {
	kind: string;
	id: string;
	title: string;
	subtitle: string | null;
	grades: string[] | null;
	status: string | null;
	is_public: boolean;
	owner_id: string | null;
	slug: string | null;
	updated_at: string | null;
};

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERVICE_KEY =
	process.env.SUPABASE_TEST_SERVICE_ROLE_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImV4cCI6MTk4MzgxMjk5Nn0.EGIM96RAZx35lJzdJsyH-qQwv8Hdp7fsn3W0YpN81IU';
const ITEMS = [{ category: 'entiers/1', quantity: 2, delay: 20 }];
/** Titre introuvable ailleurs : sert d'aiguille à `search_resources`. */
const NEEDLE = 'Qwxzv serie catalogue';

// Variables
const service = createClient(SUPABASE_URL, SERVICE_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});
const anon = createClient(SUPABASE_URL, ANON_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: Person;
let admin: Person;
/** Membre actif de K1, destinataire du contrôle publié qui utilise `assigned`. */
let studentIn: Person;
/** Membre actif de K2 : ne lit aucune série. */
let studentOut: Person;

/** Série seule, du prof : aucun élève ne la lit. */
let alone: string;
/** Série d'un contrôle publié assigné à K1. */
let assigned: string;
/** Série écrite par l'admin : le prof ne la voit pas. */
let adminOwned: string;

// Functions
async function signIn(email: string): Promise<SupabaseClient> {
	const client = createClient(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function person(role: 'student' | 'teacher' | 'admin'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await signIn(profile.email) };
}

async function createSeries(title: string, owner = teacher.id): Promise<string> {
	const { data, error } = await service
		.from('series')
		.insert({
			title,
			description: `Description de ${title}`,
			grade: '1_SPE',
			items: ITEMS,
			created_by: owner
		})
		.select('id')
		.single();
	expect(error, 'décor : série').toBeNull();
	return data!.id as string;
}

/** Les ids de série visibles par `client` dans la vue. */
async function viewIds(client: SupabaseClient): Promise<string[]> {
	const { data, error } = await client
		.from('resources')
		.select('id')
		.eq('kind', 'series')
		.in('id', [alone, assigned, adminOwned]);
	expect(error).toBeNull();
	return (data ?? []).map((row: { id: string }) => row.id).sort();
}

/** Les ids de série rendus par `search_resources` à `client`. */
async function searchIds(client: SupabaseClient): Promise<string[]> {
	const { data, error } = await client.rpc('search_resources', {
		p_query: NEEDLE,
		p_kinds: ['series']
	});
	expect(error).toBeNull();
	return ((data ?? []) as ResourceRow[]).map((row) => row.id).sort();
}

describe('vue resources : branche séries (20261208180909)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		teacher = await person('teacher');
		admin = await person('admin');
		studentIn = await person('student');
		studentOut = await person('student');

		const k1 = await TestData.class().withName('1re A séries ZZ').create();
		const k2 = await TestData.class().withName('1re B séries ZZ').create();
		const { error } = await service.from('class_members').insert([
			{ class_id: k1.id, student_id: studentIn.id, status: 'active' },
			{ class_id: k2.id, student_id: studentOut.id, status: 'active' }
		]);
		expect(error, 'décor : inscriptions').toBeNull();

		alone = await createSeries(`${NEEDLE} seule`);
		assigned = await createSeries(`${NEEDLE} du contrôle`);
		adminOwned = await createSeries(`${NEEDLE} de l’admin`, admin.id);

		const { data: evaluation, error: evaluationError } = await service
			.from('evaluations')
			.insert({
				series_id: assigned,
				form: 'interactive',
				status: 'published',
				created_by: teacher.id
			})
			.select('id')
			.single();
		expect(evaluationError, 'décor : contrôle').toBeNull();
		const { error: assignError } = await service.from('evaluation_assignments').insert({
			evaluation_id: evaluation!.id,
			assigned_by: teacher.id,
			class_id: k1.id
		});
		expect(assignError, 'décor : assignation').toBeNull();
	}, 180_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('le prof voit sa série dans la vue, colonnes issues de la série', async () => {
		const { data, error } = await teacher.client
			.from('resources')
			.select('*')
			.eq('kind', 'series')
			.eq('id', alone)
			.single();
		expect(error).toBeNull();
		const row = data as ResourceRow;
		expect(row.title).toBe(`${NEEDLE} seule`);
		expect(row.subtitle).toBe(`Description de ${NEEDLE} seule`);
		expect(row.grades).toEqual(['1_SPE']);
		expect(row.status).toBeNull();
		expect(row.is_public).toBe(false);
		expect(row.owner_id).toBe(teacher.id);
		expect(row.slug).toBeNull();
	});

	it('le prof trouve ses deux séries par search_resources', async () => {
		expect(await searchIds(teacher.client)).toEqual([alone, assigned].sort());
	});

	it('un contrôle et sa série sont deux lignes, chacune de son type', async () => {
		const { data, error } = await teacher.client.rpc('search_resources', {
			p_query: `${NEEDLE} du contrôle`
		});
		expect(error).toBeNull();
		const kinds = ((data ?? []) as ResourceRow[]).map((row) => row.kind).sort();
		expect(kinds).toEqual(['assessment', 'series']);
	});

	it('l’admin voit toutes les séries', async () => {
		expect(await viewIds(admin.client)).toEqual([alone, assigned, adminOwned].sort());
	});

	it('le prof ne voit pas une série dont il n’est pas l’auteur', async () => {
		expect(await viewIds(teacher.client)).toEqual([alone, assigned].sort());
	});

	it('l’élève ne voit que la série qu’il lisait déjà (son contrôle publié)', async () => {
		expect(await viewIds(studentIn.client)).toEqual([assigned]);
	});

	it('l’élève sans contrôle ni chapitre ne voit aucune série', async () => {
		expect(await viewIds(studentOut.client)).toEqual([]);
		expect(await searchIds(studentOut.client)).toEqual([]);
	});

	it('chaque compte voit dans la vue exactement les séries qu’il lit dans la table', async () => {
		// « Aucun accès nouveau », prouvé pour tous les chemins de lecture d'une
		// série (contrôle, chapitre…) et pas seulement pour ceux posés ici.
		for (const [name, who] of [
			['prof', teacher],
			['admin', admin],
			['élève destinataire', studentIn],
			['élève hors classe', studentOut]
		] as const) {
			const { data: inTable, error } = await who.client.from('series').select('id');
			expect(error, name).toBeNull();
			const { data: inView, error: viewError } = await who.client
				.from('resources')
				.select('id')
				.eq('kind', 'series');
			expect(viewError, name).toBeNull();
			const ids = (rows: { id: string }[] | null) => (rows ?? []).map((r) => r.id).sort();
			expect(ids(inView), name).toEqual(ids(inTable));
		}
	});

	it('anon ne lit ni la vue ni la recherche', async () => {
		const { data: rows, error: viewError } = await anon
			.from('resources')
			.select('id')
			.eq('id', alone);
		// Aucun droit sur la vue : refus explicite, pas zéro ligne.
		expect(viewError?.code).toBe('42501');
		expect(rows).toBeNull();
		const { data, error } = await anon.rpc('search_resources', {
			p_query: NEEDLE,
			p_kinds: ['series']
		});
		expect(error).not.toBeNull();
		expect(data).toBeNull();
	});

	it('la branche séries compte exactement les séries', async () => {
		const { count: inView } = await service
			.from('resources')
			.select('id', { count: 'exact', head: true })
			.eq('kind', 'series');
		const { count: inTable } = await service
			.from('series')
			.select('id', { count: 'exact', head: true });
		expect(inView).toBe(inTable);
	});
});
