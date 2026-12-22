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
import { displayText, groupedLatex } from '#lib/mathAST/cli/core/decimal-comma.ts';

/** Une virgule entre deux chiffres (`0,5` tapé au clavier) : décimale, sans espace après. */
const DECIMAL_COMMA = /(\d),(?=\d)/g;

/**
 * Les chiffres sont groupés ICI, à l'affichage (V354 : `250000` → 250 000), la
 * saisie validée comme la réponse : la donnée, que la calculatrice relit (`Ans`,
 * exacte / approchée) et copie, reste sans espace.
 */
export function calculatorMarkup(source: string): string | null {
	if (source === '' || !isSafeLatex(source)) return null;
	try {
		return convertLatexToMarkup(groupedLatex(source.replace(DECIMAL_COMMA, '$1{,}')), {
			defaultMode: 'inline-math'
		});
	} catch {
		return null;
	}
}

/**
 * Le trait d'union des réponses en texte du moteur (« f(0) = -3 », « X prend les
 * valeurs -2 ; 3 ») devient le signe moins « − » à l'affichage (V237) : en tête
 * d'un nombre ou d'un nom, entre deux espaces, après un chiffre ou une
 * parenthèse, ou entre une lettre et un chiffre (`x-2`). Entre deux lettres
 * (« peut-être »), il reste un trait d'union.
 */
const MINUS_SIGN = /(^|[\s([=;:,≈<>⩽⩾{]|[\d)])-(?=[\s\d.,(A-Za-zπ∞√])/gm;
const MINUS_AFTER_LETTER = /([A-Za-z])-(?=\d)/g;

export function withMinusSigns(text: string): string {
	return text.replace(MINUS_SIGN, '$1−').replace(MINUS_AFTER_LETTER, '$1−');
}

/** Une réponse en texte telle qu'affichée : chiffres groupés (V354), signe moins (V237). */
export function answerText(text: string): string {
	return withMinusSigns(displayText(text));
}
