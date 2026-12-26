/**
 * Associer deux colonnes : le mélange des étiquettes et la lecture d'une réponse
 * ==============================================================================
 *
 * Les étiquettes de droite sont mélangées comme celles d'un ```ranger
 * (`rangerOrder` : jamais l'ordre écrit, qui suit souvent l'ordre des éléments).
 * La réponse d'une place est la position AFFICHÉE de l'étiquette posée (`2`).
 *
 * @module ubumark/utils/associer
 */

import { createRandomSource } from '#lib/utils/random.ts';
import type { AssocierSpec } from '../types/associer';
import { rangerOrder, textSeed } from './ranger';

// Constantes
export const ASSOCIER_MIN_ITEMS = 2;
export const ASSOCIER_MAX_ITEMS = 8;
/** Moins, la réponse se devinerait */
export const ASSOCIER_MIN_LABELS = 3;
export const ASSOCIER_MAX_LABELS = 10;

/**
 * Blocs admis dans un élément : ceux qui montrent une image (outil 27, David,
 * 2026-11-30) ; pas les blocs de programme ni de jeu, pas les blocs à cases
 */
export const ASSOCIER_ITEM_BLOCKS = [
	'figure',
	'courbe',
	'variation',
	'line',
	'barres',
	'circulaire',
	'histogramme',
	'frequences-cumulees',
	'nuage',
	'boite-a-moustaches',
	'effectifs',
	'tableau-croise',
	'loi',
	'solide',
	'cubes',
	'patron',
	'horloge',
	'trig',
	'probtree',
	'partage',
	'collection',
	'monnaie',
	'schema-barres'
] as const;

/** Blocs larges : 300 px à l'écran, 7 cm au PDF (les autres : 180 px, 4,5 cm) */
export const ASSOCIER_WIDE_ITEM_BLOCKS: readonly string[] = [
	'variation',
	'line',
	'probtree',
	'schema-barres',
	'effectifs',
	'tableau-croise',
	'loi'
];

/** Ouverture d'un bloc nommé dans un élément (ligne qui commence par ```nom) */
const ITEM_BLOCK_OPEN_REGEX = /^`{3,}(\S+)\s*$/gm;

// Functions

/**
 * Étiquettes dans l'ordre où l'élève les voit, avec leur rang dans `labels`.
 * Dans une question (`case:` posée), le bloc est déjà mélangé : tel quel. Hors
 * question, mélange fixe tiré du texte des étiquettes (même rendu partout).
 */
export function displayedOrder(spec: Pick<AssocierSpec, 'caseIndex' | 'labels'>): number[] {
	if (spec.caseIndex !== undefined) return spec.labels.map((_, k) => k);
	return rangerOrder(spec.labels.length, createRandomSource(textSeed(spec.labels)));
}

/** Les étiquettes dans l'ordre affiché */
export function displayedAssocierLabels(
	spec: Pick<AssocierSpec, 'caseIndex' | 'labels'>
): string[] {
	return displayedOrder(spec).map((index) => spec.labels[index]);
}

/** Position affichée lue dans la réponse d'une place (`2`) ; `null` : place vide ou illisible */
export function associerPlacedOf(value: string, count: number): number | null {
	if (!/^\d{1,2}$/.test(value.trim())) return null;
	const position = Number(value.trim());
	return position < count ? position : null;
}

/** Les langages des blocs ouverts dans un élément, dans l'ordre */
export function associerItemBlockLanguages(item: string): string[] {
	return [...item.matchAll(ITEM_BLOCK_OPEN_REGEX)].map((match) => match[1]);
}

/** L'élément contient-il un bloc large (tableau de variation, droite graduée…) ? */
export function associerItemIsWide(item: string): boolean {
	return associerItemBlockLanguages(item).some((language) =>
		ASSOCIER_WIDE_ITEM_BLOCKS.includes(language)
	);
}
