import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { toDatetimeLocal } from '../datetime-local';

describe('toDatetimeLocal, à l’heure de Paris', () => {
	const before = process.env.TZ;
	beforeAll(() => {
		process.env.TZ = 'Europe/Paris';
	});
	afterAll(() => {
		if (before === undefined) delete process.env.TZ;
		else process.env.TZ = before;
	});

	it.each([
		['2027-01-10T08:00:00.000Z', '2027-01-10T09:00'],
		['2027-06-10T07:00:00.000Z', '2027-06-10T09:00'],
		['2026-12-31T23:30:00.000Z', '2027-01-01T00:30']
	])('%s → %s, et retour à la même date', (iso, local) => {
		expect(toDatetimeLocal(iso)).toBe(local);
		expect(new Date(toDatetimeLocal(iso)).toISOString()).toBe(iso);
	});
});
