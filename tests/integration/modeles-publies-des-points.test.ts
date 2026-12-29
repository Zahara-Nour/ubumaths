/**
 * Modèles publiés des points en UNE demande à la base (`published_point_templates`)
 * =================================================================================
 *
 * Écart V439 : en fin de série, le calcul des Mathoux lisait les tags du parcours
 * en 19 lectures simultanées et saturait la base ; le retour au chapitre attendait
 * derrière. La fonction rend en un appel, pour une liste de points, les modèles
 * PUBLIÉS de chacun (`{ point: [[modèle, durée], …] }`).
 *
 * Ce fichier prouve, avec de vrais comptes :
 *   - même contenu que l'ancienne lecture (tags joints aux modèles publiés) ;
 *   - un brouillon ne compte jamais, même pour le prof, à qui la RLS l'ouvre ;
 *   - plus de 1 000 tags : rien n'est tronqué (plafond de lignes de PostgREST) ;
 *   - liste de plus de 5 000 points refusée, visiteur anonyme refusé.
 *
 * Tous DOIVENT échouer sans la migration `published_point_templates`, sauf le témoin
 * « la RLS ouvre bien le brouillon au prof ».
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';

type Client = SupabaseClient<Database>;

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const TAG = `itest-modeles-points-${Date.now().toString(36)}`;
/** Au-delà du plafond de 1 000 lignes de PostgREST */
const MANY = 1100;

const service = createServiceRoleClient();
let eleve: Client;
let prof: Client;
let nodeId: string;
const points: Record<string, string> = {};
const templates: Record<string, string> = {};

