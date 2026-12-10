import { describe, it, expect } from 'vitest';
import {
	answerRaceSchema,
	joinRaceSchema,
	launchRaceSchema
} from '#lib/server/validation/grand-prix.ts';

const UUID = '0a11f0e0-0000-4000-8000-00000000f701';

describe('Grand Prix : entrées des routes', () => {
	it('lancer : forme, écuries 2 à 6, longueur', () => {
		const ok = launchRaceSchema.safeParse({
			seriesId: UUID,
			classId: UUID,
			format: 'teams',
			teamCount: 4,
			length: 'normal'
		});
		expect(ok.success).toBe(true);
		for (const teamCount of [1, 7, 2.5]) {
			const r = launchRaceSchema.safeParse({
				seriesId: UUID,
				classId: UUID,
				format: 'teams',
				teamCount,
				length: 'normal'
			});
			expect(r.success, String(teamCount)).toBe(false);
		}
		expect(
			launchRaceSchema.safeParse({ seriesId: 'x', classId: UUID, format: 'solo', length: 'long' })
				.success
		).toBe(false);
		expect(
			launchRaceSchema.safeParse({ seriesId: UUID, classId: UUID, format: 'duo', length: 'long' })
				.success
		).toBe(false);
	});

	it('rejoindre : code mis en majuscules, espaces retirés ; signes ambigus refusés', () => {
		expect(joinRaceSchema.parse({ code: ' k7 rx ' })).toEqual({ code: 'K7RX' });
		for (const code of ['K0RX', 'KIRX', 'K7R', 'K7RXX', '']) {
			expect(joinRaceSchema.safeParse({ code }).success, code).toBe(false);
		}
	});

	it('répondre : rang entier positif, réponses bornées', () => {
		expect(answerRaceSchema.safeParse({ position: 3, values: ['12'] }).success).toBe(true);
		expect(answerRaceSchema.safeParse({ position: -1, values: ['1'] }).success).toBe(false);
		expect(answerRaceSchema.safeParse({ position: 1.5 }).success).toBe(false);
		expect(answerRaceSchema.safeParse({ position: 0, values: ['x'.repeat(100_000)] }).success).toBe(
			false
		);
	});
});
