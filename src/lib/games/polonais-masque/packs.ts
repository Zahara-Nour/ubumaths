/**
 * Le Polonais masqué : ce que l'écran et les gardes savent d'un pack (titre, carte lue en clair,
 * carte permise). Les questions sont dans `questions.ts` (`questionsOf`), le tirage dans `grid.ts`.
 */

import { fractionLabel, isFractionCard } from './fractions.ts';
import type { PackId } from './pack-id.ts';

export { DEFAULT_PACK, isPackId, PACK_IDS, type PackId } from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

export interface PackInfo {
	title: string;
}

// ============================================================================
// Constantes
// ============================================================================

export const PACKS: Record<PackId, PackInfo> = {
	'entiers-2-99': { title: 'Les nombres de 2 à 99' },
	fractions: { title: 'Les fractions' }
};

// ============================================================================
// Fonctions
// ============================================================================

/** Une carte peut-elle être dans une grille de ce pack ? */
export function isPackCard(pack: PackId, card: number): boolean {
	if (pack === 'fractions') return isFractionCard(card);
	return Number.isInteger(card) && card >= 2 && card <= 99;
}

/** La carte telle que l'élève la lit : « 42 », « 3/4 ». */
export function cardLabel(pack: PackId, card: number): string {
	if (pack === 'fractions') return fractionLabel(card);
	return String(card);
}
