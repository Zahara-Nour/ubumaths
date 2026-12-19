/**
 * Grand Prix de Phynances : entrées des routes `/api/grand-prix/**` (Zod)
 */
import { z } from 'zod';
import { uuidSchema } from './common';
import { JOIN_CODE_PATTERN, MAX_TEAMS, MIN_TEAMS } from '#lib/grand-prix/rules.ts';
import { MAX_ANSWER_LENGTH, MAX_ANSWER_PARTS } from '#lib/questions/submission.ts';
import { savedSeriesItemsSchema } from '#lib/validation/series.ts';

/** Rang le plus grand accepté (les tours bouclent ; aucun cavalier n'y arrive) */
const MAX_POSITION = 100_000;

/**
 * Lancer : une série enregistrée (`seriesId`) OU la composition du panier (`items`,
 * mêmes bornes qu'une série enregistrée), jamais les deux.
 */
export const launchRaceSchema = z
	.object({
		seriesId: uuidSchema.optional(),
		items: savedSeriesItemsSchema.optional(),
		classId: uuidSchema,
		format: z.enum(['teams', 'solo']),
		teamCount: z.number().int().min(MIN_TEAMS).max(MAX_TEAMS).default(MIN_TEAMS),
		length: z.enum(['short', 'normal', 'long'])
	})
	.refine((input) => (input.seriesId === undefined) !== (input.items === undefined), {
		message: 'Lancer depuis une série ou depuis ma série : l’une des deux'
	});

export const joinRaceSchema = z.object({
	// Saisi au clavier : majuscules, espaces retirés
	code: z
		.string()
		.max(12)
		.transform((code) => code.replace(/\s+/g, '').toUpperCase())
		.pipe(z.string().regex(JOIN_CODE_PATTERN, 'Code invalide'))
});

export const answerRaceSchema = z.object({
	position: z.number().int().min(0).max(MAX_POSITION),
	values: z
		.array(z.string().max(MAX_ANSWER_LENGTH, 'Réponse trop longue'))
		.max(MAX_ANSWER_PARTS)
		.optional()
});

/** Signaler : le rang seulement ; le serveur compose le rapport */
export const flagRaceSchema = z.object({
	position: z.number().int().min(0).max(MAX_POSITION)
});
