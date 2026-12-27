/**
 * Vacances d'une classe de cours particuliers (`class_holidays`, `class_holiday_settings`)
 * ======================================================================================
 *
 * Phase 0 validée par David le 2026-12-27 (journal `horaires-cours-particuliers-progress.md`) :
 *   - un cours « chaque semaine » saute pendant les vacances, sauf si sa série est maintenue ;
 *   - un cours ponctuel, ou déplacé à part, a toujours lieu ;
 *   - vacances modifiées : les cours à venir sont recalculés, jamais les cours passés ;
 *   - l'élève actif lit le nom et les dates des vacances, jamais l'académie.
 *
 * DOIT échouer sans la migration `…_vacances_cours_particuliers.sql`.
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

// ============================================================================
// CONSTANTES ET VARIABLES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERIES = '6f9619ff-8b86-4d01-b42d-00cf4fc964ee';

const service = createServiceRoleClient();
const visitor = createClient<Database>(SUPABASE_URL, ANON_KEY, {
	auth: { persistSession: false, autoRefreshToken: false }
});

let teacher: SupabaseClient<Database>;
let student: SupabaseClient<Database>;
let archived: SupabaseClient<Database>;
let outsider: SupabaseClient<Database>;
let classId: string;

// ============================================================================
// HELPERS
// ============================================================================

/** Date (jour de Paris) décalée de `days` jours. */
function day(days: number): string {
	const today = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Paris' }).format(new Date());
	return new Date(Date.parse(`${today}T00:00:00Z`) + days * 86_400_000).toISOString().slice(0, 10);
}

async function lesson(date: string, extra: Record<string, unknown> = {}): Promise<string> {
	const { data, error } = await service
		.from('class_lessons')
		.insert({
			class_id: classId,
			series_id: SERIES,
			lesson_date: date,
			start_time: '17:20',
			end_time: '18:20',
			...extra
		})
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return data.id;
}

/** Vacances posées par le prof, du jour `from` au jour `to` compris. */
async function holiday(from: number, to: number): Promise<string> {
	const { data, error } = await teacher
		.from('class_holidays')
		.insert({ class_id: classId, name: 'ZZ vacances', start_date: day(from), end_date: day(to) })
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return data.id;
}

async function statuses(): Promise<Record<string, string>> {
	const { data, error } = await service
		.from('class_lessons')
		.select('lesson_date, status')
		.eq('class_id', classId);
	if (error) throw new Error(error.message);
	return Object.fromEntries(data.map((r) => [r.lesson_date, r.status]));
}

async function holidays() {
	const { data, error } = await service
		.from('class_holidays')
		.select('name, start_date, end_date')
		.eq('class_id', classId)
		.order('start_date');
	if (error) throw new Error(error.message);
	return data;
}

const period = (name: string, from: number, to: number) => ({
	name,
	start_date: day(from),
	end_date: day(to)
});

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	const prof = await TestData.profile().withRole('teacher').create();
	const [a, b, c] = await Promise.all(
		[0, 1, 2].map(() => TestData.profile().withRole('student').create())
	);
	classId = (await TestData.class().withName('ZZ vacances').create()).id;
	// L'élève d'ailleurs est actif, dans une AUTRE classe.
	const other = await TestData.class().withName('ZZ autre classe').create();
	const { error } = await service.from('class_members').insert([
		{ class_id: other.id, student_id: c.id, status: 'active' },
		{ class_id: classId, student_id: a.id, status: 'active' },
		{ class_id: classId, student_id: b.id, status: 'archived', left_at: new Date().toISOString() }
	]);
	if (error) throw new Error(error.message);

	teacher = await createAuthenticatedClient(prof.email);
	student = await createAuthenticatedClient(a.email);
	archived = await createAuthenticatedClient(b.email);
	outsider = await createAuthenticatedClient(c.email);
});

beforeEach(async () => {
	for (const table of ['class_holidays', 'class_holiday_settings', 'class_lessons'] as const) {
		const { error } = await service.from(table).delete().eq('class_id', classId);
		if (error) throw new Error(error.message);
	}
});

afterAll(async () => {
	await cleanupAllTestData();
});

// ============================================================================
// TESTS
// ============================================================================

