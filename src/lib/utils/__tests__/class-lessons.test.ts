import { describe, expect, it } from 'vitest';
import {
	formatLessonDay,
	isPastLesson,
	lessonEndTime,
	lessonMinutes,
	MAX_WEEKLY_LESSONS,
	parisNow,
	weeklyDates
} from '../class-lessons.ts';

describe('cours datés : règles pures', () => {
	it('heure de fin : une heure après, jamais au-delà de minuit', () => {
		expect(lessonEndTime('17:20', 60)).toBe('18:20');
		expect(lessonEndTime('09:05', 90)).toBe('10:35');
		expect(lessonEndTime('23:30', 60)).toBeNull();
		expect(lessonMinutes({ start_time: '17:20:00', end_time: '18:50:00' })).toBe(90);
	});

	it('chaque semaine : même jour, fin comprise, à travers le changement d’heure', () => {
		expect(weeklyDates('2027-03-17', '2027-04-07')).toEqual([
			'2027-03-17',
			'2027-03-24',
			'2027-03-31',
			'2027-04-07'
		]);
		expect(weeklyDates('2027-03-17', '2027-03-10')).toEqual([]);
		expect(weeklyDates('2027-01-01', '2099-01-01')).toHaveLength(MAX_WEEKLY_LESSONS);
	});

	it('l’heure est celle de Paris, même quand le jour diffère en UTC', () => {
		expect(parisNow(new Date('2027-01-12T23:30:00Z'))).toEqual({
			date: '2027-01-13',
			time: '00:30'
		});
		expect(parisNow(new Date('2027-07-12T22:05:00Z'))).toEqual({
			date: '2027-07-13',
			time: '00:05'
		});
	});

	it('un cours est passé une fois fini, pas pendant', () => {
		const lesson = { lesson_date: '2027-01-13', end_time: '18:20:00' };
		expect(isPastLesson(lesson, new Date('2027-01-13T17:19:00Z'))).toBe(false);
		expect(isPastLesson(lesson, new Date('2027-01-13T17:20:00Z'))).toBe(true);
		expect(isPastLesson(lesson, new Date('2027-01-14T07:00:00Z'))).toBe(true);
	});

	it('écrit le jour en français', () => {
		expect(formatLessonDay('2027-01-13')).toBe('mercredi 13 janvier');
	});
});
