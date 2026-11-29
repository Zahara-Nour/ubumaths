/**
 * Bloc ```motif — réponses, réponse attendue, jugement
 * ====================================================
 *
 * Chantier `outil-motif-suivant` (outil n° 72), phase 0 tranchée le 2026-11-29.
 *
 * - Réponse de la case : la grille de l'élève en grille fine, rangées de haut en bas séparées
 *   par `/`, `1` = une pièce (`00000/01110/00000`), comme `dessiner:` de ```cubes ; `''`
 *   quand rien n'est posé (case non répondue). Cubes : les hauteurs des piles, comme
 *   `retrouver:` de ```cubes (`0 0 0 / 0 2 1 / 0 0 0`, une case vide compte 0) ; `''` sans cube.
 * - Réponse attendue : `jetons : 010/111/010` — le genre de pièces et l'étape attendue,
 *   recadrée (sur ses coins pour les allumettes) ; `cubes : 2 1 / 1 0`.
 * - Jugement : juste si les pièces sont l'étape attendue à une translation près (d'un point
 *   entier pour les allumettes ; dans le plan, piles et hauteurs comprises, pour les cubes).
 *   Faux sinon, avec une phrase : il manque N pièces, N de trop (des cubes : le total des
 *   hauteurs), la bonne forme tournée ou retournée (Q2 : faux), ou le bon nombre mais pas la
 *   forme.
 *
 * Calcul pur, sans Svelte.
 *
 * @module ubumark/utils/motif-answer
 */

import { drawingAnswer, heightsAnswer, readDrawingAnswer, readHeightsAnswer } from './cubes-gestes';
import { MOTIF_PIECES, type MotifGrille, type MotifPieces, type MotifSpec } from '../types/motif';

export { drawingAnswer as motifAnswer };

// Types

export interface MotifAttendu {
	pieces: MotifPieces;
	/** L'étape attendue, recadrée, en grille fine */
	grid: boolean[][];
	/** Cubes seulement : les hauteurs des piles de `grid` */
	hauteurs?: number[][];
}

export interface VerdictMotif {
	juste: boolean;
	/** Pourquoi c'est faux ; absent pour rien posé ou une réponse illisible */
	message?: string;
}

type Point = readonly [number, number];

/** Une pièce et son poids : 1 (jeton, allumette) ou la hauteur de la pile (cubes) */
type Piece = readonly [number, number, number];

// Constantes

export const MOTIF_TOURNE =
	'La bonne forme, mais tournée : garde le même sens que les étapes d’avant.';

/** Pas d'une translation en grille fine : 1 case de jeton, 1 point d'allumettes (2 cases) */
const PAS: Record<MotifPieces, number> = { jetons: 1, allumettes: 2, cubes: 1 };

const NOMS: Record<MotifPieces, { un: string; des: string; deDes: string }> = {
	jetons: { un: 'jeton', des: 'jetons', deDes: 'de jetons' },
	allumettes: { un: 'allumette', des: 'allumettes', deDes: 'd’allumettes' },
	cubes: { un: 'cube', des: 'cubes', deDes: 'de cubes' }
};

const EXPECTED_REGEX = /^([a-z]+)\s*:\s*(.+)$/;

/** Les 7 rotations et symétries du carré, l'identité exclue */
const TRANSFORMATIONS: ((p: Point) => Point)[] = [
	([y, x]) => [x, -y],
	([y, x]) => [-y, -x],
	([y, x]) => [-x, y],
	([y, x]) => [y, -x],
	([y, x]) => [-y, x],
	([y, x]) => [x, y],
	([y, x]) => [-x, -y]
];

// Functions — pièces

/** Les pièces d'une grille fine */
function piecesOf(grid: readonly (readonly boolean[])[]): Point[] {
	return grid.flatMap((row, y) => row.flatMap((cell, x) => (cell ? [[y, x] as const] : [])));
}

/** Une pièce d'allumettes est sur une allumette (rangée et colonne de parités différentes) */
const isStick = ([y, x]: Point) => (y + x) % 2 === 1;

/** Arrondi au multiple de `pas` inférieur */
const floorTo = (value: number, pas: number) => Math.floor(value / pas) * pas;

/** Les pièces d'une grille fine, de poids 1 ; d'une grille de hauteurs, de poids la hauteur */
function weighted(grid: readonly (readonly boolean[])[], hauteurs?: number[][]): Piece[] {
	return piecesOf(grid).map(([y, x]) => [y, x, hauteurs?.[y]?.[x] ?? 1] as const);
}

/** Nombre de pièces (des cubes : le total des hauteurs) */
const total = (pieces: readonly Piece[]) => pieces.reduce((sum, p) => sum + p[2], 0);

/** Empreinte d'un ensemble de pièces, à une translation près */
function footprint(pieces: readonly Piece[], pas: number): string {
	const minY = floorTo(Math.min(...pieces.map((p) => p[0])), pas);
	const minX = floorTo(Math.min(...pieces.map((p) => p[1])), pas);
	return pieces
		.map(([y, x, h]) => [y - minY, x - minX, h])
		.sort((a, b) => a[0] - b[0] || a[1] - b[1])
		.map(([y, x, h]) => `${y},${x},${h}`)
		.join(' ');
}

