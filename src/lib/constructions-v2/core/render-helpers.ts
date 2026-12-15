/**
 * Render helpers — pure functions for partial rendering of animated elements.
 *
 * These combine svg-primitives coordinate logic with animator.ts interpolation
 * to render segments/arcs/circles at a given draw progress.
 *
 * We replicate minimal coordinate math from svg-primitives.ts here because
 * that module doesn't support progress parameters and is shared by the whole app.
 */

import type { Figure } from '#lib/geometry-core/graph/figure.ts';
import type { CoordinateTransformer } from '#lib/geometry-core/viewport/viewport.ts';
import { geoToNumber } from '#lib/geometry-core/compute/to-number.ts';
import type { ScalarParam } from '#lib/geometry-core/types/geo-value.ts';
import { isScalarRef, isInfinityParam } from '#lib/geometry-core/types/geo-value.ts';
import {
	isSegment,
	isVectorByPoints,
	isArcByAngles,
	isArcByPoints,
	isCircleByRadius,
	isCircleByPoint,
	type GeoCircleByRadius,
	type GeoCircleByPoint
} from '#lib/geometry-core/types/elements.ts';
// Style ÉCRAN : les couleurs nommées suivent le thème (lot 2, figures interactives)
import {
	resolveScreenStyle,
	type GeoStyleResolved
} from '#lib/geometry-core/rendering/svg-primitives.ts';
import { partialSegment, type Point2D } from './animator';
import type { DrawAnimationState, InstrumentPose, InstrumentState, InstrumentType } from '../types';
import { COMPASS_CLOSED_OPENING } from '../constants';

/**
 * Resolve a `ScalarParam` (GeoValue or `{scalarRef: id}`) to a number.
 * Choreographies (Phase 4+) route element fields like radius/startAngle/
 * endAngle through reactive scalars stored as `scalarRef`, so progressive
 * rendering needs to look them up in the figure rather than calling
 * `geoToNumber` directly (which would fail on the scalarRef shape).
 */
function scalarParamToNumber(param: ScalarParam, figure: Figure): number {
	if (isScalarRef(param)) {
		return figure.getScalarValue(param.scalarRef) ?? 0;
	}
	if (isInfinityParam(param)) {
		return param.infinity === '+' ? Infinity : -Infinity;
	}
	return geoToNumber(param);
}

// =============================================================================
// Partial segment
// =============================================================================

export interface PartialLineSVG {
	x1: number;
	y1: number;
	x2: number;
	y2: number;
	style: GeoStyleResolved;
}

export function partialSegmentSVG(
	id: string,
	figure: Figure,
	transformer: CoordinateTransformer,
	progress: number
): PartialLineSVG | null {
	const el = figure.getElementById(id);
	if (!el || (!isSegment(el) && !isVectorByPoints(el))) return null;

	const p1 = figure.getPosition(el.startId);
	const p2 = figure.getPosition(el.endId);
	if (!p1 || !p2) return null;

	const sv1 = transformer.mathToSvg(geoToNumber(p1.x), geoToNumber(p1.y));
	const sv2 = transformer.mathToSvg(geoToNumber(p2.x), geoToNumber(p2.y));
	const tip = partialSegment(sv1, sv2, progress);
	const style = resolveScreenStyle(el, figure.defaults);

	return { x1: sv1.x, y1: sv1.y, x2: tip.x, y2: tip.y, style };
}

// =============================================================================
// Partial arc (by angles or by points)
// =============================================================================

export interface PartialArcSVG {
	path: string;
	style: GeoStyleResolved;
}

