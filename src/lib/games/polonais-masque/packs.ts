/**
 * Le Polonais masqué : ce que l'écran et les gardes savent d'un pack (titre, carte lue en clair,
 * carte permise). Les questions sont dans `questions.ts` (`questionsOf`), le tirage dans `grid.ts`.
 */

import { curveOf, formulaText, isCurveCard } from './curves.ts';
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
	/** Une phrase dite une fois sous la grille, pendant la partie (les courbes : leur fenêtre). */
	note?: string;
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
	figures: { title: 'Les figures' },
	courbes: {
		title: 'Les courbes',
		note: 'Chaque courbe est tracée pour x de −4 à 4, dans un quadrillage d’unité 1.'
	}
};

/** Une fraction est un nombre : « Il reste 12 nombres » vaut pour elles (lot 4b). */
export const PACK_WORDS: Record<PackId, PackWords> = {
	'entiers-2-99': { noun: 'nombre', nouns: 'nombres', feminine: false },
	fractions: { noun: 'nombre', nouns: 'nombres', feminine: false },
	figures: { noun: 'figure', nouns: 'figures', feminine: true },
	courbes: { noun: 'courbe', nouns: 'courbes', feminine: true }
};

/** Les packs dont une carte se désigne par une lettre (D34) : son nom soufflerait les réponses. */
const LETTERED_PACKS: readonly PackId[] = ['figures', 'courbes'];

// ============================================================================
// Fonctions
// ============================================================================

/** Une carte peut-elle être dans une grille de ce pack ? */
export function isPackCard(pack: PackId, card: number): boolean {
	if (pack === 'fractions') return isFractionCard(card);
	if (pack === 'figures') return isFigureCard(card);
	if (pack === 'courbes') return isCurveCard(card);
	return Number.isInteger(card) && card >= 2 && card <= 99;
}

/**
 * La carte telle que l'élève la lit, sans la grille : « 42 », « 3/4 », « le carré »,
 * « y = x² − 4 ». Une figure ou une courbe se désigne en partie par sa lettre (`cardName`) : son
 * nom ou sa formule soufflerait les réponses (D34, D46).
 */
export function cardLabel(pack: PackId, card: number): string {
	if (pack === 'fractions') return fractionLabel(card);
	if (pack === 'figures') return figureLabel(card);
	if (pack === 'courbes') return `y = ${formulaText(curveOf(card))}`;
	return String(card);
}

/**
 * La lettre d'une carte de figure ou de courbe : sa place dans la grille (D34) ; « ? » pour une
 * carte absente (sauvegarde bricolée). null pour les packs qui se lisent en clair.
 */
export function cardLetter(pack: PackId, grid: readonly number[], card: number): string | null {
	return LETTERED_PACKS.includes(pack) ? figureLetter(grid, card) : null;
}

/** La carte désignée pendant la partie : « 42 », « 3/4 », « la figure K », « la courbe K » (D34). */
export function cardName(pack: PackId, grid: readonly number[], card: number): string {
	const letter = cardLetter(pack, grid, card);
	if (letter !== null) return `la ${PACK_WORDS[pack].noun} ${letter}`;
	return cardLabel(pack, card);
}

/**
 * La carte dévoilée en fin de partie : une figure y gagne son nom, une courbe sa formule,
 * « la figure K (le carré) », « la courbe K (y = x² − 4) ».
 */
export function cardReveal(pack: PackId, grid: readonly number[], card: number): string {
	if (cardLetter(pack, grid, card) !== null)
		return `${cardName(pack, grid, card)} (${cardLabel(pack, card)})`;
	return cardLabel(pack, card);
}
