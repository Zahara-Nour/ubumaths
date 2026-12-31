/**
 * Cours datés : ce que le serveur accepte, et ce qu'il annonce
 * @module server/class-lessons.test
 */
import { describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	addLessons,
	addLessonsSchema,
	cancelLesson,
	loadCurrentLesson,
	loadUpcomingLessons,
	moveLesson,
	setClassTimeZone,
	setTimeZoneSchema,
	settleCancelledLesson
} from '../class-lessons.ts';

const CLASS_ID = '550e8400-e29b-41d4-a716-446655440020';
const LESSON_ID = '550e8400-e29b-41d4-a716-446655440030';
/** Mercredi 13 janvier 2027, 12 h à Paris. */
const NOW = new Date('2027-01-13T11:00:00Z');

type Result = { data: unknown; error: { message: string } | null };

function createSupabase(tables: Record<string, Result>, rpcResult?: Result) {
	const insert = vi.fn();
	const from = vi.fn((table: string) => {
		const result = tables[table] ?? { data: [], error: null };
		const chain: Record<string, unknown> = {};
		for (const m of ['select', 'update', 'delete', 'eq', 'in', 'gte', 'lte', 'order', 'limit']) {
			chain[m] = vi.fn(() => chain);
		}
		let written: unknown[] | null = null;
		chain.insert = vi.fn((rows: unknown[]) => {
			insert(rows);
			written = rows;
			return chain;
		});
		chain.range = vi.fn(() => chain);
		chain.maybeSingle = vi.fn().mockResolvedValue(result);
		chain.single = vi.fn().mockResolvedValue(result);
		chain.then = (resolve: (v: unknown) => unknown) =>
			Promise.resolve(written ? { data: written, error: null } : result).then(resolve);
		return chain;
	});
	const rpc = vi.fn().mockResolvedValue(rpcResult);
	return { client: { from, rpc } as unknown as SupabaseClient<Database>, insert, rpc };
}

const privateClass = {
	classes: {
		data: { id: CLASS_ID, school_id: 'ecole', school: { is_private_lessons: true } },
		error: null
	}
};

const input = {
	classId: CLASS_ID,
	date: '2027-01-16',
	startTime: '17:20',
	minutes: 60,
	weekly: false,
	until: '',
	duringHolidays: false
};

describe('ajouter', () => {
	it('un cours le samedi à 17 h 20 : une ligne, sans série', async () => {
		const { client, insert } = createSupabase(privateClass);
		expect(await addLessons(client, input, NOW)).toEqual({ ok: true, count: 1, skipped: 0 });
		expect(insert).toHaveBeenCalledWith([
			{
				class_id: CLASS_ID,
				series_id: null,
				lesson_date: '2027-01-16',
				start_time: '17:20',
				end_time: '18:20',
				during_holidays: false
			}
		]);
	});

	it('chaque semaine : une ligne par semaine, reliées', async () => {
		const { client, insert } = createSupabase(privateClass);
		const result = await addLessons(client, { ...input, weekly: true, until: '2027-01-31' }, NOW);
		expect(result).toMatchObject({ ok: true, count: 3 });
		const rows = insert.mock.calls[0][0] as { series_id: string; lesson_date: string }[];
		expect(rows.map((r) => r.lesson_date)).toEqual(['2027-01-16', '2027-01-23', '2027-01-30']);
		expect(new Set(rows.map((r) => r.series_id)).size).toBe(1);
		expect(rows[0].series_id).not.toBeNull();
	});

	it('« aussi pendant les vacances » : retenu pour une série, jamais pour un cours seul', async () => {
		const { client, insert } = createSupabase(privateClass);
		const keep = { ...input, duringHolidays: true };
		await addLessons(client, { ...keep, weekly: true, until: '2027-01-23' }, NOW);
		await addLessons(client, keep, NOW);
		const kept = insert.mock.calls.map(([rows]) =>
			(rows as { during_holidays: boolean }[]).map((r) => r.during_holidays)
		);
		expect(kept).toEqual([[true, true], [false]]);
	});

	it('chaque semaine sans date de fin : jusqu’à la fin de l’année scolaire', async () => {
		const { client } = createSupabase({
			...privateClass,
			school_years: { data: { end_date: '2027-02-06' }, error: null }
		});
		expect(await addLessons(client, { ...input, weekly: true }, NOW)).toMatchObject({
			ok: true,
			count: 4
		});
	});

	it('chaque semaine sans date de fin ni année scolaire : la date est demandée', async () => {
		const { client, insert } = createSupabase({
			...privateClass,
			school_years: { data: null, error: null }
		});
		expect(await addLessons(client, { ...input, weekly: true }, NOW)).toMatchObject({
			ok: false,
			status: 400
		});
		expect(insert).not.toHaveBeenCalled();
	});

	it.each([
		['jour passé', { date: '2027-01-12' }],
		['heure passée aujourd’hui', { date: '2027-01-13', startTime: '08:00' }],
		['après minuit', { startTime: '23:30' }],
		['fin avant le début', { weekly: true, until: '2027-01-15' }],
		['à plus d’un an', { date: '2029-01-16' }]
	])('refuse : %s', async (_name, change) => {
		const { client, insert } = createSupabase(privateClass);
		expect(await addLessons(client, { ...input, ...change }, NOW)).toMatchObject({
			ok: false,
			status: 400
		});
		expect(insert).not.toHaveBeenCalled();
	});

	it('refuse une classe du lycée, qui garde sa grille', async () => {
		const { client, insert } = createSupabase({
			classes: {
				data: { id: CLASS_ID, school_id: 'ecole', school: { is_private_lessons: false } },
				error: null
			}
		});
		expect(await addLessons(client, input, NOW)).toMatchObject({ ok: false, status: 400 });
		expect(insert).not.toHaveBeenCalled();
	});

	it('valide ce qui vient du formulaire', () => {
		const form = {
			classId: CLASS_ID,
			date: '2027-01-16',
			startTime: '17:20',
			minutes: '60',
			weekly: 'true',
			until: '',
			duringHolidays: 'false'
		};
		expect(addLessonsSchema.safeParse(form).success).toBe(true);
		for (const bad of [
			{ date: '2027-02-30' },
			{ startTime: '25:00' },
			{ minutes: '0' },
			{ minutes: 'abc' },
			{ until: 'demain' }
		]) {
			expect(addLessonsSchema.safeParse({ ...form, ...bad }).success).toBe(false);
		}
	});
});

