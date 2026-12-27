/**
 * Vacances d'une classe : affichage des dates
 * @module utils/class-holidays.test
 */
import { describe, expect, it } from 'vitest';
import { formatHolidayRange, isHolidayDate } from '../class-holidays.ts';

describe('formatHolidayRange', () => {
	it.each([
		['2027-02-13', '2027-02-28', 'du 13 au 28 février 2027'],
		['2027-04-10', '2027-05-02', 'du 10 avril au 2 mai 2027'],
		['2026-12-19', '2027-01-03', 'du 19 décembre 2026 au 3 janvier 2027'],
		['2027-05-07', '2027-05-07', 'le 7 mai 2027']
	])('%s → %s', (start_date, end_date, text) => {
		expect(formatHolidayRange({ start_date, end_date })).toBe(text);
	});
});

it('isHolidayDate : bords compris', () => {
	const holidays = [{ start_date: '2027-02-13', end_date: '2027-02-28' }];
	expect(
		['2027-02-12', '2027-02-13', '2027-02-28', '2027-03-01'].map((d) => isHolidayDate(d, holidays))
	).toEqual([false, true, true, false]);
});
