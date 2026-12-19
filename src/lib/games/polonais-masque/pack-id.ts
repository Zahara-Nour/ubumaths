/**
 * Le Polonais masqué : les packs de cartes (D6, D27 à D29 du journal
 * docs/wip/qui-est-ce-progress.md). Un pack = une liste de cartes et sa liste de questions.
 */

export const PACK_IDS = ['entiers-2-99', 'fractions'] as const;

export type PackId = (typeof PACK_IDS)[number];

/** Le premier pack ; une partie d'avant les packs en est une. */
export const DEFAULT_PACK: PackId = 'entiers-2-99';

export function isPackId(value: unknown): value is PackId {
	return typeof value === 'string' && (PACK_IDS as readonly string[]).includes(value);
}

/** Le nombre de cartes d'une grille, quel que soit le pack. */
export const GRID_SIZE = 24;
