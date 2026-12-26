/**
 * L'intitulé d'un point du programme dans une pastille de l'éditeur, formules rendues (V277)
 * =========================================================================================
 *
 * Les pastilles (`curriculum-point-extension`, `reference-points-extension`) sont du DOM écrit à
 * la main, hors de Svelte : le texte y entre par des nœuds texte, les formules par le rendu
 * statique de MathLive (`convertLatexToMarkup`, styles chargés par `RichTextEditor`).
 *
 * ⚠️ SÉCURITÉ : MathLive écrit des attributs pour certaines commandes (`\htmlStyle`, `\href`…), et
 * l'intitulé d'une pastille introuvable vient du texte du prof. Une formule n'est rendue qu'après
 * la liste blanche `isSafeLatex` ; refusée ou illisible, elle reste en texte (LaTeX sans dollars).
 *
 * @module extensions/point-label-dom
 */

import { convertLatexToMarkup } from 'mathlive';
import { isSafeLatex } from '#lib/atelier/safe-latex.ts';
import type { PointLabelPart } from '#lib/curriculum/point-catalog.ts';

/** Le HTML de MathLive d'une formule sûre, sinon `null`. */
function formulaMarkup(latex: string): string | null {
	if (!isSafeLatex(latex)) return null;
	try {
		return convertLatexToMarkup(latex, { defaultMode: 'inline-math' });
	} catch {
		return null;
	}
}

/** Remplace le contenu de `el` par l'intitulé, puis `suffix` (« · archivé ») s'il y en a un. */
export function fillPointLabel(
	el: HTMLElement,
	parts: readonly PointLabelPart[],
	suffix = ''
): void {
	// Un seul enfant : la pastille est en `inline-flex`, où chaque morceau de texte deviendrait un
	// élément à part et perdrait ses espaces de bord (« Notations :u(n),u_n »)
	const label = document.createElement('span');
	for (const part of parts) {
		if (part.kind === 'text') {
			label.append(document.createTextNode(part.text));
			continue;
		}
		const markup = formulaMarkup(part.latex);
		if (markup === null) {
			label.append(document.createTextNode(part.latex));
			continue;
		}
		const math = document.createElement('span');
		math.innerHTML = markup;
		label.append(math);
	}
	if (suffix) label.append(document.createTextNode(suffix));
	el.replaceChildren(label);
}
