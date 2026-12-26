/**
 * Thèmes du dictionnaire rendus lisibles le 2026-12-19 (V314, validé par David), par la
 * migration 20261219202810_libelles_modeles_tableau_blanc_et_themes_dictionnaire.
 *
 * Le jeu de référence est figé (docs/systeme/dictionnaire.md, « Comment étendre ») : les
 * tests qui comparent la base à REFERENCE_DICTIONARY appliquent ce changement par
 * `withReadableThemes`.
 */

import type { MathTerm } from '#lib/dictionary/model.ts';

export const READABLE_THEMES_2026_12_19: ReadonlyMap<string, string> = new Map([
	['operations', 'opérations'],
	['calcul-littéral', 'calcul littéral'],
	['racines-carrees', 'racines carrées']
]);

/** Les entrées attendues après la migration : les trois thèmes renommés, à leur place. */
export function withReadableThemes(entries: readonly MathTerm[]): MathTerm[] {
	return entries.map((entry) =>
		entry.tags.some((tag) => READABLE_THEMES_2026_12_19.has(tag))
			? { ...entry, tags: entry.tags.map((tag) => READABLE_THEMES_2026_12_19.get(tag) ?? tag) }
			: entry
	);
}
