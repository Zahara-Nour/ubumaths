/**
 * Lignes où une sonde cherche ses blocs
 * =====================================
 *
 * Dans un bloc associer ou choix, le bloc d'un élément (```figure, ```courbe…) est décalé sous son
 * « - » (« - ```figure », puis 2 espaces) : les `find…Blocks` ne lisent qu'un bloc en début de
 * ligne et ne le voient pas. On retire ce décalage, sinon la sonde rend « 0 problème » sans avoir
 * rien lu (vu au lot 5a de Tle techno pour les courbes, outil 87 pour les figures).
 * Le texte garde son nombre de lignes : un numéro de ligne signalé reste juste.
 */

import { isAssocierBlockStart } from '../../src/lib/ubumark/parser/associer-parser';

export function lignesASonder(texte: string): string[] {
	const lignes = texte.split('\n');
	if (!lignes.some((l) => isAssocierBlockStart(l) || /^`{3,}choix\s*$/.test(l))) return lignes;
	return lignes.map((l) => l.replace(/^(?:- | {2})/, ''));
}
