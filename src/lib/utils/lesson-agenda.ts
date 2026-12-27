/**
 * Prochains cours d'un cours particulier, vus par l'élève et le parent — règles pures
 * ==================================================================================
 *
 * Un cours est enregistré à l'heure de PARIS (`class_lessons`). Il n'est converti qu'ici, à
 * l'affichage, dans le fuseau de la classe : « 19h20 (17h20 à Paris) ». Le jour affiché est
 * celui de chez l'élève, même s'il diffère.
 *
 * @module utils/lesson-agenda
 */

import { formatHolidayRange, isHolidayDate } from '#lib/utils/class-holidays.ts';
import { formatLessonDay, parisNow } from '#lib/utils/class-lessons.ts';
import { formatTimeDisplay } from '#lib/utils/schedule.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Ce que l'élève et le parent lisent d'un cours : rien d'autre (S3). */
export interface AgendaLesson {
	/** Jour de Paris, `AAAA-MM-JJ`. */
	date: string;
	/** Heures de Paris, `HH:MM`. */
	start: string;
	end: string;
	status: 'planned' | 'cancelled';
	moved: boolean;
}

export interface AgendaHoliday {
	name: string;
	start_date: string;
	end_date: string;
}

export interface LessonAgenda {
	/** Fuseau de l'élève, nom IANA. */
	time_zone: string;
	lessons: AgendaLesson[];
	holidays: AgendaHoliday[];
}

export type AgendaItem =
	{ kind: 'lesson'; lesson: AgendaLesson } | { kind: 'holiday'; text: string };

// ============================================================================
// CONSTANTS
// ============================================================================

export const PARIS = 'Europe/Paris';

