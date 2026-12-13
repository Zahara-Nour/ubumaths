/**
 * Bataille contre le Czar : entrées des routes `/api/czar/**` (Zod)
 */
import { z } from 'zod';
import { uuidSchema } from './common';
import { CZAR_DURATIONS_MINUTES } from '#lib/czar/rules.ts';
import { joinRaceSchema, answerRaceSchema, flagRaceSchema } from './grand-prix';
import { savedSeriesItemsSchema } from '#lib/validation/series.ts';

/**
 * Lancer : une série enregistrée (`seriesId`) OU la composition du panier (`items`,
 * mêmes bornes qu'une série enregistrée), jamais les deux.
 */
export const launchBattleSchema = z
	.object({
		seriesId: uuidSchema.optional(),
		items: savedSeriesItemsSchema.optional(),
		classId: uuidSchema,
		length: z.enum(['short', 'normal', 'long']),
		minutes: z
			.number()
			.int()
			.refine(
				(minutes) => (CZAR_DURATIONS_MINUTES as readonly number[]).includes(minutes),
				'Sablier de 5, 8 ou 12 minutes'
			)
	})
	.refine((input) => (input.seriesId === undefined) !== (input.items === undefined), {
		message: 'Lancer depuis une série ou depuis ma série : l’une des deux'
	});

/** Rejoindre, répondre, signaler : mêmes entrées qu'au Grand Prix */
export const joinBattleSchema = joinRaceSchema;
export const answerBattleSchema = answerRaceSchema;
export const flagBattleSchema = flagRaceSchema;
