/**
 * Lien d'abonnement d'agenda du professeur (`lesson_calendar_links`), S5
 * =====================================================================
 *
 * Validé par David le 2026-12-27 : quiconque a le lien lit les heures des cours particuliers et le
 * nom des classes ; remplacé, l'ancien lien cesse de marcher. Ni élève ni visiteur ne créent ou
 * ne lisent un lien ; l'empreinte n'est lisible par aucun compte.
 *
 * DOIT échouer sans la migration `…_abonnement_agenda_cours.sql`.
 *
 * @vitest-environment node
 */
import { createHash, randomBytes } from 'node:crypto';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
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
let student: SupabaseClient<Database>;
let teacherId: string;
let schoolId: string;
let classIds: string[] = [];

function day(days: number): string {
	const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris' }).format(new Date());
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * 86_400_000).toISOString().slice(0, 10);
}

const newHash = () => createHash('sha256').update(randomBytes(32)).digest('hex');

async function newLink(): Promise<string> {
	const hash = newHash();
	const { error } = await teacher.rpc('replace_lesson_calendar_link', { p_token_hash: hash });
	if (error) throw new Error(error.message);
	return hash;
}

async function read(hash: string) {
	const { data, error } = await service.rpc('get_lesson_calendar', { p_token_hash: hash });
	if (error) throw new Error(error.message);
	return data as { class_name: string; date: string; start: string; end: string }[] | null;
}

beforeAll(async () => {
	await cleanupAllTestData();
	const prof = await TestData.profile().withRole('teacher').create();
	const pupil = await TestData.profile().withRole('student').create();
	teacherId = prof.id;
	teacher = await createAuthenticatedClient(prof.email);
	student = await createAuthenticatedClient(pupil.email);

	const school = await service
		.from('schools')
		.insert({
			name: 'zz-ABO Cours particuliers',
			city: 'Testville',
			country: 'France',
			is_private_lessons: true
		})
		.select('id')
		.single();
	if (school.error) throw new Error(school.error.message);
	schoolId = school.data.id;

	const [active, closed, lycee] = [
		await TestData.class().withName('ZZ Jade 4e').create(),
		await TestData.class().withName('ZZ fermée').create(),
		await TestData.class().withName('ZZ lycée').create()
	].map((c) => c.id);
	classIds = [active, closed, lycee];
	for (const [id, isActive] of [
		[active, true],
		[closed, false]
	] as const) {
		const { data } = await service
			.from('classes')
			.update({ school_id: schoolId, is_active: isActive })
			.eq('id', id)
			.select('id');
		expect(data).toHaveLength(1);
	}
	const row = (class_id: string, lesson_date: string, extra = {}) => ({
		class_id,
		lesson_date,
		start_time: '17:20',
		end_time: '18:20',
		...extra
	});
	const lessons = [
		row(active, day(3)),
		row(active, day(-7)),
		row(active, day(-400)),
		row(active, day(4), { status: 'cancelled' }),
		row(closed, day(5)),
		row(closed, day(-14)),
		row(lycee, day(6))
	];
	for (const lesson of lessons) {
		const { error } = await service.from('class_lessons').insert(lesson);
		if (error) throw new Error(error.message);
	}
});

afterAll(async () => {
	await service.from('classes').delete().in('id', classIds).select('id');
	await service.from('schools').delete().eq('id', schoolId).select('id');
	await cleanupAllTestData();
});

describe('le détenteur du lien', () => {
	it('lit les cours de l’année, passés compris ; ni annulé, ni à venir d’une classe fermée, ni lycée', async () => {
		const lessons = await read(await newLink());
		expect(lessons?.map((l) => [l.class_name, l.date, l.start, l.end])).toEqual([
			['ZZ fermée', day(-14), '17:20', '18:20'],
			['ZZ Jade 4e', day(-7), '17:20', '18:20'],
			['ZZ Jade 4e', day(3), '17:20', '18:20']
		]);
		expect(Object.keys(lessons![0]).sort()).toEqual([
			'class_name',
			'date',
			'end',
			'id',
			'start',
			'updated_at'
		]);
	});

	it('ancien lien remplacé, ou lien inconnu : rien', async () => {
		const old = await newLink();
		const current = await newLink();
		expect(await read(old)).toBeNull();
		expect(await read(newHash())).toBeNull();
		expect(await read(current)).not.toBeNull();
	});

	it('le compte n’est plus professeur : rien', async () => {
		const hash = await newLink();
		const role = async (value: 'teacher' | 'student') => {
			const { data } = await service
				.from('profiles')
				.update({ role: value })
				.eq('id', teacherId)
				.select('role');
			expect(data).toEqual([{ role: value }]);
		};
		await role('student');
		try {
			expect(await read(hash)).toBeNull();
		} finally {
			await role('teacher');
		}
	});
});

describe('qui crée, qui lit', () => {
	it('le prof lit les dates de son lien, jamais l’empreinte', async () => {
		await read(await newLink());
		const { data } = await teacher.from('lesson_calendar_links').select('created_at, last_read_at');
		expect(data).toHaveLength(1);
		expect(data![0].last_read_at).not.toBeNull();
		const hidden = await teacher.from('lesson_calendar_links').select('token_hash');
		expect(hidden.error?.code).toBe('42501');
	});

	it('ni l’élève ni le visiteur ne créent ou ne lisent de lien', async () => {
		const hash = await newLink();
		for (const client of [student, visitor]) {
			const created = await client.rpc('replace_lesson_calendar_link', { p_token_hash: newHash() });
			expect(created.error?.code).toBe('42501');
		}
		expect((await student.from('lesson_calendar_links').select('created_at')).data).toEqual([]);
		expect((await visitor.from('lesson_calendar_links').select('created_at')).error?.code).toBe(
			'42501'
		);
		for (const client of [teacher, student, visitor]) {
			const direct = await client.rpc('get_lesson_calendar', { p_token_hash: hash });
			expect(direct.error?.code).toBe('42501');
		}
	});
});
