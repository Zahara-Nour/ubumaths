/**
 * « Grand classique » : un exercice que tout élève croise un jour. C'est un tag, indépendant de la
 * case « Hors programme » ; sans rapport avec le FORMAT « Classique » (forme de l'énoncé).
 */

/** Même forme canonique que `tag_slug` en base (sans accent, minuscules, tirets). */
const GREAT_CLASSIC_SLUG = 'grand-classique';

export function isGreatClassic(tags: readonly string[] | null | undefined): boolean {
	return (tags ?? []).some(
		(tag) =>
			tag
				.trim()
				.toLowerCase()
				.replace(/[\s_-]+/g, '-') === GREAT_CLASSIC_SLUG
	);
}
