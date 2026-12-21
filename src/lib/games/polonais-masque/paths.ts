/**
 * Cache-cache (ex-« Polonais masqué », D36 du journal docs/archive/wip/qui-est-ce-progress.md) : les
 * adresses des pages du jeu. Les anciennes (`/games/polonais-masque/**`) redirigent ici ; les
 * noms internes (code, tables, API) gardent `polonais`.
 */

export const GAME_PATH = '/games/cache-cache';

export function duelPath(duelId: string): string {
	return `${GAME_PATH}/duel/${duelId}`;
}
