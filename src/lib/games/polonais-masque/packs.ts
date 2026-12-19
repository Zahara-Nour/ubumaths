/**
 * Le Polonais masqué : ce que l'écran et les gardes savent d'un pack (titre, carte lue en clair,
 * carte permise). Les questions sont dans `questions.ts` (`questionsOf`), le tirage dans `grid.ts`.
 */

import { figureLabel, figureLetter, isFigureCard } from './figures.ts';
import { fractionLabel, isFractionCard } from './fractions.ts';
import type { PackId } from './pack-id.ts';

export {
	DEFAULT_PACK,
	DUEL_PACK_IDS,
	isDuelPackId,
	isPackId,
	PACK_IDS,
	type DuelPackId,
	type PackId
} from './pack-id.ts';

// ============================================================================
// Types
// ============================================================================

export interface PackInfo {
	title: string;
}

/** Le nom d'une carte dans les phrases de l'écran : « Il reste 12 nombres », « une figure fausse ». */
export interface PackWords {
	noun: string;
	nouns: string;
	feminine: boolean;
}

// ============================================================================
// Constantes
// ============================================================================

export const PACKS: Record<PackId, PackInfo> = {
	'entiers-2-99': { title: 'Les nombres de 2 à 99' },
	fractions: { title: 'Les fractions' },
	figures: { title: 'Les figures' }
};

/** Une fraction est un nombre : « Il reste 12 nombres » vaut pour elles (lot 4b). */
export const PACK_WORDS: Record<PackId, PackWords> = {
	'entiers-2-99': { noun: 'nombre', nouns: 'nombres', feminine: false },
	fractions: { noun: 'nombre', nouns: 'nombres', feminine: false },
	figures: { noun: 'figure', nouns: 'figures', feminine: true }
};

// ============================================================================
// Fonctions
// ============================================================================

/** Une carte peut-elle être dans une grille de ce pack ? */
export function isPackCard(pack: PackId, card: number): boolean {
	if (pack === 'fractions') return isFractionCard(card);
	if (pack === 'figures') return isFigureCard(card);
	return Number.isInteger(card) && card >= 2 && card <= 99;
}

/**
 * La carte telle que l'élève la lit, sans la grille : « 42 », « 3/4 », « le carré ». Une figure
 * se désigne en partie par sa lettre (`cardName`) : son nom soufflerait les réponses (D34).
 */
export function cardLabel(pack: PackId, card: number): string {
	if (pack === 'fractions') return fractionLabel(card);
	if (pack === 'figures') return figureLabel(card);
	return String(card);
}

/** La carte désignée pendant la partie : « 42 », « 3/4 », « la figure K » (D34). */
export function cardName(pack: PackId, grid: readonly number[], card: number): string {
	if (pack === 'figures') return `la figure ${figureLetter(grid, card)}`;
	return cardLabel(pack, card);
}

/** La carte dévoilée en fin de partie : une figure y gagne son nom, « la figure K (le carré) ». */
export function cardReveal(pack: PackId, grid: readonly number[], card: number): string {
	if (pack === 'figures') return `${cardName(pack, grid, card)} (${figureLabel(card)})`;
	return cardLabel(pack, card);
}
