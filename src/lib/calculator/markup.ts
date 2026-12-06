/**
 * Une formule de la calculatrice en HTML de MathLive, pour `{@html}`.
 *
 * ⚠️ SÉCURITÉ : seulement après la liste blanche `isSafeLatex` (l'historique
 * peut venir du `localStorage`, non fiable). Refusée ou illisible : `null`,
 * l'appelant montre alors le texte brut.
 *
 * @module calculator/markup
 */

import { convertLatexToMarkup } from 'mathlive';
import { isSafeLatex } from '#lib/atelier/safe-latex.ts';

/** Une virgule entre deux chiffres (`0,5` tapé au clavier) : décimale, sans espace après. */
const DECIMAL_COMMA = /(\d),(?=\d)/g;

export function calculatorMarkup(source: string): string | null {
	if (source === '' || !isSafeLatex(source)) return null;
	try {
		return convertLatexToMarkup(source.replace(DECIMAL_COMMA, '$1{,}'), {
			defaultMode: 'inline-math'
		});
	} catch {
		return null;
	}
}
