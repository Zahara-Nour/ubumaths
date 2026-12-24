/**
 * Bloc ```tri → Typst
 * ===================
 *
 * Les barres dans l'ordre de départ, leur nombre au-dessus, la légende
 * dessous ; ni bouton ni compteur. Dessin en Typst natif.
 *
 * Un bloc en erreur devient le cadre neutre « Tri indisponible » — jamais une
 * erreur de compilation (une seule erreur Typst fait échouer toute la fiche).
 *
 * @module ubumark/generators/tri-typst
 */

import { TRI_UNAVAILABLE, type TriNode } from '../types/tri';
import { typstString } from './qr-typst';

// ============================================================================
// CONSTANTES
// ============================================================================

const BAR_WIDTH_CM = 0.8;
const BAR_GAP_CM = 0.2;
/** Hauteur de la plus grande barre */
const MAX_HEIGHT_CM = 3.5;

const UNAVAILABLE_TYPST = `#block(stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt)[${TRI_UNAVAILABLE}]`;

// ============================================================================
// FONCTIONS
// ============================================================================

const cm = (value: number) => `${Number(value.toFixed(4))}cm`;

/** Typst d'un bloc ```tri */
export function generateTriTypst(node: TriNode): string {
	if (node.errors.length > 0 || node.values === null) return UNAVAILABLE_TYPST;
	const highest = Math.max(...node.values);
	const bars = node.values.map(
		(value) =>
			`  stack(dir: ttb, spacing: 3pt, text(size: 10pt)[${value}], rect(width: ${cm(BAR_WIDTH_CM)}, height: ${cm((value / highest) * MAX_HEIGHT_CM)}, fill: luma(225), stroke: 0.6pt)),`
	);
	const caption =
		node.caption === null
			? []
			: [`#v(4pt, weak: true)`, `#text(size: 9pt, ${typstString(node.caption)})`];
	return [
		'#align(center)[#block(breakable: false)[',
		`#grid(columns: ${node.values.length}, column-gutter: ${cm(BAR_GAP_CM)}, align: bottom + center,`,
		...bars,
		')',
		...caption,
		']]'
	].join('\n');
}
