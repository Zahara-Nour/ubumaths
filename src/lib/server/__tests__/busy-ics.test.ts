/** Heures prises d'un jour, lues dans un fichier iCalendar (S6). */
import { describe, expect, it } from 'vitest';
import { busyDayFromIcs, mergeBusy } from '../busy-ics.ts';
import { LESSON_UID_SUFFIX } from '#lib/utils/lesson-calendar.ts';

const PARIS_ZONE = [
	'BEGIN:VTIMEZONE',
	'TZID:Europe/Paris',
	'BEGIN:DAYLIGHT',
	'TZOFFSETFROM:+0100',
	'TZOFFSETTO:+0200',
	'TZNAME:CEST',
	'DTSTART:19810329T020000',
	'RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=-1SU',
	'END:DAYLIGHT',
	'BEGIN:STANDARD',
	'TZOFFSETFROM:+0200',
	'TZOFFSETTO:+0100',
	'TZNAME:CET',
	'DTSTART:19961027T030000',
	'RRULE:FREQ=YEARLY;BYMONTH=10;BYDAY=-1SU',
	'END:STANDARD',
	'END:VTIMEZONE'
];

function ics(...events: string[][]): string {
	return [
		'BEGIN:VCALENDAR',
		'VERSION:2.0',
		'PRODID:-//Exemple//FR',
		...PARIS_ZONE,
		...events.flatMap((lines, n) => [
			'BEGIN:VEVENT',
			...(lines.some((line) => line.startsWith('UID')) ? [] : [`UID:e${n}@exemple.fr`]),
			'SUMMARY:Rendez-vous secret',
			...lines,
			'END:VEVENT'
		]),
		'END:VCALENDAR',
		''
	].join('\r\n');
}

const paris = (day: string, start: string, end: string) => [
	`DTSTART;TZID=Europe/Paris:${day}T${start}00`,
	`DTEND;TZID=Europe/Paris:${day}T${end}00`
];

const NOTHING = { busy: [], allDay: 0 };

describe('un rendez-vous simple', () => {
	it('rend ses heures de Paris, rien d’autre', () => {
		const text = ics(paris('20270113', '1400', '1530'));
		expect(busyDayFromIcs(text, '2027-01-13')).toEqual({
			busy: [{ start: '14:00', end: '15:30' }],
			allDay: 0
		});
		expect(busyDayFromIcs(text, '2027-01-12')).toEqual(NOTHING);
		expect(busyDayFromIcs(text, '2027-01-14')).toEqual(NOTHING);
	});

	it('en UTC, dans un autre fuseau, sans fuseau, ou donné par sa durée', () => {
		const text = ics(
			['DTSTART:20270713T080000Z', 'DTEND:20270713T090000Z'],
			['DTSTART;TZID=America/New_York:20270713T060000', 'DURATION:PT45M'],
			['DTSTART:20270713T180000', 'DTEND:20270713T190000']
		);
		expect(busyDayFromIcs(text, '2027-07-13').busy).toEqual([
			{ start: '10:00', end: '11:00' },
			{ start: '12:00', end: '12:45' },
			{ start: '18:00', end: '19:00' }
		]);
	});

	it('à cheval sur minuit : coupé à la journée', () => {
		const text = ics([
			'DTSTART;TZID=Europe/Paris:20270113T230000',
			'DTEND;TZID=Europe/Paris:20270115T010000'
		]);
		expect(busyDayFromIcs(text, '2027-01-13').busy).toEqual([{ start: '23:00', end: '24:00' }]);
		expect(busyDayFromIcs(text, '2027-01-14').busy).toEqual([{ start: '00:00', end: '24:00' }]);
		expect(busyDayFromIcs(text, '2027-01-15').busy).toEqual([{ start: '00:00', end: '01:00' }]);
	});

	it('annulé, marqué « disponible », ou cours de Chiphre : pas occupé', () => {
		const text = ics(
			[...paris('20270113', '0900', '1000'), 'STATUS:CANCELLED'],
			[...paris('20270113', '1000', '1100'), 'TRANSP:TRANSPARENT'],
			[...paris('20270113', '1100', '1200'), `UID:0f7c${LESSON_UID_SUFFIX}`]
		);
		expect(busyDayFromIcs(text, '2027-01-13')).toEqual(NOTHING);
	});

	it('journée entière : comptée à part', () => {
		const text = ics(
			['DTSTART;VALUE=DATE:20270113', 'DTEND;VALUE=DATE:20270115', 'TRANSP:TRANSPARENT'],
			['DTSTART;VALUE=DATE:20270113']
		);
		expect(busyDayFromIcs(text, '2027-01-12')).toEqual(NOTHING);
		expect(busyDayFromIcs(text, '2027-01-13')).toEqual({ busy: [], allDay: 2 });
		expect(busyDayFromIcs(text, '2027-01-14')).toEqual({ busy: [], allDay: 1 });
		expect(busyDayFromIcs(text, '2027-01-15')).toEqual(NOTHING);
	});
});

