/**
 * Prochains cours vus par l'élève et le parent : heures de chez eux, vacances (S3, S8, D7)
 * @module utils/lesson-agenda.test
 */
import { describe, expect, it } from 'vitest';
import {
	agendaItems,
	LESSON_TIME_ZONES,
	lessonLine,
	timeZoneLabel,
	type AgendaLesson
} from '../lesson-agenda.ts';

const lesson = (date: string, start = '17:20', end = '18:20'): AgendaLesson => ({
	date,
	start,
	end,
	status: 'planned',
	moved: false
});

describe('heure de chez l’élève', () => {
	it('Paris : une seule heure', () => {
		expect(lessonLine(lesson('2027-01-13'), 'Europe/Paris')).toEqual({
			day: 'mercredi 13 janvier',
			times: '17h20 - 18h20',
			paris: null
		});
	});

	it('Doha ne change pas d’heure : 19 h 20 l’hiver, 18 h 20 l’été', () => {
		expect(lessonLine(lesson('2027-01-13'), 'Asia/Qatar')).toEqual({
			day: 'mercredi 13 janvier',
			times: '19h20 - 20h20',
			paris: '17h20'
		});
		expect(lessonLine(lesson('2027-07-07'), 'Asia/Qatar').times).toBe('18h20 - 19h20');
	});

	it('passage à l’heure d’été (28 mars 2027) : la veille, le matin même et après', () => {
		expect(lessonLine(lesson('2027-03-27'), 'Asia/Qatar').times).toBe('19h20 - 20h20');
		expect(lessonLine(lesson('2027-03-28', '01:30', '01:55'), 'Asia/Qatar').times).toBe(
			'3h30 - 3h55'
		);
		expect(lessonLine(lesson('2027-03-28', '03:10', '04:10'), 'Asia/Qatar').times).toBe(
			'4h10 - 5h10'
		);
		expect(lessonLine(lesson('2027-03-28'), 'Asia/Qatar').times).toBe('18h20 - 19h20');
	});

	it('retour à l’heure d’hiver (31 octobre 2027) : la veille et le jour même', () => {
		expect(lessonLine(lesson('2027-10-30'), 'Asia/Qatar').times).toBe('18h20 - 19h20');
		expect(lessonLine(lesson('2027-10-31', '01:30', '01:45'), 'Asia/Qatar').times).toBe(
			'2h30 - 2h45'
		);
		expect(lessonLine(lesson('2027-10-31'), 'Asia/Qatar').times).toBe('19h20 - 20h20');
	});

	it('l’autre pays change d’heure à une autre date (New York, 14 mars 2027)', () => {
		expect(lessonLine(lesson('2027-03-13'), 'America/New_York').times).toBe('11h20 - 12h20');
		expect(lessonLine(lesson('2027-03-15'), 'America/New_York').times).toBe('12h20 - 13h20');
		expect(lessonLine(lesson('2027-03-29'), 'America/New_York').times).toBe('11h20 - 12h20');
	});

	it('le jour est celui de chez eux, même s’il diffère', () => {
		expect(lessonLine(lesson('2027-01-13'), 'Pacific/Auckland')).toEqual({
			day: 'jeudi 14 janvier',
			times: '5h20 - 6h20',
			paris: '17h20'
		});
		expect(lessonLine(lesson('2027-01-13', '08:00', '09:00'), 'Pacific/Tahiti').day).toBe(
			'mardi 12 janvier'
		);
	});

	it('même heure qu’à Paris : pas de répétition', () => {
		expect(lessonLine(lesson('2027-01-13'), 'Europe/Madrid').paris).toBeNull();
	});

	it('fuseau inconnu : heure de Paris, nommée, sans erreur', () => {
		expect(lessonLine(lesson('2027-01-13'), 'Mars/Olympus')).toEqual({
			day: 'mercredi 13 janvier',
			times: '17h20 - 18h20',
			paris: '17h20'
		});
	});

	it('chaque fuseau proposé existe, une seule fois, et Paris est en tête', () => {
		const values = LESSON_TIME_ZONES.map((zone) => zone.value);
		expect(new Set(values).size).toBe(values.length);
		expect(values[0]).toBe('Europe/Paris');
		for (const timeZone of values) {
			expect(() => new Intl.DateTimeFormat('fr-FR', { timeZone })).not.toThrow();
		}
		expect(timeZoneLabel('Asia/Qatar')).toBe('Doha (Qatar)');
	});
});

describe('cours et vacances mêlés, dans l’ordre', () => {
	const winter = { name: 'Vacances d’Hiver', start_date: '2027-02-13', end_date: '2027-02-28' };

	it('vacances sans cours : « Pas de cours »', () => {
		const items = agendaItems(
			{
				time_zone: 'Europe/Paris',
				lessons: [lesson('2027-02-10'), lesson('2027-03-03')],
				holidays: [winter]
			},
			'2027-01-10'
		);
		expect(items.map((item) => (item.kind === 'holiday' ? item.text : item.lesson.date))).toEqual([
			'2027-02-10',
			'Pas de cours du 13 au 28 février 2027 : vacances d’Hiver',
			'2027-03-03'
		]);
	});

	it('un cours a lieu pendant les vacances : ne dit pas « Pas de cours »', () => {
		const text = (status: AgendaLesson['status']) =>
			agendaItems(
				{
					time_zone: 'Europe/Paris',
					lessons: [{ ...lesson('2027-02-17'), status }],
					holidays: [winter]
				},
				'2027-01-10'
			).flatMap((item) => (item.kind === 'holiday' ? [item.text] : []));
		expect(text('planned')).toEqual(['Vacances d’Hiver, du 13 au 28 février 2027']);
		expect(text('cancelled')).toEqual(['Pas de cours du 13 au 28 février 2027 : vacances d’Hiver']);
	});

	it('vacances commencées : un cours a pu y avoir lieu, ne dit plus « Pas de cours »', () => {
		const at = (today: string) =>
			agendaItems({ time_zone: 'Europe/Paris', lessons: [], holidays: [winter] }, today)[0];
		expect(at('2027-02-12')).toMatchObject({ text: expect.stringMatching(/^Pas de cours/) });
		expect(at('2027-02-18')).toMatchObject({
			text: 'Vacances d’Hiver, du 13 au 28 février 2027'
		});
	});

	it('cours la veille à Paris, le premier jour des vacances à Auckland : pas de contradiction', () => {
		const items = agendaItems(
			{
				time_zone: 'Pacific/Auckland',
				lessons: [lesson('2027-02-12')],
				holidays: [winter]
			},
			'2027-01-10'
		);
		expect(items[0]).toEqual({
			kind: 'holiday',
			text: 'Vacances d’Hiver, du 13 au 28 février 2027'
		});
		expect(items[1].kind).toBe('lesson');
	});
});
