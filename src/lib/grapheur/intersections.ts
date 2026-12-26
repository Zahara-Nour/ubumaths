/**
 * Intersections between plotted curves.
 *
 * La recherche est une question au registre des commandes (PR C10b-1 de
 * `registre-reference`) : `.solve f = g dans ]xMin ; xMax[`, la même ligne
 * qu'un élève, dont les points rangés donnent abscisse et ordonnée, exactes
 * quand elles existent (`registry-questions.ts`). Ce module ne garde que la
 * colle du grapheur : les paires de courbes visibles, ce qui tombe dans la
 * fenêtre, les points qui se superposent.
 *
 * It used to carry its own sweep-and-bisect implementation. That one could only
 * see a sign change, so a tangency was found by luck — when its abscissa
 * happened to fall on one of the 200 sample points — and missed otherwise.
 *
 * @module grapheur/intersections
 */

import type { Point, Viewport } from './types';
import type { AnalysisInput } from './analysis';
import { isInsideRestriction } from './restriction';
import { solvedPoints } from './registry-questions';
import type { MathNode } from '#lib/mathAST/types.ts';

// =============================================================================
// Types
// =============================================================================

/** Un point de croisement, avec ses coordonnées exactes quand le registre les a. */
export interface IntersectionPoint extends Point {
	/** L'abscisse exacte (`\sqrt{2}`) ; absente quand elle n'est qu'approchée. */
	readonly exactX?: MathNode;
	/** L'ordonnée exacte ; absente quand elle n'est qu'approchée. */
	readonly exactY?: MathNode;
}

/** One intersection point, and the two curves that meet there. */
export interface IntersectionResult {
	readonly point: Point;
	readonly functionIds: readonly [string, string];
	/** L'abscisse exacte, quand le registre l'a trouvée exactement. */
	readonly exactX?: MathNode;
	/** L'ordonnée exacte, quand le registre l'a trouvée exactement. */
	readonly exactY?: MathNode;
}

// =============================================================================
// Constants
// =============================================================================

/** Default distance below which two intersection points are considered one. */
const DEFAULT_DEDUP_TOLERANCE = 0.001;

/** Fenêtres gardées par paire avant que son cache ne soit vidé. */
const MAX_WINDOWS_PER_PAIR = 200;

// =============================================================================
// Cache
// =============================================================================

/**
 * Intersections, par paire d'expressions puis par fenêtre.
 *
 * Les points de croisement ne dépendent que des deux expressions et de la
 * fenêtre. Or deux composants les redemandent (points d'intersection, survol)
 * à chaque changement de la liste des courbes ou de la fenêtre : sans cache,
 * le calcul de toutes les paires se faisait deux fois, et ajouter une courbe
 * recalculait aussi les paires anciennes.
 *
 * Les valeurs des paramètres n'ont pas besoin de clé : `bindParameters` rend
 * un nœud distinct par jeu de valeurs (même raisonnement que `analyzeCached`).
 * La restriction de chaque courbe est appliquée APRÈS, par l'appelant.
 */
const intersectionCache = new WeakMap<
	MathNode,
	WeakMap<MathNode, Map<string, readonly IntersectionPoint[]>>
>();

function viewportKey(viewport: Viewport): string {
	return `${viewport.xMin},${viewport.xMax},${viewport.yMin},${viewport.yMax}`;
}

// =============================================================================
// Core
// =============================================================================

/**
 * Find where two curves meet inside the viewport.
 *
 * Asks the registry `f₁(x) = f₂(x)` on the window. A curve whose expression
 * could not be compiled carries no AST and yields no intersection.
 *
 * @param f1 - First curve
 * @param f2 - Second curve
 * @param viewport - Bounds; a point outside them is dropped, in x as in y
 * @returns The intersection points, ascending in x
 */
export function findIntersections(
	f1: AnalysisInput,
	f2: AnalysisInput,
	viewport: Viewport
): readonly IntersectionPoint[] {
	if (!f1.ast || !f2.ast) return [];

	const first = f1.ast.expression;
	const second = f2.ast.expression;
	const key = viewportKey(viewport);

	let bySecond = intersectionCache.get(first);
	if (!bySecond) {
		bySecond = new WeakMap();
		intersectionCache.set(first, bySecond);
	}
	let byWindow = bySecond.get(second);
	if (!byWindow) {
		byWindow = new Map();
		bySecond.set(second, byWindow);
	}

	const cached = byWindow.get(key);
	if (cached) return cached;

	// Un panoramique crée une clé par fenêtre traversée : on repart à zéro
	// plutôt que de laisser la carte enfler sans fin.
	if (byWindow.size >= MAX_WINDOWS_PER_PAIR) byWindow.clear();

	const points = computeIntersections(first, second, viewport);
	byWindow.set(key, points);
	return points;
}

/** Le calcul lui-même, sans cache : la question au registre, dans la fenêtre. */
function computeIntersections(
	first: MathNode,
	second: MathNode,
	viewport: Viewport
): readonly IntersectionPoint[] {
	return solvedPoints(first, second, viewport).filter(
		(point) => Number.isFinite(point.y) && point.y >= viewport.yMin && point.y <= viewport.yMax
	);
}

/**
 * Find the intersections of every pair among the given curves.
 *
 * @param functions - The curves to cross, built by `toAnalysisInputs()`
 * @param viewport - Current viewport bounds
 * @returns One result per intersection found, unordered
 */
export function findAllIntersections(
	functions: readonly AnalysisInput[],
	viewport: Viewport
): IntersectionResult[] {
	const results: IntersectionResult[] = [];

	for (let i = 0; i < functions.length; i++) {
		for (let j = i + 1; j < functions.length; j++) {
			const f1 = functions[i];
			const f2 = functions[j];

			for (const point of findIntersections(f1, f2, viewport)) {
				// Un croisement hors de l'ensemble d'une des courbes n'est pas tracé.
				if (!isInsideRestriction(f1.restriction, point.x)) continue;
				if (!isInsideRestriction(f2.restriction, point.x)) continue;
				results.push({
					point: { x: point.x, y: point.y },
					functionIds: [f1.id, f2.id] as const,
					...(point.exactX && { exactX: point.exactX }),
					...(point.exactY && { exactY: point.exactY })
				});
			}
		}
	}

	return results;
}

// =============================================================================
// Deduplication
// =============================================================================

/**
 * Drop intersection points that sit within `tolerance` of one already kept.
 *
 * Three curves meeting at one place produce three results for the same visual
 * point; only the first is kept.
 *
 * @param intersections - Results to filter
 * @param tolerance - Minimum distance between two distinct points
 * @returns The kept results, in their original order
 */
export function deduplicateIntersections(
	intersections: readonly IntersectionResult[],
	tolerance: number = DEFAULT_DEDUP_TOLERANCE
): IntersectionResult[] {
	const result: IntersectionResult[] = [];

	for (const intersection of intersections) {
		const isDuplicate = result.some(
			(existing) =>
				Math.abs(existing.point.x - intersection.point.x) < tolerance &&
				Math.abs(existing.point.y - intersection.point.y) < tolerance
		);

		if (!isDuplicate) result.push(intersection);
	}

	return result;
}