describe('un rendez-vous répété', () => {
	const weekly = [...paris('20260902', '1400', '1500'), 'RRULE:FREQ=WEEKLY'];

	it('garde son heure de Paris après un changement d’heure', () => {
		for (const date of ['2026-10-21', '2026-10-28', '2027-03-31']) {
			expect(busyDayFromIcs(ics(weekly), date).busy).toEqual([{ start: '14:00', end: '15:00' }]);
		}
		expect(busyDayFromIcs(ics(weekly), '2026-10-22')).toEqual(NOTHING);
		expect(busyDayFromIcs(ics(weekly), '2026-08-26')).toEqual(NOTHING);
	});

	it('s’arrête à sa fin', () => {
		const text = ics([
			...paris('20260902', '1400', '1500'),
			'RRULE:FREQ=WEEKLY;UNTIL=20260916T120000Z'
		]);
		expect(busyDayFromIcs(text, '2026-09-16').busy).toHaveLength(1);
		expect(busyDayFromIcs(text, '2026-09-23').busy).toEqual([]);
	});

	it('une fois supprimée, une autre déplacée à un autre jour', () => {
		const text = ics(
			['UID:serie', ...weekly, 'EXDATE;TZID=Europe/Paris:20260909T140000'],
			[
				'UID:serie',
				'RECURRENCE-ID;TZID=Europe/Paris:20260916T140000',
				...paris('20260911', '1000', '1100')
			]
		);
		expect(busyDayFromIcs(text, '2026-09-09')).toEqual(NOTHING);
		expect(busyDayFromIcs(text, '2026-09-16')).toEqual(NOTHING);
		expect(busyDayFromIcs(text, '2026-09-11').busy).toEqual([{ start: '10:00', end: '11:00' }]);
		expect(busyDayFromIcs(text, '2026-09-23').busy).toHaveLength(1);
	});

	it('une fois supprimée, écrite en UTC', () => {
		const text = ics([...weekly, 'EXDATE:20260909T120000Z']);
		expect(busyDayFromIcs(text, '2026-09-09')).toEqual(NOTHING);
	});

	it('dates listées une à une : la première compte aussi', () => {
		const text = ics([
			'DTSTART:20270106T130000Z',
			'DTEND:20270106T140000Z',
			'RDATE:20270120T130000Z,20270127T130000Z',
			'EXDATE:20270127T130000Z'
		]);
		for (const date of ['2027-01-06', '2027-01-20']) {
			expect(busyDayFromIcs(text, date).busy).toEqual([{ start: '14:00', end: '15:00' }]);
		}
		expect(busyDayFromIcs(text, '2027-01-27')).toEqual(NOTHING);
	});

	it('fin en UTC, fuseau non décrit dans le fichier : la dernière fois compte', () => {
		const text = ics([
			'DTSTART;TZID=America/New_York:20270106T100000',
			'DTEND;TZID=America/New_York:20270106T110000',
			'RRULE:FREQ=WEEKLY;UNTIL=20270120T150000Z'
		]);
		expect(busyDayFromIcs(text, '2027-01-20').busy).toHaveLength(1);
		expect(busyDayFromIcs(text, '2027-01-27').busy).toEqual([]);
	});

	it('quotidien depuis 1970', () => {
		const text = ics([...paris('19700105', '0800', '0900'), 'RRULE:FREQ=DAILY']);
		expect(busyDayFromIcs(text, '2027-01-13').busy).toEqual([{ start: '08:00', end: '09:00' }]);
	});

	it('journée entière chaque année', () => {
		const text = ics(['DTSTART;VALUE=DATE:19800113', 'RRULE:FREQ=YEARLY']);
		expect(busyDayFromIcs(text, '2027-01-13')).toEqual({ busy: [], allDay: 1 });
		expect(busyDayFromIcs(text, '2027-01-14')).toEqual(NOTHING);
	});
});