export function partialArcSVGPath(
	id: string,
	figure: Figure,
	transformer: CoordinateTransformer,
	progress: number
): PartialArcSVG | null {
	const el = figure.getElementById(id);
	if (!el) return null;

	if (isArcByAngles(el)) {
		const center = figure.getPosition(el.centerId);
		if (!center) return null;
		const cx = geoToNumber(center.x);
		const cy = geoToNumber(center.y);
		const r = scalarParamToNumber(el.radius, figure);
		const startAngle = scalarParamToNumber(el.startAngle, figure);
		const endAngle = scalarParamToNumber(el.endAngle, figure);
		const partialEnd = startAngle + (endAngle - startAngle) * Math.max(0, Math.min(1, progress));
		const path = buildArcPath(cx, cy, r, startAngle, partialEnd, transformer);
		if (!path) return null;
		return { path, style: resolveScreenStyle(el, figure.defaults) };
	}

	if (isArcByPoints(el)) {
		const startPos = figure.getPosition(el.startId);
		const centerPos = figure.getPosition(el.centerId);
		const endPos = figure.getPosition(el.endId);
		if (!startPos || !centerPos || !endPos) return null;
		const cx = geoToNumber(centerPos.x);
		const cy = geoToNumber(centerPos.y);
		const sx = geoToNumber(startPos.x);
		const sy = geoToNumber(startPos.y);
		const ex = geoToNumber(endPos.x);
		const ey = geoToNumber(endPos.y);
		const r = Math.sqrt((sx - cx) ** 2 + (sy - cy) ** 2);
		const startAngle = Math.atan2(sy - cy, sx - cx);
		const endAngle = Math.atan2(ey - cy, ex - cx);
		const partialEnd = startAngle + (endAngle - startAngle) * Math.max(0, Math.min(1, progress));
		const path = buildArcPath(cx, cy, r, startAngle, partialEnd, transformer);
		if (!path) return null;
		return { path, style: resolveScreenStyle(el, figure.defaults) };
	}

	return null;
}

// =============================================================================
// Partial circle
// =============================================================================

export function partialCircleSVGPath(
	id: string,
	figure: Figure,
	transformer: CoordinateTransformer,
	progress: number
): PartialArcSVG | null {
	const el = figure.getElementById(id);
	if (!el) return null;

	let cx: number,
		cy: number,
		r: number,
		startAngle = 0;

	if (isCircleByRadius(el)) {
		const center = figure.getPosition(el.centerId);
		if (!center) return null;
		cx = geoToNumber(center.x);
		cy = geoToNumber(center.y);
		r = scalarParamToNumber(el.radius, figure);
	} else if (isCircleByPoint(el)) {
		const center = figure.getPosition(el.centerId);
		const edge = figure.getPosition(el.edgePointId);
		if (!center || !edge) return null;
		cx = geoToNumber(center.x);
		cy = geoToNumber(center.y);
		const dx = geoToNumber(edge.x) - cx;
		const dy = geoToNumber(edge.y) - cy;
		r = Math.sqrt(dx * dx + dy * dy);
		startAngle = Math.atan2(dy, dx);
	} else {
		return null;
	}

	const sweep = 2 * Math.PI * Math.max(0, Math.min(1, progress));
	if (sweep < 1e-6) return null;
	const path = buildArcPath(cx, cy, r, startAngle, startAngle + sweep, transformer);
	if (!path) return null;
	return { path, style: resolveScreenStyle(el, figure.defaults) };
}

// =============================================================================
// Drawing tip position (for pencil tracking)
// =============================================================================

/**
 * Returns the SVG position of the "drawing tip" — where the pencil should be.
 * Looks at the first animating element and returns its current endpoint.
 */
export function drawingTipPosition(
	animatingIds: Set<string>,
	figure: Figure,
	transformer: CoordinateTransformer,
	progress: number
): Point2D | null {
	for (const id of animatingIds) {
		const el = figure.getElementById(id);
		if (!el) continue;

		if (isSegment(el) || isVectorByPoints(el)) {
			const p1 = figure.getPosition(el.startId);
			const p2 = figure.getPosition(el.endId);
			if (!p1 || !p2) continue;
			const sv1 = transformer.mathToSvg(geoToNumber(p1.x), geoToNumber(p1.y));
			const sv2 = transformer.mathToSvg(geoToNumber(p2.x), geoToNumber(p2.y));
			return partialSegment(sv1, sv2, progress);
		}

		if (isArcByAngles(el)) {
			const center = figure.getPosition(el.centerId);
			if (!center) continue;
			const cx = geoToNumber(center.x);
			const cy = geoToNumber(center.y);
			const r = scalarParamToNumber(el.radius, figure);
			const startAngle = scalarParamToNumber(el.startAngle, figure);
			const endAngle = scalarParamToNumber(el.endAngle, figure);
			const angle = startAngle + (endAngle - startAngle) * Math.max(0, Math.min(1, progress));
			return transformer.mathToSvg(cx + r * Math.cos(angle), cy + r * Math.sin(angle));
		}

		if (isArcByPoints(el)) {
			const startPos = figure.getPosition(el.startId);
			const centerPos = figure.getPosition(el.centerId);
			const endPos = figure.getPosition(el.endId);
			if (!startPos || !centerPos || !endPos) continue;
			const cx = geoToNumber(centerPos.x);
			const cy = geoToNumber(centerPos.y);
			const sx = geoToNumber(startPos.x);
			const sy = geoToNumber(startPos.y);
			const ex = geoToNumber(endPos.x);
			const ey = geoToNumber(endPos.y);
			const r = Math.sqrt((sx - cx) ** 2 + (sy - cy) ** 2);
			const startAngle = Math.atan2(sy - cy, sx - cx);
			const endAngle = Math.atan2(ey - cy, ex - cx);
			const angle = startAngle + (endAngle - startAngle) * Math.max(0, Math.min(1, progress));
			return transformer.mathToSvg(cx + r * Math.cos(angle), cy + r * Math.sin(angle));
		}

		if (isCircleByRadius(el) || isCircleByPoint(el)) {
			const tip = circleTipPosition(el, figure, progress);
			if (tip) return transformer.mathToSvg(tip.x, tip.y);
		}
	}
	return null;
}

