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
import { formatLessonDay } from '#lib/utils/class-lessons.ts';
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

/** Jour et heure d'un instant dans un fuseau. */
function wallClock(instant: number, timeZone: string): { date: string; time: string } {
	const format = new Intl.DateTimeFormat('en-CA', {
		timeZone,
		year: 'numeric',
		month: '2-digit',
		day: '2-digit',
		hour: '2-digit',
		minute: '2-digit',
		hourCycle: 'h23'
	});
	const parts = Object.fromEntries(format.formatToParts(instant).map((p) => [p.type, p.value]));
	return {
		date: `${parts.year}-${parts.month}-${parts.day}`,
		time: `${parts.hour}:${parts.minute}`
	};
}

/** L'instant d'un jour et d'une heure de Paris. */
function parisInstant(date: string, time: string): number {
	const asUtc = Date.parse(`${date}T${time}:00Z`);
	const parisOffset = (instant: number) => {
		const wall = wallClock(instant, PARIS);
		return Date.parse(`${wall.date}T${wall.time}:00Z`) - instant;
	};
	// Second passage : près d'un changement d'heure, le premier écart est celui d'après.
	const guess = asUtc - parisOffset(asUtc);
	return asUtc - parisOffset(guess);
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

/** Cours et vacances mêlés, dans l'ordre des dates. */
export function agendaItems(agenda: LessonAgenda): AgendaItem[] {
	const dated: { date: string; item: AgendaItem }[] = [
		...agenda.holidays.map((holiday) => ({
			date: holiday.start_date,
			item: { kind: 'holiday' as const, text: holidayText(holiday, agenda.lessons) }
		})),
		...agenda.lessons.map((lesson) => ({
			date: lesson.date,
			item: { kind: 'lesson' as const, lesson }
		}))
	];
	// Tri stable : le premier jour des vacances passe avant un cours du même jour.
	return dated.sort((a, b) => a.date.localeCompare(b.date)).map(({ item }) => item);
}

/** « Pas de cours du … » seulement si c'est vrai : une série maintenue a lieu pendant les vacances. */
function holidayText(holiday: AgendaHoliday, lessons: AgendaLesson[]): string {
	const range = formatHolidayRange(holiday);
	const hasLesson = lessons.some(
		(lesson) => lesson.status === 'planned' && isHolidayDate(lesson.date, [holiday])
	);
	if (hasLesson) return `${holiday.name}, ${range}`;
	return `Pas de cours ${range} : ${holiday.name.replace(/^Vacances/, 'vacances')}`;
}