/** Fuseaux proposés au professeur : Paris, puis par ordre alphabétique. */
export const LESSON_TIME_ZONES = [
	{ value: PARIS, label: 'Paris' },
	{ value: 'Africa/Abidjan', label: 'Abidjan (Côte d’Ivoire)' },
	{ value: 'Asia/Dubai', label: 'Abou Dabi, Dubaï (Émirats arabes unis)' },
	{ value: 'Africa/Addis_Ababa', label: 'Addis-Abeba (Éthiopie)' },
	{ value: 'Africa/Algiers', label: 'Alger (Algérie)' },
	{ value: 'Indian/Antananarivo', label: 'Antananarivo (Madagascar)' },
	{ value: 'Europe/Athens', label: 'Athènes (Grèce)' },
	{ value: 'Pacific/Auckland', label: 'Auckland (Nouvelle-Zélande)' },
	{ value: 'Asia/Bangkok', label: 'Bangkok (Thaïlande)' },
	{ value: 'Europe/Berlin', label: 'Berlin (Allemagne)' },
	{ value: 'Asia/Beirut', label: 'Beyrouth (Liban)' },
	{ value: 'America/Bogota', label: 'Bogota (Colombie)' },
	{ value: 'Europe/Brussels', label: 'Bruxelles (Belgique)' },
	{ value: 'Europe/Bucharest', label: 'Bucarest (Roumanie)' },
	{ value: 'America/Argentina/Buenos_Aires', label: 'Buenos Aires (Argentine)' },
	{ value: 'Africa/Casablanca', label: 'Casablanca (Maroc)' },
	{ value: 'America/Cayenne', label: 'Cayenne (Guyane)' },
	{ value: 'America/Chicago', label: 'Chicago (États-Unis)' },
	{ value: 'Africa/Dakar', label: 'Dakar (Sénégal)' },
	{ value: 'America/Denver', label: 'Denver (États-Unis)' },
	{ value: 'Africa/Djibouti', label: 'Djibouti' },
	{ value: 'Asia/Qatar', label: 'Doha (Qatar)' },
	{ value: 'Africa/Douala', label: 'Douala (Cameroun)' },
	{ value: 'America/Martinique', label: 'Fort-de-France (Martinique)' },
	{ value: 'Europe/Zurich', label: 'Genève (Suisse)' },
	{ value: 'Asia/Ho_Chi_Minh', label: 'Hanoï, Hô Chi Minh-Ville (Viêt Nam)' },
	{ value: 'Asia/Hong_Kong', label: 'Hong Kong' },
	{ value: 'Europe/Istanbul', label: 'Istanbul (Turquie)' },
	{ value: 'Asia/Jakarta', label: 'Jakarta (Indonésie)' },
	{ value: 'Asia/Jerusalem', label: 'Jérusalem' },
	{ value: 'Africa/Johannesburg', label: 'Johannesburg (Afrique du Sud)' },
	{ value: 'Africa/Kinshasa', label: 'Kinshasa (RD Congo)' },
	{ value: 'Asia/Kuwait', label: 'Koweït' },
	{ value: 'Asia/Kuala_Lumpur', label: 'Kuala Lumpur (Malaisie)' },
	{ value: 'Africa/Lagos', label: 'Lagos (Nigeria)' },
	{ value: 'Africa/Cairo', label: 'Le Caire (Égypte)' },
	{ value: 'Africa/Libreville', label: 'Libreville (Gabon)' },
	{ value: 'America/Lima', label: 'Lima (Pérou)' },
	{ value: 'Europe/Lisbon', label: 'Lisbonne (Portugal)' },
	{ value: 'Europe/London', label: 'Londres (Royaume-Uni)' },
	{ value: 'America/Los_Angeles', label: 'Los Angeles (États-Unis)' },
	{ value: 'Europe/Luxembourg', label: 'Luxembourg' },
	{ value: 'Europe/Madrid', label: 'Madrid (Espagne)' },
	{ value: 'Indian/Mayotte', label: 'Mamoudzou (Mayotte)' },
	{ value: 'Asia/Manila', label: 'Manille (Philippines)' },
	{ value: 'America/Mexico_City', label: 'Mexico (Mexique)' },
	{ value: 'America/Toronto', label: 'Montréal, Toronto (Canada)' },
	{ value: 'Europe/Moscow', label: 'Moscou (Russie)' },
	{ value: 'Africa/Nairobi', label: 'Nairobi (Kenya)' },
	{ value: 'Asia/Kolkata', label: 'New Delhi (Inde)' },
	{ value: 'America/New_York', label: 'New York (États-Unis)' },
	{ value: 'Pacific/Noumea', label: 'Nouméa (Nouvelle-Calédonie)' },
	{ value: 'Pacific/Tahiti', label: 'Papeete (Polynésie)' },
	{ value: 'Asia/Shanghai', label: 'Pékin, Shanghai (Chine)' },
	{ value: 'Asia/Phnom_Penh', label: 'Phnom Penh (Cambodge)' },
	{ value: 'America/Guadeloupe', label: 'Pointe-à-Pitre (Guadeloupe)' },
	{ value: 'Indian/Mauritius', label: 'Port-Louis (Maurice)' },
	{ value: 'Asia/Riyadh', label: 'Riyad (Arabie saoudite)' },
	{ value: 'Europe/Rome', label: 'Rome (Italie)' },
	{ value: 'Indian/Reunion', label: 'Saint-Denis (La Réunion)' },
	{ value: 'America/Miquelon', label: 'Saint-Pierre-et-Miquelon' },
	{ value: 'America/Santiago', label: 'Santiago (Chili)' },
	{ value: 'America/Sao_Paulo', label: 'São Paulo (Brésil)' },
	{ value: 'Asia/Seoul', label: 'Séoul (Corée du Sud)' },
	{ value: 'Asia/Singapore', label: 'Singapour' },
	{ value: 'Australia/Sydney', label: 'Sydney (Australie)' },
	{ value: 'Asia/Taipei', label: 'Taipei (Taïwan)' },
	{ value: 'Asia/Tokyo', label: 'Tokyo (Japon)' },
	{ value: 'Africa/Tunis', label: 'Tunis (Tunisie)' },
	{ value: 'America/Vancouver', label: 'Vancouver (Canada)' },
	{ value: 'Europe/Warsaw', label: 'Varsovie (Pologne)' },
	{ value: 'Europe/Vienna', label: 'Vienne (Autriche)' }
];

// ============================================================================
// FUNCTIONS
// ============================================================================

export function timeZoneLabel(timeZone: string): string {
	return LESSON_TIME_ZONES.find((zone) => zone.value === timeZone)?.label ?? timeZone;
}

/** Créer un formateur coûte bien plus que s'en servir. */
const wallClockFormats = new Map<string, Intl.DateTimeFormat>();

