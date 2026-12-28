/**
 * Liens « Calendrier public » du professeur (`busy_calendars`), S6
 * ===============================================================
 *
 * Validé par David le 2026-12-27 : le lien est lu par le serveur seul, jamais réaffiché, pas même
 * au professeur, qui lit seulement le nom et la date d'ajout des siens.
 *
 * DOIT échouer sans la migration `…_heures_prises_agenda.sql`.
 *
 * @vitest-environment node
 */
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const service = createServiceRoleClient();
const visitor = createClient<Database>(SUPABASE_URL, ANON_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: SupabaseClient<Database>;
let admin: SupabaseClient<Database>;
let student: SupabaseClient<Database>;
let teacherId: string;

const link = (n: number) => `https://p52-caldav.icloud.com/published/2/exemple${n}`;
const add = (client: SupabaseClient<Database>, url: string, name = 'Perso') =>
	client.rpc('add_busy_calendar', { p_name: name, p_url: url });

beforeAll(async () => {
	await cleanupAllTestData();
	const prof = await TestData.profile().withRole('teacher').create();
	const colleague = await TestData.profile().withRole('admin').create();
	const pupil = await TestData.profile().withRole('student').create();
	teacherId = prof.id;
	teacher = await createAuthenticatedClient(prof.email);
	admin = await createAuthenticatedClient(colleague.email);
	student = await createAuthenticatedClient(pupil.email);
});

beforeEach(async () => {
	const { error } = await service.from('busy_calendars').delete().eq('teacher_id', teacherId);
	expect(error).toBeNull();
});

afterAll(cleanupAllTestData);

describe('le professeur', () => {
	it('ajoute un lien, en relit le nom, jamais l’adresse, puis le retire', async () => {
		expect((await add(teacher, link(1), ' Perso ')).error).toBeNull();

		const { data } = await teacher.from('busy_calendars').select('id, name, created_at');
		expect(data?.map((row) => row.name)).toEqual(['Perso']);
		for (const columns of ['url', '*']) {
			const hidden = await teacher.from('busy_calendars').select(columns);
			expect(hidden.error?.code).toBe('42501');
		}
		// Filtrer sur l'adresse la ferait deviner lettre par lettre
		const guessed = await teacher.from('busy_calendars').select('id').like('url', 'https%');
		expect(guessed.error?.code).toBe('42501');

		const kept = await service.from('busy_calendars').select('url').eq('teacher_id', teacherId);
		expect(kept.data).toEqual([{ url: link(1) }]);

		const removed = await teacher
			.from('busy_calendars')
			.delete()
			.eq('id', data![0].id)
			.select('id');
		expect(removed.data).toHaveLength(1);
	});

	it('ni le même lien deux fois, ni plus de cinq', async () => {
		for (let n = 1; n <= 5; n++) expect((await add(teacher, link(n))).error).toBeNull();
		expect((await add(teacher, link(6))).error?.message).toBe('too_many_calendars');
		const { data } = await service
			.from('busy_calendars')
			.delete()
			.eq('teacher_id', teacherId)
			.eq('url', link(5))
			.select('id');
		expect(data).toHaveLength(1);
		// L'erreur de PostgreSQL recopierait le lien dans ses journaux
		const twice = await add(teacher, link(1));
		expect(twice.error?.message).toBe('already_added');
		expect(JSON.stringify(twice.error)).not.toContain('icloud');
	});

	it.each([
		'http://p52-caldav.icloud.com/published/2/a',
		'https://exemple.fr/published/2/a',
		'https://p52-caldav.icloud.com.exemple.fr/published/2/a',
		'https://p52-caldav.icloud.com@exemple.fr/published/2/a', // garde-donnees:ok (adresse inventée)
		'https://p52-caldav.icloud.com:8080/published/2/a',
		'https://127.0.0.1/published/2/a',
		'https://p52-caldav.icloud.com/published/2/a\nhttps://exemple.fr'
	])('adresse refusée : %s', async (url) => {
		const { error } = await add(teacher, url);
		expect(error?.message).toBe('invalid_calendar');
		expect(JSON.stringify(error)).not.toContain('published');
	});

	it.each(['', '   ', 'x'.repeat(41)])('nom refusé : « %s »', async (name) => {
		expect((await add(teacher, link(1), name)).error?.message).toBe('invalid_calendar');
	});

	it('n’écrit pas dans la table sans passer par la fonction', async () => {
		const direct = await teacher
			.from('busy_calendars')
			.insert({ teacher_id: teacherId, name: 'Perso', url: link(1) });
		expect(direct.error?.code).toBe('42501');
	});
});

describe('les autres comptes', () => {
	it('l’admin, un autre compte, ne lit ni ne retire ce lien', async () => {
		await add(teacher, link(1));
		expect((await admin.from('busy_calendars').select('id')).data).toEqual([]);
		const removed = await admin
			.from('busy_calendars')
			.delete()
			.eq('teacher_id', teacherId)
			.select('id');
		expect(removed.data).toEqual([]);
		expect((await teacher.from('busy_calendars').select('id')).data).toHaveLength(1);
	});

	it('ni l’élève ni le visiteur n’ajoutent, ne lisent ou ne retirent', async () => {
		await add(teacher, link(1));
		for (const client of [student, visitor]) {
			expect((await add(client, link(2))).error?.code).toBe('42501');
		}
		expect((await student.from('busy_calendars').select('id')).data).toEqual([]);
		expect((await visitor.from('busy_calendars').select('id')).error?.code).toBe('42501');
		const removed = await student
			.from('busy_calendars')
			.delete()
			.eq('teacher_id', teacherId)
			.select('id');
		expect(removed.data).toEqual([]);
	});
});
