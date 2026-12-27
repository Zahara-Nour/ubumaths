/**
 * Games Validation Schemas
 * ========================
 * Zod validation schemas for game-related API endpoints
 */

import { z } from 'zod';
import { NOMBRE_EPURES } from '#lib/games/epures/campagne.ts';
import { NOMBRE_GRILLES } from '#lib/games/peages/peages.ts';
import { TRAVERSER_MAX } from '#lib/ubumark/types/traverser.ts';
import { CONSTRUCTION_ANSWER_LIMITS } from '#lib/questions/construction/answer.ts';
import { GAME_LEADERBOARD_GAMES, GAME_LEADERBOARD_SCOPES } from '#lib/games/leaderboards.ts';

// ============================================================================
// 2048 GAME SCHEMAS
// ============================================================================

/**
 * Schema for submitting a 2048 game score
 * POST /api/games/2048/scores
 */
export const submit2048ScoreSchema = z
	.object({
		score: z
			.number()
			.int('Score must be an integer')
			.min(0, 'Score cannot be negative')
			.max(4_000_000, 'Score exceeds maximum possible value (theoretical max ~3.9M)')
			.finite('Score must be a finite number'),
		reached_2048: z.boolean(),
		reached_4096: z.boolean()
	})
	.refine(
		(data) => {
			// Business logic validation: must reach 2048 before 4096
			if (data.reached_4096 && !data.reached_2048) {
				return false;
			}
			return true;
		},
		{
			message: 'Invalid tile progression: cannot reach 4096 without reaching 2048 first'
		}
	);

// ============================================================================
// RESPONSE SCHEMAS (for output validation)
// ============================================================================

/**
 * Response schema for POST /api/games/2048/scores (legacy, without rewards)
 */
export const submit2048ScoreResponseSchema = z.object({
	success: z.literal(true),
	best_score: z.number().int().nonnegative(),
	is_new_best: z.boolean(),
	games_played: z.number().int().positive()
});

/**
 * Schema for 2048 reward data returned in score submission response
 */
export const reward2048Schema = z.object({
	theoretical_reward: z.number().nonnegative(),
	actual_reward: z.number().nonnegative(),
	is_first_win_of_day: z.boolean(),
	week_best_reward: z.number().nonnegative()
});

/**
 * Schema for a milestone unlocked during a 2048 game
 */
export const milestone2048Schema = z.object({
	slug: z.string(),
	name: z.string(),
	gidouilles_reward: z.number().nonnegative()
});

/**
 * Response schema for POST /api/games/2048/scores (with rewards)
 */
export const submit2048ScoreWithRewardResponseSchema = z.object({
	success: z.literal(true),
	best_score: z.number().int().nonnegative(),
	is_new_best: z.boolean(),
	games_played: z.number().int().positive(),
	reward: reward2048Schema.nullable(),
	milestones: z.array(milestone2048Schema)
});

/**
 * Response schema for GET /api/games/2048/scores
 */
export const get2048ScoreResponseSchema = z.object({
	best_score: z.number().int().nonnegative(),
	games_played: z.number().int().nonnegative(),
	tiles_2048_reached: z.number().int().nonnegative(),
	tiles_4096_reached: z.number().int().nonnegative()
});

// ============================================================================
// MATHEMO GAME SCHEMAS
// ============================================================================

/**
 * Schema for submitting a Mathemo game result
 * POST /api/games/mathemo/scores
 */
export const submitMathemoScoreSchema = z
	.object({
		word_length: z
			.number()
			.int()
			.min(2, 'Word length must be at least 2')
			.max(20, 'Word length cannot exceed 20'),
		attempts_used: z
			.number()
			.int()
			.min(1, 'Must use at least 1 attempt')
			.max(10, 'Cannot exceed 10 attempts'),
		max_attempts: z
			.number()
			.int()
			.min(3, 'Max attempts must be at least 3')
			.max(10, 'Max attempts cannot exceed 10'),
		won: z.boolean(),
		found_first_try: z.boolean(),
		score_multiplier: z.number().min(1).max(2).default(1)
	})
	.refine((data) => data.attempts_used <= data.max_attempts, {
		message: 'attempts_used cannot exceed max_attempts'
	})
	.refine((data) => !data.found_first_try || (data.won && data.attempts_used === 1), {
		message: 'found_first_try requires won=true and attempts_used=1'
	});

