/**
 * Bloc ```courbe — place du nom d'un point
 * ========================================
 *
 * Le nom s'écrit en haut à droite du point s'il y a la place, sinon dans le
 * premier coin libre (haut gauche, bas droite, bas gauche). Aucun coin libre :
 * il reste en haut à droite, avec un contour de la couleur du fond (`halo`).
 *
 * Calculé une fois dans la scène, pour que l'écran et le PDF choisissent le même
 * coin. Les tailles sont celles du PDF, où les lettres sont les plus grandes par
 * rapport au cadre : un coin libre au PDF l'est aussi à l'écran.
 *
 * @module ubumark/utils/courbe-point-names
 */

import type { CourbeSize, CourbeSpec } from '../types/courbe';
import { fitCourbeFrame, type CourbeFrameSpec } from './courbe-frame';
import type { LabelPosition } from '#lib/geometry-core/types/elements.ts';
import { CAP_HEIGHT_EM, labelDirection } from '#lib/geometry-core/rendering/label-placement.ts';

// ============================================================================
// TYPES
// ============================================================================

interface Point {
	x: number;
	y: number;
}

export type PointNameCorner = Extract<
	LabelPosition,
	'top-right' | 'top-left' | 'bottom-right' | 'bottom-left'
>;

export interface PointNamePlace {
	corner: PointNameCorner;
	/** Aucun coin libre : le nom garde sa place habituelle, avec un contour couleur du fond */
	halo: boolean;
}

/** Ce qu'un nom doit éviter, en coordonnées mathématiques */
export interface PointNameObstacles {
	/** Courbes, droites, axes, flèches */
	lines: Point[][];
	/** Disques : points, bornes, termes, données */
	discs: Point[];
	/**
	 * Nombres des axes : `below` centré sous l'ancre, `left` à gauche, `corner` en bas à gauche
	 * (le « O ») ; `rank` : rang u_k d'un escalier, sous les nombres
	 */
	numbers: (Point & { text: string; side: 'below' | 'left' | 'corner' | 'rank' })[];
	/** Noms de courbes, à droite de l'ancre, au-dessus ou `below` */
	curveNames: (Point & { text: string; below?: boolean })[];
}

