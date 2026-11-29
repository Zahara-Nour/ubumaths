/**
 * Bloc ```motif → Typst
 * =====================
 *
 * Les étapes données dessinées côte à côte (« Étape 1 », « Étape 2 »…), puis « Étape N » : la
 * grille vide où l'élève dessine au crayon — un quadrillage pour les jetons, une grille de
 * points pour les allumettes —, de la taille de la grille de l'écran (l'étape attendue, un
 * carreau de plus de chaque côté). `solution: oui` (corrigé imprimé) y dessine l'étape
 * attendue. Les étapes vont à la ligne quand la page est pleine.
 *
 * Cubes : les étapes données en perspective (le dessin de ```cubes, réduit), puis la vue de
 * dessus vide (« devant » dessous) où l'élève écrit la hauteur de chaque pile ; `solution: oui`
 * y écrit les hauteurs.
 *
 * Formes Typst natives (`box`, `place`, `circle`, `line`, `rect`). Chaque pièce porte un
 * commentaire `data-motif-…` (compté par les tests, sans effet sur le rendu). Un bloc en
 * erreur devient le cadre neutre « Motif indisponible » — jamais une erreur de compilation.
 *
 * @module ubumark/generators/motif-typst
 */

import {
	MOTIF_UNAVAILABLE,
	type MotifGrille,
	type MotifNode,
	type MotifPieces
} from '../types/motif';
import { solutionGrid, solutionHeights } from '../utils/motif-answer';
import { cubesPerspectiveTypst } from './espace-typst';

// ============================================================================
// CONSTANTES
// ============================================================================

const FRAME = 'stroke: 0.5pt + luma(160), inset: 6pt, radius: 3pt';

const UNAVAILABLE_TYPST = `#block(${FRAME})[${MOTIF_UNAVAILABLE}]`;

/** Côté d'une case de jeton, écart entre deux points d'allumettes (cm) */
const CASE_CM = 0.5;

const JETON = 'fill: luma(40)';
const ALLUMETTE = 'stroke: (paint: luma(40), thickness: 1.6pt, cap: "round")';

/** Côté d'une case de la vue de dessus des cubes : on y écrit un chiffre au crayon (cm) */
const PILE_CM = 0.7;

/** Réduction des étapes de cubes dessinées (arête de 1 cm dans ```cubes) */
const CUBES_SCALE = '60%';

// ============================================================================
// FONCTIONS
// ============================================================================

const cm = (value: number) => `${Number(value.toFixed(3))}cm`;

/** Taille dessinée d'une grille fine : jetons, une case chacune ; allumettes, un écart entre points */
function drawnSize(rows: number, cols: number, pieces: MotifPieces): { w: number; h: number } {
	if (pieces === 'jetons') return { w: cols * CASE_CM, h: rows * CASE_CM };
	return { w: ((cols - 1) / 2) * CASE_CM, h: ((rows - 1) / 2) * CASE_CM };
}

/** Les pièces d'une grille fine, en `place` */
function piecesTypst(cases: readonly (readonly boolean[])[], pieces: MotifPieces): string[] {
	return cases.flatMap((row, y) =>
		row.flatMap((cell, x) => {
			if (!cell) return [];
			if (pieces === 'jetons') {
				const r = CASE_CM * 0.35;
				const dx = x * CASE_CM + CASE_CM / 2 - r;
				const dy = y * CASE_CM + CASE_CM / 2 - r;
				return [
					`/* data-motif-jeton */#place(dx: ${cm(dx)}, dy: ${cm(dy)}, circle(radius: ${cm(r)}, ${JETON}))`
				];
			}
			// Allumette : de coin à coin, la rangée (ou la colonne) impaire est son milieu
			const horizontal = y % 2 === 0;
			const x1 = (horizontal ? (x - 1) / 2 : x / 2) * CASE_CM;
			const y1 = (horizontal ? y / 2 : (y - 1) / 2) * CASE_CM;
			const x2 = horizontal ? x1 + CASE_CM : x1;
			const y2 = horizontal ? y1 : y1 + CASE_CM;
			return [
				`/* data-motif-allumette */#place(line(start: (${cm(x1)}, ${cm(y1)}), end: (${cm(x2)}, ${cm(y2)}), ${ALLUMETTE}))`
			];
		})
	);
}