/** Jour et heure d'un instant dans un fuseau. */
export function wallClock(instant: number, timeZone: string): { date: string; time: string } {
	let format = wallClockFormats.get(timeZone);
	if (!format) {
		format = new Intl.DateTimeFormat('en-CA', {
			timeZone,
			year: 'numeric',
			month: '2-digit',
			day: '2-digit',
			hour: '2-digit',
			minute: '2-digit',
			hourCycle: 'h23'
		});
		wallClockFormats.set(timeZone, format);
	}
	const parts = Object.fromEntries(format.formatToParts(instant).map((p) => [p.type, p.value]));
	return {
		date: `${parts.year}-${parts.month}-${parts.day}`,
		time: `${parts.hour}:${parts.minute}`
	};
}

/** L'instant d'un jour et d'une heure `HH:MM` dans un fuseau. */
export function zonedInstant(date: string, time: string, timeZone: string): number {
	const asUtc = Date.parse(`${date}T${time}:00Z`);
	const offset = (instant: number) => {
		const wall = wallClock(instant, timeZone);
		return Date.parse(`${wall.date}T${wall.time}:00Z`) - instant;
	};
	// Second passage : près d'un changement d'heure, le premier écart est celui d'après.
	const guess = asUtc - offset(asUtc);
	return asUtc - offset(guess);
}

/** L'instant d'un jour et d'une heure de Paris. */
export function parisInstant(date: string, time: string): number {
	return zonedInstant(date, time, PARIS);
}

/** Jour et heures d'un cours chez l'élève ; `paris` : heure de Paris, si elle diffère. */
export function lessonLine(
	lesson: Pick<AgendaLesson, 'date' | 'start' | 'end'>,
	timeZone: string
): { day: string; times: string; paris: string | null } {
	let start = { date: lesson.date, time: lesson.start };
	let end = { date: lesson.date, time: lesson.end };
	if (timeZone !== PARIS) {
		try {
			start = wallClock(parisInstant(lesson.date, lesson.start), timeZone);
			end = wallClock(parisInstant(lesson.date, lesson.end), timeZone);
		} catch {
			// Fuseau inconnu de ce navigateur : l'heure de Paris reste vraie, et l'écran la nomme.
			return {
				day: formatLessonDay(lesson.date),
				times: `${formatTimeDisplay(lesson.start)} - ${formatTimeDisplay(lesson.end)}`,
				paris: formatTimeDisplay(lesson.start)
			};
		}
	}
	const same = start.date === lesson.date && start.time === lesson.start;
	return {
		day: formatLessonDay(start.date),
		times: `${formatTimeDisplay(start.time)} - ${formatTimeDisplay(end.time)}`,
		paris: same ? null : formatTimeDisplay(lesson.start)
	};
}

/** Jour du cours chez l'élève, `AAAA-MM-JJ`. */
function localDate(lesson: AgendaLesson, timeZone: string): string {
	if (timeZone === PARIS) return lesson.date;
	try {
		return wallClock(parisInstant(lesson.date, lesson.start), timeZone).date;
	} catch {
		return lesson.date;
	}
}

/** Cours et vacances mêlés, dans l'ordre des jours affichés. `today` : jour de Paris. */
export function agendaItems(agenda: LessonAgenda, today: string = parisNow().date): AgendaItem[] {
	const lessons = agenda.lessons.map((lesson) => ({
		date: localDate(lesson, agenda.time_zone),
		item: { kind: 'lesson' as const, lesson }
	}));
	// Jours avec cours, à Paris et chez l'élève : ils diffèrent parfois.
	const lessonDays = lessons
		.filter(({ item }) => item.lesson.status === 'planned')
		.flatMap(({ date, item }) => [date, item.lesson.date]);
	const holidays = agenda.holidays.map((holiday) => ({
		date: holiday.start_date,
		item: { kind: 'holiday' as const, text: holidayText(holiday, lessonDays, today) }
	}));
	// Tri stable : le premier jour des vacances passe avant un cours du même jour.
	return [...holidays, ...lessons]
		.sort((a, b) => a.date.localeCompare(b.date))
		.map(({ item }) => item);
}

/**
 * « Pas de cours du … » seulement si c'est sûr : une série maintenue a lieu pendant les vacances,
 * et, une fois celles-ci commencées, un cours a pu y avoir lieu (les cours passés ne sont pas lus).
 */
function holidayText(holiday: AgendaHoliday, lessonDays: string[], today: string): string {
	const range = formatHolidayRange(holiday);
	const started = holiday.start_date <= today;
	if (started || lessonDays.some((day) => isHolidayDate(day, [holiday]))) {
		return `${holiday.name}, ${range}`;
	}
	return `Pas de cours ${range} : ${holiday.name.replace(/^Vacances/, 'vacances')}`;
}