interface Box {
	x0: number;
	y0: number;
	x1: number;
	y1: number;
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Largeur du cadre dans le PDF, en cm ; une colonne de fiche fait ~8,7 cm */
export const COURBE_WIDTH_CM: Record<CourbeSize, number> = {
	petite: 4.5,
	moyenne: 6.5,
	grande: 7.6
};

/** Écart entre le point et son nom dans le PDF, en cm */
export const POINT_NAME_GAP_CM = 0.08;

const CM_PER_PT = 2.54 / 72;
/** Nom de point : 8 pt dans le PDF */
const NAME_EM_CM = 8 * CM_PER_PT;
/** Nombre d'un axe : 6,5 pt dans le PDF, à 0,1 cm de l'axe */
const NUMBER_EM_CM = 6.5 * CM_PER_PT;
const NUMBER_GAP_CM = 0.1;
/** Espace gardé à côté d'un nombre : sans lui, « 1 » et « A » se lisent « 1A » */
const NUMBER_CLEARANCE_CM = 0.1;

/** Rang u_k d'un escalier : à 0,38 cm sous l'axe dans le PDF */
const RANK_GAP_CM = 0.38;
/** Nom de courbe : 9 pt dans le PDF, à 0,12 cm de son ancre */
const CURVE_NAME_EM_CM = 9 * CM_PER_PT;
const CURVE_NAME_GAP_CM = 0.12;

/** Largeur moyenne d'un caractère, en em */
const NAME_CHAR_EM = 0.7;
const NUMBER_CHAR_EM = 0.55;

/** Demi-épaisseur d'une courbe (1,1 pt), et rayon d'un disque, en cm */
const LINE_MARGIN_CM = 0.02;
const DISC_RADIUS_CM = 0.06;

const CORNERS: PointNameCorner[] = ['top-right', 'top-left', 'bottom-right', 'bottom-left'];

// ============================================================================
// FONCTIONS
// ============================================================================

const overlap = (a: Box, b: Box): boolean =>
	a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;

/** Le segment [p ; q] traverse-t-il l'intérieur de la boîte ? (Liang-Barsky) */
function crosses(p: Point, q: Point, box: Box): boolean {
	const dx = q.x - p.x;
	const dy = q.y - p.y;
	let t0 = 0;
	let t1 = 1;
	const checks: [number, number][] = [
		[-dx, p.x - box.x0],
		[dx, box.x1 - p.x],
		[-dy, p.y - box.y0],
		[dy, box.y1 - p.y]
	];
	for (const [direction, distance] of checks) {
		if (direction === 0) {
			if (distance <= 0) return false;
			continue;
		}
		const t = distance / direction;
		if (direction < 0) t0 = Math.max(t0, t);
		else t1 = Math.min(t1, t);
	}
	return t0 < t1;
}

/** Place du nom de chaque point, dans l'ordre : un nom déjà placé est un obstacle pour les suivants. */
export function placePointNames(
	points: { name: string; x: number; y: number }[],
	obstacles: PointNameObstacles,
	spec: CourbeFrameSpec & Pick<CourbeSpec, 'size'>
): PointNamePlace[] {
	if (points.length === 0) return [];
	const w = spec.window;
	const { width, height } = fitCourbeFrame(
		COURBE_WIDTH_CM[spec.size] ?? COURBE_WIDTH_CM.moyenne,
		spec
	);
	const toCm = (p: Point): Point => ({
		x: ((p.x - w.xMin) / (w.xMax - w.xMin)) * width,
		y: ((p.y - w.yMin) / (w.yMax - w.yMin)) * height
	});

	const lines = obstacles.lines.map((line) => line.map(toCm));
	const boxes: Box[] = obstacles.discs.map(toCm).map((c) => ({
		x0: c.x - DISC_RADIUS_CM,
		y0: c.y - DISC_RADIUS_CM,
		x1: c.x + DISC_RADIUS_CM,
		y1: c.y + DISC_RADIUS_CM
	}));
	for (const number of obstacles.numbers) {
		const anchor = toCm(number);
		const textWidth = number.text.length * NUMBER_CHAR_EM * NUMBER_EM_CM;
		const textHeight = CAP_HEIGHT_EM * NUMBER_EM_CM;
		const centered = number.side === 'below' || number.side === 'rank';
		const gap = number.side === 'rank' ? RANK_GAP_CM : NUMBER_GAP_CM;
		const right = centered ? anchor.x + textWidth / 2 : anchor.x - gap;
		const top = number.side === 'left' ? anchor.y + textHeight / 2 : anchor.y - gap;
		boxes.push({
			x0: right - textWidth - NUMBER_CLEARANCE_CM,
			y0: top - textHeight,
			x1: right + NUMBER_CLEARANCE_CM,
			y1: top
		});
	}

	for (const curveName of obstacles.curveNames) {
		const anchor = toCm(curveName);
		const x0 = anchor.x + CURVE_NAME_GAP_CM;
		const near = anchor.y + (curveName.below ? -1 : 1) * CURVE_NAME_GAP_CM;
		const far = near + (curveName.below ? -1 : 1) * CAP_HEIGHT_EM * CURVE_NAME_EM_CM;
		boxes.push({
			x0,
			y0: Math.min(near, far),
			x1: x0 + curveName.text.length * NAME_CHAR_EM * CURVE_NAME_EM_CM,
			y1: Math.max(near, far)
		});
	}

	const nameBox = (name: string, at: Point, corner: PointNameCorner): Box => {
		const { ux, uy } = labelDirection(corner);
		const nearX = at.x + ux * POINT_NAME_GAP_CM;
		const nearY = at.y + uy * POINT_NAME_GAP_CM;
		const farX = nearX + ux * name.length * NAME_CHAR_EM * NAME_EM_CM;
		const farY = nearY + uy * CAP_HEIGHT_EM * NAME_EM_CM;
		return {
			x0: Math.min(nearX, farX),
			y0: Math.min(nearY, farY),
			x1: Math.max(nearX, farX),
			y1: Math.max(nearY, farY)
		};
	};

	const isFree = (box: Box): boolean => {
		if (boxes.some((other) => overlap(box, other))) return false;
		const wide: Box = {
			x0: box.x0 - LINE_MARGIN_CM,
			y0: box.y0 - LINE_MARGIN_CM,
			x1: box.x1 + LINE_MARGIN_CM,
			y1: box.y1 + LINE_MARGIN_CM
		};
		return !lines.some((line) => line.some((q, i) => i > 0 && crosses(line[i - 1], q, wide)));
	};

	return points.map((point) => {
		const at = toCm(point);
		const free = CORNERS.find((corner) => isFree(nameBox(point.name, at, corner)));
		const corner = free ?? 'top-right';
		boxes.push(nameBox(point.name, at, corner));
		return { corner, halo: free === undefined };
	});
}
