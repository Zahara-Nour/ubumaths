/**
 * Vacances d'une classe de cours particuliers — lecture, réglage, dates officielles
 * ================================================================================
 *
 * Trois réglages : une académie (dates du calendrier scolaire officiel, corrigeables classe par
 * classe), à la main, ou aucune. Les cours à venir sont recalculés par la base à chaque écriture
 * (triggers de `class_holidays` et `class_lessons`).
 *
 * Vers l'extérieur ne part que le nom de l'académie : ni classe, ni élève.
 *
 * @module server/class-holidays
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import { formDataTransforms } from '#lib/server/validation/common.ts';
import {
	dateSchema,
	flagSchema,
	readPrivateClass,
	refuse,
	type LessonWriteResult
} from '#lib/server/class-lessons.ts';
import {
	ACADEMIES,
	type Academy,
	type ClassHolidaySettings,
	type HolidayMode
} from '#lib/utils/class-holidays.ts';
import { parisNow } from '#lib/utils/class-lessons.ts';
import { parseIsoDate, toIsoDate } from '#lib/utils/class-sessions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type SB = SupabaseClient<Database>;

interface OfficialHoliday {
	name: string;
	start_date: string;
	end_date: string;
}

/** Vacances officielles à venir, par année scolaire (« 2026-2027 »). */
export type OfficialYears = Map<string, OfficialHoliday[]>;

export interface HolidayImportReport {
	classes: number;
	/** Années ajoutées, toutes classes confondues. */
	added: number;
	/** Académies dont les dates n'ont pas pu être lues ou écrites. */
	failed: number;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/class-holidays');

const OFFICIAL_URL =
	'https://data.education.gouv.fr/api/explore/v2.1/catalog/datasets/fr-en-calendrier-scolaire/records';
const OFFICIAL_TIMEOUT_MS = 8000;

/** Le calendrier mêle élèves, enseignants et îles d'un même territoire. */
const PUPIL_POPULATIONS = new Set(['', '-', 'Élèves']);

const MAX_HOLIDAY_DAYS = 366;
const MS_PER_DAY = 86_400_000;

// ============================================================================
// SCHEMAS
// ============================================================================

const officialSchema = z.object({
	total_count: z.number().int(),
	results: z
		.array(
			z.object({
				description: z.string().trim().min(1),
				population: z.string().nullish(),
				start_date: z.string().datetime({ offset: true }),
				end_date: z.string().datetime({ offset: true }),
				annee_scolaire: z.string().regex(/^\d{4}-\d{4}$/)
			})
		)
		.max(100)
});

export const setHolidayModeSchema = z
	.object({
		classId: formDataTransforms.uuid,
		mode: z.enum(['none', 'academy', 'manual']),
		academy: z.union([z.literal(''), z.enum(ACADEMIES)])
	})
	.refine((value) => (value.mode === 'academy') === (value.academy !== ''), {
		message: 'Choisissez une académie',
		path: ['academy']
	});

export const saveHolidaySchema = z.object({
	classId: formDataTransforms.uuid,
	/** Vide : une période de plus. */
	holidayId: z.union([z.literal(''), formDataTransforms.uuid]),
	name: z.string().trim().min(1, 'Nom manquant').max(80, 'Nom trop long'),
	startDate: dateSchema,
	endDate: dateSchema
});

export const holidayIdSchema = z.object({ holidayId: formDataTransforms.uuid });

export const keepSeriesSchema = z.object({ seriesId: formDataTransforms.uuid, keep: flagSchema });

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Vacances officielles en cours et à venir d'une académie. Exception si elles sont illisibles.
 *
 * Le jeu officiel donne des instants (minuit à Paris) et, pour fin, le jour de la REPRISE ; un
 * congé d'un seul jour (pont de l'Ascension) a, lui, la même date des deux côtés.
 */
