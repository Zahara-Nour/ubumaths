/**
 * Vacances d'une classe : dates officielles lues juste, pannes dites, reprise annuelle
 * @module server/class-holidays.test
 */
import { describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	fetchOfficialHolidays,
	importNewHolidays,
	saveHoliday,
	setHolidayMode,
	setHolidayModeSchema
} from '../class-holidays.ts';

const CLASS_ID = '550e8400-e29b-41d4-a716-446655440020';
const NOW = new Date('2027-01-13T11:00:00Z');

/** Extrait du jeu `fr-en-calendrier-scolaire`, tel que servi le 2026-12-27. */
const row = (description: string, start: string, end: string, extra = {}) => ({
	description,
	population: '-',
	start_date: `${start}:00:00+00:00`,
	end_date: `${end}:00:00+00:00`,
	annee_scolaire: '2026-2027',
	...extra
});
const LYON = [
	row("Vacances d'Hiver", '2027-02-12T23', '2027-02-28T23'),
	row('Vacances de Printemps', '2027-04-09T22', '2027-04-25T22'),
	row("Pont de l'Ascension", '2027-05-06T22', '2027-05-06T22'),
	row("Vacances d'Été", '2027-07-02T22', '2027-08-31T22', { population: 'Enseignants' }),
	row("Vacances d'Été", '2027-07-02T22', '2027-09-01T22', { population: 'Élèves' }),
	row('Abolition de l’esclavage', '2027-05-27T22', '2027-05-28T22', { population: 'Saint-Martin' })
];

function official(results: unknown[], status = 200, total = results.length) {
	return vi.fn(async (_url: string | URL | Request) =>
		Response.json({ total_count: total, results }, { status })
	);
}

function createSupabase(tables: Record<string, unknown>, rpcData: unknown = true) {
	const from = vi.fn((table: string) => {
		const result = { data: tables[table] ?? [], error: null };
		const chain: Record<string, unknown> = {};
		for (const m of ['select', 'insert', 'update', 'eq']) chain[m] = vi.fn(() => chain);
		chain.maybeSingle = vi.fn().mockResolvedValue(result);
		chain.then = (resolve: (v: unknown) => unknown) => Promise.resolve(result).then(resolve);
		return chain;
	});
	const rpc = vi.fn().mockResolvedValue({ data: rpcData, error: null });
	return { client: { from, rpc } as unknown as SupabaseClient<Database>, from, rpc };
}

const classe = (is_private_lessons: boolean) => ({
	classes: { id: CLASS_ID, school_id: 'ecole', school: { is_private_lessons } }
});

describe('dates officielles', () => {
	it('jours de Paris, dernier jour de congé et non jour de reprise, élèves seulement', async () => {
		const holidays = await fetchOfficialHolidays('Lyon', official(LYON), NOW);
		expect(holidays.map(({ period: _period, ...dates }) => dates)).toEqual([
			{ name: "Vacances d'Hiver", start_date: '2027-02-13', end_date: '2027-02-28' },
			{ name: 'Vacances de Printemps', start_date: '2027-04-10', end_date: '2027-04-25' },
			{ name: "Pont de l'Ascension", start_date: '2027-05-07', end_date: '2027-05-07' },
			{ name: "Vacances d'Été", start_date: '2027-07-03', end_date: '2027-09-01' }
		]);
		expect(holidays[0].period).toBe("2026-2027 Vacances d'Hiver");
	});

	it('été sans reprise publiée : écarté, jamais réduit à un jour ; second degré gardé', async () => {
		const rows = [
			row("Début des Vacances d'Été", '2028-07-03T22', '2028-07-03T22'),
			row('Grandes Vacances', '2027-07-01T22', '2027-08-23T22', {
				population: 'Élèves du premier degré'
			}),
			row('Grandes Vacances', '2027-07-02T22', '2027-08-23T22', {
				population: 'Élèves du second degré'
			})
		];
		expect(await fetchOfficialHolidays('Polynésie', official(rows), NOW)).toEqual([
			{
				period: '2026-2027 Grandes Vacances',
				name: 'Grandes Vacances',
				start_date: '2027-07-03',
				end_date: '2027-08-23'
			}
		]);
	});

	it('ne demande que l’académie et la date', async () => {
		const fetcher = official(LYON);
		await fetchOfficialHolidays('Lyon', fetcher, NOW);
		const url = new URL(String(fetcher.mock.calls[0][0]));
		expect(url.host).toBe('data.education.gouv.fr');
		expect(url.searchParams.get('where')).toBe(`location="Lyon" and end_date>=date'2027-01-13'`);
	});

	it.each([
		['panne', official([], 503)],
		['liste coupée', official(LYON, 200, 140)],
		['autre format', official([{ titre: 'x' }])]
	])('illisibles (%s) : exception, jamais une liste vide', async (_name, fetcher) => {
		await expect(fetchOfficialHolidays('Lyon', fetcher, NOW)).rejects.toThrow(
			'Calendrier officiel'
		);
	});
});

