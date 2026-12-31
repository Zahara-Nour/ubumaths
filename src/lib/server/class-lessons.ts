/**
 * Cours datés des cours particuliers — lecture et écriture
 * =======================================================
 *
 * Réservé aux classes de l'école de cours particuliers (`schools.is_private_lessons`) : les
 * classes du lycée gardent leur grille (`class_schedules`). La RLS laisse écrire le prof et
 * l'admin seulement ; un refus rend zéro ligne, d'où le compte vérifié à chaque écriture.
 *
 * @module server/class-lessons
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import { formDataTransforms } from '#lib/server/validation/common.ts';
import {
	isPastLesson,
	lessonEndTime,
	parisNow,
	weeklyDates,
	type ClassLesson,
	type CurrentLesson
} from '#lib/utils/class-lessons.ts';
import { parseIsoDate, toIsoDate } from '#lib/utils/class-sessions.ts';
import { LESSON_TIME_ZONES } from '#lib/utils/lesson-agenda.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type SB = SupabaseClient<Database>;

export type LessonWriteResult = { ok: true; count: number; skipped?: number } | LessonRefusal;

export interface LessonRefusal {
	ok: false;
	status: 400 | 403 | 404 | 500 | 502;
	message: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/class-lessons');

const COLUMNS =
	'id, class_id, series_id, lesson_date, start_time, end_time, status, original_date, original_start_time, during_holidays';

/** Plafond de lignes d'une réponse PostgREST (`max_rows`). */
const PAGE_SIZE = 1000;

/** On ne prévoit pas un cours à plus d'un an. */
const MAX_DAYS_AHEAD = 366;

/** Codes levés par `move_class_lesson` et `cancel_class_lesson`. */
const DATABASE_REFUSALS: Record<string, string> = {
	lesson_past: 'Ce cours est déjà passé : il ne change plus.',
	lesson_cancelled: 'Ce cours est annulé : rétablissez-le d’abord.',
	date_past: 'Ce jour ou cette heure est déjà passé.'
};

// ============================================================================
// SCHEMAS
// ============================================================================

export const dateSchema = z
	.string()
	.refine((value) => parseIsoDate(value) !== null, { message: 'Date invalide' });
const timeSchema = z.string().regex(/^([01]\d|2[0-3]):[0-5]\d$/, 'Heure invalide');
const minutesSchema = formDataTransforms.int.pipe(
	z.number().int().min(15, 'Durée trop courte').max(300, 'Durée trop longue')
);
export const flagSchema = z.enum(['true', 'false']).transform((value) => value === 'true');

export const addLessonsSchema = z.object({
	classId: formDataTransforms.uuid,
	date: dateSchema,
	startTime: timeSchema,
	minutes: minutesSchema,
	weekly: flagSchema,
	/** Dernier jour d'un cours hebdomadaire ; vide : fin de l'année scolaire. */
	until: z.union([z.literal(''), dateSchema]),
	/** « Cours aussi pendant les vacances » ; sans effet sur un cours ajouté une seule fois. */
	duringHolidays: flagSchema
});

export const moveLessonSchema = z.object({
	lessonId: formDataTransforms.uuid,
	date: dateSchema,
	startTime: timeSchema,
	minutes: minutesSchema,
	following: flagSchema
});

export const cancelLessonSchema = z.object({
	lessonId: formDataTransforms.uuid,
	following: flagSchema
});

export const setTimeZoneSchema = z.object({
	classId: formDataTransforms.uuid,
	timeZone: z.enum(
		LESSON_TIME_ZONES.map((zone) => zone.value),
		'Fuseau inconnu'
	)
});

export const lessonIdSchema = z.object({ lessonId: formDataTransforms.uuid });

// ============================================================================
// FUNCTIONS
// ============================================================================

export function refuse(status: LessonRefusal['status'], message: string): LessonRefusal {
	return { ok: false, status, message };
}

function addDays(date: string, days: number): string {
	return toIsoDate((parseIsoDate(date) ?? 0) + days * 86_400_000);
}

/** École d'une classe active de cours particuliers, ou le refus à rendre. */
export async function readPrivateClass(
	supabase: SB,
	classId: string,
	failure: string
): Promise<{ ok: true; schoolId: string } | LessonRefusal> {
	const { data: classe, error } = await supabase
		.from('classes')
		.select('id, school_id, school:schools(is_private_lessons)')
		.eq('id', classId)
		.eq('is_active', true)
		.maybeSingle();
	if (error) {
		logger.error('Classe illisible :', error.message);
		return refuse(500, failure);
	}
	if (!classe) return refuse(404, 'Classe introuvable');
	if (!classe.school_id || !classe.school?.is_private_lessons) {
		return refuse(400, 'Cette classe a un emploi du temps : ce n’est pas un cours particulier.');
	}
	return { ok: true, schoolId: classe.school_id };
}