export async function fetchOfficialHolidays(
	academy: Academy,
	fetcher: typeof fetch = fetch,
	now: Date = new Date()
): Promise<OfficialYears> {
	const today = parisNow(now).date;
	const query = new URLSearchParams({
		limit: '100',
		order_by: 'start_date',
		where: `location="${academy}" and end_date>=date'${today}'`
	});
	const response = await fetcher(`${OFFICIAL_URL}?${query}`, {
		signal: AbortSignal.timeout(OFFICIAL_TIMEOUT_MS)
	});
	if (!response.ok) throw new Error(`Calendrier officiel : HTTP ${response.status}`);
	const parsed = officialSchema.safeParse(await response.json());
	if (!parsed.success) throw new Error('Calendrier officiel : réponse inattendue');
	// Liste coupée : des vacances manqueraient sans qu'on le voie.
	if (parsed.data.total_count > parsed.data.results.length) {
		throw new Error('Calendrier officiel : réponse incomplète');
	}

	const years: OfficialYears = new Map();
	for (const row of parsed.data.results) {
		if (!PUPIL_POPULATIONS.has(row.population ?? '')) continue;
		const start = parisNow(new Date(row.start_date)).date;
		const back = parisNow(new Date(row.end_date)).date;
		const end = back > start ? toIsoDate((parseIsoDate(back) ?? 0) - MS_PER_DAY) : start;
		if (end < today) continue;
		const list = years.get(row.annee_scolaire) ?? [];
		list.push({ name: row.description.slice(0, 80), start_date: start, end_date: end });
		years.set(row.annee_scolaire, list);
	}
	if (years.size === 0) throw new Error('Calendrier officiel : aucune date à venir');
	return years;
}

/** Réglage et vacances en cours ou à venir de ces classes. Panne : exception. */
export async function loadClassHolidays(
	supabase: SB,
	classIds: string[],
	now: Date = new Date()
): Promise<Record<string, ClassHolidaySettings>> {
	const byClass: Record<string, ClassHolidaySettings> = Object.fromEntries(
		classIds.map((id) => [id, { mode: 'none', academy: null, holidays: [] }])
	);
	if (classIds.length === 0) return byClass;

	const [settings, holidays] = await Promise.all([
		supabase
			.from('class_holiday_settings')
			.select('class_id, mode, academy')
			.in('class_id', classIds),
		supabase
			.from('class_holidays')
			.select('id, class_id, name, start_date, end_date')
			.in('class_id', classIds)
			.gte('end_date', parisNow(now).date)
			.order('start_date')
			.order('id')
	]);
	if (settings.error) throw new Error(`Réglage illisible : ${settings.error.message}`);
	if (holidays.error) throw new Error(`Vacances illisibles : ${holidays.error.message}`);

	for (const row of settings.data) {
		const target = byClass[row.class_id];
		if (!target) continue;
		target.mode = row.mode as HolidayMode;
		target.academy = row.academy;
	}
	for (const holiday of holidays.data) byClass[holiday.class_id]?.holidays.push(holiday);
	return byClass;
}

/** Règle les vacances d'une classe ; dates officielles illisibles : rien ne change. */
export async function setHolidayMode(
	supabase: SB,
	input: z.infer<typeof setHolidayModeSchema>,
	fetcher: typeof fetch = fetch,
	now: Date = new Date()
): Promise<LessonWriteResult> {
	const failure = 'Impossible de régler les vacances.';
	const classe = await readPrivateClass(supabase, input.classId, failure);
	if (!classe.ok) return classe;

	let years: OfficialYears = new Map();
	if (input.academy !== '') {
		try {
			years = await fetchOfficialHolidays(input.academy, fetcher, now);
		} catch (err) {
			logger.error('Dates officielles illisibles :', err);
			return refuse(
				502,
				'Les dates officielles sont indisponibles : rien n’a changé. Réessayez plus tard, ou écrivez les vacances à la main.'
			);
		}
	}

	const holidays = [...years.values()].flat();
	const { error } = await supabase.rpc('set_class_holidays', {
		p_class_id: input.classId,
		p_mode: input.mode,
		p_academy: input.academy === '' ? undefined : input.academy,
		p_years: [...years.keys()],
		p_holidays: holidays.map((holiday) => ({ ...holiday }))
	});
	if (error) {
		logger.error(failure, error.message);
		return refuse(500, failure);
	}
	return { ok: true, count: holidays.length };
}

