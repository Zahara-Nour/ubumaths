/**
 * Recherche de la banque d'exercices (L222)
 *
 * La colonne générée `exercises.search_text` contient le titre et la source repliés par la
 * fonction SQL `public.search_fold` (migration 20261219162725) : minuscules, sans accents.
 * Le texte tapé est replié ici de la même façon, puis cherché par `ilike` : « equation »
 * trouve « Équation », un morceau de mot suffit.
 */

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Pendant TypeScript de `public.search_fold` : minuscules, sans accents, œ → oe, æ → ae */
export function foldForSearch(text: string): string {
	return (
		text
			.normalize('NFD')
			// Marques combinantes seulement : `\p{Diacritic}` retirerait aussi `^`, `` ` ``, `¨`, `·`
			.replace(/[\u0300-\u036f]/g, '')
			.toLowerCase()
			.replaceAll('œ', 'oe')
			.replaceAll('æ', 'ae')
	);
}

/**
 * Motif `ilike` « contient » pour `search_text`. `%`, `_` et `\` tapés par le prof sont
 * cherchés tels quels, pas comme jokers.
 */
export function searchTextPattern(search: string): string {
	const escaped = foldForSearch(search.trim()).replace(/[\\%_]/g, (c) => `\\${c}`);
	return `%${escaped}%`;
}
