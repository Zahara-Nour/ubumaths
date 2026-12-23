/**
 * Jour de l'élève (Europe/Paris) : la maîtrise des séries garde la dernière réponse
 * de chaque jour (`series-mastery.ts`, ADR 0060).
 */
import { describe, it, expect } from 'vitest';
import { schoolDay } from '../course-card-attempts';

describe('schoolDay (Europe/Paris)', () => {
	it('23 h 30 UTC le 28 septembre = le 29 à Paris', () => {
		expect(schoolDay(new Date('2026-09-28T23:30:00Z'))).toBe('2026-09-29');
		expect(schoolDay(new Date('2026-09-28T21:30:00Z'))).toBe('2026-09-28');
	});
});