/** Cours à venir ou en cours de ces classes, par classe, dans l'ordre. Panne : exception. */
export async function loadUpcomingLessons(
	supabase: SB,
	classIds: string[],
	now: Date = new Date()
): Promise<Record<string, ClassLesson[]>> {
	const byClass: Record<string, ClassLesson[]> = Object.fromEntries(classIds.map((id) => [id, []]));
	if (classIds.length === 0) return byClass;

	for (let from = 0; ; from += PAGE_SIZE) {
		const { data, error } = await supabase
			.from('class_lessons')
			.select(COLUMNS)
			.in('class_id', classIds)
			.gte('lesson_date', parisNow(now).date)
			.order('lesson_date')
			.order('start_time')
			.order('id')
			.range(from, from + PAGE_SIZE - 1);
		if (error) throw new Error(`Cours illisibles : ${error.message}`);
		for (const lesson of data) {
			if (!isPastLesson(lesson, now)) byClass[lesson.class_id]?.push(lesson);
		}
		if (data.length < PAGE_SIZE) return byClass;
	}
}

/**
 * Le cours prévu qui a lieu maintenant, début compris et fin exclue, dans une classe active.
 * Deux cours à la même heure : le premier commencé. Panne : exception.
 */
export async function loadCurrentLesson(
	supabase: SB,
	now: Date = new Date()
): Promise<CurrentLesson | null> {
	const paris = parisNow(now);
	const { data, error } = await supabase
		.from('class_lessons')
		.select('class_id, start_time, end_time, class:classes!inner(is_active)')
		.eq('lesson_date', paris.date)
		.eq('status', 'planned')
		.eq('class.is_active', true)
		.order('start_time')
		.order('id');
	if (error) throw new Error(`Cours illisibles : ${error.message}`);
	const lesson = data.find(
		(l) => l.start_time.slice(0, 5) <= paris.time && paris.time < l.end_time.slice(0, 5)
	);
	if (!lesson) return null;
	return {
		class_id: lesson.class_id,
		start_time: lesson.start_time,
		end_time: lesson.end_time
	};
}

/** Règle le fuseau de l'élève ; les cours restent à l'heure de Paris. */
export async function setClassTimeZone(
	supabase: SB,
	input: z.infer<typeof setTimeZoneSchema>
): Promise<LessonWriteResult> {
	const failure = 'Impossible de régler le fuseau.';
	const classe = await readPrivateClass(supabase, input.classId, failure);
	if (!classe.ok) return classe;
	const { data, error } = await supabase
		.from('classes')
		.update({ time_zone: input.timeZone })
		.eq('id', input.classId)
		.select('id');
	if (error) {
		logger.error(failure, error.message);
		return refuse(500, failure);
	}
	if (data.length === 0) return refuse(403, failure);
	return { ok: true, count: data.length };
}

