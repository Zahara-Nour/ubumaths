/**
 * Heures prises d'un jour, lues dans un fichier iCalendar (RFC 5545)
 * =================================================================
 *
 * Ne rend que des heures de Paris : ni titre, ni lieu, ni participant. Un fichier douteux lève une
 * exception, car une journée lue à moitié passerait pour libre.
 *
 * @module server/busy-ics
 */

import ICAL from 'ical.js';
import type { BusySlot } from '#lib/utils/busy-day.ts';
import { parisInstant, PARIS, wallClock, zonedInstant } from '#lib/utils/lesson-agenda.ts';
import { LESSON_UID_SUFFIX } from '#lib/utils/lesson-calendar.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const MS_PER_DAY = 86_400_000;

/** Écart de fuseau et changement d'heure : au-delà, un rendez-vous est sûrement hors du jour. */
const SLACK = 2 * MS_PER_DAY;

/** Plus de cinquante ans d'un rendez-vous quotidien ; au-delà, la répétition est aberrante. */
const MAX_OCCURRENCES = 20_000;

// ============================================================================
// FUNCTIONS
// ============================================================================

function pad(value: number): string {
	return String(value).padStart(2, '0');
}

function isoDay(time: ICAL.Time): string {
	return `${String(time.year).padStart(4, '0')}-${pad(time.month)}-${pad(time.day)}`;
}

/** Date et heure écrites, lues comme si elles étaient en UTC : rapide, à un fuseau près. */
function naiveInstant(time: ICAL.Time): number {
	return Date.UTC(time.year, time.month - 1, time.day, time.hour, time.minute, time.second);
}

function isKnownZone(timeZone: string): boolean {
	try {
		new Intl.DateTimeFormat('en', { timeZone });
		return true;
	} catch {
		return false;
	}
}

/** L'instant exact. Sans fuseau, ou fuseau inconnu : heure de Paris. */
function exactInstant(time: ICAL.Time, tzid: string | null): number {
	if (time.zone === ICAL.Timezone.utcTimezone) return naiveInstant(time);
	if (tzid && !isKnownZone(tzid) && time.zone && time.zone !== ICAL.Timezone.localTimezone) {
		return time.toUnixTime() * 1000;
	}
	const zone = tzid && isKnownZone(tzid) ? tzid : PARIS;
	return zonedInstant(isoDay(time), `${pad(time.hour)}:${pad(time.minute)}`, zone);
}

function tzidOf(property: ICAL.Property | null): string | null {
	const tzid = property?.getParameter('tzid');
	return typeof tzid === 'string' ? tzid : null;
}

/** Clé d'une occurrence : son jour (journée entière) ou son instant. */
function occurrenceKey(time: ICAL.Time, tzid: string | null): string {
	return time.isDate ? isoDay(time) : String(exactInstant(time, tzid));
}

function timeOf(event: ICAL.Component, name: string): ICAL.Time | null {
	const value = event.getFirstPropertyValue(name);
	return value instanceof ICAL.Time ? value : null;
}

function textOf(event: ICAL.Component, name: string): string {
	const value = event.getFirstPropertyValue(name);
	return typeof value === 'string' ? value : '';
}

/** Débuts d'un rendez-vous, répétitions comprises, entre deux instants naïfs. */
function* starts(
	event: ICAL.Component,
	start: ICAL.Time,
	tzid: string | null,
	replaced: Set<string>,
	since: number,
	until: number
): Generator<ICAL.Time> {
	if (!event.hasProperty('rrule') && !event.hasProperty('rdate')) {
		yield start;
		return;
	}
	const removed = new Set(replaced);
	for (const property of event.getAllProperties('exdate')) {
		for (const value of property.getValues()) {
			if (value instanceof ICAL.Time) removed.add(occurrenceKey(value, tzidOf(property)));
		}
	}
	const expansion = new ICAL.RecurExpansion({ component: event, dtstart: start });
	for (let n = 0; ; n++) {
		if (n >= MAX_OCCURRENCES) throw new Error('Répétition trop longue');
		const next = expansion.next();
		if (!next || naiveInstant(next) >= until) return;
		// Passée depuis longtemps : inutile de la convertir
		if (naiveInstant(next) < since) continue;
		if (removed.size > 0 && removed.has(occurrenceKey(next, tzid))) continue;
		// `EXDATE` d'un jour entier sur un rendez-vous à heure fixe
		if (removed.has(isoDay(next))) continue;
		yield next;
	}
}

