/**
 * Abonnement d'agenda : heures justes, texte échappé (S5)
 * @module utils/lesson-calendar.test
 */
import { describe, expect, it } from 'vitest';
import { LESSON_UID_SUFFIX, lessonCalendar, type CalendarLesson } from '../lesson-calendar.ts';

const lesson = (extra: Partial<CalendarLesson> = {}): CalendarLesson => ({
	id: '550e8400-e29b-41d4-a716-446655440030',
	class_name: 'ZZ 4e',
	date: '2027-01-13',
	start: '17:20',
	end: '18:20',
	updated_at: '2026-12-27T10:00:00.123456+00:00',
	...extra
});

describe('lessonCalendar', () => {
	it('un cours : identifiant stable, heures en UTC, nom de la classe', () => {
		const text = lessonCalendar([lesson()]);
		expect(text).toContain(
			[
				'BEGIN:VEVENT',
				`UID:550e8400-e29b-41d4-a716-446655440030${LESSON_UID_SUFFIX}`,
				'DTSTAMP:20261227T100000Z',
				'DTSTART:20270113T162000Z',
				'DTEND:20270113T172000Z',
				'SUMMARY:ZZ 4e',
				'END:VEVENT',
				''
			].join('\r\n')
		);
	});

	it('17 h 20 à Paris avant et après les deux changements d’heure', () => {
		const start = (date: string) => /DTSTART:(\S+)/.exec(lessonCalendar([lesson({ date })]))?.[1];
		expect(start('2027-03-27')).toBe('20270327T162000Z');
		expect(start('2027-03-28')).toBe('20270328T152000Z');
		expect(start('2027-10-30')).toBe('20271030T152000Z');
		expect(start('2027-10-31')).toBe('20271031T162000Z');
	});

	it('un nom ne peut pas ajouter de ligne ni de champ', () => {
		const text = lessonCalendar([lesson({ class_name: 'A, B; C\\D\r\nEND:VEVENT' })]);
		expect(text).toContain('SUMMARY:A\\, B\\; C\\\\D\\nEND:VEVENT\r\n');
		expect(text.match(/^END:VEVENT/gm)).toHaveLength(1);
	});

	it('lignes de 75 octets au plus, accents entiers', () => {
		const name = 'é'.repeat(80);
		const text = lessonCalendar([lesson({ class_name: name })]);
		for (const line of text.split('\r\n')) {
			expect(new TextEncoder().encode(line).length).toBeLessThanOrEqual(75);
		}
		expect(text.replace(/\r\n /g, '')).toContain(`SUMMARY:${name}`);
	});

	it('aucun cours : un agenda valide et vide', () => {
		const text = lessonCalendar([]);
		expect(text.startsWith('BEGIN:VCALENDAR\r\nVERSION:2.0\r\n')).toBe(true);
		expect(text.endsWith('END:VCALENDAR\r\n')).toBe(true);
	});
});
