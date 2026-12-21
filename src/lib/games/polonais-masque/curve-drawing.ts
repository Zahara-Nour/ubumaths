/**
 * Cache-cache (code `polonais-masque`) : le dessin d'une courbe du pack des courbes (D46 du
 * journal docs/archive/wip/qui-est-ce-progress.md). La fenêtre [−4 ; 4] × [−4 ; 4] remplit tout le
 * carré du dessin (y vers le bas, comme le SVG) ; le SVG coupe ce qui en sort.
 *
 * Le tracé est échantillonné depuis `evaluateCurve`, la même fonction que l'arbitre : le dessin
 * ne peut pas dire autre chose que les réponses. Un trou (inverse) ou un début (racine) coupe le
 * tracé en morceaux.
 */

import { evaluateCurve, type Curve } from './curves.ts';
import type { Segment } from './figure-drawing.ts';

// ============================================================================
// Constantes
// ============================================================================

export const CURVE_DRAWING_SIZE = 100;

/** La fenêtre, en unités du repère. */
const MIN = -4;
const MAX = 4;
/** Le pas d'échantillonnage : 320 intervalles sur la fenêtre. */
const STEPS = 320;
/** Au-delà, le point est loin hors de la fenêtre : on coupe là (asymptote de l'inverse). */
const FAR = 2 * MAX;

// ============================================================================
// Fonctions
// ============================================================================

function round(value: number): number {
	return Math.round(value * 100) / 100;
}

function screenX(x: number): number {
	return round(((x - MIN) / (MAX - MIN)) * CURVE_DRAWING_SIZE);
}

function screenY(y: number): number {
	return round(((MAX - y) / (MAX - MIN)) * CURVE_DRAWING_SIZE);
}

/** Les morceaux du tracé, chacun « x,y x,y … » pour une `<polyline>`. */
export function curveDrawing(curve: Curve): string[] {
	const pieces: string[][] = [];
	let current: string[] = [];
	for (let i = 0; i <= STEPS; i++) {
		const x = MIN + ((MAX - MIN) * i) / STEPS;
		const y = evaluateCurve(curve, x);
		if (Number.isNaN(y) || Math.abs(y) > FAR) {
			if (current.length > 1) pieces.push(current);
			current = [];
			continue;
		}
		current.push(`${screenX(x)},${screenY(y)}`);
	}
	if (current.length > 1) pieces.push(current);
	return pieces.map((piece) => piece.join(' '));
}

/** Le quadrillage (une ligne par unité, sans les bords ni les axes) et les deux axes. */
export function curveGridLines(): { grid: Segment[]; axes: Segment[] } {
	const grid: Segment[] = [];
	for (let u = MIN + 1; u < MAX; u++) {
		if (u === 0) continue;
		grid.push({ x1: screenX(u), y1: 0, x2: screenX(u), y2: CURVE_DRAWING_SIZE });
		grid.push({ x1: 0, y1: screenY(u), x2: CURVE_DRAWING_SIZE, y2: screenY(u) });
	}
	const axes: Segment[] = [
		{ x1: screenX(0), y1: 0, x2: screenX(0), y2: CURVE_DRAWING_SIZE },
		{ x1: 0, y1: screenY(0), x2: CURVE_DRAWING_SIZE, y2: screenY(0) }
	];
	return { grid, axes };
}
