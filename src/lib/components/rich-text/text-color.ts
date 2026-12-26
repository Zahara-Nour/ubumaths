/**
 * Couleur du texte dans l'éditeur riche (écart V322, ADR 0042)
 * ===========================================================
 *
 * L'éditeur ne retient jamais une teinte : il retient la valeur écran d'un nom
 * de la palette des figures (`var(--color-fig-rouge)`), que l'enregistrement
 * écrit `[texte]{.rouge}`. Changer une teinte du thème ne touche donc à aucun
 * texte stocké. Toute autre valeur (couleur collée depuis Word…) n'est pas un
 * nom : le texte s'enregistre sans couleur.
 *
 * @module components/rich-text/text-color
 */

import { NAMED_COLORS, namedColorScreen, type NamedColor } from '#lib/theme/named-colors.ts';

/** La valeur que l'éditeur pose pour un nom de la palette */
export function editorColorValue(named: NamedColor): string {
	return namedColorScreen(named);
}

/** Le nom de la palette d'une valeur posée par l'éditeur, ou `null` (pas un nom) */
export function namedColorFromEditor(value: unknown): NamedColor | null {
	if (typeof value !== 'string') return null;
	const trimmed = value.trim();
	return NAMED_COLORS.find((named) => namedColorScreen(named) === trimmed) ?? null;
}
