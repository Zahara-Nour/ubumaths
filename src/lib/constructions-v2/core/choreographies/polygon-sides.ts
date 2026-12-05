/**
 * Côtés d'un polygone tracés à la règle, un après l'autre.
 *
 * Partagé par le tracé d'un polygone sans chorégraphie (D28 : `polygone(A,
 * B, C, D)` → AB, BC, CD, DA) et par la fin de `triangle_equilateral
 * @euclide` (D27 : [AB], [AC], [BC]).
 *
 * Chaque côté est un segment d'appui caché (même trait que le polygone),
 * révélé et tracé par une sous-étape `ruler-trace` : règle posée sur le
 * premier sommet, tournée vers le second, crayon qui suit. Le polygone est
 * caché pendant les premiers côtés ; la dernière sous-étape le révèle
 * (`animateDrawableIds`) : la toile le masque jusqu'à la fin du tracé du
 * dernier côté, puis il apparaît entier. Les segments d'appui vont en
 * `hiddenSupport` (cachés au pas suivant, quel que soit le mode).
 *
 * Un côté déjà tracé avant (segment visible entre ces deux sommets, dans un
 * sens ou dans l'autre) est sauté.
 */

import type { Figure } from '#lib/geometry-core/graph/figure.ts';
import type { GeoStyle } from '#lib/geometry-core/types/elements.ts';
import { isPolygon, isSegment } from '#lib/geometry-core/types/elements.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import type { SubStep } from './types';

/** Un côté à tracer : du sommet `fromId` au sommet `toId`. */
export interface PolygonSide {
	readonly fromId: string;
	readonly toId: string;
	/** Consigne affichée pendant le tracé de ce côté (aucune par défaut). */
	readonly instruction?: string;
}

export interface PolygonSideTraces {
	readonly subSteps: SubStep[];
	/** Segments d'appui créés (à classer en `hiddenSupport`). */
	readonly segmentIds: string[];
}

/** Un segment visible joint déjà `a` et `b` (dans un sens ou dans l'autre). */
export function isSideTraced(figure: Figure, a: string, b: string): boolean {
	return figure
		.getAllElements()
		.some(
			(el) =>
				isSegment(el) &&
				el.visible !== false &&
				((el.startId === a && el.endId === b) || (el.startId === b && el.endId === a))
		);
}

/** Côtés d'un polygone dans l'ordre de ses sommets : AB, BC, …, dernier → premier. */
export function polygonSides(figure: Figure, polygonId: string): PolygonSide[] {
	const el = figure.getElementById(polygonId);
	if (!el || !isPolygon(el)) return [];
	const v = el.dependsOn;
	return v.map((fromId, i) => ({ fromId, toId: v[(i + 1) % v.length] }));
}

/** Trait du polygone repris par les segments d'appui (pas le remplissage). */
function strokeStyle(style: GeoStyle | undefined): GeoStyle | undefined {
	if (!style) return undefined;
	const { color, opacity, strokeWidth, dash } = style;
	const stroke: GeoStyle = {
		...(color !== undefined ? { color } : {}),
		...(opacity !== undefined ? { opacity } : {}),
		...(strokeWidth !== undefined ? { strokeWidth } : {}),
		...(dash !== undefined ? { dash } : {})
	};
	return Object.keys(stroke).length > 0 ? stroke : undefined;
}

/**
 * Crée les segments d'appui et les sous-étapes `ruler-trace` des côtés
 * `sides` du polygone `polygonId` (côtés déjà tracés sautés). Rien à tracer
 * → aucune sous-étape, le polygone n'est pas touché.
 */
export function buildPolygonSideTraces(
	figure: Figure,
	polygonId: string,
	sides: readonly PolygonSide[]
): PolygonSideTraces {
	const polygon = figure.getElementById(polygonId);
	if (!polygon) return { subSteps: [], segmentIds: [] };
	const toDraw = sides.filter((s) => !isSideTraced(figure, s.fromId, s.toId));
	const subSteps: SubStep[] = [];
	const segmentIds: string[] = [];
	for (const side of toDraw) {
		const p1 = figure.getPosition(side.fromId);
		const p2 = figure.getPosition(side.toId);
		if (!p1 || !p2) continue;
		const x1 = geoToNumber(p1.x);
		const y1 = geoToNumber(p1.y);
		const x2 = geoToNumber(p2.x);
		const y2 = geoToNumber(p2.y);
		const seg = figure.createSegment(side.fromId, side.toId, {
			color: polygon.color,
			style: strokeStyle(polygon.style)
		});
		figure.hideElement(seg);
		segmentIds.push(seg);
		subSteps.push({
			kind: 'ruler-trace',
			instrument: 'ruler',
			secondaryInstrument: 'pencil',
			instrumentTarget: {
				x: x1,
				y: y1,
				rotation: (Math.atan2(y2 - y1, x2 - x1) * 180) / Math.PI
			},
			geometricDistance: Math.hypot(x2 - x1, y2 - y1),
			animateDrawableIds: [seg],
			animatePointIds: [],
			animateLineIds: [],
			...(side.instruction ? { instruction: side.instruction } : {})
		});
	}
	if (subSteps.length === 0) return { subSteps, segmentIds };
	// Polygone caché jusqu'au dernier côté, puis révélé par la toile à la fin
	// de son tracé (le segment d'appui reste en tête : crayon et règle le suivent).
	figure.hideElement(polygonId);
	const last = subSteps[subSteps.length - 1];
	subSteps[subSteps.length - 1] = {
		...last,
		animateDrawableIds: [...last.animateDrawableIds, polygonId]
	};
	return { subSteps, segmentIds };
}
