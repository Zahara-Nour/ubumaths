/**
 * Vacances d'une classe de cours particuliers — règles pures
 * =========================================================
 *
 * Les deux dates d'une période sont des jours de congé. Quels cours sautent est décidé par la
 * base (`class_lessons_skip_holidays`) : ici, seulement les académies et l'affichage.
 *
 * @module utils/class-holidays
 */

import type { Tables } from '#lib/types/database.ts';
import { parseIsoDate } from '#lib/utils/class-sessions.ts';

// ============================================================================
// TYPES
// ============================================================================

export type HolidayMode = 'none' | 'academy' | 'manual';

export type ClassHoliday = Pick<
	Tables<'class_holidays'>,
	'id' | 'class_id' | 'name' | 'start_date' | 'end_date'
>;

/** Réglage d'une classe et ses vacances en cours ou à venir. */
export interface ClassHolidaySettings {
	mode: HolidayMode;
	academy: string | null;
	holidays: ClassHoliday[];
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Académies et territoires, écrits comme dans le calendrier scolaire officiel. */
export const ACADEMIES = [
	'Aix-Marseille',
	'Amiens',
	'Besançon',
	'Bordeaux',
	'Clermont-Ferrand',
	'Corse',
	'Créteil',
	'Dijon',
	'Grenoble',
	'Guadeloupe',
	'Guyane',
	'Lille',
	'Limoges',
	'Lyon',
	'Martinique',
	'Mayotte',
	'Montpellier',
	'Nancy-Metz',
	'Nantes',
	'Nice',
	'Normandie',
	'Orléans-Tours',
	'Paris',
	'Poitiers',
	'Polynésie',
	'Reims',
	'Rennes',
	'Réunion',
	'Saint Pierre et Miquelon',
	'Strasbourg',
	'Toulouse',
	'Versailles'
] as const;

export type Academy = (typeof ACADEMIES)[number];

const DAY_ONLY = new Intl.DateTimeFormat('fr-FR', { timeZone: 'UTC', day: 'numeric' });
const DAY_MONTH = new Intl.DateTimeFormat('fr-FR', {
	timeZone: 'UTC',
	day: 'numeric',
	month: 'long'
});
const DAY_MONTH_YEAR = new Intl.DateTimeFormat('fr-FR', {
	timeZone: 'UTC',
	day: 'numeric',
	month: 'long',
	year: 'numeric'
});

// ============================================================================
// FUNCTIONS
// ============================================================================

/** « du 13 au 28 février 2027 », « du 19 décembre 2026 au 3 janvier 2027 », « le 7 mai 2027 » */
export function formatHolidayRange(holiday: Pick<ClassHoliday, 'start_date' | 'end_date'>): string {
	const start = parseIsoDate(holiday.start_date);
	const end = parseIsoDate(holiday.end_date);
	if (start === null || end === null) return `du ${holiday.start_date} au ${holiday.end_date}`;
	const last = DAY_MONTH_YEAR.format(end);
	if (start === end) return `le ${last}`;
	const sameYear = holiday.start_date.slice(0, 4) === holiday.end_date.slice(0, 4);
	const sameMonth = holiday.start_date.slice(0, 7) === holiday.end_date.slice(0, 7);
	const first = (sameMonth ? DAY_ONLY : sameYear ? DAY_MONTH : DAY_MONTH_YEAR).format(start);
	return `du ${first} au ${last}`;
}

/** Ce jour est-il dans une des périodes ? (dates `AAAA-MM-JJ`, bords compris) */
export function isHolidayDate(
	date: string,
	holidays: Pick<ClassHoliday, 'start_date' | 'end_date'>[]
): boolean {
	return holidays.some((h) => date >= h.start_date && date <= h.end_date);
}