describe('qui lit, qui écrit', () => {
	it('vacances : le prof et l’élève actif ; ni l’archivé, ni l’élève d’ailleurs, ni le visiteur', async () => {
		await holiday(5, 9);
		const count = async (client: SupabaseClient<Database>) =>
			(await client.from('class_holidays').select('id').eq('class_id', classId)).data?.length;

		expect(await count(teacher)).toBe(1);
		expect(await count(student)).toBe(1);
		expect(await count(archived)).toBe(0);
		expect(await count(outsider)).toBe(0);

		expect((await visitor.from('class_holidays').select('id')).error?.code).toBe('42501');
		expect((await visitor.from('class_holiday_settings').select('mode')).error?.code).toBe('42501');
	});

	it('l’académie : le prof seulement, jamais l’élève', async () => {
		await teacher.rpc('set_class_holidays', {
			p_class_id: classId,
			p_mode: 'academy',
			p_academy: 'Lyon'
		});
		const read = async (client: SupabaseClient<Database>) =>
			(await client.from('class_holiday_settings').select('academy').eq('class_id', classId)).data;
		expect(await read(teacher)).toEqual([{ academy: 'Lyon' }]);
		expect(await read(student)).toEqual([]);
		expect(await read(archived)).toEqual([]);
		expect(await read(outsider)).toEqual([]);
	});

	it('le réglage : l’élève ne le crée, ne le change ni ne l’efface', async () => {
		const row = { class_id: classId, mode: 'manual' };
		expect((await student.from('class_holiday_settings').insert(row)).error?.code).toBe('42501');
		await teacher.rpc('set_class_holidays', {
			p_class_id: classId,
			p_mode: 'academy',
			p_academy: 'Lyon'
		});
		await student
			.from('class_holiday_settings')
			.update({ academy: 'Paris' })
			.eq('class_id', classId);
		await student.from('class_holiday_settings').delete().eq('class_id', classId);
		const { data } = await service
			.from('class_holiday_settings')
			.select('mode, academy')
			.eq('class_id', classId);
		expect(data).toEqual([{ mode: 'academy', academy: 'Lyon' }]);
	});

	it('le visiteur ne lance aucune des deux fonctions', async () => {
		const set = await visitor.rpc('set_class_holidays', { p_class_id: classId, p_mode: 'none' });
		expect(set.error?.code).toBe('42501');
		const add = { p_class_id: classId, p_academy: 'Lyon', p_holidays: [] };
		expect((await visitor.rpc('add_class_holidays', add)).error?.code).toBe('42501');
	});

	it('l’élève n’écrit rien, et ne lance pas la reprise annuelle', async () => {
		const id = await holiday(5, 9);
		await student.from('class_holidays').update({ name: 'pirate' }).eq('id', id);
		await student.from('class_holidays').delete().eq('id', id);
		const row = { class_id: classId, ...period('pirate', 1, 2) };
		expect((await student.from('class_holidays').insert(row)).error?.code).toBe('42501');
		const set = await student.rpc('set_class_holidays', { p_class_id: classId, p_mode: 'none' });
		expect(set.error?.code).toBe('42501');
		const add = { p_class_id: classId, p_academy: 'Lyon', p_holidays: [] };
		expect((await student.rpc('add_class_holidays', add)).error?.code).toBe('42501');
		expect((await teacher.rpc('add_class_holidays', add)).error?.code).toBe('42501');
		expect(await holidays()).toEqual([period('ZZ vacances', 5, 9)]);
	});

	it('l’élève ne lit pas un cours sauté', async () => {
		await lesson(day(7));
		await lesson(day(14));
		await holiday(5, 9);
		const { data } = await student
			.from('class_lessons')
			.select('lesson_date')
			.eq('class_id', classId);
		expect(data).toEqual([{ lesson_date: day(14) }]);
	});
});

describe('les cours réguliers sautent', () => {
	it('bords compris, que le cours soit ajouté avant ou après les vacances', async () => {
		await lesson(day(4));
		await lesson(day(5));
		await holiday(5, 9);
		await lesson(day(9));
		await lesson(day(10));
		expect(await statuses()).toEqual({
			[day(4)]: 'planned',
			[day(5)]: 'skipped',
			[day(9)]: 'skipped',
			[day(10)]: 'planned'
		});
	});

	it('jamais un cours ponctuel, déplacé à part, annulé, passé ou maintenu', async () => {
		await lesson(day(-3));
		await lesson(day(5), { series_id: null });
		await lesson(day(6), { original_date: day(12), original_start_time: '17:20' });
		await lesson(day(7), { status: 'cancelled' });
		await lesson(day(8), { during_holidays: true });
		await holiday(-5, 9);
		expect(await statuses()).toEqual({
			[day(-3)]: 'planned',
			[day(5)]: 'planned',
			[day(6)]: 'planned',
			[day(7)]: 'cancelled',
			[day(8)]: 'planned'
		});
	});

	it('vacances changées puis effacées : les cours à venir suivent', async () => {
		await lesson(day(7));
		await lesson(day(14));
		const id = await holiday(5, 9);
		await teacher
			.from('class_holidays')
			.update({ start_date: day(12), end_date: day(16) })
			.eq('id', id);
		expect(await statuses()).toEqual({ [day(7)]: 'planned', [day(14)]: 'skipped' });
		await teacher.from('class_holidays').delete().eq('id', id);
		expect(await statuses()).toEqual({ [day(7)]: 'planned', [day(14)]: 'planned' });
	});

	it('deux périodes qui se recouvrent : en effacer une ne rétablit pas le cours', async () => {
		await lesson(day(7));
		const id = await holiday(5, 9);
		await holiday(6, 8);
		await teacher.from('class_holidays').delete().eq('id', id);
		expect(await statuses()).toEqual({ [day(7)]: 'skipped' });
	});

	it('série maintenue pendant les vacances, puis non', async () => {
		await lesson(day(7));
		await holiday(5, 9);
		const keep = (value: boolean) =>
			teacher.from('class_lessons').update({ during_holidays: value }).eq('series_id', SERIES);
		await keep(true);
		expect(await statuses()).toEqual({ [day(7)]: 'planned' });
		await keep(false);
		expect(await statuses()).toEqual({ [day(7)]: 'skipped' });
	});
});

