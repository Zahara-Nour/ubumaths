import { describe, it, expect } from 'vitest';
import { isGreatClassic } from '../great-classic.ts';

describe('isGreatClassic', () => {
	it('reconnaît le tag quelle que soit son écriture', () => {
		expect(isGreatClassic(['python', 'grand classique'])).toBe(true);
		expect(isGreatClassic(['Grand Classique'])).toBe(true);
		expect(isGreatClassic(['grand-classique'])).toBe(true);
	});

	it('ni « classique » seul (c’est un format), ni l’absence de tags', () => {
		expect(isGreatClassic(['classique'])).toBe(false);
		expect(isGreatClassic([])).toBe(false);
		expect(isGreatClassic(undefined)).toBe(false);
	});
});
