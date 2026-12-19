/**
 * Le Polonais masqué : entrées des routes `/api/games/polonais-masque/duel/**` (Zod)
 *
 * Le joueur (0 ou 1) n'est JAMAIS reçu : le serveur le déduit de la session.
 * Une question est une clé de la liste du pack (D5) : rien d'autre ne passe.
 */
import { z } from 'zod';
import { GRID_SIZE } from '#lib/games/polonais-masque/grid.ts';
import { questionFromKey, type Question } from '#lib/games/polonais-masque/questions.ts';

const versionSchema = z.number().int().min(0).max(1_000_000);
const cardSchema = z.number().int().min(2).max(99);

/** Une clé de question de la liste du pack, rendue en question */
const questionKeySchema = z
	.string()
	.max(20)
	.transform((key, ctx): Question => {
		const question = questionFromKey(key);
		if (!question) {
			ctx.addIssue({ code: 'custom', message: 'Question inconnue' });
			return z.NEVER;
		}
		return question;
	});

/** Un coup : poser, répondre, finir son tour, deviner, abandonner */
export const duelMoveSchema = z.discriminatedUnion('type', [
	z
		.object({ type: z.literal('ask'), question: questionKeySchema, version: versionSchema })
		.strict(),
	z.object({ type: z.literal('answer'), value: z.boolean(), version: versionSchema }).strict(),
	z.object({ type: z.literal('end_turn'), version: versionSchema }).strict(),
	z.object({ type: z.literal('guess'), card: cardSchema, version: versionSchema }).strict(),
	z.object({ type: z.literal('resign'), version: versionSchema }).strict()
]);

/** Ma trappe : l'ensemble des cartes, sans doublon */
export const duelTrapSchema = z
	.object({
		cards: z
			.array(cardSchema)
			.max(GRID_SIZE)
			.refine((cards) => new Set(cards).size === cards.length, 'Carte en double')
	})
	.strict();
