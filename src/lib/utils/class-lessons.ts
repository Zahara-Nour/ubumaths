/**
 * Cours datés des cours particuliers (`class_lessons`) — règles pures
 * ==================================================================
 *
 * Une date et des heures de PARIS, jamais un instant : « tous les mercredis à 17 h 20 » reste
 * à 17 h 20 après un changement d'heure. Les dates sont des chaînes `AAAA-MM-JJ`, les heures
 * `HH:MM` ou `HH:MM:SS` : elles se comparent comme du texte.
 *
 * @module utils/class-lessons
 */

import type { Tables } from '#lib/types/database.ts';
import { parseIsoDate, toIsoDate } from '#lib/utils/class-sessions.ts';
import { formatTimeDisplay } from '#lib/utils/schedule.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Un cours, tel que les écrans le reçoivent. */
export type ClassLesson = Pick<
	Tables<'class_lessons'>,
	| 'id'
	| 'class_id'
	| 'series_id'
	| 'lesson_date'
	| 'start_time'
	| 'end_time'
	| 'status'
	| 'original_date'
	| 'original_start_time'
	| 'during_holidays'
>;

/** Le cours qui a lieu maintenant : sa classe et ses heures (de Paris). */
export type CurrentLesson = Pick<ClassLesson, 'class_id' | 'start_time' | 'end_time'>;

// ============================================================================
// CONSTANTS
// ============================================================================

export const DEFAULT_LESSON_MINUTES = 60;

/** Durées proposées, en minutes. */
export const LESSON_DURATIONS = [30, 45, 60, 75, 90, 120, 150, 180] as const;

/** Un an de cours hebdomadaires au plus. */
export const MAX_WEEKLY_LESSONS = 53;

const MS_PER_WEEK = 7 * 86_400_000;

const PARIS_NOW = new Intl.DateTimeFormat('en-CA', {
	timeZone: 'Europe/Paris',
	year: 'numeric',
	month: '2-digit',
	day: '2-digit',
	hour: '2-digit',
	minute: '2-digit',
	hourCycle: 'h23'
});

const LONG_DAY = new Intl.DateTimeFormat('fr-FR', {
	timeZone: 'UTC',
	weekday: 'long',
	day: 'numeric',
	month: 'long'
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Le jour et l'heure qu'il est à Paris. */
export function parisNow(now: Date = new Date()): { date: string; time: string } {
	const parts = Object.fromEntries(PARIS_NOW.formatToParts(now).map((p) => [p.type, p.value]));
	return {
		date: `${parts.year}-${parts.month}-${parts.day}`,
		time: `${parts.hour}:${parts.minute}`
	};
}

function toMinutes(time: string): number {
	const [hours, minutes] = time.split(':').map(Number);
	return hours * 60 + minutes;
}

/** Heure de fin `HH:MM` ; `null` si le cours passerait minuit. */
export function lessonEndTime(start: string, minutes: number): string | null {
	const end = toMinutes(start) + minutes;
	if (!Number.isFinite(end) || end >= 24 * 60) return null;
	return `${String(Math.floor(end / 60)).padStart(2, '0')}:${String(end % 60).padStart(2, '0')}`;
}

/** Durée d'un cours, en minutes. */
export function lessonMinutes(lesson: Pick<ClassLesson, 'start_time' | 'end_time'>): number {
	return toMinutes(lesson.end_time) - toMinutes(lesson.start_time);
}

/** Même jour chaque semaine, de `start` à `until` compris ; plafonné à un an. */
export function weeklyDates(start: string, until: string): string[] {
	const first = parseIsoDate(start);
	const last = parseIsoDate(until);
	if (first === null || last === null) return [];
	const dates: string[] = [];
	for (let day = first; day <= last && dates.length < MAX_WEEKLY_LESSONS; day += MS_PER_WEEK) {
		dates.push(toIsoDate(day));
	}
	return dates;
}

/** Le cours est-il fini (heure de Paris) ? Un cours fini ne change plus. */
export function isPastLesson(
	lesson: Pick<ClassLesson, 'lesson_date' | 'end_time'>,
	now: Date = new Date()
): boolean {
	const paris = parisNow(now);
	if (lesson.lesson_date !== paris.date) return lesson.lesson_date < paris.date;
	return lesson.end_time.slice(0, 5) <= paris.time;
}

/** « mercredi 13 janvier » */
export function formatLessonDay(date: string): string {
	const day = parseIsoDate(date);
	return day === null ? date : LONG_DAY.format(day);
}

/** « 17h20 - 18h20 » */
export function formatLessonTimes(lesson: Pick<ClassLesson, 'start_time' | 'end_time'>): string {
	return `${formatTimeDisplay(lesson.start_time)} - ${formatTimeDisplay(lesson.end_time)}`;
}