/**
 * Schema for Mathemo reward data
 */
export const rewardMathemoSchema = z.object({
	theoretical_reward: z.number().nonnegative(),
	actual_reward: z.number().nonnegative(),
	is_first_win_of_day: z.boolean(),
	week_best_reward: z.number().nonnegative()
});

/**
 * Schema for a milestone unlocked during a Mathemo game
 */
export const milestoneMathemoSchema = z.object({
	slug: z.string(),
	name: z.string(),
	gidouilles_reward: z.number().nonnegative()
});

/**
 * Response schema for POST /api/games/mathemo/scores
 */
export const submitMathemoScoreWithRewardResponseSchema = z.object({
	success: z.literal(true),
	games_played: z.number().int().positive(),
	games_won: z.number().int().nonnegative(),
	reward: rewardMathemoSchema.nullable(),
	milestones: z.array(milestoneMathemoSchema)
});

/**
 * Response schema for GET /api/games/mathemo/scores
 */
export const getMathemoScoreResponseSchema = z.object({
	games_played: z.number().int().nonnegative(),
	games_won: z.number().int().nonnegative(),
	best_word_length: z.number().int().nonnegative(),
	first_try_count: z.number().int().nonnegative()
});

// ============================================================================
// UNIFIED GAME LEADERBOARDS (3 scopes: class / grade / school)
// ============================================================================
// Value tuples live in #lib/games/leaderboards (client-safe, shared with the UI).

/**
 * Schema for the unified leaderboard page query params.
 * Load: /games/leaderboards?game=...&scope=...&limit=...
 *
 * Query params arrive as strings (or absent). Designed to NEVER throw on a page load:
 * - `game`/`scope` absent OR unknown → fall back (first game / `class` scope) via `.catch()`;
 * - `limit` is coerced, truncated and clamped to [1, 200] (absent/invalid → 50).
 * The RPC re-guards game/scope and re-clamps limit anyway (defense-in-depth).
 */
export const gameLeaderboardQuerySchema = z.object({
	game: z.enum(GAME_LEADERBOARD_GAMES).catch(GAME_LEADERBOARD_GAMES[0]),
	scope: z.enum(GAME_LEADERBOARD_SCOPES).catch('class'),
	limit: z.coerce
		.number()
		.catch(50)
		.transform((n) => {
			const t = Math.trunc(n);
			return Math.min(Math.max(Number.isFinite(t) ? t : 50, 1), 200);
		})
});

// ============================================================================
// COMPTES DE MÈRE UBU
// ============================================================================

/** Une case rayée : ligne et colonne, de 1 à 6 (taille la plus grande du bloc ```rayer) */
const comptesCaseSchema = z
	.object({
		ligne: z.number().int().min(1).max(6),
		col: z.number().int().min(1).max(6)
	})
	.strict();

/**
 * Une grille validée, juste ou fausse
 * POST /api/games/comptes
 *
 * Le serveur retire la grille de la partie (registre, graine ou date) et rejuge les cases
 * rayées : rien de ce que dit le navigateur sur la grille n'est cru.
 */
export const comptesGrilleSchema = z
	.object({
		partie: z.discriminatedUnion('kind', [
			z.object({ kind: z.literal('registre'), numero: z.number().int().min(1).max(15) }).strict(),
			z
				.object({
					kind: z.literal('libre'),
					graine: z.number().int().min(1).max(2_147_483_647)
				})
				.strict(),
			z
				.object({
					kind: z.literal('jour'),
					date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'Date AAAA-MM-JJ attendue')
				})
				.strict()
		]),
		rayees: z.array(comptesCaseSchema).min(1).max(36),
		/** « Réessayer » la gidouille : la réponse est déjà enregistrée, on ne la compte pas deux fois */
		renvoi: z.boolean().default(false)
	})
	.strict();

export type ComptesGrille = z.infer<typeof comptesGrilleSchema>;

