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

export function calculatorMarkup(source: string): string | null {
	if (source === '' || !isSafeLatex(source)) return null;
	try {
		return convertLatexToMarkup(source, { defaultMode: 'inline-math' });
	} catch {
		return null;
	}
}