// =============================================================================
// Internal: circle tip position (for pencil tracking)
// =============================================================================

function circleTipPosition(
	el: GeoCircleByRadius | GeoCircleByPoint,
	figure: Figure,
	progress: number
): { x: number; y: number } | null {
	let cx: number,
		cy: number,
		r: number,
		startAngle = 0;
	if (isCircleByRadius(el)) {
		const center = figure.getPosition(el.centerId);
		if (!center) return null;
		cx = geoToNumber(center.x);
		cy = geoToNumber(center.y);
		r = scalarParamToNumber(el.radius, figure);
	} else {
		const center = figure.getPosition(el.centerId);
		const edge = figure.getPosition(el.edgePointId);
		if (!center || !edge) return null;
		cx = geoToNumber(center.x);
		cy = geoToNumber(center.y);
		const dx = geoToNumber(edge.x) - cx;
		const dy = geoToNumber(edge.y) - cy;
		r = Math.sqrt(dx * dx + dy * dy);
		startAngle = Math.atan2(dy, dx);
	}
	const angle = startAngle + 2 * Math.PI * Math.max(0, Math.min(1, progress));
	return { x: cx + r * Math.cos(angle), y: cy + r * Math.sin(angle) };
}

// =============================================================================
// Compass rotation angle during draw phase
// =============================================================================

/**
 * Returns the compass rotation delta (in degrees, SVG convention) for the
 * current draw progress. This is the angle swept SINCE the start of drawing,
 * not the absolute angle. The initial compass orientation (startAngle) is
 * already handled by the instrument positioning.
 */
export function compassDrawAngle(
	animatingIds: Set<string>,
	figure: Figure,
	progress: number
): number {
	for (const id of animatingIds) {
		const el = figure.getElementById(id);
		if (!el) continue;

		if (isArcByAngles(el)) {
			const startAngle = scalarParamToNumber(el.startAngle, figure);
			const endAngle = scalarParamToNumber(el.endAngle, figure);
			const sweep = (endAngle - startAngle) * Math.max(0, Math.min(1, progress));
			return -sweep * (180 / Math.PI);
		}

		if (isArcByPoints(el)) {
			const startPos = figure.getPosition(el.startId);
			const centerPos = figure.getPosition(el.centerId);
			const endPos = figure.getPosition(el.endId);
			if (!startPos || !centerPos || !endPos) continue;
			const cx = geoToNumber(centerPos.x);
			const cy = geoToNumber(centerPos.y);
			const startAngle = Math.atan2(geoToNumber(startPos.y) - cy, geoToNumber(startPos.x) - cx);
			const endAngle = Math.atan2(geoToNumber(endPos.y) - cy, geoToNumber(endPos.x) - cx);
			const sweep = (endAngle - startAngle) * Math.max(0, Math.min(1, progress));
			return -sweep * (180 / Math.PI);
		}

		if (isCircleByRadius(el) || isCircleByPoint(el)) {
			const sweep = 2 * Math.PI * Math.max(0, Math.min(1, progress));
			return -sweep * (180 / Math.PI);
		}
	}
	return 0;
}

// =============================================================================
// Internal: build SVG arc path (replicated from svg-primitives.ts)
// =============================================================================