function newClient(): Client {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<Client> {
	const client = newClient();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return client;
}

async function insertNode(kind: string, parentId: string | null): Promise<string> {
	const { data, error } = await service
		.from('classification_nodes')
		.insert({ kind, name: `${TAG} ${kind}`, parent_id: parentId })
		.select('id')
		.single();
	if (error || !data) throw new Error(`décor : nœud : ${error?.message}`);
	return data.id;
}

async function insertPoint(label: string, grade = '2'): Promise<void> {
	const { data, error } = await service
		.from('curriculum_points')
		.insert({
			kind: 'savoir_faire',
			name: `${TAG} ${label}`,
			code: `${TAG}-${label}`,
			grade,
			node_id: nodeId
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`décor : point ${label} : ${error?.message}`);
	points[label] = data.id;
}

function templateRow(label: string, delay: number | null) {
	return {
		title: `${TAG} ${label}`,
		type: 'numerical_exact',
		level: 1,
		grades: ['6'],
		status: 'published',
		variations: [{}],
		classification_node_id: nodeId,
		delay
	};
}

async function insertTemplate(label: string, delay: number | null, on: string[]): Promise<void> {
	const { data, error } = await service
		.from('question_templates')
		.insert(templateRow(label, delay))
		.select('id')
		.single();
	if (error || !data) throw new Error(`décor : modèle ${label} : ${error?.message}`);
	templates[label] = data.id;
	const tags = await service
		.from('question_template_points')
		.insert(on.map((p) => ({ template_id: data.id, point_id: points[p] })));
	if (tags.error) throw new Error(`décor : tags ${label} : ${tags.error.message}`);
}

const ids = (...labels: string[]) => labels.map((l) => points[l]);

describe('published_point_templates : les modèles publiés des points en une demande', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		const profilEleve = await TestData.profile().withRole('student').create();
		const profilProf = await TestData.profile().withRole('teacher').create();
		eleve = await clientFor(profilEleve.email);
		prof = await clientFor(profilProf.email);

		nodeId = await insertNode('notion', await insertNode('branch', null));
		for (const label of ['deux', 'brouillon', 'vide', 'foule']) await insertPoint(label);
		await insertPoint('autre_niveau', '3');

		await insertTemplate('a', 30, ['deux', 'autre_niveau']);
		await insertTemplate('b', null, ['deux']);
		// Un modèle a au plus un point par programme : un brouillon par point
		await insertTemplate('c', 10, ['deux']);
		await insertTemplate('d', 10, ['brouillon']);
		const draft = await service
			.from('question_templates')
			.update({ status: 'draft' })
			.in('id', [templates.c, templates.d])
			.select('id');
		if (draft.data?.length !== 2) throw new Error(`décor : brouillon : ${draft.error?.message}`);

		const many = await service
			.from('question_templates')
			.insert(Array.from({ length: MANY }, (_, i) => templateRow(`foule ${i}`, 20)));
		if (many.error) throw new Error(`décor : foule : ${many.error.message}`);
		const pg = await getPostgresClient();
		await pg.query(
			'insert into public.question_template_points (template_id, point_id) select id, $1 from public.question_templates where title like $2',
			[points.foule, `${TAG} foule %`]
		);
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query(
			'delete from public.question_template_points where template_id in (select id from public.question_templates where title like $1)',
			[`${TAG}%`]
		);
		await pg.query('delete from public.question_templates where title like $1', [`${TAG}%`]);
		await pg.query('delete from public.curriculum_points where code like $1', [`${TAG}%`]);
		for (const kind of ['notion', 'branch']) {
			await pg.query('delete from public.classification_nodes where kind = $1 and name like $2', [
				kind,
				`${TAG}%`
			]);
		}
		await cleanupAllTestData();
	});

	it.each([
		['élève', () => eleve],
		['prof', () => prof]
	])('%s : les modèles publiés de chaque point, jamais un brouillon', async (_role, client) => {
		const { data, error } = await client().rpc('published_point_templates', {
			p_point_ids: ids('deux', 'brouillon', 'vide', 'autre_niveau')
		});
		expect(error).toBeNull();
		const expected = [
			[templates.a, 30],
			[templates.b, null]
		].sort((x, y) => (String(x[0]) < String(y[0]) ? -1 : 1));
		// Ni `brouillon` ni `vide` : un point sans modèle publié n'a pas d'entrée
		expect(data).toEqual({
			[points.deux]: expected,
			[points.autre_niveau]: [[templates.a, 30]]
		});
	});

	it('même contenu que l’ancienne lecture (tags joints aux modèles publiés), aux droits de l’élève', async () => {
		const list = ids('deux', 'brouillon', 'vide', 'autre_niveau');
		const old = await eleve
			.from('question_template_points')
			.select('point_id, template_id, question_templates!inner(status, delay)')
			.eq('question_templates.status', 'published')
			.in('point_id', list)
			.order('point_id')
			.order('template_id');
		expect(old.error).toBeNull();
		expect(old.data?.length).toBe(3);
		const expected: Record<string, unknown[]> = {};
		for (const row of old.data ?? []) {
			(expected[row.point_id] ??= []).push([row.template_id, row.question_templates.delay]);
		}
		const { data, error } = await eleve.rpc('published_point_templates', { p_point_ids: list });
		expect(error).toBeNull();
		expect(data).toEqual(expected);
	});

	it('la RLS ouvre bien le brouillon au prof : c’est la fonction qui l’écarte', async () => {
		const { data } = await prof.from('question_templates').select('id').eq('id', templates.c);
		expect(data).toHaveLength(1);
	});

	it(`${MANY} modèles sur un point : aucun n’est tronqué`, async () => {
		const { data, error } = await eleve.rpc('published_point_templates', {
			p_point_ids: ids('foule')
		});
		expect(error).toBeNull();
		expect((data as Record<string, unknown[]>)[points.foule]).toHaveLength(MANY);
	});

	it('liste vide ou points inconnus : objet vide', async () => {
		for (const list of [[], [crypto.randomUUID()]]) {
			const { data, error } = await eleve.rpc('published_point_templates', { p_point_ids: list });
			expect(error).toBeNull();
			expect(data).toEqual({});
		}
	});

	it('plus de 5 000 points : refusé', async () => {
		const { data, error } = await eleve.rpc('published_point_templates', {
			p_point_ids: Array.from({ length: 5001 }, () => crypto.randomUUID())
		});
		expect(data).toBeNull();
		expect(error?.code).toBe('22023');
	});

	it('un visiteur anonyme est refusé', async () => {
		const { data, error } = await newClient().rpc('published_point_templates', {
			p_point_ids: ids('deux')
		});
		expect(data).toBeNull();
		expect(error?.code).toBe('42501');
	});
});
