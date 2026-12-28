/**
 * Cours datés des cours particuliers (`class_lessons`)
 * ====================================================
 *
 * Phase 0 validée par David le 2026-12-27 (journal `horaires-cours-particuliers-progress.md`) :
 *   - l'élève lit les cours de sa classe active, et rien d'autre ; il n'écrit rien ;
 *   - déplacer « ce cours » ou « celui-ci et les suivants » ; les cours passés ne changent jamais ;
 *   - annuler un cours le garde (l'élève le verra annulé), arrêter la suite l'efface ;
 *   - la fin d'une séance du cahier et le bilan quotidien suivent les cours datés.
 *
 * DOIT échouer sans la migration `…_cours_dates_particuliers.sql`.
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
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTES ET VARIABLES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const SERIES = '6f9619ff-8b86-4d01-b42d-00cf4fc964ff';

const service = createServiceRoleClient();

let teacher: SupabaseClient<Database>;
let student: SupabaseClient<Database>;
let archived: SupabaseClient<Database>;
let outsider: SupabaseClient<Database>;
let classId: string;
let studentId: string;
let teacherId: string;
let schoolId: string;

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

async function rows() {
	const { data, error } = await service
		.from('class_lessons')
		.select('id, lesson_date, start_time, end_time, status, original_date, original_start_time')
		.eq('class_id', classId)
		.order('lesson_date');
	if (error) throw new Error(error.message);
	return data;
}

const move = (
	client: SupabaseClient<Database>,
	id: string,
	date: string,
	following = false,
	start = '10:00'
) =>
	client.rpc('move_class_lesson', {
		p_lesson_id: id,
		p_date: date,
		p_start: start,
		p_end: '19:00',
		p_following: following
	});

const cancel = (client: SupabaseClient<Database>, id: string, following = false) =>
	client.rpc('cancel_class_lesson', { p_lesson_id: id, p_following: following });

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	const prof = await TestData.profile().withRole('teacher').create();
	const [a, b, c] = await Promise.all(
		[0, 1, 2].map(() => TestData.profile().withRole('student').create())
	);
	studentId = a.id;
	teacherId = prof.id;
	classId = (await TestData.class().withName('ZZ cours datés').create()).id;

	const { data: school, error: schoolError } = await service
		.from('schools')
		.insert({ name: 'ZZ cours datés', city: 'ZZ', country: 'France', timezone: 'Europe/Paris' })
		.select('id')
		.single();
	if (schoolError) throw new Error(schoolError.message);
	schoolId = school.id;
	await service.from('classes').update({ school_id: schoolId }).eq('id', classId);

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
	for (const table of ['class_holidays', 'class_lessons'] as const) {
		const { error } = await service.from(table).delete().eq('class_id', classId);
		if (error) throw new Error(error.message);
	}
});

afterAll(async () => {
	await cleanupAllTestData();
	await service.from('schools').delete().eq('id', schoolId);
});

// ============================================================================
// TESTS
// ============================================================================

describe('qui lit, qui écrit', () => {
	it('le prof et l’élève actif lisent ; l’archivé, l’élève d’ailleurs et le visiteur non', async () => {
		await lesson(day(3));
		const count = async (client: SupabaseClient<Database>) =>
			(await client.from('class_lessons').select('id').eq('class_id', classId)).data?.length;

		expect(await count(teacher)).toBe(1);
		expect(await count(student)).toBe(1);
		expect(await count(archived)).toBe(0);
		expect(await count(outsider)).toBe(0);

		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const denied = await anon.from('class_lessons').select('id').eq('class_id', classId);
		expect(denied.error?.code).toBe('42501');
		const [{ id }] = await rows();
		expect((await move(anon, id, day(9))).error?.code).toBe('42501');
		expect((await cancel(anon, id)).error?.code).toBe('42501');
	});

	it('le prof ajoute un cours ; l’élève ne peut ni ajouter, ni modifier, ni effacer', async () => {
		const row = {
			class_id: classId,
			lesson_date: day(4),
			start_time: '17:20',
			end_time: '18:20'
		};
		expect((await teacher.from('class_lessons').insert(row)).error).toBeNull();
		expect((await student.from('class_lessons').insert(row)).error).not.toBeNull();

		const [{ id }] = await rows();
		await student.from('class_lessons').update({ status: 'cancelled' }).eq('id', id);
		await student.from('class_lessons').delete().eq('id', id);
		await move(student, id, day(9));
		await cancel(student, id);
		await cancel(student, id, true);

		expect(await rows()).toEqual([
			expect.objectContaining({ id, lesson_date: day(4), status: 'planned' })
		]);
	});

	it('une fin avant le début est refusée', async () => {
		await expect(lesson(day(3), { end_time: '17:00' })).rejects.toThrow();
	});
});

describe('déplacer', () => {
	it('un seul cours : les autres restent, l’ancienne place est gardée', async () => {
		const first = await lesson(day(7), { series_id: SERIES });
		await lesson(day(14), { series_id: SERIES });

		const { data } = await move(teacher, first, day(9));
		expect(data).toBe(1);
		const after = await rows();
		expect(after[0]).toMatchObject({
			lesson_date: day(9),
			start_time: '10:00:00',
			original_date: day(7),
			original_start_time: '17:20:00'
		});
		expect(after[1]).toMatchObject({ lesson_date: day(14), original_date: null });
	});

	it('remis à sa place, il n’est plus « déplacé »', async () => {
		const id = await lesson(day(7));
		await move(teacher, id, day(9));
		await move(teacher, id, day(7), false, '17:20');
		expect((await rows())[0]).toMatchObject({
			lesson_date: day(7),
			original_date: null,
			original_start_time: null
		});
	});

	it('celui-ci et les suivants : ni les précédents, ni les déplacés ou annulés à part', async () => {
		await lesson(day(7), { series_id: SERIES });
		const second = await lesson(day(14), { series_id: SERIES });
		await lesson(day(23), {
			series_id: SERIES,
			original_date: day(21),
			original_start_time: '17:20'
		});
		await lesson(day(28), { series_id: SERIES, status: 'cancelled' });
		await lesson(day(35), { series_id: SERIES });

		const { data } = await move(teacher, second, day(15), true);
		expect(data).toBe(2);
		const after = await rows();
		expect(after.map((r) => r.lesson_date)).toEqual([day(7), day(15), day(23), day(28), day(36)]);
		expect(after[1].original_date).toBeNull();
		expect(after[4].start_time).toBe('10:00:00');
	});

	it('et les suivants, depuis un cours déplacé dont seule l’heure change : les jours restent', async () => {
		const first = await lesson(day(9), {
			series_id: SERIES,
			original_date: day(7),
			original_start_time: '17:20'
		});
		await lesson(day(14), { series_id: SERIES });

		expect((await move(teacher, first, day(9), true)).data).toBe(2);
		expect(await rows()).toEqual([
			expect.objectContaining({
				lesson_date: day(9),
				start_time: '10:00:00',
				original_date: day(7)
			}),
			expect.objectContaining({
				lesson_date: day(14),
				start_time: '10:00:00',
				original_date: null
			})
		]);
	});

	it('ni un cours passé, ni vers un jour passé, ni un cours annulé', async () => {
		const past = await lesson(day(-1));
		const next = await lesson(day(3));
		const off = await lesson(day(5), { status: 'cancelled' });

		expect((await move(teacher, past, day(4))).error?.message).toBe('lesson_past');
		expect((await cancel(teacher, past)).error?.message).toBe('lesson_past');
		expect((await move(teacher, next, day(-2))).error?.message).toBe('date_past');
		expect((await move(teacher, off, day(6))).error?.message).toBe('lesson_cancelled');
	});
});

describe('annuler', () => {
	it('un cours : gardé, marqué annulé', async () => {
		const id = await lesson(day(7), { series_id: SERIES });
		await lesson(day(14), { series_id: SERIES });
		expect((await cancel(teacher, id)).data).toBe(1);
		expect((await rows()).map((r) => r.status)).toEqual(['cancelled', 'planned']);
	});

	it('celui-ci et les suivants : effacés, le passé et les autres cours restent', async () => {
		await lesson(day(-7), { series_id: SERIES });
		const id = await lesson(day(7), { series_id: SERIES });
		await lesson(day(14), { series_id: SERIES });
		await lesson(day(15));
		expect((await cancel(teacher, id, true)).data).toBe(2);
		expect((await rows()).map((r) => r.lesson_date)).toEqual([day(-7), day(15)]);
	});
});

describe('ce qui dépend des jours de cours', () => {
	it('fin de séance : celle du dernier cours du jour, annulés exclus, hiver et été', async () => {
		const endAt = async (date: string) => {
			const { data, error } = await service.rpc('journal_session_end_at', {
				p_class_id: classId,
				p_date: date
			});
			if (error) throw new Error(error.message);
			return new Date(data).toISOString();
		};
		await lesson('2027-01-13');
		await lesson('2027-01-13', { start_time: '19:00', end_time: '20:00', status: 'cancelled' });
		await lesson('2027-07-14');
		expect(await endAt('2027-01-13')).toBe('2027-01-13T17:20:00.000Z');
		expect(await endAt('2027-07-14')).toBe('2027-07-14T16:20:00.000Z');
	});

	it('séance dont le cours a été déplacé ou annulé : fin du prochain cours, jamais plus tôt', async () => {
		const endAt = async (date: string) => {
			const { data, error } = await service.rpc('journal_session_end_at', {
				p_class_id: classId,
				p_date: date
			});
			if (error) throw new Error(error.message);
			return new Date(data).toISOString();
		};
		const id = await lesson('2099-01-13');
		await move(teacher, id, '2099-01-15', false, '17:20');
		expect(await endAt('2099-01-13')).toBe('2099-01-15T18:00:00.000Z');

		expect((await cancel(teacher, id)).error).toBeNull();
		await lesson('2099-01-20');
		expect(await endAt('2099-01-13')).toBe('2099-01-20T17:20:00.000Z');

		// Séance d'avant la saisie des cours : règle d'origine, un sujet déjà ouvert le reste.
		expect(await endAt('2026-01-14')).toBe('2026-01-14T23:00:00.000Z');
	});

	// Phase 0 validée par David le 2026-12-28 (L281). DOIT échouer sans la migration
	// `…_sujet_evaluation_attend_prochain_cours.sql`.
	it('dernier cours annulé ou sauté, aucun cours ne suit : la séance n’a pas de fin', async () => {
		const endAt = async (date: string) => {
			const { data, error } = await service.rpc('journal_session_end_at', {
				p_class_id: classId,
				p_date: date
			});
			if (error) throw new Error(error.message);
			return data === 'infinity' ? data : new Date(data).toISOString();
		};
		// Dates lointaines : un cours passé ne s'annule plus, le test rougirait ce jour-là.
		expect((await cancel(teacher, await lesson('2099-01-13'))).error).toBeNull();
		expect(await endAt('2099-01-13')).toBe('infinity');

		// Sauté pour vacances : ni le cours du jour, ni un suivant sauté lui aussi ne comptent.
		const { error } = await service
			.from('class_holidays')
			.insert({ class_id: classId, name: 'ZZ', start_date: '2099-02-08', end_date: '2099-02-21' });
		if (error) throw new Error(error.message);
		await lesson('2099-02-10', { series_id: SERIES });
		await lesson('2099-02-17', { series_id: SERIES });
		expect((await rows()).map((r) => r.status)).toEqual(['cancelled', 'skipped', 'skipped']);
		expect(await endAt('2099-02-10')).toBe('infinity');

		// Un cours ajouté plus tard fixe de nouveau l'heure ; la séance d'avant la saisie ne bouge pas.
		await lesson('2099-03-03');
		expect(await endAt('2099-01-13')).toBe('2099-03-03T17:20:00.000Z');
		expect(await endAt('2099-02-10')).toBe('2099-03-03T17:20:00.000Z');
		expect(await endAt('2026-01-14')).toBe('2026-01-14T23:00:00.000Z');
	});

	it('le sujet du dernier cours annulé reste caché à l’élève, puis s’ouvre après le cours suivant', async () => {
		const { data: sheet, error: sheetError } = await service
			.from('worksheets')
			.insert({ title: 'ZZ sujet', type: 'worksheet', status: 'published', created_by: teacherId })
			.select('id')
			.single();
		if (sheetError) throw new Error(sheetError.message);
		try {
			const { error } = await service.from('class_journal_entries').insert({
				class_id: classId,
				entry_date: day(-3),
				is_published: true,
				lesson_content: `> [!évaluation]\n> [[worksheet:${sheet.id}|ZZ sujet]]`,
				assessment_worksheet_ids: [sheet.id]
			});
			if (error) throw new Error(error.message);
			const hidden = async () => {
				const res = await student.rpc('hidden_assessment_worksheets', { p_ids: [sheet.id] });
				if (res.error) throw new Error(res.error.message);
				return res.data;
			};
			const read = async () => {
				const res = await student.rpc('get_assessment_worksheet_for_student', {
					p_worksheet_id: sheet.id
				});
				if (res.error) throw new Error(res.error.message);
				return res.data;
			};
			const created_at = `${day(-10)}T08:00:00Z`;

			await lesson(day(-3), { status: 'cancelled', created_at });
			expect(await hidden()).toEqual([sheet.id]);
			expect(await read()).toBeNull();

			// L'évaluation a eu lieu au cours suivant, fini hier.
			await lesson(day(-1), { created_at });
			expect(await hidden()).toEqual([]);
			expect(await read()).not.toBeNull();
		} finally {
			await service.from('class_journal_entries').delete().eq('class_id', classId);
			await service.from('worksheets').delete().eq('id', sheet.id);
		}
	});

	it('déplacer vers une heure déjà passée aujourd’hui est refusé', async () => {
		const id = await lesson(day(3));
		const { error } = await teacher.rpc('move_class_lesson', {
			p_lesson_id: id,
			p_date: day(0),
			p_start: '00:00',
			p_end: '00:01'
		});
		expect(error?.message).toBe('date_past');
	});

	it('bilan quotidien : part après un cours daté, pas après un cours annulé', async () => {
		const pg = await getPostgresClient();
		const count = async (status: string) => {
			await pg.query('begin');
			try {
				const { rows: zones } = await pg.query<{ tz: string }>(
					`select 'Etc/GMT' || case when d >= 0 then '-' else '+' end || abs(d) as tz
					 from (select case when b > 12 then b - 24 when b < -11 then b + 24 else b end as d
					       from (select 18 - extract(hour from now() at time zone 'UTC')::int as b) x) y`
				);
				const tz = zones[0].tz;
				await pg.query('update public.schools set timezone = $2 where id = $1', [schoolId, tz]);
				await pg.query('update public.profiles set is_test = false where id = $1', [studentId]);
				await pg.query(
					`insert into public.class_lessons (class_id, lesson_date, start_time, end_time, status)
					 values ($1, (now() at time zone $2)::date - 1, '10:00', '11:00', $3)`,
					[classId, tz, status]
				);
				await pg.query(
					`insert into public.gidouilles_activity (student_id, class_id, delta, reason, created_at)
					 values ($1, $2, 1, 'zz', ((now() at time zone $3)::date - 1 + time '12:00') at time zone $3)`,
					[studentId, classId, tz]
				);
				await pg.query('select public.run_daily_summaries()');
				const { rows: found } = await pg.query(
					`select 1 from public.notifications
					 where system_event_type = 'daily_summary' and $1 = any(target_user_ids)`,
					[studentId]
				);
				return found.length;
			} finally {
				await pg.query('rollback');
			}
		};
		expect(await count('planned')).toBe(1);
		expect(await count('cancelled')).toBe(0);
	});
});