describe('régler', () => {
	const input = { classId: CLASS_ID, mode: 'academy', academy: 'Lyon' } as const;

	it('académie : les dates et l’année partent d’un seul tenant', async () => {
		const { client, rpc } = createSupabase(classe(true));
		expect(await setHolidayMode(client, input, official(LYON), NOW)).toEqual({
			ok: true,
			count: 4
		});
		expect(rpc).toHaveBeenCalledWith(
			'set_class_holidays',
			expect.objectContaining({ p_mode: 'academy', p_academy: 'Lyon' })
		);
	});

	it('dates indisponibles : on le dit, rien n’est écrit', async () => {
		const { client, rpc } = createSupabase(classe(true));
		const down = vi.fn().mockRejectedValue(new TypeError('fetch failed'));
		expect(await setHolidayMode(client, input, down, NOW)).toMatchObject({
			ok: false,
			status: 502
		});
		expect(rpc).not.toHaveBeenCalled();
	});

	it('aucune date publiée : on le dit autrement qu’une panne, rien n’est écrit', async () => {
		const { client, rpc } = createSupabase(classe(true));
		expect(await setHolidayMode(client, input, official([]), NOW)).toMatchObject({ status: 400 });
		expect(rpc).not.toHaveBeenCalled();
	});

	it('refuse une classe du lycée', async () => {
		const { client, rpc } = createSupabase(classe(false));
		expect(await setHolidayMode(client, input, official(LYON), NOW)).toMatchObject({ status: 400 });
		expect(rpc).not.toHaveBeenCalled();
	});

	it('valide le formulaire : une académie connue, et seulement avec ce réglage', () => {
		const ok = (value: object) =>
			setHolidayModeSchema.safeParse({ classId: CLASS_ID, ...value }).success;
		expect(ok({ mode: 'academy', academy: 'Lyon' })).toBe(true);
		expect(ok({ mode: 'manual', academy: '' })).toBe(true);
		expect(ok({ mode: 'academy', academy: '' })).toBe(false);
		expect(ok({ mode: 'academy', academy: 'Lyon" or 1=1' })).toBe(false);
		expect(ok({ mode: 'none', academy: 'Lyon' })).toBe(false);
	});
});

describe('écrire une période', () => {
	const input = {
		classId: CLASS_ID,
		holidayId: '',
		name: 'Pause',
		startDate: '2027-02-13',
		endDate: '2027-02-28'
	};

	it.each([
		['fin avant le début', { endDate: '2027-02-12' }],
		['déjà finies', { startDate: '2026-12-19', endDate: '2027-01-12' }],
		['plus d’un an', { endDate: '2028-03-01' }]
	])('refuse : %s', async (_name, change) => {
		const { client, from } = createSupabase(classe(true));
		expect(await saveHoliday(client, { ...input, ...change }, NOW)).toMatchObject({ status: 400 });
		expect(from).not.toHaveBeenCalled();
	});

	it('zéro ligne touchée n’est pas un succès', async () => {
		const { client } = createSupabase({ ...classe(true), class_holidays: [] });
		expect(await saveHoliday(client, { ...input, holidayId: CLASS_ID }, NOW)).toMatchObject({
			status: 404
		});
	});
});

describe('reprise hebdomadaire', () => {
	const setting = (class_id: string, academy: string) => ({ class_id, academy });
	const next = row('Vacances de la Toussaint', '2027-10-22T22', '2027-11-07T23', {
		annee_scolaire: '2027-2028'
	});

	it('une lecture par académie, un ajout par classe', async () => {
		const { client, rpc } = createSupabase(
			{ class_holiday_settings: [setting('a', 'Lyon'), setting('b', 'Lyon')] },
			2
		);
		const fetcher = official([next]);
		expect(await importNewHolidays(client, fetcher, NOW)).toEqual({
			classes: 2,
			added: 4,
			failed: 0
		});
		expect(fetcher).toHaveBeenCalledTimes(1);
		expect(rpc.mock.calls[0]).toEqual([
			'add_class_holidays',
			{
				p_class_id: 'a',
				p_academy: 'Lyon',
				p_holidays: [
					{
						period: '2027-2028 Vacances de la Toussaint',
						name: 'Vacances de la Toussaint',
						start_date: '2027-10-23',
						end_date: '2027-11-07'
					}
				]
			}
		]);
	});

	it('une académie illisible n’arrête pas les autres ; rien de publié n’est pas un échec', async () => {
		const { client } = createSupabase(
			{
				class_holiday_settings: [
					setting('a', 'Paris'),
					setting('b', 'Réunion'),
					setting('c', 'Lyon')
				]
			},
			1
		);
		const fetcher = vi.fn(async (url: string | URL | Request) => {
			if (String(url).includes('Paris')) return new Response('', { status: 500 });
			const results = String(url).includes('Lyon') ? [next] : [];
			return Response.json({ total_count: results.length, results });
		});
		expect(await importNewHolidays(client, fetcher, NOW)).toEqual({
			classes: 3,
			added: 1,
			failed: 1
		});
	});
});
