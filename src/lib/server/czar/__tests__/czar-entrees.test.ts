/**
 * Bataille contre le Czar : entrées des routes (Zod), annonces, rapport de signalement
 */
import { describe, it, expect, vi } from 'vitest';
import { launchBattleSchema } from '#lib/server/validation/czar.ts';
import { createCzarAnnouncer } from '../announce';
import { composeFlagReport } from '#lib/server/grand-prix/flag-report.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';

const CLASSE = '0a11f0e0-0000-4000-8000-000000000001';
const SERIE = '0a11f0e0-0000-4000-8000-000000000002';

describe('Czar : lancer (Zod)', () => {
	it('accepte une série, une longueur et un sablier de 5, 8 ou 12 minutes', () => {
		for (const minutes of [5, 8, 12]) {
			expect(
				launchBattleSchema.safeParse({
					seriesId: SERIE,
					classId: CLASSE,
					length: 'normal',
					minutes
				}).success
			).toBe(true);
		}
	});

	it('refuse un autre sablier, une longueur inconnue, série ET panier, ni l’un ni l’autre', () => {
		const base = { seriesId: SERIE, classId: CLASSE, length: 'normal', minutes: 8 };
		expect(launchBattleSchema.safeParse({ ...base, minutes: 7 }).success).toBe(false);
		expect(launchBattleSchema.safeParse({ ...base, minutes: 8.5 }).success).toBe(false);
		expect(launchBattleSchema.safeParse({ ...base, length: 'epic' }).success).toBe(false);
		expect(
			launchBattleSchema.safeParse({
				...base,
				items: [{ templateId: SERIE, quantity: 1, delay: 20 }]
			}).success
		).toBe(false);
		const { seriesId: _s, ...sansSerie } = base;
		expect(launchBattleSchema.safeParse(sansSerie).success).toBe(false);
	});
});

describe('Czar : annonces', () => {
	it('diffuse sur le canal PRIVÉ de la bataille', async () => {
		const fetcher = vi.fn(async () => new Response(null, { status: 202 }));
		const announce = createCzarAnnouncer({
			url: 'http://supabase.test',
			serviceKey: 'cle-service',
			fetcher
		});
		await announce('bataille-1', 'hit', { hp: 41 });
		const [, init] = fetcher.mock.calls[0] as unknown as [string, RequestInit];
		expect(JSON.parse(String(init.body))).toEqual({
			messages: [{ topic: 'czar:bataille-1', event: 'hit', payload: { hp: 41 }, private: true }]
		});
	});
});

describe('Czar : rapport de signalement', () => {
	it('nomme la bataille, jamais la course', () => {
		const report = composeFlagReport({
			game: 'czar',
			raceId: 'bataille-1',
			raceTitle: 'Fractions',
			questionPosition: 4,
			templateId: 'modele-1',
			seed: 12,
			instance: {
				title: 'Moitié',
				statement: 'La moitié de 8',
				blanks: []
			} as unknown as QuestionInstance
		});
		expect(report.title).toBe('Bataille contre le Czar : question signalée — Moitié');
		expect(report.description).toContain('en pleine Bataille contre le Czar');
		expect(report.description).toContain('Bataille : Fractions (rang 4)');
		expect(report.description).not.toContain('Grand Prix');
		expect(report.context).toMatchObject({ source: 'czar', battleId: 'bataille-1' });
		expect(report.context).not.toHaveProperty('raceId');
	});
});
