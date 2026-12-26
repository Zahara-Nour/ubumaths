/**
 * Le Polonais masqué : le dessin codé d'une figure du pack des figures (D30 du journal
 * docs/archive/wip/qui-est-ce-progress.md). Petit carré sur chaque angle droit, traits sur les côtés de
 * même longueur ; ni quadrillage, ni codage des parallèles (ils se voient).
 *
 * Le dessin vit dans un carré de DRAWING_SIZE de côté (y vers le bas, comme le SVG) : la figure y
 * est agrandie sans être déformée, et centrée. Les marques viennent des mêmes calculs que les
 * réponses (`figure-geometry.ts`) : le dessin ne peut pas dire autre chose que l'arbitre.
 */

import { rightAngleVertices, sideMarks, type Point } from './figure-geometry.ts';

// ============================================================================
// Types
// ============================================================================

export interface Segment {
	x1: number;
	y1: number;
	x2: number;
	y2: number;
}

export interface FigureDrawing {
	/** Les sommets, « x,y x,y … », pour un `<polygon points>`. */
	outline: string;
	/** Un petit carré par angle droit : trois points, « x,y x,y x,y », pour une `<polyline>`. */
	rightAngles: string[];
	/** Les traits des côtés de même longueur. */
	ticks: Segment[];
}

// ============================================================================
// Constantes
// ============================================================================

export const DRAWING_SIZE = 100;

/** La marge autour de la figure : les traits débordent un peu des côtés. */
const MARGIN = 6;
const RIGHT_ANGLE_SIZE = 8;
const TICK_HALF_LENGTH = 4;
const TICK_GAP = 3;

// ============================================================================
// Fonctions
// ============================================================================

function round(value: number): number {
	return Math.round(value * 100) / 100;
}

function format([x, y]: Point): string {
	return `${round(x)},${round(y)}`;
}

/** Les sommets dans le carré du dessin : agrandis d'un seul facteur, centrés, y retourné. */
function toScreen(points: readonly Point[]): Point[] {
	const xs = points.map(([x]) => x);
	const ys = points.map(([, y]) => y);
	const [minX, maxX, minY, maxY] = [
		Math.min(...xs),
		Math.max(...xs),
		Math.min(...ys),
		Math.max(...ys)
	];
	const inner = DRAWING_SIZE - 2 * MARGIN;
	const scale = inner / Math.max(maxX - minX, maxY - minY);
	const offsetX = (DRAWING_SIZE - (maxX - minX) * scale) / 2;
	const offsetY = (DRAWING_SIZE - (maxY - minY) * scale) / 2;
	return points.map(([x, y]): Point => [
		offsetX + (x - minX) * scale,
		offsetY + (maxY - y) * scale
	]);
}

function unit(from: Point, to: Point): Point {
	const dx = to[0] - from[0];
	const dy = to[1] - from[1];
	const length = Math.hypot(dx, dy);
	return [dx / length, dy / length];
}

/** Le petit carré au sommet i : il s'appuie sur les deux côtés, au plus au tiers du plus court. */
function rightAngleMark(screen: readonly Point[], i: number): string {
	const n = screen.length;
	const vertex = screen[i];
	const before = screen[(i - 1 + n) % n];
	const after = screen[(i + 1) % n];
	const size = Math.min(
		RIGHT_ANGLE_SIZE,
		Math.hypot(before[0] - vertex[0], before[1] - vertex[1]) / 3,
		Math.hypot(after[0] - vertex[0], after[1] - vertex[1]) / 3
	);
	const u = unit(vertex, before);
	const v = unit(vertex, after);
	const a: Point = [vertex[0] + size * u[0], vertex[1] + size * u[1]];
	const corner: Point = [a[0] + size * v[0], a[1] + size * v[1]];
	const b: Point = [vertex[0] + size * v[0], vertex[1] + size * v[1]];
	return [a, corner, b].map(format).join(' ');
}

/** Les `count` traits du côté [p ; q], en travers, groupés autour de son milieu. */
function sideTicks(p: Point, q: Point, count: number): Segment[] {
	const [dx, dy] = unit(p, q);
	const [nx, ny] = [-dy, dx];
	const middle: Point = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
	return Array.from({ length: count }, (_, k): Segment => {
		const shift = (k - (count - 1) / 2) * TICK_GAP;
		const cx = middle[0] + shift * dx;
		const cy = middle[1] + shift * dy;
		return {
			x1: round(cx - TICK_HALF_LENGTH * nx),
			y1: round(cy - TICK_HALF_LENGTH * ny),
			x2: round(cx + TICK_HALF_LENGTH * nx),
			y2: round(cy + TICK_HALF_LENGTH * ny)
		};
	});
}

export function figureDrawing(points: readonly Point[]): FigureDrawing {
	const screen = toScreen(points);
	const marks = sideMarks(points);
	return {
		outline: screen.map(format).join(' '),
		rightAngles: rightAngleVertices(points).map((i) => rightAngleMark(screen, i)),
		ticks: marks.flatMap((count, i) => sideTicks(screen[i], screen[(i + 1) % screen.length], count))
	};
}
