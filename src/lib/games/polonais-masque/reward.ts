/**
 * Cache-cache : ce que vaut une partie gagnée (lot 6, D40 à D42 du journal
 * docs/archive/wip/qui-est-ce-progress.md).
 *
 * La valeur ne sert qu'au bonus de la semaine (meilleure partie de la semaine) ; la première
 * victoire du jour rapporte 1 gidouille quelle que soit sa valeur (`record_game_reward`).
 */

import type { ComputerLevel } from './computer.ts';
import type { PackId } from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

/** Ce qu'il est advenu de la gidouille du jour (comme pour les Comptes de Mère Ubu) */
export type CacheCacheReward = 'versee' | 'deja_gagnee' | 'sans_ecole';

/** Les fins d'un duel (comme `EndReason` du serveur) */
type DuelEndReason = 'found' | 'wrong_guess' | 'timeout' | 'resigned';

// ============================================================================
// Constantes
// ============================================================================

/** Type de jeu dans `daily_game_rewards` et `weekly_best_rewards` */
export const CACHE_CACHE_GAME_TYPE = 'cache_cache';

/** D42 : selon l'adversaire */
const SOLO_VALUES: Record<ComputerLevel, number> = { galopin: 1, czar: 3 };
const DUEL_VALUE = 4;

/** D42 : les packs plus difficiles que les entiers, +1 */
const PACK_BONUS: Record<PackId, number> = {
	'entiers-2-99': 0,
	fractions: 1,
	figures: 1,
	courbes: 1
};

// ============================================================================
// Fonctions
// ============================================================================

/** Valeur d'une victoire contre l'ordinateur : de 1 (Galopin, entiers) à 4 (Czar, figures ou courbes) */
export function soloRewardValue(pack: PackId, level: ComputerLevel): number {
	return SOLO_VALUES[level] + PACK_BONUS[pack];
}

/** Valeur d'un duel gagné : 4, ou 5 pour les fractions, les figures et les courbes */
export function duelRewardValue(pack: PackId): number {
	return DUEL_VALUE + PACK_BONUS[pack];
}

/**
 * D41 : seul un duel gagné en jouant rapporte (carte trouvée, ou l'autre s'est trompé en
 * devinant). Un abandon ou un délai dépassé, rien : un camarade offrirait la gidouille.
 */
export function duelEndRewards(reason: DuelEndReason): boolean {
	return reason === 'found' || reason === 'wrong_guess';
}

/** La phrase de fin de partie (D43) ; `echec` : la page propose de réessayer */
export function rewardText(reward: CacheCacheReward | 'echec'): string {
	switch (reward) {
		case 'versee':
			return '+1 gidouille : ta première victoire du jour à Cache-cache.';
		case 'deja_gagnee':
			return 'Ta gidouille du jour est déjà gagnée.';
		case 'sans_ecole':
			return 'Les gidouilles se gagnent quand tu es inscrit dans une école.';
		case 'echec':
			return 'Gidouille non enregistrée, réessaie plus tard.';
	}
}
