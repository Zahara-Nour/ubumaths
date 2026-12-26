/**
 * La vue `resources` lit les exercices BLOCS (chantier mon-travail, PR 4)
 * =======================================================================
 *
 * Migration `20261213084723_resources_blocs.sql` : une branche
 * `kind = 'blockly_exercise'` qui lit `blockly_exercises`. Question d'accès tranchée par
 * David (2026-12-13) : AUCUN accès nouveau. Vue `security_invoker` : le prof voit les
 * siens et les publics, l'élève les publics et ceux qu'on lui a donnés, anon rien.
 * Exercice archivé : `status = 'archive'`.
 *
 * DOIVENT échouer sans la migration (« le prof voit son exercice »).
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
type ResourceRow = { kind: string; id: string; status: string | null; owner_id: string | null };

// Constantes
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERVICE_KEY =
	process.env.SUPABASE_TEST_SERVICE_ROLE_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImV4cCI6MTk4MzgxMjk5Nn0.EGIM96RAZx35lJzdJsyH-qQwv8Hdp7fsn3W0YpN81IU';
const DEPART = { blocks: { languageVersion: 0, blocks: [] } };
/** Titre introuvable ailleurs : sert d'aiguille à `search_resources`. */
const NEEDLE = 'Qwxzv blocs catalogue';

// Variables
const service = createClient(SUPABASE_URL, SERVICE_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});
const anon = createClient(SUPABASE_URL, ANON_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: Person;
/** Autre auteur : l'admin (mono-professeur, un seul compte prof). */
let otherTeacher: Person;
/** Membre actif de K1, à qui `given` est donné par sa classe. */
let student: Person;
/** Élève d'une autre classe, sans aucun exercice donné. */
let outsider: Person;
/** Ancien membre de K1 (inscription inactive). */
let formerMember: Person;

/** Exercice privé du prof, donné à K1. */
let given: string;
/** Exercice privé du prof, donné à personne. */
let alone: string;
/** Exercice public d'un autre prof. */
let othersPublic: string;
/** Exercice privé d'un autre prof. */
let othersPrivate: string;
/** Exercice privé du prof, archivé. */
let archived: string;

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

async function createExercise(
	title: string,
	authorId: string,
	isPublic: boolean,
	archivedAt: string | null = null
): Promise<string> {
	const { data, error } = await service
		.from('blockly_exercises')
		.insert({
			author_id: authorId,
			title: `${NEEDLE} ${title}`,
			is_public: isPublic,
			starter: DEPART,
			archived_at: archivedAt
		})
		.select('id')
		.single();
	expect(error, 'décor : exercice').toBeNull();
	return data!.id as string;
}

/** Les ids d'exercice Blocs visibles par `client` dans la vue. */
async function viewIds(client: SupabaseClient): Promise<string[]> {
	const { data, error } = await client
		.from('resources')
		.select('id')
		.eq('kind', 'blockly_exercise')
		.in('id', [given, alone, othersPublic, othersPrivate, archived]);
	expect(error).toBeNull();
	return (data ?? []).map((row: { id: string }) => row.id).sort();
}

describe('vue resources : branche exercices Blocs (20261213084723)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();

		teacher = await person('teacher');
		otherTeacher = await person('admin');
		student = await person('student');
		outsider = await person('student');
		formerMember = await person('student');

		const k1 = await TestData.class().withName('5e A blocs ZZ').create();
		const k2 = await TestData.class().withName('5e B blocs ZZ').create();
		const { error } = await service.from('class_members').insert([
			{ class_id: k1.id, student_id: student.id, status: 'active' },
			{ class_id: k2.id, student_id: outsider.id, status: 'active' },
			{ class_id: k1.id, student_id: formerMember.id, status: 'archived' }
		]);
		expect(error, 'décor : inscription').toBeNull();

		given = await createExercise('donné', teacher.id, false);
		alone = await createExercise('seul', teacher.id, false);
		othersPublic = await createExercise('public', otherTeacher.id, true);
		othersPrivate = await createExercise('privé', otherTeacher.id, false);
		archived = await createExercise('archivé', teacher.id, false, new Date().toISOString());

		const { error: assignError } = await service.from('blockly_exercise_assignments').insert({
			exercise_id: given,
			class_id: k1.id,
			assigned_by: teacher.id
		});
		expect(assignError, 'décor : affectation').toBeNull();
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it('le prof voit ses exercices et les publics, pas le privé de l’admin', async () => {
		expect(await viewIds(teacher.client)).toEqual([given, alone, othersPublic, archived].sort());
	});

	it('l’élève voit les publics et celui qu’on lui a donné', async () => {
		expect(await viewIds(student.client)).toEqual([given, othersPublic].sort());
	});

	it('un élève d’une autre classe ne voit que le public', async () => {
		expect(await viewIds(outsider.client)).toEqual([othersPublic]);
	});

	it('un ancien membre de la classe ne voit plus l’exercice donné', async () => {
		expect(await viewIds(formerMember.client)).toEqual([othersPublic]);
	});

	it('l’admin ne voit que les publics (et les siens)', async () => {
		expect(await viewIds(otherTeacher.client)).toEqual([othersPublic, othersPrivate].sort());
	});

	it('anon ne lit rien de la vue', async () => {
		const { data } = await anon
			.from('resources')
			.select('id')
			.eq('kind', 'blockly_exercise')
			.in('id', [othersPublic]);
		expect(data ?? []).toEqual([]);
	});

	it('un exercice archivé porte le statut « archive », son auteur pour propriétaire', async () => {
		const { data, error } = await teacher.client
			.from('resources')
			.select('kind, id, status, owner_id')
			.eq('id', archived)
			.single();
		expect(error).toBeNull();
		expect(data as ResourceRow).toMatchObject({
			kind: 'blockly_exercise',
			status: 'archive',
			owner_id: teacher.id
		});
	});

	it('search_resources trouve les exercices Blocs du prof par le type', async () => {
		const { data, error } = await teacher.client.rpc('search_resources', {
			p_query: NEEDLE,
			p_kinds: ['blockly_exercise']
		});
		expect(error).toBeNull();
		const ids = ((data ?? []) as ResourceRow[]).map((row) => row.id).sort();
		expect(ids).toEqual([given, alone, othersPublic, archived].sort());
	});
});