/** Une transformation du plan, appliquée à une pièce (son poids gardé) */
const moved =
	(t: (p: Point) => Point) =>
	(piece: Piece): Piece => {
		const [y, x] = t([piece[0], piece[1]]);
		return [y, x, piece[2]];
	};

/** Le genre de pièces ; null si inconnu */
function readPieces(text: string): MotifPieces | null {
	return (MOTIF_PIECES as readonly string[]).includes(text) ? (text as MotifPieces) : null;
}

// Functions — grilles

/**
 * Une grille fine recadrée sur ses pièces : sur leurs cases (jetons), sur leurs coins
 * (allumettes : de la rangée et la colonne paires qui les bordent) ; [] sans pièce
 */
export function cropPieces(
	grid: readonly (readonly boolean[])[],
	pieces: MotifPieces
): boolean[][] {
	const points = piecesOf(grid);
	if (points.length === 0) return [];
	const pas = PAS[pieces];
	const ys = points.map((p) => p[0]);
	const xs = points.map((p) => p[1]);
	const top = floorTo(Math.min(...ys), pas);
	const left = floorTo(Math.min(...xs), pas);
	const bottom = -floorTo(-Math.max(...ys), pas);
	const right = -floorTo(-Math.max(...xs), pas);
	return Array.from({ length: bottom - top + 1 }, (_, r) =>
		Array.from({ length: right - left + 1 }, (_, c) => grid[top + r]?.[left + c] ?? false)
	);
}

/** Les hauteurs recadrées sur les piles (la boîte de `cropPieces`) ; [] sans pile */
export function cropHeights(hauteurs: readonly (readonly number[])[]): number[][] {
	const occupied = hauteurs.map((row) => row.map((h) => h > 0));
	const points = piecesOf(occupied);
	if (points.length === 0) return [];
	const top = Math.min(...points.map((p) => p[0]));
	const left = Math.min(...points.map((p) => p[1]));
	const bottom = Math.max(...points.map((p) => p[0]));
	const right = Math.max(...points.map((p) => p[1]));
	return hauteurs.slice(top, bottom + 1).map((row) => row.slice(left, right + 1));
}

/** Taille d'une grille fine recadrée, en unités de l'auteur (jetons : cases ; allumettes : points ; cubes : piles) */
export function boxOf(cropped: MotifGrille, pieces: MotifPieces): { rows: number; cols: number } {
	if (pieces !== 'allumettes') return { rows: cropped.rows, cols: cropped.cols };
	return { rows: (cropped.rows + 1) / 2, cols: (cropped.cols + 1) / 2 };
}

/** Taille en grille fine de la grille vide de l'élève : la boîte, plus 1 de chaque côté */
export function answerGridSize(
	box: { rows: number; cols: number },
	pieces: MotifPieces
): { rows: number; cols: number } {
	if (pieces !== 'allumettes') return { rows: box.rows + 2, cols: box.cols + 2 };
	return { rows: 2 * (box.rows + 2) - 1, cols: 2 * (box.cols + 2) - 1 };
}

/** L'étape attendue placée dans la grille de l'élève, à un carreau (un point) du bord ; null si masquée */
export function solutionGrid(spec: MotifSpec): boolean[][] | null {
	if (spec.attendue === null) return null;
	const grid = Array.from({ length: spec.grille.rows }, () =>
		Array<boolean>(spec.grille.cols).fill(false)
	);
	const offset = PAS[spec.pieces];
	const cropped = cropPieces(spec.attendue.cases, spec.pieces);
	cropped.forEach((row, r) =>
		row.forEach((cell, c) => {
			if (cell) grid[r + offset][c + offset] = true;
		})
	);
	return grid;
}

/** Cubes : les hauteurs de l'étape attendue dans la grille de l'élève, à une pile du bord ; null si masquée */
export function solutionHeights(spec: MotifSpec): number[][] | null {
	if (spec.attendue?.hauteurs === undefined) return null;
	return placeHeights(cropHeights(spec.attendue.hauteurs), spec.grille);
}

/** Des hauteurs recadrées, posées à une pile du bord d'une grille de cette taille */
function placeHeights(
	cropped: readonly (readonly number[])[],
	size: { rows: number; cols: number }
): number[][] {
	return Array.from({ length: size.rows }, (_, r) =>
		Array.from({ length: size.cols }, (_, c) => cropped[r - 1]?.[c - 1] ?? 0)
	);
}

/** Réponse de la case des cubes : les hauteurs de la grille ; '' sans cube */
export function motifCubesAnswer(hauteurs: readonly (readonly number[])[]): string {
	if (!hauteurs.some((row) => row.some((h) => h > 0))) return '';
	return heightsAnswer(hauteurs);
}

