/**
 * L188 — « cette fiche est-elle un sujet d'évaluation pas encore passé ? »
 * =======================================================================
 *
 * Migration : 20261213093307_sujet_evaluation_pas_encore_ouvert.sql
 * Accès tranché par David le 2026-12-13 : prof et admin reçoivent un booléen
 * seul (ni date ni classe) ; élève et visiteur sont refusés.
 *
 * Les appelants sont de vrais rôles connectés : le client service contourne
 * tout et ne prouverait rien sur ce qui est refusé.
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
import { isUnreleasedAssessmentWorksheet } from '#lib/server/journal-assessments.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

// Appel non typé : la fonction n'est pas dans `database.ts` quand la preuve
// rouge est jouée (migration absente).
type Rpc = (
	fn: string,
	args: Record<string, unknown>
) => PromiseLike<{ data: unknown; error: { code?: string; message: string } | null }>;

const service = createServiceRoleClient();

function rpc(client: SupabaseClient<Database>): Rpc {
	return client.rpc.bind(client) as unknown as Rpc;
}

function dayOffset(days: number): string {
	const d = new Date();
	d.setUTCDate(d.getUTCDate() + days);
	return d.toISOString().slice(0, 10);
}

describe('is_unreleased_assessment_worksheet (L188)', () => {
	let teacherId: string;
	let teacherEmail: string;
	let studentEmail: string;
	let classA: string;
	let classB: string;
	let aVenir: string;
	let passe: string;
	let ordinaire: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacher = await TestData.profile().withRole('teacher').create();
		teacherId = teacher.id;
		teacherEmail = teacher.email;
		const student = await TestData.profile().withRole('student').create();
		studentEmail = student.email;
		classA = (await TestData.class().withName('Classe A').create()).id;
		classB = (await TestData.class().withName('Classe B').create()).id;

		const ids: string[] = [];
		for (const titre of ['Sujet à venir', 'Sujet passé', 'Fiche ordinaire']) {
			const { data, error } = await service
				.from('worksheets')
				.insert({ title: titre, type: 'worksheet', status: 'published', created_by: teacherId })
				.select('id')
				.single();
			if (error) throw new Error(`fiche : ${error.message}`);
			ids.push(data.id);
		}
		[aVenir, passe, ordinaire] = ids;

		const seances = [
			// Passé pour la classe A, à venir (brouillon) pour la classe B : encore caché.
			{
				class_id: classA,
				entry_date: dayOffset(-3),
				is_published: true,
				assessment_worksheet_ids: [aVenir]
			},
			{
				class_id: classB,
				entry_date: dayOffset(2),
				is_published: false,
				assessment_worksheet_ids: [aVenir]
			},
			{
				class_id: classB,
				entry_date: dayOffset(-2),
				is_published: true,
				assessment_worksheet_ids: [passe]
			}
		];
		const { error } = await service.from('class_journal_entries').insert(seances);
		if (error) throw new Error(`séances : ${error.message}`);
	});

	afterAll(async () => {
		await service.from('class_journal_entries').delete().in('class_id', [classA, classB]);
		await service.from('worksheets').delete().in('id', [aVenir, passe, ordinaire]);
		await cleanupAllTestData();
	});

	async function demander(client: SupabaseClient<Database>, id: string) {
		return rpc(client)('is_unreleased_assessment_worksheet', { p_worksheet_id: id });
	}

	it('prof : vrai pour un sujet dont une séance n’est pas encore finie', async () => {
		const prof = await createAuthenticatedClient(teacherEmail);
		expect(await demander(prof, aVenir)).toMatchObject({ data: true, error: null });
	});

	it('prof : faux pour un sujet déjà passé partout, et pour une fiche ordinaire', async () => {
		const prof = await createAuthenticatedClient(teacherEmail);
		expect(await demander(prof, passe)).toMatchObject({ data: false, error: null });
		expect(await demander(prof, ordinaire)).toMatchObject({ data: false, error: null });
	});

	it('élève : refusé (42501)', async () => {
		const eleve = await createAuthenticatedClient(studentEmail);
		const { data, error } = await demander(eleve, aVenir);
		expect(data).toBeNull();
		expect(error?.code).toBe('42501');
	});

	it('visiteur : refusé', async () => {
		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data, error } = await demander(anon, aVenir);
		expect(data).toBeNull();
		expect(error).not.toBeNull();
	});

	it('module serveur : même réponse sous la session du prof', async () => {
		const prof = await createAuthenticatedClient(teacherEmail);
		expect(await isUnreleasedAssessmentWorksheet(prof, aVenir)).toBe(true);
		expect(await isUnreleasedAssessmentWorksheet(prof, ordinaire)).toBe(false);
	});
});