describe('déplacer un cours et vacances', () => {
	const move = (id: string, date: string, following: boolean) =>
		teacher.rpc('move_class_lesson', {
			p_lesson_id: id,
			p_date: date,
			p_start: '10:00',
			p_end: '11:00',
			p_following: following
		});

	it('un cours sauté déplacé à part a lieu', async () => {
		const id = await lesson(day(7));
		await holiday(5, 9);
		expect((await move(id, day(8), false)).data).toBe(1);
		expect(await statuses()).toEqual({ [day(8)]: 'planned' });
	});

	it('celui-ci et les suivants : les cours sautés changent d’heure et de jour aussi', async () => {
		const id = await lesson(day(7));
		await lesson(day(14));
		await lesson(day(21));
		await holiday(10, 14);
		expect((await move(id, day(8), true)).data).toBe(3);
		expect(await statuses()).toEqual({
			[day(8)]: 'planned',
			[day(15)]: 'planned',
			[day(22)]: 'planned'
		});
		const { data } = await service
			.from('class_lessons')
			.select('start_time')
			.eq('class_id', classId);
		expect(new Set(data?.map((r) => r.start_time))).toEqual(new Set(['10:00:00']));
	});
});

describe('régler les vacances d’une classe', () => {
	const set = (mode: string, academy?: string, list: ReturnType<typeof period>[] = []) =>
		teacher.rpc('set_class_holidays', {
			p_class_id: classId,
			p_mode: mode,
			p_academy: academy,
			p_holidays: list.map((h) => ({ ...h, period: `2026-2027 ${h.name}` }))
		});

	it('changer d’académie remplace les vacances à venir, garde les finies ; « aucune » les retire', async () => {
		await holiday(-9, -5);
		await lesson(day(7));
		expect((await set('academy', 'Lyon', [period('Hiver', 5, 9)])).error).toBeNull();
		expect(await statuses()).toEqual({ [day(7)]: 'skipped' });

		await set('academy', 'Paris', [period('Hiver', 12, 16)]);
		expect(await statuses()).toEqual({ [day(7)]: 'planned' });
		expect(await holidays()).toEqual([period('ZZ vacances', -9, -5), period('Hiver', 12, 16)]);

		await set('none');
		expect(await holidays()).toEqual([period('ZZ vacances', -9, -5)]);
	});

	it('passer « à la main » garde la liste', async () => {
		await set('academy', 'Lyon', [period('Hiver', 5, 9)]);
		await set('manual');
		expect(await holidays()).toEqual([period('Hiver', 5, 9)]);
	});

	it('dates impossibles : tout est refusé, rien n’est perdu', async () => {
		await set('academy', 'Lyon', [period('Hiver', 5, 9)]);
		expect((await set('academy', 'Paris', [period('Hiver', 9, 5)])).error).not.toBeNull();
		expect(await holidays()).toEqual([period('Hiver', 5, 9)]);
		const { data } = await teacher.from('class_holiday_settings').select('academy');
		expect(data).toEqual([{ academy: 'Lyon' }]);
	});

	it('une période publiée plus tard s’ajoute une seule fois ; corrigée ou effacée, elle le reste', async () => {
		await set('academy', 'Lyon', [period('Hiver', 5, 9), period('Printemps', 50, 60)]);
		await teacher
			.from('class_holidays')
			.update({ end_date: day(10) })
			.eq('class_id', classId)
			.eq('name', 'Hiver');
		await teacher.from('class_holidays').delete().eq('class_id', classId).eq('name', 'Printemps');
		const add = async (academy: string) => {
			const { data, error } = await service.rpc('add_class_holidays', {
				p_class_id: classId,
				p_academy: academy,
				p_holidays: [
					period('Hiver', 5, 9),
					period('Printemps', 50, 60),
					period('Été', 100, 160)
				].map((h) => ({ ...h, period: `2026-2027 ${h.name}` }))
			});
			if (error) throw new Error(error.message);
			return data;
		};
		expect(await add('Paris')).toBe(0);
		expect(await add('Lyon')).toBe(1);
		expect(await add('Lyon')).toBe(0);
		expect(await holidays()).toEqual([period('Hiver', 5, 10), period('Été', 100, 160)]);
	});

	it('effacer la classe emporte cours, vacances et réglage', async () => {
		const gone = (await TestData.class().withName('ZZ à effacer').create()).id;
		await service.from('class_lessons').insert({
			class_id: gone,
			series_id: SERIES,
			lesson_date: day(7),
			start_time: '17:20',
			end_time: '18:20'
		});
		await service.from('class_holidays').insert({ class_id: gone, ...period('Hiver', 5, 9) });
		expect((await service.from('classes').delete().eq('id', gone)).error).toBeNull();
		const { data } = await service.from('class_lessons').select('id').eq('class_id', gone);
		expect(data).toEqual([]);
	});
});
