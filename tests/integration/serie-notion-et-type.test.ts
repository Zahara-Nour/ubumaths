/**
 * Notion et type d'une série, forme Saisie au rattachement — tests d'intégration
 * ==============================================================================
 *
 * Chantier `bilan-chapitre`, migration `*_serie_notion_et_type.sql`. Question
 * d'accès (validée par David le 2026-12-01) : aucun nouvel accès — les deux
 * colonnes se lisent avec la ligne `series`, par ceux qui la lisent déjà.
 *
 * Ce qui est vérifié :
 * - le professeur écrit la notion et le type de SA série ; un type hors liste
 *   est refusé par la base ;
 * - le verrou (`series_lock_guard`) ne bloque PAS la notion et le type d'une
 *   série verrouillée, mais bloque toujours son titre ;
 * - l'élève qui lit la série par le chapitre lit aussi notion et type ; celui
 *   d'une autre classe ne lit rien ;
 * - un rattachement en forme `typing` (Saisie) est accepté, une forme inconnue
 *   refusée.
 *
 * ⚠️ La RLS échoue en silence : chaque écriture est relue (service_role).
 *
 * DOIVENT échouer sans la migration.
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

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERVICE_KEY =
	process.env.SUPABASE_TEST_SERVICE_ROLE_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImV4cCI6MTk4MzgxMjk5Nn0.EGIM96RAZx35lJzdJsyH-qQwv8Hdp7fsn3W0YpN81IU';
const ITEMS = [{ templateId: '0a11f0e0-0000-4000-8000-00000000c5d2', quantity: 4, delay: 20 }];
const PAST = new Date(Date.now() - 3600_000).toISOString();

// Variables
const service = createClient(SUPABASE_URL, SERVICE_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: Person;
/** Membre actif de la classe du chapitre. */
let student: Person;
/** Membre actif d'une autre classe. */
let elsewhere: Person;
let chapterId: string;
let notionId: string;
/** Série rattachée et publiée. */
let seriesId: string;
/** Série verrouillée : une séance d'élève existe sur son évaluation. */
let lockedSeriesId: string;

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

async function person(role: 'student' | 'teacher'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await signIn(profile.email) };
}

async function insertRow(table: string, row: Record<string, unknown>): Promise<string> {
	const { data, error } = await service.from(table).insert(row).select('id').single();
	if (error) throw new Error(`décor ${table} : ${error.message}`);
	return (data as { id: string }).id;
}

async function seriesTruth(id: string) {
	const { data, error } = await service
		.from('series')
		.select('title, notion_node_id, series_type')
		.eq('id', id)
		.single();
	expect(error).toBeNull();
	return data as { title: string; notion_node_id: string | null; series_type: string | null };
}

describe('notion et type d’une série', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		teacher = await person('teacher');
		student = await person('student');
		elsewhere = await person('student');

		const k1 = await TestData.class().withName('1SPE bilan chapitre BC').create();
		const k2 = await TestData.class().withName('2DE bilan chapitre BC').create();
		const { error } = await service.from('class_members').insert([
			{ class_id: k1.id, student_id: student.id, status: 'active' },
			{ class_id: k2.id, student_id: elsewhere.id, status: 'active' }
		]);
		expect(error, 'décor : inscriptions').toBeNull();

		const { data: node, error: nodeError } = await service
			.from('classification_nodes')
			.select('id')
			.eq('kind', 'notion')
			.limit(1)
			.single();
		expect(nodeError, 'décor : une notion de l’arbre').toBeNull();
		notionId = (node as { id: string }).id;

		chapterId = await insertRow('class_chapters', {
			class_id: k1.id,
			title: 'Probabilités BC',
			display_order: 1,
			is_visible: true
		});
		seriesId = await insertRow('series', {
			title: 'Arbres BC',
			grade: '1_SPE',
			items: ITEMS,
			created_by: teacher.id
		});
		await insertRow('chapter_series', {
			chapter_id: chapterId,
			series_id: seriesId,
			published_at: PAST
		});

		lockedSeriesId = await insertRow('series', {
			title: 'Verrouillée BC',
			grade: '1_SPE',
			items: ITEMS,
			created_by: teacher.id
		});
		const evaluationId = await insertRow('evaluations', {
			series_id: lockedSeriesId,
			form: 'interactive',
			status: 'published',
			created_by: teacher.id
		});
		await insertRow('test_sessions', {
			user_id: student.id,
			mode: 'interactive',
			items: ITEMS,
			total_questions: 2,
			evaluation_id: evaluationId
		});
	}, 180_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('le professeur écrit la notion et le type de sa série', async () => {
		const { data, error } = await teacher.client
			.from('series')
			.update({ notion_node_id: notionId, series_type: 'methods' })
			.eq('id', seriesId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await seriesTruth(seriesId)).toMatchObject({
			notion_node_id: notionId,
			series_type: 'methods'
		});
	});

	it('un type hors liste est refusé par la base', async () => {
		const { error } = await teacher.client
			.from('series')
			.update({ series_type: 'quiz' })
			.eq('id', seriesId)
			.select('id');
		expect(error?.code).toBe('23514');
		expect((await seriesTruth(seriesId)).series_type).toBe('methods');
	});

	it('série verrouillée : notion et type se changent, le titre reste bloqué', async () => {
		const typed = await teacher.client
			.from('series')
			.update({ notion_node_id: notionId, series_type: 'review' })
			.eq('id', lockedSeriesId)
			.select('id');
		expect(typed.error).toBeNull();
		expect(typed.data).toHaveLength(1);
		expect(await seriesTruth(lockedSeriesId)).toMatchObject({ series_type: 'review' });

		const renamed = await teacher.client
			.from('series')
			.update({ title: 'Renommée BC' })
			.eq('id', lockedSeriesId)
			.select('id');
		expect(renamed.error?.code).toBe('UBS01');
		expect((await seriesTruth(lockedSeriesId)).title).toBe('Verrouillée BC');
	});

	it('l’élève de la classe lit la notion et le type de la série du chapitre', async () => {
		const { data, error } = await student.client
			.from('series')
			.select('id, notion_node_id, series_type')
			.eq('id', seriesId);
		expect(error).toBeNull();
		expect(data).toEqual([{ id: seriesId, notion_node_id: notionId, series_type: 'methods' }]);
	});

	it('l’élève, qui lit la série, ne peut pas en changer le type : 0 ligne, rien de changé', async () => {
		const { data, error } = await student.client
			.from('series')
			.update({ series_type: 'review', notion_node_id: null })
			.eq('id', seriesId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toEqual([]);
		expect(await seriesTruth(seriesId)).toMatchObject({
			notion_node_id: notionId,
			series_type: 'methods'
		});
	});

	it('l’élève d’une autre classe ne lit pas la série', async () => {
		const { data, error } = await elsewhere.client.from('series').select('id').eq('id', seriesId);
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it('un rattachement en Saisie est accepté, une forme inconnue refusée', async () => {
		const typing = await teacher.client
			.from('chapter_series')
			.update({ form: 'typing' })
			.eq('chapter_id', chapterId)
			.select('form');
		expect(typing.error).toBeNull();
		expect(typing.data).toEqual([{ form: 'typing' }]);

		const unknown = await teacher.client
			.from('chapter_series')
			.update({ form: 'course' })
			.eq('chapter_id', chapterId)
			.select('form');
		expect(unknown.error?.code).toBe('23514');
	});
});
