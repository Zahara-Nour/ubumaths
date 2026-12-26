/**
 * Bloc ```traverser → Typst
 * =========================
 *
 * Le nombre de départ au-dessus de la première case, les cases, la valeur demandée sous la
 * dernière. À traverser (`traverser: oui`), l'élève trace son chemin au crayon : rien de plus.
 * `solution: oui` (corrigé imprimé) : les cases du bon chemin grisées, la valeur après chacune en
 * petit dans son coin, et le calcul en une ligne ; lisible aussi imprimé en noir et blanc.
 *
 * Un contrôle (« passe si > 3 ») a un bord en tirets, comme à l'écran. Formes Typst natives, ni
 * paquet ni image. Un bloc en erreur devient le cadre neutre « Grille indisponible » : jamais une
 * erreur de compilation (une seule ferait échouer toute la fiche).
 *
 * @module ubumark/generators/traverser-typst
 */

import { calculDuChemin, cheminDit, ecrireNombre, morceauxCase } from '../utils/traverser-answer';
import { estControle } from '../utils/traverser-moteur';
import { TRAVERSER_UNAVAILABLE, type TraverserNode } from '../types/traverser';

// ============================================================================
// CONSTANTES
// ============================================================================

const FRAME = 'stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt';

const UNAVAILABLE_TYPST = `#block(${FRAME})[${TRAVERSER_UNAVAILABLE}]`;

/** 4 colonnes : 8,4 cm, la largeur d'une colonne de fiche */
const LARGEUR_CM = 2.1;
const HAUTEUR_CM = 1.1;

/** Teinte des cases du bon chemin, au corrigé */
const GRIS = 'luma(225)';

// ============================================================================
// FONCTIONS
// ============================================================================

/** Texte posé tel quel (`<`, `*`, `|` ne sont jamais lus comme du Typst) */
const texte = (contenu: string, options = '') =>
	`#text(${options === '' ? '' : `${options}, `}${JSON.stringify(contenu)})`;

/** Typst d'un bloc ```traverser : la grille ; en solution, le bon chemin et son calcul */
export function generateTraverserTypst(node: TraverserNode): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;

	const valeurs = new Map(
		spec.solution ? calculDuChemin(spec).map((p) => [p.rang, ecrireNombre(p.valeur)]) : []
	);
	const cellules = spec.cases.map((c, rang) => {
		const { avant, texte: principal } = morceauxCase(c);
		const valeur = valeurs.get(rang);
		const trait = estControle(c)
			? '(paint: luma(70), thickness: 0.8pt, dash: "dashed")'
			: '0.5pt + luma(110)';
		const contenu = [
			valeur === undefined
				? ''
				: `#place(top + left, dx: ${estControle(c) ? 7 : 3}pt, dy: 3pt, ${texte(valeur, 'size: 7pt, weight: "bold"').slice(1)})`,
			// Un contrôle a deux lignes : elles descendent sous la valeur
			`#pad(top: ${valeur !== undefined && estControle(c) ? 7 : 0}pt)[#align(center + horizon)[`,
			avant === '' ? '' : `${texte(avant, 'size: 7.5pt')}#linebreak()`,
			`${texte(principal, avant === '' ? 'size: 11pt' : 'size: 9pt')}]]`
		].join('');
		return `box(width: ${LARGEUR_CM}cm, height: ${HAUTEUR_CM}cm, radius: ${estControle(c) ? '8pt' : '0pt'}, fill: ${valeur === undefined ? 'white' : GRIS}, stroke: ${trait})[${contenu}]`;
	});

	const largeur = Number((spec.colonnes * LARGEUR_CM + (spec.colonnes - 1) * 0.1).toFixed(2));
	return [
		'#align(center)[#block(breakable: false)[',
		'#set par(leading: 0.35em)',
		`#box(width: ${largeur}cm)[#align(left)[Départ : ${texte(ecrireNombre(spec.depart), 'weight: "bold"')} #sym.arrow.b]]`,
		`#grid(columns: ${spec.colonnes}, gutter: 0.1cm, ${cellules.join(', ')})`,
		`#box(width: ${largeur}cm)[#align(right)[#sym.arrow.b Sortie : ${texte(ecrireNombre(spec.cible), 'weight: "bold"')}]]`,
		...(spec.solution ? [`#align(center)[${texte(cheminDit(spec))}]`] : []),
		']]'
	].join('\n');
}
