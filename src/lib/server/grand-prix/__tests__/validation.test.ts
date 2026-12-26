import { describe, it, expect } from 'vitest';
import {
	answerRaceSchema,
	flagRaceSchema,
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

	it('lancer depuis le panier : la composition tient lieu de série', () => {
		const items = [{ templateId: UUID, quantity: 3, delay: 20 }];
		const options = { classId: UUID, format: 'teams', teamCount: 2, length: 'short' };
		expect(launchRaceSchema.safeParse({ ...options, items }).success).toBe(true);
		// Ni les deux, ni aucun
		expect(launchRaceSchema.safeParse({ ...options, items, seriesId: UUID }).success).toBe(false);
		expect(launchRaceSchema.safeParse(options).success).toBe(false);
		// Bornes du panier : 1 à 50 modèles, répétitions 1 à 99, 500 questions, UUID
		expect(launchRaceSchema.safeParse({ ...options, items: [] }).success).toBe(false);
		const trop = Array.from({ length: 51 }, () => ({ templateId: UUID, quantity: 1, delay: 20 }));
		expect(launchRaceSchema.safeParse({ ...options, items: trop }).success).toBe(false);
		for (const quantity of [0, 100, 1.5]) {
			const r = launchRaceSchema.safeParse({
				...options,
				items: [{ templateId: UUID, quantity, delay: 20 }]
			});
			expect(r.success, String(quantity)).toBe(false);
		}
		const longue = Array.from({ length: 6 }, () => ({ templateId: UUID, quantity: 99, delay: 20 }));
		expect(launchRaceSchema.safeParse({ ...options, items: longue }).success).toBe(false);
		expect(
			launchRaceSchema.safeParse({
				...options,
				items: [{ templateId: 'x', quantity: 1, delay: 20 }]
			}).success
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

	it('signaler : le rang seulement, entier positif borné', () => {
		expect(flagRaceSchema.safeParse({ position: 3 }).success).toBe(true);
		for (const position of [-1, 2.5, 100_001, '3']) {
			expect(flagRaceSchema.safeParse({ position }).success).toBe(false);
		}
		// Un rapport composé par le navigateur est ignoré (jamais transmis)
		const extra = flagRaceSchema.safeParse({ position: 0, title: 'x', seed: 1 });
		expect(extra.success && extra.data).toEqual({ position: 0 });
	});
});
