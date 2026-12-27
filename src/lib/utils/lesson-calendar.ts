/**
 * Cours particuliers au format iCalendar (RFC 5545), pour l'abonnement du professeur
 * =================================================================================
 *
 * Les heures partent en UTC : chaque cours est converti depuis l'heure de Paris à sa propre date,
 * l'agenda l'affiche donc juste avant comme après un changement d'heure.
 *
 * @module utils/lesson-calendar
 */

import { parisInstant } from '#lib/utils/lesson-agenda.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface CalendarLesson {
	id: string;
	class_name: string;
	/** Jour et heures de Paris. */
	date: string;
	start: string;
	end: string;
	updated_at: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Fin des identifiants : reconnaît un cours de Chiphre relu dans un agenda. */
export const LESSON_UID_SUFFIX = '@cours.chiph.re';

const MAX_LINE_BYTES = 75;

// ============================================================================
// FUNCTIONS
// ============================================================================

/** `20270113T162000Z` */
function utcStamp(instant: number): string {
	return new Date(instant).toISOString().replace(/[-:]|\.\d{3}/g, '');
}

function escapeText(text: string): string {
	return text.replace(/[\\;,]/g, (character) => `\\${character}`).replace(/\r\n|\r|\n/g, '\\n');
}

/** Coupe une ligne à 75 octets, sans couper un caractère. */
function foldLine(line: string): string {
	const encoder = new TextEncoder();
	let folded = '';
	let bytes = 0;
	for (const character of line) {
		const size = encoder.encode(character).length;
		if (bytes + size > MAX_LINE_BYTES) {
			folded += '\r\n ';
			bytes = 1;
		}
		folded += character;
		bytes += size;
	}
	return folded;
}

export function lessonCalendar(lessons: CalendarLesson[]): string {
	const lines = [
		'BEGIN:VCALENDAR',
		'VERSION:2.0',
		'PRODID:-//Chiphre//Cours particuliers//FR',
		'CALSCALE:GREGORIAN',
		'METHOD:PUBLISH',
		'X-WR-CALNAME:Cours particuliers',
		'REFRESH-INTERVAL;VALUE=DURATION:PT1H',
		'X-PUBLISHED-TTL:PT1H',
		...lessons.flatMap((lesson) => [
			'BEGIN:VEVENT',
			`UID:${lesson.id}${LESSON_UID_SUFFIX}`,
			`DTSTAMP:${utcStamp(Date.parse(lesson.updated_at))}`,
			`DTSTART:${utcStamp(parisInstant(lesson.date, lesson.start))}`,
			`DTEND:${utcStamp(parisInstant(lesson.date, lesson.end))}`,
			`SUMMARY:${escapeText(lesson.class_name)}`,
			'END:VEVENT'
		]),
		'END:VCALENDAR'
	];
	return lines.map((line) => `${foldLine(line)}\r\n`).join('');
}