/** Ajoute une période, ou en corrige une. */
export async function saveHoliday(
	supabase: SB,
	input: z.infer<typeof saveHolidaySchema>,
	now: Date = new Date()
): Promise<LessonWriteResult> {
	const failure = 'Impossible d’enregistrer ces vacances.';
	const start = parseIsoDate(input.startDate) ?? 0;
	const end = parseIsoDate(input.endDate) ?? 0;
	if (end < start) return refuse(400, 'Le dernier jour est avant le premier.');
	if (end - start > MAX_HOLIDAY_DAYS * MS_PER_DAY) {
		return refuse(400, 'Ces vacances durent plus d’un an.');
	}
	if (input.endDate < parisNow(now).date) return refuse(400, 'Ces vacances sont déjà finies.');

	const classe = await readPrivateClass(supabase, input.classId, failure);
	if (!classe.ok) return classe;

	const values = { name: input.name, start_date: input.startDate, end_date: input.endDate };
	const table = supabase.from('class_holidays');
	const { data, error } =
		input.holidayId === ''
			? await table.insert({ ...values, class_id: input.classId }).select('id')
			: await table
					.update(values)
					.eq('id', input.holidayId)
					.eq('class_id', input.classId)
					.select('id');
	if (error) {
		logger.error(failure, error.message);
		return refuse(500, failure);
	}
	if (data.length === 0) return refuse(404, 'Vacances introuvables');
	return { ok: true, count: data.length };
}

export async function deleteHoliday(supabase: SB, holidayId: string): Promise<LessonWriteResult> {
	const failure = 'Impossible d’effacer ces vacances.';
	const { data, error } = await supabase
		.from('class_holidays')
		.delete()
		.eq('id', holidayId)
		.select('id');
	if (error) {
		logger.error(failure, error.message);
		return refuse(500, failure);
	}
	if (data.length === 0) return refuse(404, 'Vacances introuvables');
	return { ok: true, count: data.length };
}

/** « Cours aussi pendant les vacances », pour toute la suite d'un cours hebdomadaire. */
export async function keepSeriesDuringHolidays(
	supabase: SB,
	input: z.infer<typeof keepSeriesSchema>,
	now: Date = new Date()
): Promise<LessonWriteResult> {
	const failure = 'Impossible de changer ces cours.';
	const { data, error } = await supabase
		.from('class_lessons')
		.update({ during_holidays: input.keep })
		.eq('series_id', input.seriesId)
		.gte('lesson_date', parisNow(now).date)
		.select('id');
	if (error) {
		logger.error(failure, error.message);
		return refuse(500, failure);
	}
	if (data.length === 0) return refuse(404, 'Cours introuvables');
	return { ok: true, count: data.length };
}

/**
 * Reprise annuelle : ajoute à chaque classe réglée sur une académie les années scolaires publiées
 * depuis. Une année déjà reprise ne l'est jamais deux fois : les dates corrigées restent.
 */
export async function importNewHolidayYears(
	service: SB,
	fetcher: typeof fetch = fetch,
	now: Date = new Date()
): Promise<HolidayImportReport> {
	const { data, error } = await service
		.from('class_holiday_settings')
		.select('class_id, academy, imported_years, class:classes!inner(is_active)')
		.eq('mode', 'academy')
		.eq('class.is_active', true);
	if (error) throw new Error(`Réglages illisibles : ${error.message}`);

	const report: HolidayImportReport = { classes: data.length, added: 0, failed: 0 };
	for (const academy of new Set(data.map((row) => row.academy))) {
		try {
			const known = ACADEMIES.find((name) => name === academy);
			if (!known) throw new Error('Académie inconnue');
			const years = await fetchOfficialHolidays(known, fetcher, now);
			for (const row of data.filter((r) => r.academy === academy)) {
				for (const [year, holidays] of years) {
					if (row.imported_years.includes(year)) continue;
					const { data: added, error: addError } = await service.rpc('add_class_holiday_year', {
						p_class_id: row.class_id,
						p_academy: known,
						p_year: year,
						p_holidays: holidays.map((holiday) => ({ ...holiday }))
					});
					if (addError) throw new Error(addError.message);
					if (added) report.added += 1;
				}
			}
		} catch (err) {
			logger.error('Reprise des vacances officielles :', err);
			report.failed += 1;
		}
	}
	return report;
}
