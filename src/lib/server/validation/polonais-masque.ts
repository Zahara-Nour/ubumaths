/**
 * Le Polonais masqué : entrées des routes `/api/games/polonais-masque/duel/**` (Zod)
 *
 * Le joueur (0 ou 1) n'est JAMAIS reçu : le serveur le déduit de la session.
 * Une question est une clé de la liste d'un pack (D5) : rien d'autre ne passe.
 */
import { z } from 'zod';
import { CURVE_CARDS } from '#lib/games/polonais-masque/curves.ts';
import { FIGURE_CARDS } from '#lib/games/polonais-masque/figures.ts';
import { FRACTION_CARDS } from '#lib/games/polonais-masque/fractions.ts';
import { GRID_SIZE } from '#lib/games/polonais-masque/grid.ts';
import { DEFAULT_PACK, DUEL_PACK_IDS, PACK_IDS } from '#lib/games/polonais-masque/packs.ts';
import { questionFromKey, type Question } from '#lib/games/polonais-masque/questions.ts';

const versionSchema = z.number().int().min(0).max(1_000_000);

/**
 * Une carte de l'un des packs : de 0 (première fraction, figure ou courbe) à 161 (dernière
 * fraction). La route ne connaît pas la partie ; le serveur vérifie la carte dans SA grille.
 */
const cardSchema = z
	.number()
	.int()
	.min(0)
	.max(Math.max(99, FRACTION_CARDS.length - 1, FIGURE_CARDS.length - 1, CURVE_CARDS.length - 1));

/** Défier un camarade : le pack choisi, les entiers par défaut (D29) ; les figures depuis le lot 5c, les courbes depuis le 7c */
export const duelCreateSchema = z
	.object({ pack: z.enum(DUEL_PACK_IDS).default(DEFAULT_PACK) })
	.strict();

/**
 * Une clé de question de la liste de l'un des packs du duel, rendue en
 * question. Le serveur la refuse si elle n'est pas du pack de la partie.
 */
const questionKeySchema = z
	.string()
	.max(30)
	.transform((key, ctx): Question => {
		const question = DUEL_PACK_IDS.map((pack) => questionFromKey(key, pack)).find(Boolean);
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

/**
 * Une partie solo gagnée (lot 6, D40) : le pack et l'adversaire, rien d'autre. Le serveur ne
 * peut pas prouver la victoire (la partie vit dans le navigateur) : le plafond d'une
 * gidouille par jour borne la triche, comme pour 2048 et Mathémo.
 */
export const soloWinSchema = z
	.object({ pack: z.enum(PACK_IDS), level: z.enum(['galopin', 'czar']) })
	.strict();

/** Réponse de POST /api/games/polonais-masque/solo/win */
export const soloWinResponseSchema = z.object({
	reward: z.enum(['versee', 'deja_gagnee', 'sans_ecole', 'echec'])
});