/** Hauteurs d'une réponse de cubes (case vide = 0) ; [] sans réponse, null si illisible */
export function readMotifCubesAnswer(answer: string): number[][] | null {
	if (answer.trim() === '') return [];
	const cells = readHeightsAnswer(answer);
	return cells === null ? null : cells.map((row) => row.map((h) => h ?? 0));
}

// Functions — attendu et jugement

/** Réponse attendue : `jetons : 010/111/010` (l'étape attendue recadrée) */
export function expectedMotifAnswer(spec: MotifSpec): string {
	if (spec.attendue === null) return '';
	if (spec.attendue.hauteurs !== undefined) {
		return `cubes : ${heightsAnswer(cropHeights(spec.attendue.hauteurs))}`;
	}
	return `${spec.pieces} : ${drawingAnswer(cropPieces(spec.attendue.cases, spec.pieces))}`;
}

/** Lecture de la réponse attendue ; null si illisible */
export function readExpectedMotifAnswer(expected: string): MotifAttendu | null {
	const match = EXPECTED_REGEX.exec(expected.trim());
	if (!match) return null;
	const pieces = readPieces(match[1]);
	if (pieces === 'cubes') {
		const hauteurs = readMotifCubesAnswer(match[2]);
		if (hauteurs === null || hauteurs.length === 0) return null;
		if (!hauteurs.some((row) => row.some((h) => h > 0))) return null;
		return { pieces, grid: hauteurs.map((row) => row.map((h) => h > 0)), hauteurs };
	}
	const grid = readDrawingAnswer(match[2]);
	if (pieces === null || grid === null || grid.length === 0) return null;
	return { pieces, grid };
}

/** « 1 jeton », « 3 allumettes » */
function quantity(n: number, pieces: MotifPieces): string {
	return `${n} ${n > 1 ? NOMS[pieces].des : NOMS[pieces].un}`;
}

/** Les pièces de la réponse de l'élève ; null si illisible */
function posedPieces(userAnswer: string, pieces: MotifPieces): Piece[] | null {
	if (pieces === 'cubes') {
		const hauteurs = readMotifCubesAnswer(userAnswer);
		if (hauteurs === null) return null;
		return weighted(
			hauteurs.map((row) => row.map((h) => h > 0)),
			hauteurs
		);
	}
	const grid = readDrawingAnswer(userAnswer);
	return grid === null ? null : weighted(grid);
}

/** Verdict de la grille de l'élève ; une réponse attendue illisible n'est jamais juste */
export function motifAnswerVerdict(userAnswer: string, expected: string): VerdictMotif {
	const attendu = readExpectedMotifAnswer(expected);
	if (attendu === null) return { juste: false };
	const { pieces } = attendu;
	const posees = posedPieces(userAnswer, pieces);
	if (posees === null || posees.length === 0) return { juste: false };
	// Allumettes : une pièce sur un coin ou au milieu d'un carré ne se lit pas
	if (pieces === 'allumettes' && !posees.every(([y, x]) => isStick([y, x]))) {
		return { juste: false };
	}

	const voulues = weighted(attendu.grid, attendu.hauteurs);
	const pas = PAS[pieces];
	const cible = footprint(voulues, pas);
	if (footprint(posees, pas) === cible) return { juste: true };
	const nPosees = total(posees);
	const nVoulues = total(voulues);
	if (nPosees < nVoulues) {
		return { juste: false, message: `Il manque ${quantity(nVoulues - nPosees, pieces)}.` };
	}
	if (nPosees > nVoulues) {
		return { juste: false, message: `${quantity(nPosees - nVoulues, pieces)} de trop.` };
	}
	if (TRANSFORMATIONS.some((t) => footprint(posees.map(moved(t)), pas) === cible)) {
		return { juste: false, message: MOTIF_TOURNE };
	}
	return {
		juste: false,
		message: `Le bon nombre ${NOMS[pieces].deDes}, mais pas la bonne forme.`
	};
}

export function isMotifAnswerCorrect(userAnswer: string, expected: string): boolean {
	return motifAnswerVerdict(userAnswer, expected).juste;
}

/**
 * Réponse juste à donner en exemple (`expectedAnswerLatex`) : l'étape attendue dans la grille
 * de l'élève, à un carreau (un point) du bord ; '' si l'attendu est illisible
 */
export function motifSolutionAnswer(expected: string): string {
	const attendu = readExpectedMotifAnswer(expected);
	if (attendu === null) return '';
	const { pieces, grid } = attendu;
	if (attendu.hauteurs !== undefined) {
		return motifCubesAnswer(
			placeHeights(
				attendu.hauteurs,
				answerGridSize({ rows: grid.length, cols: grid[0].length }, pieces)
			)
		);
	}
	const box = boxOf({ rows: grid.length, cols: grid[0].length, cases: grid }, pieces);
	const size = answerGridSize(box, pieces);
	const offset = PAS[pieces];
	const placed = Array.from({ length: size.rows }, (_, r) =>
		Array.from({ length: size.cols }, (_, c) => grid[r - offset]?.[c - offset] ?? false)
	);
	return drawingAnswer(placed);
}