describe('un fichier illisible : exception, jamais une journée libre', () => {
	it.each([
		['vide', ''],
		['page web', '<!doctype html><html></html>'],
		['coupé', ics(paris('20270113', '1400', '1530')).slice(0, -40)],
		[
			'suite entière modifiée',
			ics([
				'RECURRENCE-ID;RANGE=THISANDFUTURE:20270106T130000Z',
				...paris('20270106', '1700', '1800')
			])
		],
		[
			'périodes listées',
			ics([
				...paris('20270106', '1400', '1500'),
				'RDATE;VALUE=PERIOD:20270113T130000Z/20270113T140000Z'
			])
		],
		['rendez-vous sans début', ics(['DTEND:20270113T100000Z'])],
		[
			'répétition sans fin raisonnable',
			ics(['DTSTART:20200101T000000Z', 'DTEND:20200101T000001Z', 'RRULE:FREQ=SECONDLY'])
		]
	])('%s', (_name, text) => {
		expect(() => busyDayFromIcs(text, '2027-01-13')).toThrow();
	});
});

describe('erreurs et cas limites', () => {
	it('l’erreur ne recopie jamais un titre', () => {
		const text = ics([...paris('20270113', '1400', '1530'), 'Dentiste sans deux-points']);
		expect(() => busyDayFromIcs(text, '2027-01-13')).toThrow(/^calendrier illisible$/);
	});

	it('une répétition qui ne tombe jamais (31 février) se termine', () => {
		const text = ics([
			'DTSTART:20200101T000000Z',
			'DTEND:20200101T010000Z',
			'RRULE:FREQ=YEARLY;BYMONTH=2;BYMONTHDAY=31'
		]);
		expect(busyDayFromIcs(text, '2027-01-13')).toEqual(NOTHING);
	});
});

describe('un gros agenda, un fichier piégé', () => {
	const DAY = 86_400_000;
	const stamp = (n: number) =>
		new Date(Date.UTC(2012, 0, 1) + n * DAY).toISOString().slice(0, 10).replaceAll('-', '');

	it('quinze ans de rendez-vous se lisent vite', () => {
		const text = ics(
			...Array.from({ length: 15_000 }, (_, n) => paris(stamp(n % 5400), '1400', '1500'))
		);
		const begun = performance.now();
		busyDayFromIcs(text, '2026-06-10');
		expect(performance.now() - begun).toBeLessThan(1500);
	});

	it.each([
		['FREQ=DAILY;BYMONTH=2;BYMONTHDAY=30', 1],
		['FREQ=SECONDLY;BYMONTH=2;BYMONTHDAY=30', 1],
		['FREQ=DAILY', 1000]
	])('%s, %i fois : arrêté, jamais une journée libre', (rule, count) => {
		const event = ['DTSTART:19750101T000000Z', 'DTEND:19750101T010000Z', `RRULE:${rule}`];
		const text = ics(...Array.from({ length: count }, () => event));
		const begun = performance.now();
		expect(() => busyDayFromIcs(text, '2027-01-13')).toThrow(/^calendrier illisible$/);
		expect(performance.now() - begun).toBeLessThan(4000);
	});
});

describe('mergeBusy', () => {
	it('réunit les heures qui se chevauchent, dans l’ordre ; deux heures qui se touchent restent', () => {
		expect(
			mergeBusy([
				{ start: '14:00', end: '15:00' },
				{ start: '09:00', end: '10:00' },
				{ start: '14:30', end: '16:00' },
				{ start: '10:00', end: '11:00' },
				{ start: '14:00', end: '15:00' }
			])
		).toEqual([
			{ start: '09:00', end: '10:00' },
			{ start: '10:00', end: '11:00' },
			{ start: '14:00', end: '16:00' }
		]);
	});
});
