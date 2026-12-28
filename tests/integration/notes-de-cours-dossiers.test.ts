/**
 * « Notes de cours » : dossier Drive d'une classe (nécessite une base locale)
 * ===========================================================================
 *
 * Migration : 20261228112949_notes_de_cours_dossiers.sql
 *
 *  - le professeur associe, relit, masque et dissocie ;
 *  - un dossier ne va qu'à UNE classe, une classe n'a qu'UN dossier ;
 *  - un élève, même inscrit dans la classe, ne lit ni n'écrit les deux tables ;
 *  - un visiteur sans compte n'y a aucun droit ;
 *  - dissocier efface les masquages.
 *
 * ⚠️ La RLS refuse en silence : chaque refus est relu avec le client service.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const DOSSIER_A = 'dossierFictifClasseA';
const DOSSIER_B = 'dossierFictifClasseB';
const NOTE = 'noteFictiveUn';

function anonClient(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = anonClient();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

describe('« Notes de cours » : dossiers et masquages', () => {
	const service = createServiceRoleClient();
	let prof: SupabaseClient<Database>;
	let eleve: SupabaseClient<Database>;
	let classA: string;
	let classB: string;

	async function dossiers() {
		const { data, error } = await service
			.from('class_note_folders')
			.select('class_id, drive_folder_id')
			.in('class_id', [classA, classB]);
		if (error) throw new Error(error.message);
		return data;
	}

	async function masquees() {
		const { data, error } = await service
			.from('class_note_hidden_files')
			.select('drive_file_id')
			.eq('class_id', classA);
		if (error) throw new Error(error.message);
		return data.map((ligne) => ligne.drive_file_id);
	}

	async function associerA() {
		const { data, error } = await prof
			.from('class_note_folders')
			.insert({ class_id: classA, drive_folder_id: DOSSIER_A, folder_name: '1re A' })
			.select('class_id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const profProfile = await TestData.profile().withRole('teacher').create();
		prof = await clientFor(profProfile.email);
		const eleveProfile = await TestData.profile().withRole('student').create();
		eleve = await clientFor(eleveProfile.email);
		classA = (await TestData.class().withName('Notes de cours A').create()).id;
		classB = (await TestData.class().withName('Notes de cours B').create()).id;
		const { error } = await service
			.from('class_members')
			.insert({ class_id: classA, student_id: eleveProfile.id, status: 'active' });
		if (error) throw new Error(`inscription : ${error.message}`);
	});

	beforeEach(async () => {
		const { error } = await service
			.from('class_note_folders')
			.delete()
			.in('class_id', [classA, classB]);
		if (error) throw new Error(error.message);
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('le professeur associe un dossier et le relit', async () => {
		await associerA();
		const { data } = await prof.from('class_note_folders').select('*').eq('class_id', classA);
		expect(data).toEqual([
			expect.objectContaining({ drive_folder_id: DOSSIER_A, folder_name: '1re A' })
		]);
	});

	it('refuse le même dossier pour une seconde classe', async () => {
		await associerA();
		const { error } = await prof
			.from('class_note_folders')
			.insert({ class_id: classB, drive_folder_id: DOSSIER_A, folder_name: '1re A' });
		expect(error?.code).toBe('23505');
		expect(await dossiers()).toEqual([{ class_id: classA, drive_folder_id: DOSSIER_A }]);
	});

	it('refuse un second dossier pour la même classe', async () => {
		await associerA();
		const { error } = await prof
			.from('class_note_folders')
			.insert({ class_id: classA, drive_folder_id: DOSSIER_B, folder_name: 'autre' });
		expect(error?.code).toBe('23505');
	});

	it('refuse un identifiant de dossier mal formé', async () => {
		const { error } = await prof
			.from('class_note_folders')
			.insert({ class_id: classA, drive_folder_id: "x' or '1'='1", folder_name: 'x' });
		expect(error?.code).toBe('23514');
	});

	it('dissocier le dossier efface ses masquages', async () => {
		await associerA();
		const { error } = await prof
			.from('class_note_hidden_files')
			.insert({ class_id: classA, drive_file_id: NOTE });
		expect(error).toBeNull();
		expect(await masquees()).toEqual([NOTE]);

		const { data } = await prof
			.from('class_note_folders')
			.delete()
			.eq('class_id', classA)
			.select('class_id');
		expect(data).toHaveLength(1);
		expect(await masquees()).toEqual([]);
	});

	it('un élève de la classe ne lit ni le dossier ni les masquages', async () => {
		await associerA();
		await service.from('class_note_hidden_files').insert({ class_id: classA, drive_file_id: NOTE });
		// Décor : les lignes existent bien, le vide vient donc du refus.
		expect(await dossiers()).toHaveLength(1);
		expect(await masquees()).toHaveLength(1);

		const lus = await eleve.from('class_note_folders').select('*');
		const caches = await eleve.from('class_note_hidden_files').select('*');
		expect(lus.error).toBeNull();
		expect(lus.data).toEqual([]);
		expect(caches.error).toBeNull();
		expect(caches.data).toEqual([]);
	});

	it('un élève ne peut ni associer, ni détourner, ni réafficher', async () => {
		const ajout = await eleve
			.from('class_note_folders')
			.insert({ class_id: classA, drive_folder_id: DOSSIER_B, folder_name: 'x' });
		expect(ajout.error?.code).toBe('42501');

		await associerA();
		await service.from('class_note_hidden_files').insert({ class_id: classA, drive_file_id: NOTE });
		await eleve
			.from('class_note_folders')
			.update({ drive_folder_id: DOSSIER_B })
			.eq('class_id', classA);
		await eleve.from('class_note_hidden_files').delete().eq('class_id', classA);
		expect(await dossiers()).toEqual([{ class_id: classA, drive_folder_id: DOSSIER_A }]);
		expect(await masquees()).toEqual([NOTE]);
	});

	it('un visiteur sans compte n’a aucun droit sur les deux tables', async () => {
		await associerA();
		const anon = anonClient();
		expect((await anon.from('class_note_folders').select('*')).error?.code).toBe('42501');
		expect((await anon.from('class_note_hidden_files').select('*')).error?.code).toBe('42501');
	});
});
