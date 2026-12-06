/**
 * Curseur des lois coupé — contexte des composants markdown
 * ==========================================================
 *
 * Le curseur qui relie une loi et sa fonction de répartition (chantier
 * lois-post-bac, L1f-b ; phase 0 § 6f, Q-F-1 tranchée par David le
 * 2026-12-06) écrit F(x) = P(X ⩽ x) pour chaque position : dans l'énoncé
 * d'une question (« calcule P(X ⩽ 4) »), il donnerait la réponse. Les
 * composants qui montrent une question ou un exercice à faire le coupent ; le
 * dessin reste, sans curseur. Partout ailleurs (cours, fiches, Atelier), il est
 * là.
 *
 * Un rendu imbriqué sous un rendu coupé reste coupé.
 *
 * @module components/markdown/law-cursor
 */

import { getContext, hasContext, setContext } from 'svelte';

const LAW_CURSOR_OFF_KEY = Symbol('markdown-law-cursor-off');

type FlagGetter = () => boolean;

/** Couper le curseur des lois pour les descendants (énoncé de question, exercice à faire). */
export function provideLawCursorOff(): void {
	setContext<FlagGetter>(LAW_CURSOR_OFF_KEY, () => true);
}

/** Le curseur des lois est-il coupé ? Repli : non. */
export function readLawCursorOff(): FlagGetter {
	return hasContext(LAW_CURSOR_OFF_KEY) ? getContext<FlagGetter>(LAW_CURSOR_OFF_KEY) : () => false;
}