/** Réunit les heures qui se chevauchent, dans l'ordre. */
export function mergeBusy(slots: BusySlot[]): BusySlot[] {
	const merged: BusySlot[] = [];
	for (const slot of slots.toSorted((a, b) => a.start.localeCompare(b.start))) {
		const last = merged.at(-1);
		if (last && slot.start < last.end) {
			if (slot.end > last.end) last.end = slot.end;
		} else merged.push({ ...slot });
	}
	return merged;
}

/**
 * Heures prises le jour `date` (`AAAA-MM-JJ`, à Paris). Fichier illisible : exception, sans son
 * motif, car `ical.js` y recopie la ligne fautive, titre du rendez-vous compris.
 */
export function busyDayFromIcs(text: string, date: string): { busy: BusySlot[]; allDay: number } {
	try {
		return readBusyDay(text, date);
	} catch {
		throw new Error('calendrier illisible');
	}
}

function readBusyDay(text: string, date: string): { busy: BusySlot[]; allDay: number } {
	const calendar = new ICAL.Component(ICAL.parse(text));
	if (calendar.name !== 'vcalendar') throw new Error('Ce n’est pas un calendrier');

	const naiveDay = Date.parse(`${date}T00:00:00Z`);
	const nextDay = new Date(naiveDay + MS_PER_DAY).toISOString().slice(0, 10);
	const dayStart = parisInstant(date, '00:00');
	const dayEnd = parisInstant(nextDay, '00:00');

	const events = calendar.getAllSubcomponents('vevent');

	// Occurrences modifiées une à une : elles remplacent celle de la série
	const replacedByUid = new Map<string, Set<string>>();
	for (const event of events) {
		const id = timeOf(event, 'recurrence-id');
		if (!id) continue;
		const uid = textOf(event, 'uid');
		const replaced = replacedByUid.get(uid) ?? new Set();
		replaced.add(occurrenceKey(id, tzidOf(event.getFirstProperty('recurrence-id'))));
		replacedByUid.set(uid, replaced);
	}

	const busy: BusySlot[] = [];
	let allDay = 0;
	for (const event of events) {
		const uid = textOf(event, 'uid');
		if (uid.endsWith(LESSON_UID_SUFFIX)) continue;
		if (textOf(event, 'status').toUpperCase() === 'CANCELLED') continue;

		const start = timeOf(event, 'dtstart');
		if (!start) throw new Error('Rendez-vous sans début');
		const tzid = tzidOf(event.getFirstProperty('dtstart'));
		const free = textOf(event, 'transp').toUpperCase() === 'TRANSPARENT';
		if (free && !start.isDate) continue;

		const end = timeOf(event, 'dtend');
		const duration = event.getFirstPropertyValue('duration');
		let length = 0;
		if (end) {
			length = start.isDate
				? naiveInstant(end) - naiveInstant(start)
				: exactInstant(end, tzidOf(event.getFirstProperty('dtend'))) - exactInstant(start, tzid);
		} else if (duration instanceof ICAL.Duration) {
			length = duration.toSeconds() * 1000;
		}
		if (start.isDate) length = Math.max(length, MS_PER_DAY);

		const replaced = event.hasProperty('recurrence-id')
			? new Set<string>()
			: (replacedByUid.get(uid) ?? new Set<string>());
		const since = naiveDay - length - SLACK;
		const until = naiveDay + MS_PER_DAY + SLACK;
		for (const time of starts(event, start, tzid, replaced, since, until)) {
			const naive = naiveInstant(time);
			if (naive < since || naive >= until) continue;
			if (start.isDate) {
				if (naive <= naiveDay && naiveDay < naive + length) allDay++;
				continue;
			}
			const from = Math.max(exactInstant(time, tzid), dayStart);
			const to = Math.min(exactInstant(time, tzid) + length, dayEnd);
			if (from >= to) continue;
			busy.push({
				start: wallClock(from, PARIS).time,
				end: to === dayEnd ? '24:00' : wallClock(to, PARIS).time
			});
		}
	}
	return { busy: mergeBusy(busy), allDay };
}
