/**
 * Bloc ```motif — réponses, réponse attendue, jugement
 * ====================================================
 *
 * Chantier `outil-motif-suivant` (outil n° 72), phase 0 tranchée le 2026-11-29.
 *
 * - Réponse de la case : la grille de l'élève en grille fine, rangées de haut en bas séparées
 *   par `/`, `1` = une pièce (`00000/01110/00000`), comme `dessiner:` de ```cubes ; `''`
 *   quand rien n'est posé (case non répondue).
 * - Réponse attendue : `jetons : 010/111/010` — le genre de pièces et l'étape attendue,
 *   recadrée (sur ses coins pour les allumettes).
 * - Jugement : juste si les pièces sont l'étape attendue à une translation près (d'un point
 *   entier pour les allumettes). Faux sinon, avec une phrase : il manque N pièces, N de trop,
 *   la bonne forme tournée ou retournée (Q2 : faux), ou le bon nombre mais pas la forme.
 *
 * Calcul pur, sans Svelte.
 *
 * @module ubumark/utils/motif-answer
 */

import { drawingAnswer, readDrawingAnswer } from './cubes-gestes';
import { MOTIF_PIECES, type MotifGrille, type MotifPieces, type MotifSpec } from '../types/motif';

export { drawingAnswer as motifAnswer };

// Types

export interface MotifAttendu {
	pieces: MotifPieces;
	/** L'étape attendue, recadrée, en grille fine */
	grid: boolean[][];
}

export interface VerdictMotif {
	juste: boolean;
	/** Pourquoi c'est faux ; absent pour rien posé ou une réponse illisible */
	message?: string;
}

type Point = readonly [number, number];

// Constantes

export const MOTIF_TOURNE =
	'La bonne forme, mais tournée : garde le même sens que les étapes d’avant.';

/** Pas d'une translation en grille fine : 1 case de jeton, 1 point d'allumettes (2 cases) */
const PAS: Record<MotifPieces, number> = { jetons: 1, allumettes: 2 };

const NOMS: Record<MotifPieces, { un: string; des: string; deDes: string }> = {
	jetons: { un: 'jeton', des: 'jetons', deDes: 'de jetons' },
	allumettes: { un: 'allumette', des: 'allumettes', deDes: 'd’allumettes' }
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

/** Empreinte d'un ensemble de pièces, à une translation près */
function footprint(points: readonly Point[], pas: number): string {
	const minY = floorTo(Math.min(...points.map((p) => p[0])), pas);
	const minX = floorTo(Math.min(...points.map((p) => p[1])), pas);
	return points
		.map(([y, x]) => [y - minY, x - minX])
		.sort((a, b) => a[0] - b[0] || a[1] - b[1])
		.map(([y, x]) => `${y},${x}`)
		.join(' ');
}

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

/** Taille d'une grille fine recadrée, en unités de l'auteur (jetons : cases ; allumettes : points) */
export function boxOf(cropped: MotifGrille, pieces: MotifPieces): { rows: number; cols: number } {
	if (pieces === 'jetons') return { rows: cropped.rows, cols: cropped.cols };
	return { rows: (cropped.rows + 1) / 2, cols: (cropped.cols + 1) / 2 };
}

/** Taille en grille fine de la grille vide de l'élève : la boîte, plus 1 de chaque côté */
export function answerGridSize(
	box: { rows: number; cols: number },
	pieces: MotifPieces
): { rows: number; cols: number } {
	if (pieces === 'jetons') return { rows: box.rows + 2, cols: box.cols + 2 };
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

// Functions — attendu et jugement

/** Réponse attendue : `jetons : 010/111/010` (l'étape attendue recadrée) */
export function expectedMotifAnswer(spec: MotifSpec): string {
	if (spec.attendue === null) return '';
	return `${spec.pieces} : ${drawingAnswer(cropPieces(spec.attendue.cases, spec.pieces))}`;
}

/** Lecture de la réponse attendue ; null si illisible */
export function readExpectedMotifAnswer(expected: string): MotifAttendu | null {
	const match = EXPECTED_REGEX.exec(expected.trim());
	if (!match) return null;
	const pieces = readPieces(match[1]);
	const grid = readDrawingAnswer(match[2]);
	if (pieces === null || grid === null || grid.length === 0) return null;
	return { pieces, grid };
}

/** « 1 jeton », « 3 allumettes » */
function quantity(n: number, pieces: MotifPieces): string {
	return `${n} ${n > 1 ? NOMS[pieces].des : NOMS[pieces].un}`;
}

/** Verdict de la grille de l'élève ; une réponse attendue illisible n'est jamais juste */
export function motifAnswerVerdict(userAnswer: string, expected: string): VerdictMotif {
	const attendu = readExpectedMotifAnswer(expected);
	const grid = readDrawingAnswer(userAnswer);
	if (attendu === null || grid === null || grid.length === 0) return { juste: false };
	const { pieces } = attendu;
	const posees = piecesOf(grid);
	if (posees.length === 0) return { juste: false };
	// Allumettes : une pièce sur un coin ou au milieu d'un carré ne se lit pas
	if (pieces === 'allumettes' && !posees.every(isStick)) return { juste: false };

	const voulues = piecesOf(attendu.grid);
	const pas = PAS[pieces];
	const cible = footprint(voulues, pas);
	if (footprint(posees, pas) === cible) return { juste: true };
	if (posees.length < voulues.length) {
		return {
			juste: false,
			message: `Il manque ${quantity(voulues.length - posees.length, pieces)}.`
		};
	}
	if (posees.length > voulues.length) {
		return {
			juste: false,
			message: `${quantity(posees.length - voulues.length, pieces)} de trop.`
		};
	}
	if (TRANSFORMATIONS.some((t) => footprint(posees.map(t), pas) === cible)) {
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
	const box = boxOf({ rows: grid.length, cols: grid[0].length, cases: grid }, pieces);
	const size = answerGridSize(box, pieces);
	const offset = PAS[pieces];
	const placed = Array.from({ length: size.rows }, (_, r) =>
		Array.from({ length: size.cols }, (_, c) => grid[r - offset]?.[c - offset] ?? false)
	);
	return drawingAnswer(placed);
}