/** Le fond de la grille de l'élève : quadrillage (jetons) ou points (allumettes) */
function backgroundTypst(rows: number, cols: number, pieces: MotifPieces): string[] {
	if (pieces === 'jetons') {
		return Array.from({ length: rows * cols }, (_, k) => {
			const dx = (k % cols) * CASE_CM;
			const dy = Math.floor(k / cols) * CASE_CM;
			return `/* data-motif-carreau */#place(dx: ${cm(dx)}, dy: ${cm(dy)}, rect(width: ${cm(CASE_CM)}, height: ${cm(CASE_CM)}, stroke: 0.5pt + luma(150)))`;
		});
	}
	const r = 0.04;
	const pointRows = (rows + 1) / 2;
	const pointCols = (cols + 1) / 2;
	return Array.from({ length: pointRows * pointCols }, (_, k) => {
		const dx = (k % pointCols) * CASE_CM - r;
		const dy = Math.floor(k / pointCols) * CASE_CM - r;
		return `/* data-motif-point */#place(dx: ${cm(dx)}, dy: ${cm(dy)}, circle(radius: ${cm(r)}, fill: luma(90)))`;
	});
}

/** Un dessin de cette taille, ses pièces posées dedans */
function dessinTypst(w: number, h: number, contenu: string[]): string {
	// Une marge pour les bouts arrondis des allumettes et les points du bord
	return `box(width: ${cm(w)}, height: ${cm(h)}, inset: 0pt, outset: 2pt)[${contenu.join('')}]`;
}

/** Une étape : son étiquette, puis son dessin (expression Typst, sans `#`) */
function etapeTypst(label: string, dessin: string): string {
	return `#box(inset: 4pt)[#stack(dir: ttb, spacing: 6pt, align(center, text(size: 9pt)[${label}]), align(center, ${dessin}))]`;
}

/** Cubes : une étape donnée, en perspective réduite */
function cubesEtapeTypst(hauteurs: number[][]): string {
	return `/* data-motif-cubes */scale(x: ${CUBES_SCALE}, y: ${CUBES_SCALE}, reflow: true)[${cubesPerspectiveTypst(hauteurs)}]`;
}

/** Cubes : la vue de dessus de l'élève, vide (ou les hauteurs de la solution), « devant » dessous */
function cubesGrilleTypst(rows: number, cols: number, hauteurs: number[][] | null): string {
	const cases = Array.from({ length: rows * cols }, (_, k) => {
		const r = Math.floor(k / cols);
		const c = k % cols;
		const h = hauteurs?.[r]?.[c] ?? 0;
		const chiffre = h > 0 ? `align(center + horizon)[${h}]` : '';
		return `/* data-motif-carreau */#place(dx: ${cm(c * PILE_CM)}, dy: ${cm(r * PILE_CM)}, rect(width: ${cm(PILE_CM)}, height: ${cm(PILE_CM)}, stroke: 0.5pt + luma(150), inset: 0pt)[${chiffre === '' ? '' : `#${chiffre}`}])`;
	});
	const grille = dessinTypst(cols * PILE_CM, rows * PILE_CM, cases);
	return `stack(dir: ttb, spacing: 4pt, ${grille}, align(center, text(size: 8pt)[devant]))`;
}

/** Typst d'un bloc ```motif : les étapes données, puis la grille vide (ou l'étape attendue) */
export function generateMotifTypst(node: MotifNode): string {
	const spec = node.spec;
	if (node.errors.length > 0 || spec === null) return UNAVAILABLE_TYPST;
	const { pieces } = spec;
	const { rows, cols } = spec.grille;
	const derniereLabel = `Étape ${spec.donnees.length + 1}`;

	if (pieces === 'cubes') {
		const donnees = spec.donnees.map((grille: MotifGrille, k) =>
			etapeTypst(`Étape ${k + 1}`, cubesEtapeTypst(grille.hauteurs ?? [[0]]))
		);
		const hauteurs = spec.solution ? solutionHeights(spec) : null;
		const derniere = etapeTypst(derniereLabel, cubesGrilleTypst(rows, cols, hauteurs));
		return ['#align(center)[', [...donnees, derniere].join(' #h(0.4cm) '), ']'].join('\n');
	}

	const donnees = spec.donnees.map((grille: MotifGrille, k) => {
		const { w, h } = drawnSize(grille.rows, grille.cols, pieces);
		return etapeTypst(`Étape ${k + 1}`, dessinTypst(w, h, piecesTypst(grille.cases, pieces)));
	});

	const { w, h } = drawnSize(rows, cols, pieces);
	const solution = spec.solution ? solutionGrid(spec) : null;
	const derniere = etapeTypst(
		derniereLabel,
		dessinTypst(w, h, [
			...backgroundTypst(rows, cols, pieces),
			...(solution === null ? [] : piecesTypst(solution, pieces))
		])
	);

	return ['#align(center)[', [...donnees, derniere].join(' #h(0.4cm) '), ']'].join('\n');
}