describe('déplacer, annuler, rétablir', () => {
	const move = { lessonId: LESSON_ID, date: '2027-01-20', startTime: '10:00', minutes: 60 };

	it('zéro cours touché (refus de la base) n’est pas un succès', async () => {
		const { client } = createSupabase({}, { data: 0, error: null });
		expect(await moveLesson(client, { ...move, following: false }, NOW)).toMatchObject({
			status: 404
		});
		expect(await cancelLesson(client, { lessonId: LESSON_ID, following: true })).toMatchObject({
			status: 404
		});
	});

	it('un cours passé : la raison est dite en français', async () => {
		const { client } = createSupabase({}, { data: null, error: { message: 'lesson_past' } });
		expect(await moveLesson(client, { ...move, following: false }, NOW)).toEqual({
			ok: false,
			status: 400,
			message: 'Ce cours est déjà passé : il ne change plus.'
		});
	});

	it('ne rétablit ni n’efface un cours annulé déjà passé', async () => {
		const { client } = createSupabase({
			class_lessons: { data: { lesson_date: '2027-01-12', end_time: '18:20:00' }, error: null }
		});
		expect(await settleCancelledLesson(client, LESSON_ID, 'delete', NOW)).toMatchObject({
			ok: false,
			status: 400
		});
	});
});

describe('lire', () => {
	it('écarte les cours finis aujourd’hui, garde ceux à venir', async () => {
		const lesson = (id: string, start: string, end: string) => ({
			id,
			class_id: CLASS_ID,
			lesson_date: '2027-01-13',
			start_time: start,
			end_time: end
		});
		const { client } = createSupabase({
			class_lessons: {
				data: [lesson('fini', '09:00:00', '10:00:00'), lesson('à venir', '17:20:00', '18:20:00')],
				error: null
			}
		});
		const lessons = await loadUpcomingLessons(client, [CLASS_ID], NOW);
		expect(lessons[CLASS_ID].map((l) => l.id)).toEqual(['à venir']);
	});

	it('une panne n’est pas une liste vide', async () => {
		const { client } = createSupabase({ class_lessons: { data: null, error: { message: 'x' } } });
		await expect(loadUpcomingLessons(client, [CLASS_ID], NOW)).rejects.toThrow();
	});
});

describe('le cours en cours maintenant (M85)', () => {
	const lesson = { class_id: CLASS_ID, start_time: '11:20:00', end_time: '12:20:00' };
	const read = (data: unknown[], now = NOW) =>
		loadCurrentLesson(createSupabase({ class_lessons: { data, error: null } }).client, now);

	it('rend le cours qui a lieu à l’heure de PARIS', async () => {
		expect(await read([{ ...lesson, class: { is_active: true } }])).toEqual(lesson);
	});

	it('début compris, fin exclue', async () => {
		expect(await read([lesson], new Date('2027-01-13T10:20:00Z'))).toEqual(lesson);
		expect(await read([lesson], new Date('2027-01-13T10:19:59Z'))).toBeNull();
		expect(await read([lesson], new Date('2027-01-13T11:20:00Z'))).toBeNull();
	});

	it('demande les cours prévus du jour de Paris, dans une classe active', async () => {
		const eq = vi.fn();
		const chain: Record<string, unknown> = {};
		for (const m of ['select', 'order']) chain[m] = vi.fn(() => chain);
		chain.eq = eq.mockImplementation(() => chain);
		chain.then = (resolve: (v: unknown) => unknown) =>
			Promise.resolve({ data: [], error: null }).then(resolve);
		const client = { from: () => chain } as unknown as SupabaseClient<Database>;
		// 23 h 30 en temps universel : déjà le lendemain à Paris
		expect(await loadCurrentLesson(client, new Date('2027-01-13T23:30:00Z'))).toBeNull();
		expect(eq.mock.calls).toEqual(
			expect.arrayContaining([
				['lesson_date', '2027-01-14'],
				['status', 'planned'],
				['class.is_active', true]
			])
		);
	});

	it('une panne n’est pas « aucun cours »', async () => {
		const { client } = createSupabase({ class_lessons: { data: null, error: { message: 'x' } } });
		await expect(loadCurrentLesson(client, NOW)).rejects.toThrow();
	});
});

describe('fuseau de l’élève', () => {
	it('accepte un fuseau de la liste, refuse tout autre texte', () => {
		const parse = (timeZone: string) =>
			setTimeZoneSchema.safeParse({ classId: CLASS_ID, timeZone }).success;
		expect(parse('Asia/Qatar')).toBe(true);
		expect(parse('Mars/Olympus')).toBe(false);
		expect(parse('')).toBe(false);
	});

	it('refuse une classe du lycée', async () => {
		const { client } = createSupabase({
			classes: {
				data: { id: CLASS_ID, school_id: 'lycee', school: { is_private_lessons: false } },
				error: null
			}
		});
		const result = await setClassTimeZone(client, { classId: CLASS_ID, timeZone: 'Asia/Qatar' });
		expect(result).toMatchObject({ ok: false, status: 400 });
	});
});