function buildArcPath(
	cx: number,
	cy: number,
	r: number,
	startAngle: number,
	endAngle: number,
	transformer: CoordinateTransformer
): string | null {
	if (r < 1e-10) return null;

	const sx = cx + r * Math.cos(startAngle);
	const sy = cy + r * Math.sin(startAngle);
	const ex = cx + r * Math.cos(endAngle);
	const ey = cy + r * Math.sin(endAngle);

	const svgStart = transformer.mathToSvg(sx, sy);
	const svgEnd = transformer.mathToSvg(ex, ey);
	const rPx = r * transformer.scaleX;

	let sweep = endAngle - startAngle;
	while (sweep < 0) sweep += 2 * Math.PI;
	while (sweep >= 2 * Math.PI) sweep -= 2 * Math.PI;

	const largeArc = sweep > Math.PI ? 1 : 0;
	// In SVG, y is inverted: counterclockwise in math = clockwise in SVG = sweep-flag 0
	const sweepFlag = 0;

	return `M ${svgStart.x} ${svgStart.y} A ${rPx} ${rPx} 0 ${largeArc} ${sweepFlag} ${svgEnd.x} ${svgEnd.y}`;
}

// =============================================================================
// Instruments affichés
// =============================================================================

/**
 * Instruments que le canevas affiche. Une fois l'étape finie, les instruments
 * montrés automatiquement restent affichés (et ceux laissés en place pendant
 * une directive aussi) ; ils disparaissent à la fin de toute la construction.
 * Pendant le déplacement d'un autre instrument (règle, équerre), le crayon qui
 * trace ensuite reste caché jusqu'au début du tracé ; le crayon qui se déplace
 * lui-même (repère d'une graduation, `milieu @mesure`) reste visible.
 *
 * @param drawProgress Avancement du tracé dans l'étape (0 pendant le déplacement).
 */
export function visibleInstruments(
	states: Iterable<InstrumentState>,
	animation:
		| Pick<
				DrawAnimationState,
				| 'drawProgress'
				| 'autoInstruments'
				| 'instrumentMoves'
				| 'heldInstruments'
				| 'constructionFinished'
		  >
		| undefined,
	drawProgress: number
): InstrumentState[] {
	const all = [...states].filter((s) => s.visible);
	if (!animation) return all;
	if (animation.constructionFinished) {
		return all.filter(
			(s) => !animation.autoInstruments.has(s.type) && !animation.heldInstruments.has(s.type)
		);
	}
	if (
		drawProgress <= 0 &&
		animation.autoInstruments.has('pencil') &&
		!animation.instrumentMoves.has('pencil')
	) {
		return all.filter((s) => s.type !== 'pencil');
	}
	return all;
}

/**
 * Pose de fin de geste d'un instrument automatique, une fois l'étape finie
 * (crayon au bout du trait, compas à la fin de l'arc) ; `null` pendant le
 * geste ou pour un instrument qui ne bouge pas en traçant.
 */
export function instrumentEndPose(
	type: InstrumentType,
	animation:
		Pick<DrawAnimationState, 'drawProgress' | 'autoInstruments' | 'instrumentEndPoses'> | undefined
): InstrumentPose | null {
	if (!animation || animation.drawProgress < 1 || !animation.autoInstruments.has(type)) {
		return null;
	}
	return animation.instrumentEndPoses.get(type) ?? null;
}

/**
 * Avancement du fondu d'un point ou d'une droite (0 → 1). Un fondu de
 * sous-étape (`point-fade-in`, `line-fade-in`) se joue sur [0, `drawPhaseEnd`]
 * puis l'élément reste en place pendant la pause de lecture ; une étape sans
 * phases de fondu (`drawPhaseEnd` = 1, ou geste d'instrument) garde
 * l'avancement brut du pas.
 */
export function fadeInProgress(
	stepProgress: number,
	phases: Pick<DrawAnimationState, 'movePhaseEnd' | 'drawPhaseStart' | 'drawPhaseEnd'>
): number {
	const isFade = phases.movePhaseEnd === 0 && phases.drawPhaseStart === 0;
	if (!isFade || phases.drawPhaseEnd <= 0 || phases.drawPhaseEnd >= 1) return stepProgress;
	return Math.min(1, stepProgress / phases.drawPhaseEnd);
}

/**
 * Écartement du compas pendant son déplacement (unités math), de l'écartement
 * précédent à l'écartement voulu. Première utilisation (`previous` = 0) : il part
 * presque fermé (`COMPASS_CLOSED_OPENING`), pour qu'on le voie s'ouvrir.
 */
export function compassOpening(previous: number, current: number, moveProgress: number): number {
	if (moveProgress >= 1) return current;
	const from = previous > 0 ? previous : Math.min(COMPASS_CLOSED_OPENING, current);
	return from + (current - from) * moveProgress;
}
