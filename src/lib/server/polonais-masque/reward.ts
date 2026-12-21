/**
 * Cache-cache : la gidouille d'une partie gagnée (lot 6, D40 à D44 du journal
 * docs/archive/wip/qui-est-ce-progress.md)
 *
 * Versée par `record_game_reward` (type `cache_cache`, client service) : 1 gidouille à la
 * première victoire du jour, la valeur de la partie pour le bonus de la semaine. Appelée par
 * la route du solo (`POST /api/games/polonais-masque/solo/win`) et à la fin d'un duel
 * (`playMove`). L'identité vient toujours de la session ou de la partie, jamais du corps.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { CACHE_CACHE_GAME_TYPE, type CacheCacheReward } from '#lib/games/polonais-masque/reward.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Types
// ============================================================================

export interface CacheCacheWin {
	/** Client service : seul à exécuter `record_game_reward` */
	service: SupabaseClient<Database>;
	studentId: string;
	/** Son école (fuseau du jour compté) ; sans école, aucune gidouille */
	schoolId: string | null;
	/** La partie : un duel garde son identifiant, une partie solo en reçoit un neuf */
	gameId: string;
	/** Valeur de la partie (D42), pour le bonus de la semaine */
	value: number;
}

/** `echec` : la récompense n'a pas pu s'écrire (la victoire reste) */
export type CacheCacheRewardResult = CacheCacheReward | 'echec';

// ============================================================================
// Constantes
// ============================================================================

const logger = createServerLogger('server/polonais-masque/reward');

// ============================================================================
// Fonctions
// ============================================================================

/** Verse la gidouille d'une victoire ; ne lève jamais (une panne rend `echec`) */
export async function creditCacheCacheWin(win: CacheCacheWin): Promise<CacheCacheRewardResult> {
	if (win.schoolId === null) return 'sans_ecole';
	const { data, error } = await win.service.rpc('record_game_reward', {
		p_student_id: win.studentId,
		p_game_type: CACHE_CACHE_GAME_TYPE,
		p_game_id: win.gameId,
		p_theoretical_reward: win.value,
		p_school_id: win.schoolId
	});
	if (error) {
		logger.error('Récompense de Cache-cache non enregistrée :', error);
		return 'echec';
	}
	const versee = Array.isArray(data) ? data[0]?.actual_reward : undefined;
	return typeof versee === 'number' && versee > 0 ? 'versee' : 'deja_gagnee';
}

/**
 * Ce qu'a rapporté un duel au gagnant, relu dans `daily_game_rewards` (la ligne de la
 * partie) : null si rien n'a été écrit (fin sans gidouille, ou panne au versement).
 */
export async function duelRewardOf(
	service: SupabaseClient<Database>,
	duelId: string,
	studentId: string
): Promise<CacheCacheReward | null> {
	const { data, error } = await service
		.from('daily_game_rewards')
		.select('actual_reward')
		.eq('game_id', duelId)
		.eq('student_id', studentId)
		.eq('game_type', CACHE_CACHE_GAME_TYPE)
		.limit(1);
	if (error) {
		logger.error('Récompense du duel illisible :', error);
		return null;
	}
	const row = data?.[0];
	if (!row) return null;
	return Number(row.actual_reward) > 0 ? 'versee' : 'deja_gagnee';
}
