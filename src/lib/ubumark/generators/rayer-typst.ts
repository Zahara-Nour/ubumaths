/**
 * Bloc ```rayer → Typst
 * =====================
 *
 * La grille de nombres, le total de chaque ligne à droite et de chaque colonne en dessous, en
 * gras. À rayer (`rayer: oui`), l'élève barre au crayon : rien de plus. `solution: oui`
 * (corrigé imprimé) : les cases à rayer grisées et barrées en diagonale (un trait horizontal se
 * confondrait avec le signe moins), lisibles aussi imprimées en noir et blanc.
 *
 * Formes Typst natives (`#grid`, `box`, `line`), ni paquet ni image. Un bloc en erreur
 * devient le cadre neutre « Grille indisponible » — jamais une erreur de compilation (une
 * seule erreur Typst fait échouer toute la fiche).
 *
 * @module ubumark/generators/rayer-typst
 */

import { ecrireValeur } from '../utils/rayer-moteur';
import { RAYER_UNAVAILABLE, type RayerNode } from '../types/rayer';

// ============================================================================
// CONSTANTES
// ============================================================================

const FRAME = 'stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt';

const UNAVAILABLE_TYPST = `#block(${FRAME})[${RAYER_UNAVAILABLE}]`;

/** Largeur que la grille ne dépasse pas (cm), colonne des totaux comprise */
const LARGEUR_MAX_CM = 8.5;

/** Hauteur d'une case (cm) */
const HAUTEUR_CM = 0.75;

/** Largeur d'une case : de quoi écrire le plus long nombre (cm par caractère, marge) */
const CM_PAR_CARACTERE = 0.2;
const MARGE_CM = 0.35;
const LARGEUR_MIN_CM = 0.9;

/** Teinte des cases à rayer, au corrigé */
const GRIS = 'luma(225)';

// ============================================================================
// FONCTIONS
// ============================================================================

const cm = (value: number) => `${Number(value.toFixed(3))}cm`;

/** Typst d'un bloc ```rayer : la grille et ses totaux ; les cases rayées en solution */
export function generateRayerTypst(node: RayerNode): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;

	const ecrire = (v: number) => ecrireValeur(v, spec.nombres.echelle);
	const textes = [...spec.valeurs.flat(), ...spec.totauxLignes, ...spec.totauxColonnes].map(ecrire);
	const plusLong = Math.max(...textes.map((t) => t.length));
	const voulue = Math.max(LARGEUR_MIN_CM, plusLong * CM_PAR_CARACTERE + MARGE_CM);
	// Arrondie vers le bas au millième : la grille ne dépasse jamais la colonne
	const largeur = Math.floor(Math.min(voulue, LARGEUR_MAX_CM / (spec.colonnes + 1)) * 1000) / 1000;
	// Plus étroite que voulu : le texte rapetisse d'autant
	const taille = Math.max(6, Math.round(10 * (largeur / voulue) * 10) / 10);

	const total = (v: number) => `[#text(weight: "bold")[${ecrire(v)}]]`;
	const cellules: string[] = [];
	for (let l = 0; l < spec.lignes; l++) {
		for (let c = 0; c < spec.colonnes; c++) {
			const nombre = ecrire(spec.valeurs[l][c]);
			const rayee = spec.solution && spec.rayees[l][c];
			// Trait en diagonale, jamais horizontal (il se confondrait avec le signe moins)
			const texte = rayee
				? `#place(line(start: (0%, 100%), end: (100%, 0%), stroke: 0.8pt))#text(fill: luma(90))[${nombre}]`
				: nombre;
			cellules.push(
				`box(width: ${cm(largeur)}, height: ${cm(HAUTEUR_CM)}, fill: ${rayee ? GRIS : 'white'}, stroke: 0.4pt + luma(110))[#align(center + horizon)[${texte}]]`
			);
		}
		cellules.push(total(spec.totauxLignes[l]));
	}
	for (const t of spec.totauxColonnes) cellules.push(total(t));
	cellules.push('[]');

	const colonnes = Array(spec.colonnes + 1).fill(cm(largeur));
	return [
		'#align(center)[#block(breakable: false)[',
		`#set text(size: ${taille}pt)`,
		`#grid(columns: (${colonnes.join(', ')}), rows: ${cm(HAUTEUR_CM)}, align: center + horizon, ${cellules.join(', ')})`,
		']]'
	].join('\n');
}