/** Ajoute un cours, ou un par semaine. */
export async function addLessons(
	supabase: SB,
	input: z.infer<typeof addLessonsSchema>,
	now: Date = new Date()
): Promise<LessonWriteResult> {
	const today = parisNow(now).date;
	const end = lessonEndTime(input.startTime, input.minutes);
	if (end === null) return refuse(400, 'Le cours doit finir avant minuit.');
	if (isPastLesson({ lesson_date: input.date, end_time: end }, now)) {
		return refuse(400, DATABASE_REFUSALS.date_past);
	}
	if (input.date > addDays(today, MAX_DAYS_AHEAD)) {
		return refuse(400, 'Ce jour est à plus d’un an.');
	}

	const classe = await readPrivateClass(supabase, input.classId, 'Impossible d’ajouter le cours.');
	if (!classe.ok) return classe;

	let dates = [input.date];
	if (input.weekly) {
		let until = input.until;
		if (until === '') {
			const { data: year, error: yearError } = await supabase
				.from('school_years')
				.select('end_date')
				.eq('school_id', classe.schoolId)
				.lte('start_date', input.date)
				.gte('end_date', input.date)
				.order('start_date', { ascending: false })
				.limit(1)
				.maybeSingle();
			if (yearError) {
				logger.error('Année scolaire illisible :', yearError.message);
				return refuse(500, 'Impossible d’ajouter le cours.');
			}
			if (!year) {
				return refuse(400, 'Aucune année scolaire à cette date : indiquez une date de fin.');
			}
			until = year.end_date;
		}
		if (until < input.date) return refuse(400, 'La date de fin est avant le premier cours.');
		if (until > addDays(input.date, MAX_DAYS_AHEAD)) {
			return refuse(400, 'La date de fin est à plus d’un an du premier cours.');
		}
		dates = weeklyDates(input.date, until);
	}

	const seriesId = input.weekly ? crypto.randomUUID() : null;
	const { data, error } = await supabase
		.from('class_lessons')
		.insert(
			dates.map((date) => ({
				class_id: input.classId,
				series_id: seriesId,
				lesson_date: date,
				start_time: input.startTime,
				end_time: end,
				during_holidays: input.weekly && input.duringHolidays
			}))
		)
		.select('id, status');
	if (error) {
		logger.error('Ajout de cours refusé :', error.message);
		return refuse(500, 'Impossible d’ajouter le cours.');
	}
	return {
		ok: true,
		count: data.length,
		skipped: data.filter((lesson) => lesson.status === 'skipped').length
	};
}

/** Verdict commun des deux fonctions SQL : compte des cours touchés ou refus nommé. */
function readVerdict(
	result: { data: number | null; error: { message: string } | null },
	failure: string
): LessonWriteResult {
	if (result.error) {
		const known = DATABASE_REFUSALS[result.error.message];
		if (known) return refuse(400, known);
		logger.error(failure, result.error.message);
		return refuse(500, failure);
	}
	if (!result.data) return refuse(404, 'Cours introuvable');
	return { ok: true, count: result.data };
}

/** Déplace ce cours, ou celui-ci et les suivants. */
export async function moveLesson(
	supabase: SB,
	input: z.infer<typeof moveLessonSchema>,
	now: Date = new Date()
): Promise<LessonWriteResult> {
	const end = lessonEndTime(input.startTime, input.minutes);
	if (end === null) return refuse(400, 'Le cours doit finir avant minuit.');
	if (input.date > addDays(parisNow(now).date, MAX_DAYS_AHEAD)) {
		return refuse(400, 'Ce jour est à plus d’un an.');
	}
	return readVerdict(
		await supabase.rpc('move_class_lesson', {
			p_lesson_id: input.lessonId,
			p_date: input.date,
			p_start: input.startTime,
			p_end: end,
			p_following: input.following
		}),
		'Impossible de déplacer le cours.'
	);
}

/** Annule ce cours (il reste, marqué annulé), ou arrête la suite (elle est effacée). */
export async function cancelLesson(
	supabase: SB,
	input: z.infer<typeof cancelLessonSchema>
): Promise<LessonWriteResult> {
	return readVerdict(
		await supabase.rpc('cancel_class_lesson', {
			p_lesson_id: input.lessonId,
			p_following: input.following
		}),
		'Impossible d’annuler le cours.'
	);
}

/** Rétablit un cours annulé, ou l'efface pour de bon ; jamais un cours passé. */
export async function settleCancelledLesson(
	supabase: SB,
	lessonId: string,
	action: 'restore' | 'delete',
	now: Date = new Date()
): Promise<LessonWriteResult> {
	const failure =
		action === 'restore' ? 'Impossible de rétablir le cours.' : 'Impossible d’effacer le cours.';
	const { data: lesson, error: readError } = await supabase
		.from('class_lessons')
		.select('lesson_date, end_time')
		.eq('id', lessonId)
		.eq('status', 'cancelled')
		.maybeSingle();
	if (readError) {
		logger.error(failure, readError.message);
		return refuse(500, failure);
	}
	if (!lesson) return refuse(404, 'Cours annulé introuvable');
	if (isPastLesson(lesson, now)) return refuse(400, DATABASE_REFUSALS.lesson_past);

	const table = supabase.from('class_lessons');
	const write = action === 'restore' ? table.update({ status: 'planned' }) : table.delete();
	const { data, error } = await write.eq('id', lessonId).eq('status', 'cancelled').select('id');
	if (error) {
		logger.error(failure, error.message);
		return refuse(500, failure);
	}
	if (data.length === 0) return refuse(403, failure);
	return { ok: true, count: data.length };
}
