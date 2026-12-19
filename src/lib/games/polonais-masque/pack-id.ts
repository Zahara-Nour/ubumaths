/**
 * Le Polonais masqué : les packs de cartes (D6, D27 à D29 du journal
 * docs/wip/qui-est-ce-progress.md). Un pack = une liste de cartes et sa liste de questions.
 */

export const PACK_IDS = ['entiers-2-99', 'fractions', 'figures'] as const;

export type PackId = (typeof PACK_IDS)[number];

/** Les packs qui se jouent aussi en duel (les figures attendent le lot 5c : base et API). */
export const DUEL_PACK_IDS = ['entiers-2-99', 'fractions'] as const satisfies readonly PackId[];

export type DuelPackId = (typeof DUEL_PACK_IDS)[number];

/** Le premier pack ; une partie d'avant les packs en est une. */
export const DEFAULT_PACK = 'entiers-2-99' satisfies DuelPackId;

export function isPackId(value: unknown): value is PackId {
	return typeof value === 'string' && (PACK_IDS as readonly string[]).includes(value);
}

/** Le nombre de cartes d'une grille, quel que soit le pack. */
export const GRID_SIZE = 24;

export function isDuelPackId(value: unknown): value is DuelPackId {
	return typeof value === 'string' && (DUEL_PACK_IDS as readonly string[]).includes(value);
}
