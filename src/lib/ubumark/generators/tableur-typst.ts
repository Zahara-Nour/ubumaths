/**
 * Bloc ```tableur → Typst
 * =======================
 *
 * La feuille comme dans un tableur : lettres des colonnes en haut, numéros des lignes à
 * gauche (en-têtes grisés), cellules encadrées. Une cellule `?` reste vide, encadrée d'un
 * trait épais (l'élève y écrit sa formule au crayon) ; `solution: oui` (corrigé imprimé) y
 * écrit la formule de l'auteur.
 *
 * Forme Typst native (`#table`). Un bloc en erreur devient le cadre neutre « Tableur
 * indisponible » — jamais une erreur de compilation (une seule erreur Typst fait échouer
 * toute la fiche).
 *
 * @module ubumark/generators/tableur-typst
 */

import { TABLEUR_UNAVAILABLE, type TableurNode } from '../types/tableur';

// ============================================================================
// CONSTANTES
// ============================================================================

const FRAME = 'stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt';

const UNAVAILABLE_TYPST = `#block(${FRAME})[${TABLEUR_UNAVAILABLE}]`;

/** Largeur minimale d'une colonne de la feuille (cm) : une formule y tient à la main */
const LARGEUR_MIN_CM = 2.4;

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * Un texte de cellule en contenu Typst sûr : une chaîne Typst (`#"…"`), jamais du balisage —
 * `=A2*2` en tête serait un titre, `*` du gras
 */
const texte = (valeur: string) =>
	valeur === '' ? '' : `#"${valeur.replaceAll('\\', '\\\\').replaceAll('"', '\\"')}"`;

/** Typst d'un bloc ```tableur : la feuille, cellules `?` vides (ou la formule, `solution: oui`) */
export function generateTableurTypst(node: TableurNode): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;

	const cellules: string[] = ['table.cell(fill: luma(230))[]'];
	for (const colonne of spec.colonnes) {
		cellules.push(`table.cell(fill: luma(230))[*${colonne}*]`);
	}
	for (const ligne of spec.lignes) {
		cellules.push(`table.cell(fill: luma(230))[*${ligne}*]`);
		for (const colonne of spec.colonnes) {
			const adresse = `${colonne}${ligne}`;
			if (spec.cases.includes(adresse)) {
				const formule = spec.solution ? (spec.attendus[adresse] ?? '') : '';
				cellules.push(`table.cell(stroke: 1.5pt + luma(40))[${texte(formule)}]`);
			} else {
				cellules.push(`[${texte(spec.cellules[adresse] ?? '')}]`);
			}
		}
	}
	const colonnes = ['auto', ...spec.colonnes.map(() => `${LARGEUR_MIN_CM}cm`)];
	return [
		'#align(center)[#block(breakable: false)[',
		`#table(columns: (${colonnes.join(', ')}), align: center + horizon, inset: 5pt, stroke: 0.5pt + luma(140), ${cellules.join(', ')})`,
		']]'
	].join('\n');
}
