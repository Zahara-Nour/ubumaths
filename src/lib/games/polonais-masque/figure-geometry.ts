/**
 * Le Polonais masqué : les propriétés d'une figure plane, CALCULÉES depuis ses sommets
 * (pack des figures, lot 5 du journal docs/archive/wip/qui-est-ce-progress.md). Le catalogue ne déclare
 * aucune réponse : tout se lit sur les coordonnées, avec une tolérance pour les figures
 * régulières (sommets non entiers).
 */

// ============================================================================
// Types
// ============================================================================

export type Point = readonly [number, number];

export interface FigureProperties {
	sides: number;
	/** Nombre d'angles droits saillants (le coin rentrant d'une équerre ne compte pas). */
	rightAngles: number;
	/** Au moins un angle droit. */
	rightAngle: boolean;
	allSidesEqual: boolean;
	/** Au moins deux côtés de même longueur. */
	twoSidesEqual: boolean;
	/** Au moins deux côtés parallèles. */
	parallelSides: boolean;
	/** Nombre d'axes de symétrie. */
	axes: number;
	/** Quadrilatère à quatre angles droits (un carré en est un). */
	rectangle: boolean;
	/** Quadrilatère à quatre côtés de même longueur (un carré en est un). */
	rhombus: boolean;
}

// ============================================================================
// Constantes
// ============================================================================

const EPSILON = 1e-9;

// ============================================================================
// Fonctions
// ============================================================================

function near(a: number, b: number): boolean {
	return Math.abs(a - b) < EPSILON * Math.max(1, Math.abs(a), Math.abs(b));
}

function samePoint(p: Point, q: Point): boolean {
	return near(p[0], q[0]) && near(p[1], q[1]);
}

function edge(points: readonly Point[], i: number): Point {
	const p = points[i];
	const q = points[(i + 1) % points.length];
	return [q[0] - p[0], q[1] - p[1]];
}

function length([x, y]: Point): number {
	return Math.hypot(x, y);
}

function cross(u: Point, v: Point): number {
	return u[0] * v[1] - u[1] * v[0];
}

function dot(u: Point, v: Point): number {
	return u[0] * v[0] + u[1] * v[1];
}

/** Les longueurs des côtés, le côté i allant du sommet i au sommet i + 1. */
export function sideLengths(points: readonly Point[]): number[] {
	return points.map((_, i) => length(edge(points, i)));
}

/**
 * Le codage des côtés égaux (D30) : pour chaque côté, son nombre de traits. Les côtés de même
 * longueur portent le même nombre ; la première famille rencontrée en a 1, la suivante 2… Un
 * côté qu'aucun autre n'égale n'en a pas (0).
 */
export function sideMarks(points: readonly Point[]): number[] {
	const lengths = sideLengths(points);
	const families: number[] = [];
	return lengths.map((l, i) => {
		const twins = lengths.filter((m) => near(l, m)).length;
		if (twins < 2) return 0;
		const family = families.findIndex((f) => near(f, l));
		if (family >= 0) return family + 1;
		families.push(lengths[i]);
		return families.length;
	});
}

/** Aire orientée (positive si les sommets tournent dans le sens direct). */
function signedArea(points: readonly Point[]): number {
	return points.reduce((sum, p, i) => sum + cross(p, points[(i + 1) % points.length]), 0) / 2;
}

/**
 * Les sommets où l'angle est droit ET saillant : un coin rentrant à 270° (équerre, croix) a des
 * côtés perpendiculaires mais n'est pas un angle droit de la figure.
 */
export function rightAngleVertices(points: readonly Point[]): number[] {
	const n = points.length;
	const orientation = Math.sign(signedArea(points));
	return points
		.map((_, i) => i)
		.filter((i) => {
			const before = edge(points, (i - 1 + n) % n);
			const after = edge(points, i);
			const perpendicular = Math.abs(dot(before, after)) < EPSILON * length(before) * length(after);
			return perpendicular && Math.sign(cross(before, after)) === orientation;
		});
}

function hasParallelSides(points: readonly Point[]): boolean {
	const n = points.length;
	for (let i = 0; i < n; i++)
		for (let j = i + 1; j < n; j++) {
			const u = edge(points, i);
			const v = edge(points, j);
			if (Math.abs(cross(u, v)) < EPSILON * length(u) * length(v)) return true;
		}
	return false;
}

/** Le symétrique de p par rapport à la droite (a, b). */
function reflect(p: Point, a: Point, b: Point): Point {
	const d: Point = [b[0] - a[0], b[1] - a[1]];
	const t = dot([p[0] - a[0], p[1] - a[1]], d) / dot(d, d);
	const foot: Point = [a[0] + t * d[0], a[1] + t * d[1]];
	return [2 * foot[0] - p[0], 2 * foot[1] - p[1]];
}

/**
 * Le nombre d'axes de symétrie. Une symétrie axiale d'un polygone renverse l'ordre des sommets :
 * elle envoie le sommet i sur le sommet k − i, pour un k. Pour chaque k, l'axe passerait par les
 * milieux de [sommet i ; sommet k − i] ; on vérifie que la symétrie par cette droite marche.
 */
export function symmetryAxes(points: readonly Point[]): number {
	const n = points.length;
	let axes = 0;
	for (let k = 0; k < n; k++) {
		const partner = (i: number) => (((k - i) % n) + n) % n;
		const middles = points.map((p, i): Point => {
			const q = points[partner(i)];
			return [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2];
		});
		// les deux milieux les plus éloignés portent l'axe
		let a = middles[0];
		let b = middles[0];
		let best = 0;
		for (const m of middles)
			for (const m2 of middles) {
				const d = length([m2[0] - m[0], m2[1] - m[1]]);
				if (d > best) [a, b, best] = [m, m2, d];
			}
		if (best < EPSILON) continue;
		if (points.every((p, i) => samePoint(reflect(p, a, b), points[partner(i)]))) axes++;
	}
	return axes;
}

export function figureProperties(points: readonly Point[]): FigureProperties {
	const sides = points.length;
	const lengths = sideLengths(points);
	const rights = rightAngleVertices(points).length;
	const allSidesEqual = lengths.every((l) => near(l, lengths[0]));
	const twoSidesEqual = lengths.some((l, i) => lengths.some((m, j) => j > i && near(l, m)));
	return {
		sides,
		rightAngles: rights,
		rightAngle: rights > 0,
		allSidesEqual,
		twoSidesEqual,
		parallelSides: hasParallelSides(points),
		axes: symmetryAxes(points),
		rectangle: sides === 4 && rights === 4,
		rhombus: sides === 4 && allSidesEqual
	};
}