/** Réponse de POST /api/games/comptes */
export const comptesGrilleResponseSchema = z.object({
	/** Le verdict du serveur sur la grille */
	juste: z.boolean(),
	/** Ce qu'il est advenu de la gidouille du jour (`ComptesRecompense`) ; null si la grille est fausse */
	recompense: z.enum(['versee', 'deja_gagnee', 'sans_ecole', 'echec']).nullable(),
	/** Compte du jour : réussi pour la première fois aujourd'hui (true), déjà réussi (false) */
	compte_du_jour_nouveau: z.boolean().nullable()
});

// ============================================================================
// PÉAGES D'EMPOCHE-LES-BAINS
// ============================================================================

const peagesCampagneSchema = z.enum(['peages', 'ecluses']);

/**
 * Une grille vérifiée, juste ou fausse
 * POST /api/games/peages
 *
 * Le serveur retire la grille de la partie (numéro, graine ou date) et refait le calcul du
 * chemin : rien de ce que dit le navigateur sur la grille n'est cru.
 */
export const peagesGrilleSchema = z
	.object({
		partie: z.discriminatedUnion('kind', [
			z
				.object({
					kind: z.literal('grille'),
					campagne: peagesCampagneSchema,
					numero: z.number().int().min(1).max(NOMBRE_GRILLES.peages)
				})
				.strict(),
			z
				.object({
					kind: z.literal('libre'),
					campagne: peagesCampagneSchema,
					graine: z.number().int().min(1).max(2_147_483_647)
				})
				.strict(),
			z
				.object({
					kind: z.literal('jour'),
					campagne: peagesCampagneSchema,
					date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'Date AAAA-MM-JJ attendue')
				})
				.strict()
		]),
		/** Le chemin tracé, dans l'ordre : 16 cases au plus (4 × 4) */
		chemin: z
			.array(
				z
					.object({
						ligne: z.number().int().min(1).max(TRAVERSER_MAX),
						col: z.number().int().min(1).max(TRAVERSER_MAX)
					})
					.strict()
			)
			.min(1)
			.max(TRAVERSER_MAX * TRAVERSER_MAX),
		/** « Réessayer » la gidouille : la réponse est déjà enregistrée, on ne la compte pas deux fois */
		renvoi: z.boolean().default(false)
	})
	.strict();

export type PeagesGrille = z.infer<typeof peagesGrilleSchema>;

/** Réponse de POST /api/games/peages */
export const peagesGrilleResponseSchema = z.object({
	/** Le verdict du serveur sur la grille */
	juste: z.boolean(),
	/** Ce qu'il est advenu de la gidouille du jour (`PeagesRecompense`) ; null si la grille est fausse */
	recompense: z.enum(['versee', 'deja_gagnee', 'sans_ecole', 'echec']).nullable()
});

// ============================================================================
// ÉPURES D'ACHRAS
// ============================================================================

/**
 * Une construction vérifiée, juste ou fausse
 * POST /api/games/epures
 *
 * Le serveur retire l'épure de son numéro (campagne) ou de sa date (épure du jour), et rejuge
 * la construction.
 */
const epuresEnvoi = {
	/** Ce que l'élève a tracé (`droite(…)|cercle(…)`) */
	construction: z.string().min(1).max(CONSTRUCTION_ANSWER_LIMITS.chars),
	/** « Réessayer » la gidouille : la réponse est déjà enregistrée, on ne la compte pas deux fois */
	renvoi: z.boolean().default(false)
};

export const epuresConstructionSchema = z.union([
	z.object({ numero: z.number().int().min(1).max(NOMBRE_EPURES), ...epuresEnvoi }).strict(),
	z
		.object({
			date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'Date AAAA-MM-JJ attendue'),
			/** Empreinte de la figure affichée (`lireEpureDuJour`) */
			empreinte: z.string().regex(/^[0-9a-f]{16}$/, 'Empreinte attendue'),
			...epuresEnvoi
		})
		.strict()
]);

export type EpuresConstruction = z.infer<typeof epuresConstructionSchema>;

/** Réponse de POST /api/games/epures */
export const epuresConstructionResponseSchema = z.object({
	/** Le verdict du serveur */
	verdict: z.enum(['gagnee', 'trop_longue', 'fausse']),
	/** Ce qu'il est advenu de la gidouille du jour ; null si l'épure n'est pas gagnée */
	recompense: z.enum(['versee', 'deja_gagnee', 'sans_ecole', 'echec']).nullable()
});
