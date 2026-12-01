/**
 * Nom de groupe et partie d'une série — tests d'intégration
 * ==========================================================
 *
 * Chantier `bilan-chapitre`, PR 2, migration `*_serie_groupe_et_partie.sql`.
 * Question d'accès (phase 0 validée par David le 2026-12-01) : aucun nouvel
 * accès — les deux colonnes se lisent avec la ligne `series`.
 *
 * Ce qui est vérifié :
 * - le professeur écrit le nom de groupe et la partie de SA série ; un nom
 *   vide ou de plus de 80 caractères est refusé par la base ;
 * - le verrou (`series_lock_guard`) ne bloque PAS ces deux champs ;
 * - l'élève qui lit la série par le chapitre les lit aussi, sans pouvoir les
 *   changer ; celui d'une autre classe ne lit rien.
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
type Placement = { group_name: string | null; part_name: string | null };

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
const GROUP = 'Arbres pondérés et probabilités totales';
const PART = 'Probabilités conditionnelles';

// Variables
const service = createClient(SUPABASE_URL, SERVICE_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: Person;
/** Membre actif de la classe du chapitre. */
let student: Person;
/** Membre actif d'une autre classe. */
let elsewhere: Person;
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

async function placementTruth(id: string): Promise<Placement> {
	const { data, error } = await service
		.from('series')
		.select('group_name, part_name')
		.eq('id', id)
		.single();
	expect(error).toBeNull();
	return data as Placement;
}

describe('nom de groupe et partie d’une série', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		teacher = await person('teacher');
		student = await person('student');
		elsewhere = await person('student');

		const k1 = await TestData.class().withName('1SPE groupes GP').create();
		const k2 = await TestData.class().withName('2DE groupes GP').create();
		const { error } = await service.from('class_members').insert([
			{ class_id: k1.id, student_id: student.id, status: 'active' },
			{ class_id: k2.id, student_id: elsewhere.id, status: 'active' }
		]);
		expect(error, 'décor : inscriptions').toBeNull();

		const chapterId = await insertRow('class_chapters', {
			class_id: k1.id,
			title: 'Probabilités GP',
			display_order: 1,
			is_visible: true
		});
		seriesId = await insertRow('series', {
			title: 'Arbres GP',
			grade: '1_SPE',
			items: ITEMS,
			series_type: 'methods',
			created_by: teacher.id
		});
		await insertRow('chapter_series', {
			chapter_id: chapterId,
			series_id: seriesId,
			published_at: PAST
		});

		lockedSeriesId = await insertRow('series', {
			title: 'Verrouillée GP',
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

	it('le professeur écrit le nom de groupe et la partie de sa série', async () => {
		const { data, error } = await teacher.client
			.from('series')
			.update({ group_name: GROUP, part_name: PART })
			.eq('id', seriesId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await placementTruth(seriesId)).toEqual({ group_name: GROUP, part_name: PART });
	});

	it('un nom vide ou de plus de 80 caractères est refusé par la base', async () => {
		for (const update of [
			{ group_name: '   ' },
			{ part_name: '' },
			{ group_name: 'x'.repeat(81) },
			{ part_name: 'x'.repeat(81) }
		]) {
			const { error } = await teacher.client
				.from('series')
				.update(update)
				.eq('id', seriesId)
				.select('id');
			expect(error?.code, JSON.stringify(update).slice(0, 40)).toBe('23514');
		}
		expect(await placementTruth(seriesId)).toEqual({ group_name: GROUP, part_name: PART });
	});

	it('80 caractères passent', async () => {
		const { data, error } = await teacher.client
			.from('series')
			.update({ group_name: 'g'.repeat(80) })
			.eq('id', seriesId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		const { error: back } = await teacher.client
			.from('series')
			.update({ group_name: GROUP })
			.eq('id', seriesId)
			.select('id');
		expect(back).toBeNull();
	});

	it('série verrouillée : nom de groupe et partie se changent', async () => {
		const { data, error } = await teacher.client
			.from('series')
			.update({ group_name: 'Bilan', part_name: PART })
			.eq('id', lockedSeriesId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(await placementTruth(lockedSeriesId)).toEqual({ group_name: 'Bilan', part_name: PART });
	});

	it('l’élève de la classe lit le nom de groupe et la partie de la série du chapitre', async () => {
		const { data, error } = await student.client
			.from('series')
			.select('id, group_name, part_name')
			.eq('id', seriesId);
		expect(error).toBeNull();
		expect(data).toEqual([{ id: seriesId, group_name: GROUP, part_name: PART }]);
	});

	it('l’élève, qui lit la série, ne peut pas les changer : 0 ligne, rien de changé', async () => {
		const { data, error } = await student.client
			.from('series')
			.update({ group_name: 'Autre', part_name: null })
			.eq('id', seriesId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toEqual([]);
		expect(await placementTruth(seriesId)).toEqual({ group_name: GROUP, part_name: PART });
	});

	it('l’élève d’une autre classe ne lit pas la série', async () => {
		const { data, error } = await elsewhere.client
			.from('series')
			.select('id, group_name')
			.eq('id', seriesId);
		expect(error).toBeNull();
		expect(data).toEqual([]);
	});
});
