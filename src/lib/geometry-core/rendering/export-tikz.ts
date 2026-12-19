/**
 * Export a Figure to TikZ (LaTeX) code.
 *
 * Produces a self-contained \begin{tikzpicture}...\end{tikzpicture} block.
 * Coordinates are in math units (not pixels).
 */

import type { Figure } from '../graph/figure';
import { conicPointFromParam } from '../graph/conic-helpers';
import type { Viewport } from '../viewport/types';
import type { GeoElement, ConicParams } from '../types/elements';
import { isPointElement, isVector, type GeoImage } from '../types/elements';
import { geoToNumber } from '../compute/to-number';
import { circumcircle } from '../geometry/circumcircle';
import { resolvePrintStyle, resolveStyle } from './svg-primitives';
import { computeAngleGeometry, projectAngleEndpoints } from './angle-geometry-shared';
import { extendLineToViewport, extendRayToViewport } from './viewport-clipping';

export interface TikZExportOptions {
	scale?: number;
	showGrid?: boolean;
	showAxes?: boolean;
	showLabels?: boolean;
	showMeasures?: boolean;
}

const MARK_RADIUS = 0.4; // math units for angle arc radius
const MARK_SPACING = 0.12; // spacing between multiple arcs
const RIGHT_ANGLE_SIZE = 0.3; // math units
const TICK_HALF = 0.15; // half-length of segment tick
const TICK_SPACING = 0.08; // spacing between ticks

function coord(x: number, y: number): string {
	const rx = Math.round(x * 1000) / 1000;
	const ry = Math.round(y * 1000) / 1000;
	return `(${rx}, ${ry})`;
}

function hexToTikZColor(hex: string): { name: string; def: string } {
	const r = parseInt(hex.slice(1, 3), 16);
	const g = parseInt(hex.slice(3, 5), 16);
	const b = parseInt(hex.slice(5, 7), 16);
	const name = `c${hex.slice(1)}`;
	const def = `\\definecolor{${name}}{RGB}{${r},${g},${b}}`;
	return { name, def };
}

function styleOptions(el: GeoElement, defaults?: Parameters<typeof resolveStyle>[1]): string {
	const sty = resolvePrintStyle(el, defaults);
	const opts: string[] = [];

	const { name } = hexToTikZColor(sty.color);
	opts.push(name);

	if (sty.strokeWidth >= 2.5) opts.push('very thick');
	else if (sty.strokeWidth >= 1.5) opts.push('thick');
	else if (sty.strokeWidth <= 0.5) opts.push('very thin');
	else if (sty.strokeWidth <= 0.8) opts.push('thin');

	if (sty.dash === 'dashed') opts.push('dashed');
	if (sty.dash === 'dotted') opts.push('dotted');

	if (sty.opacity < 1) opts.push(`opacity=${sty.opacity}`);

	return opts.join(', ');
}

export function exportToTikZ(
	figure: Figure,
	viewport: Viewport,
	options?: TikZExportOptions
): string {
	const scale = options?.scale ?? 1;
	const showGrid = options?.showGrid ?? false;
	const showAxes = options?.showAxes ?? false;
	const showLabels = options?.showLabels ?? true;
	const showMeasures = options?.showMeasures ?? true;

	const lines: string[] = [];
	const colorDefs = new Set<string>();
	const elements = figure.getAllElements();

	// Collect all colors used
	for (const el of elements) {
		if (!el.visible) continue;
		const sty = resolvePrintStyle(el, figure.defaults);
		const { def } = hexToTikZColor(sty.color);
		colorDefs.add(def);
		if (el.type === 'zone' && sty.fillColor) colorDefs.add(hexToTikZColor(sty.fillColor).def);
	}

	// Header
	const scaleOpt = scale !== 1 ? `[scale=${scale}]` : '';
	lines.push(`\\begin{tikzpicture}${scaleOpt}`);

	// Color definitions
	for (const def of colorDefs) {
		lines.push(`  ${def}`);
	}

	// Grid
	if (showGrid) {
		lines.push(
			`  \\draw[gray!30, very thin, step=1] ${coord(viewport.xMin, viewport.yMin)} grid ${coord(viewport.xMax, viewport.yMax)};`
		);
	}

	// Axes
	if (showAxes) {
		lines.push(`  \\draw[gray, ->] ${coord(viewport.xMin, 0)} -- ${coord(viewport.xMax, 0)};`);
		lines.push(`  \\draw[gray, ->] ${coord(0, viewport.yMin)} -- ${coord(0, viewport.yMax)};`);
	}

	// Pass 0: background images (couche="fond")
	for (const el of elements) {
		if (!el.visible || el.type !== 'image' || el.layer !== 'fond') continue;
		const tikz = imageToTikZ(el, figure);
		if (tikz) lines.push(tikz);
	}

	// Pass 0b: zones (`zone(...)`) — remplies, sans bord, sous les traits ;
	// les morceaux d'arcs en `arc[…]` natif de TikZ
	for (const el of elements) {
		if (!el.visible || el.type !== 'zone') continue;
		const contour = figure.getZoneContour(el.id);
		if (!contour) continue;
		const sty = resolvePrintStyle(el, figure.defaults);
		const fillName = hexToTikZColor(sty.fillColor ?? sty.color).name;
		const deg = (rad: number) => Math.round(((rad * 180) / Math.PI) * 100) / 100;
		const parts = [coord(contour.start.x, contour.start.y)];
		for (const piece of contour.pieces) {
			if (piece.kind === 'line') {
				parts.push(`-- ${coord(piece.to.x, piece.to.y)}`);
			} else {
				parts.push(
					`arc[start angle=${deg(piece.startAngle)}, delta angle=${deg(piece.sweep)}, radius=${Math.round(piece.r * 1000) / 1000}]`
				);
			}
		}
		const opacity = sty.opacity < 1 ? `, opacity=${sty.opacity}` : '';
		lines.push(
			`  \\fill[${fillName}, fill opacity=${sty.fillOpacity}${opacity}] ${parts.join(' ')} -- cycle;`
		);
	}

	// Render elements by type: lines first, then circles, then marks, then points on top
	// Pass 1: segments, lines, rays
	for (const el of elements) {
		if (!el.visible) continue;
		const opts = styleOptions(el, figure.defaults);

		if (el.type === 'segment') {
			const p1 = figure.getPosition(el.startId);
			const p2 = figure.getPosition(el.endId);
			if (!p1 || !p2) continue;
			const c1 = coord(geoToNumber(p1.x), geoToNumber(p1.y));
			const c2 = coord(geoToNumber(p2.x), geoToNumber(p2.y));
			lines.push(`  \\draw[${opts}] ${c1} -- ${c2};`);
		} else if (el.type === 'line') {
			const p1 = figure.getPosition(el.point1Id);
			const p2 = figure.getPosition(el.point2Id);
			if (!p1 || !p2) continue;
			// Extend to viewport bounds
			const extended = extendLineToViewport(
				geoToNumber(p1.x),
				geoToNumber(p1.y),
				geoToNumber(p2.x),
				geoToNumber(p2.y),
				viewport
			);
			if (!extended) continue;
			lines.push(
				`  \\draw[${opts}] ${coord(extended.x1, extended.y1)} -- ${coord(extended.x2, extended.y2)};`
			);
		} else if (el.type === 'ray') {
			const origin = figure.getPosition(el.originId);
			const through = figure.getPosition(el.throughId);
			if (!origin || !through) continue;
			const ox = geoToNumber(origin.x);
			const oy = geoToNumber(origin.y);
			const ext = extendRayToViewport(
				ox,
				oy,
				geoToNumber(through.x),
				geoToNumber(through.y),
				viewport
			);
			if (!ext) continue;
			lines.push(`  \\draw[${opts}] ${coord(ox, oy)} -- ${coord(ext.x, ext.y)};`);
		} else if (isVector(el)) {
			const comp = figure.getVectorComponents(el.id);
			if (!comp) continue;
			let startX: number, startY: number;
			if (el.type === 'vectorByPoints') {
				const p1 = figure.getPosition(el.startId);
				if (!p1) continue;
				startX = geoToNumber(p1.x);
				startY = geoToNumber(p1.y);
			} else {
				const pos = figure.getPosition(el.id);
				startX = pos ? geoToNumber(pos.x) : 0;
				startY = pos ? geoToNumber(pos.y) : 0;
			}
			const endX = startX + geoToNumber(comp.dx);
			const endY = startY + geoToNumber(comp.dy);
			lines.push(
				`  \\draw[${opts}, ->, >=stealth] ${coord(startX, startY)} -- ${coord(endX, endY)};`
			);
		}
	}

	// Pass 2: circles
	for (const el of elements) {
		if (!el.visible) continue;
		const opts = styleOptions(el, figure.defaults);

		if (el.type === 'circleByRadius') {
			const center = figure.getPosition(el.centerId);
			if (!center) continue;
			const r = figure.resolveParam(el.radius);
			lines.push(
				`  \\draw[${opts}] ${coord(geoToNumber(center.x), geoToNumber(center.y))} circle (${Math.round(r * 1000) / 1000});`
			);
		} else if (el.type === 'circleByPoint') {
			const center = figure.getPosition(el.centerId);
			const edge = figure.getPosition(el.edgePointId);
			if (!center || !edge) continue;
			const cx = geoToNumber(center.x);
			const cy = geoToNumber(center.y);
			const dx = geoToNumber(edge.x) - cx;
			const dy = geoToNumber(edge.y) - cy;
			const r = Math.sqrt(dx * dx + dy * dy);
			lines.push(`  \\draw[${opts}] ${coord(cx, cy)} circle (${Math.round(r * 1000) / 1000});`);
		} else if (el.type === 'circleBy3Points') {
			const p1 = figure.getPosition(el.point1Id);
			const p2 = figure.getPosition(el.point2Id);
			const p3 = figure.getPosition(el.point3Id);
			if (!p1 || !p2 || !p3) continue;
			const cc = circumcircle(
				geoToNumber(p1.x),
				geoToNumber(p1.y),
				geoToNumber(p2.x),
				geoToNumber(p2.y),
				geoToNumber(p3.x),
				geoToNumber(p3.y)
			);
			if (!cc) continue;
			lines.push(
				`  \\draw[${opts}] ${coord(cc.ux, cc.uy)} circle (${Math.round(cc.r * 1000) / 1000});`
			);
		} else if (el.type === 'osculatingCircle') {
			const centre = figure.getPosition(el.id);
			const radius = figure.getOsculatingCircleRadius(el.id);
			if (!centre || radius === null || !Number.isFinite(radius)) continue;
			lines.push(
				`  \\draw[${opts}] ${coord(geoToNumber(centre.x), geoToNumber(centre.y))} circle (${Math.round(radius * 1000) / 1000});`
			);
		}
	}

	// Pass 2a: arcs
	for (const el of elements) {
		if (!el.visible) continue;
		if (el.type !== 'arcByAngles' && el.type !== 'arcByPoints') continue;
		const opts = styleOptions(el, figure.defaults);

		let cx: number, cy: number, r: number, startDeg: number, endDeg: number;

		if (el.type === 'arcByAngles') {
			const center = figure.getPosition(el.centerId);
			if (!center) continue;
			cx = geoToNumber(center.x);
			cy = geoToNumber(center.y);
			r = figure.resolveParam(el.radius);
			startDeg = (figure.resolveParam(el.startAngle) * 180) / Math.PI;
			endDeg = (figure.resolveParam(el.endAngle) * 180) / Math.PI;
		} else {
			const startPos = figure.getPosition(el.startId);
			const centerPos = figure.getPosition(el.centerId);
			const endPos = figure.getPosition(el.endId);
			if (!startPos || !centerPos || !endPos) continue;
			cx = geoToNumber(centerPos.x);
			cy = geoToNumber(centerPos.y);
			const sx = geoToNumber(startPos.x);
			const sy = geoToNumber(startPos.y);
			r = Math.sqrt((sx - cx) ** 2 + (sy - cy) ** 2);
			startDeg = (Math.atan2(sy - cy, sx - cx) * 180) / Math.PI;
			endDeg = (Math.atan2(geoToNumber(endPos.y) - cy, geoToNumber(endPos.x) - cx) * 180) / Math.PI;
		}

		// Normalize sweep counterclockwise
		let sweep = endDeg - startDeg;
		while (sweep < 0) sweep += 360;
		while (sweep >= 360) sweep -= 360;
		const tikzEnd = Math.round((startDeg + sweep) * 100) / 100;
		const tikzStart = Math.round(startDeg * 100) / 100;

		const startX = cx + r * Math.cos((tikzStart * Math.PI) / 180);
		const startY = cy + r * Math.sin((tikzStart * Math.PI) / 180);
		lines.push(
			`  \\draw[${opts}] ${coord(startX, startY)} arc (${tikzStart}:${tikzEnd}:${Math.round(r * 1000) / 1000});`
		);
	}

	// Pass 2b: polygons
	for (const el of elements) {
		if (!el.visible || el.type !== 'polygon') continue;
		const opts = styleOptions(el, figure.defaults);
		const verts = el.dependsOn.map((id) => figure.getPosition(id));
		if (verts.some((p) => !p)) continue;
		const pts = verts.map((p) => coord(geoToNumber(p!.x), geoToNumber(p!.y)));
		const sty = resolvePrintStyle(el, figure.defaults);
		const fillPart = sty.fillColor
			? `, fill=${hexToTikZColor(sty.fillColor).name}, fill opacity=${sty.fillOpacity}`
			: '';
		lines.push(`  \\draw[${opts}${fillPart}] ${pts.join(' -- ')} -- cycle;`);
	}

	// Pass 2c: quadratic curves (conics)
	for (const el of elements) {
		if (!el.visible || el.type !== 'quadraticCurve') continue;
		const opts = styleOptions(el, figure.defaults);
		const conic = el.conic;
		if (conic.type === 'degenerate') continue;

		const paths = sampleConicPaths(conic, viewport);
		for (const pts of paths) {
			const tikzPts = pts.map((p) => coord(p.x, p.y));
			lines.push(`  \\draw[${opts}, smooth] plot coordinates {${tikzPts.join(' ')}};`);
		}
	}

	// Pass 2e: parametric curves
	for (const el of elements) {
		if (!el.visible || el.type !== 'parametricCurve') continue;
		const opts = styleOptions(el, figure.defaults);

		const result = figure.computeParametricCurveSampling(el.id, viewport);
		if (!result || result.points.length < 2) continue;

		// Split at discontinuity indices into sub-paths
		const subPaths: { x: number; y: number }[][] = [];
		let segStart = 0;
		for (const discIdx of result.discontinuityIndices) {
			if (discIdx > segStart) {
				subPaths.push(Array.from(result.points.slice(segStart, discIdx)));
			}
			segStart = discIdx;
		}
		if (segStart < result.points.length) {
			subPaths.push(Array.from(result.points.slice(segStart)));
		}

		const isLastSeg = (idx: number) => idx === subPaths.length - 1;

		for (let i = 0; i < subPaths.length; i++) {
			const pts = subPaths[i];
			if (pts.length < 2) continue;
			const tikzPts = pts.map((p) => coord(p.x, p.y));
			// Close the last sub-path if the full curve is closed and there are no discontinuities
			const closePart =
				result.closed && result.discontinuityIndices.length === 0 && isLastSeg(i)
					? ' -- cycle'
					: '';
			lines.push(`  \\draw[${opts}, smooth] plot coordinates {${tikzPts.join(' ')}}${closePart};`);
		}
	}

	// Pass 2d: tangents to quadratic curves
	for (const el of elements) {
		if (!el.visible || el.type !== 'tangentToQuadratic') continue;
		const opts = styleOptions(el, figure.defaults);
		const curveEl = figure.getElementById(el.curveId);
		if (!curveEl || curveEl.type !== 'quadraticCurve') continue;

		let x0: number, y0: number;
		if (el.pointOnCurveId) {
			const pos = figure.getPosition(el.pointOnCurveId);
			if (!pos) continue;
			x0 = geoToNumber(pos.x);
			y0 = geoToNumber(pos.y);
		} else if (el.t !== undefined) {
			const pt = conicPointFromParam(curveEl.conic, el.t);
			if (!pt) continue;
			x0 = pt.x;
			y0 = pt.y;
		} else {
			continue;
		}

		const [A, B, C, D, E] = curveEl.coefficients;
		const dFx = 2 * A * x0 + B * y0 + D;
		const dFy = B * x0 + 2 * C * y0 + E;
		if (Math.abs(dFx) < 1e-12 && Math.abs(dFy) < 1e-12) continue;

		// Extend tangent to viewport
		const tDir = { x: -dFy, y: dFx };
		const len = Math.sqrt(tDir.x ** 2 + tDir.y ** 2);
		const diag = Math.sqrt(
			(viewport.xMax - viewport.xMin) ** 2 + (viewport.yMax - viewport.yMin) ** 2
		);
		const scale = diag / len;
		lines.push(
			`  \\draw[${opts}] ${coord(x0 - tDir.x * scale, y0 - tDir.y * scale)} -- ${coord(x0 + tDir.x * scale, y0 + tDir.y * scale)};`
		);
	}

	// Pass 3: angles (first-class GeoAngle)
	for (const el of elements) {
		if (!el.visible || el.type !== 'angle') continue;

		// Project endpoints to math coords (identity for TikZ).
		const projected = projectAngleEndpoints(el, figure, (mx, my) => ({ x: mx, y: my }));
		if (!projected) continue;

		// Convert px radius/spacing to math units (same ratios as before).
		const baseR = el.arcRadiusPx ? (el.arcRadiusPx / 25) * MARK_RADIUS : MARK_RADIUS;
		const arcSpacing = el.arcSpacingPx ? (el.arcSpacingPx / 6) * MARK_SPACING : MARK_SPACING;

		const geom = computeAngleGeometry(el, projected, {
			arcRadius: baseR,
			arcSpacing,
			rightAngleSize: RIGHT_ANGLE_SIZE,
			// Label sits 0.2 math units beyond the inner arc (legacy offset).
			labelOffset: 0.2
		});
		if (!geom) continue;

		const { vertexX: vx, vertexY: vy, marque } = geom;
		const { name } = hexToTikZColor(resolvePrintStyle(el, figure.defaults).color);

		if (marque === 'aucune') {
			// Label-only — handled below.
		} else if (marque === 'carre' && geom.rightAngle) {
			const r = geom.rightAngle;
			lines.push(`  % Right angle at ${coord(vx, vy)}`);
			lines.push(
				`  \\draw[${name}] ${coord(r.startX, r.startY)} -- ${coord(r.cornerX, r.cornerY)} -- ${coord(r.endX, r.endY)};`
			);
		} else {
			const angle1Deg = (geom.angle1 * 180) / Math.PI;
			const sweepDeg = (geom.sweepRad * 180) / Math.PI;
			const startAngle = Math.round(angle1Deg * 100) / 100;
			const endAngle = Math.round((angle1Deg + sweepDeg) * 100) / 100;

			// Optional sector fill (rendered before strokes). Uses OUTER radius
			// so the fill covers the full visible arc extent.
			const sty = resolvePrintStyle(el, figure.defaults);
			if (sty.fillColor) {
				const { name: fillName } = hexToTikZColor(sty.fillColor);
				const outerR = geom.outerRadius;
				const startX = vx + outerR * Math.cos((startAngle * Math.PI) / 180);
				const startY = vy + outerR * Math.sin((startAngle * Math.PI) / 180);
				lines.push(
					`  \\path[fill=${fillName}, fill opacity=${sty.fillOpacity}] ${coord(vx, vy)} -- ${coord(startX, startY)} arc (${startAngle}:${endAngle}:${Math.round(outerR * 1000) / 1000}) -- cycle;`
				);
			}

			for (const arc of geom.arcs) {
				lines.push(
					`  \\draw[${name}] ${coord(arc.startX, arc.startY)} arc (${startAngle}:${endAngle}:${Math.round(arc.radius * 1000) / 1000});`
				);
			}
		}

		if (showLabels && geom.label) {
			// Use \text{} to render label as-is (handles ° and = uniformly).
			const safe = geom.label.replace(/°/g, '^{\\circ}');
			lines.push(`  \\node[${name}] at ${coord(geom.labelX, geom.labelY)} {$${safe}$};`);
		}
	}

	// Pass 4: segment marks
	for (const el of elements) {
		if (!el.visible || el.type !== 'segmentMark') continue;
		const p1 = figure.getPosition(el.startId);
		const p2 = figure.getPosition(el.endId);
		if (!p1 || !p2) continue;

		const x1 = geoToNumber(p1.x);
		const y1 = geoToNumber(p1.y);
		const x2 = geoToNumber(p2.x);
		const y2 = geoToNumber(p2.y);
		const mx = (x1 + x2) / 2;
		const my = (y1 + y2) / 2;

		const dx = x2 - x1;
		const dy = y2 - y1;
		const len = Math.sqrt(dx * dx + dy * dy);
		if (len < 1e-10) continue;
		const ux = dx / len;
		const uy = dy / len;
		const px = -uy;
		const py = ux;

		const { name } = hexToTikZColor(resolvePrintStyle(el, figure.defaults).color);
		const totalWidth = (el.markCount - 1) * TICK_SPACING;
		const startOffset = -totalWidth / 2;

		lines.push(`  % Segment mark`);
		for (let i = 0; i < el.markCount; i++) {
			const offset = startOffset + i * TICK_SPACING;
			const cx = mx + ux * offset;
			const cy = my + uy * offset;
			lines.push(
				`  \\draw[${name}] ${coord(cx + px * TICK_HALF, cy + py * TICK_HALF)} -- ${coord(cx - px * TICK_HALF, cy - py * TICK_HALF)}; % Tick ${i + 1}`
			);
		}
	}

	// Pass 5: points (on top)
	for (const el of elements) {
		if (!el.visible || !isPointElement(el)) continue;
		const pos = figure.getPosition(el.id);
		if (!pos) continue;

		const x = geoToNumber(pos.x);
		const y = geoToNumber(pos.y);
		const sty = resolvePrintStyle(el, figure.defaults);
		const { name } = hexToTikZColor(sty.color);
		const c = coord(x, y);

		// Nom masqué (`labelHidden`) : le point reste dessiné, comme à l'écran
		const named = showLabels && el.label !== undefined && el.label !== '' && !el.labelHidden;
		const labelPart = named ? ` node[above right, font=\\small] {$${el.label}$}` : '';

		if (sty.pointShape === 'dot') {
			lines.push(`  \\fill[${name}] ${c} circle (2pt)${labelPart};`);
		} else if (sty.pointShape === 'circle') {
			lines.push(`  \\draw[${name}] ${c} circle (2pt)${labelPart};`);
		} else if (sty.pointShape === 'cross') {
			lines.push(`  \\node[${name}, cross out, draw, inner sep=2pt] at ${c} {};`);
			if (named) {
				lines.push(`  \\node[${name}, above right, font=\\small] at ${c} {$${el.label}$};`);
			}
		} else if (sty.pointShape === 'square') {
			const s = 0.06;
			lines.push(
				`  \\fill[${name}] ${coord(x - s, y - s)} rectangle ${coord(x + s, y + s)}${labelPart};`
			);
		}
	}

	// Pass 6: text elements
	if (showMeasures) {
		for (const el of elements) {
			if (!el.visible || (el.type !== 'text' && el.type !== 'mathText' && el.type !== 'richText'))
				continue;
			const text = figure.resolveTemplate(el.id);
			if (text === undefined) continue;

			const { name } = hexToTikZColor(resolvePrintStyle(el, figure.defaults).color);
			let mx: number | undefined;
			let my: number | undefined;

			if (el.autoPosition && el.autoTargetIds) {
				const positions = el.autoTargetIds.map((tid) => figure.getPosition(tid));
				if (positions.some((p) => !p)) continue;

				if (el.autoPosition === 'midpoint') {
					const [a, b] = positions;
					mx = (geoToNumber(a!.x) + geoToNumber(b!.x)) / 2;
					my = (geoToNumber(a!.y) + geoToNumber(b!.y)) / 2;
					const dx = geoToNumber(b!.x) - geoToNumber(a!.x);
					const dy = geoToNumber(b!.y) - geoToNumber(a!.y);
					const len = Math.sqrt(dx * dx + dy * dy);
					if (len > 1e-10) {
						mx += (-dy / len) * 0.4;
						my += (dx / len) * 0.4;
					}
				} else if (el.autoPosition === 'bisector') {
					const v = positions[1]!;
					mx = geoToNumber(v.x);
					my = geoToNumber(v.y);
					const d1x = geoToNumber(positions[0]!.x) - mx;
					const d1y = geoToNumber(positions[0]!.y) - my;
					const d2x = geoToNumber(positions[2]!.x) - mx;
					const d2y = geoToNumber(positions[2]!.y) - my;
					const l1 = Math.sqrt(d1x * d1x + d1y * d1y);
					const l2 = Math.sqrt(d2x * d2x + d2y * d2y);
					if (l1 > 1e-10 && l2 > 1e-10) {
						const bx = d1x / l1 + d2x / l2;
						const by = d1y / l1 + d2y / l2;
						const bl = Math.sqrt(bx * bx + by * by);
						if (bl > 1e-10) {
							mx += (bx / bl) * 0.8;
							my += (by / bl) * 0.8;
						}
					}
				} else {
					let sx = 0;
					let sy = 0;
					for (const p of positions) {
						sx += geoToNumber(p!.x);
						sy += geoToNumber(p!.y);
					}
					mx = sx / positions.length;
					my = sy / positions.length;
				}
			} else if (el.anchorId) {
				const anchorPos = figure.getPosition(el.anchorId);
				if (!anchorPos) continue;
				mx = geoToNumber(anchorPos.x) + (el.anchorOffset?.dx ?? 0.5);
				my = geoToNumber(anchorPos.y) + (el.anchorOffset?.dy ?? 0.5);
			} else if (el.position) {
				mx = el.position.x;
				my = el.position.y;
			}

			if (mx === undefined || my === undefined) continue;
			// Escape degree symbol for LaTeX math mode
			const texText = text.replace(/°/g, '^{\\circ}');
			lines.push(`  \\node[${name}, font=\\small] at ${coord(mx, my)} {$${texText}$};`);
		}
	}

	// Pass 7: foreground images (layer !== 'fond')
	for (const el of elements) {
		if (!el.visible || el.type !== 'image' || el.layer === 'fond') continue;
		const tikz = imageToTikZ(el, figure);
		if (tikz) lines.push(tikz);
	}

	lines.push('\\end{tikzpicture}');
	return lines.join('\n');
}

/** Convert a GeoImage to a TikZ \node with \includegraphics. */
function imageToTikZ(el: GeoImage, figure: Figure): string | null {
	let mx: number | undefined;
	let my: number | undefined;
	let w: number;
	let h: number | undefined;

	if (el.point1Id && el.point2Id) {
		const p1 = figure.getPosition(el.point1Id);
		const p2 = figure.getPosition(el.point2Id);
		if (!p1 || !p2) return null;
		mx = Math.min(geoToNumber(p1.x), geoToNumber(p2.x));
		my = Math.max(geoToNumber(p1.y), geoToNumber(p2.y));
		w = Math.abs(geoToNumber(p2.x) - geoToNumber(p1.x));
		h = Math.abs(geoToNumber(p2.y) - geoToNumber(p1.y));
	} else if (el.anchorId) {
		const pos = figure.getPosition(el.anchorId);
		if (!pos) return null;
		mx = geoToNumber(pos.x) + (el.anchorOffset?.dx ?? 0);
		my = geoToNumber(pos.y) + (el.anchorOffset?.dy ?? 0);
		w = el.width;
		h = el.height;
	} else if (el.position) {
		mx = el.position.x;
		my = el.position.y;
		w = el.width;
		h = el.height;
	} else {
		return null;
	}

	const sty = resolvePrintStyle(el, figure.defaults);
	const opacityOpt = (sty.opacity ?? 1) < 1 ? `, opacity=${sty.opacity}` : '';
	const heightOpt = h !== undefined ? `, height=${Math.round(h * 1000) / 1000}cm` : '';
	const rotDeg = ((el.rotation ?? 0) * 180) / Math.PI;
	const rotateOpt = Math.abs(rotDeg) > 0.01 ? `, rotate=${Math.round(rotDeg * 100) / 100}` : '';
	const imgContent = `\\includegraphics[width=${Math.round(w * 1000) / 1000}cm${heightOpt}]{${el.url}}`;
	const wrappedContent = el.flipped ? `\\reflectbox{${imgContent}}` : imgContent;
	// Note: URL must be replaced with a local file path for LaTeX compilation
	return `  \\node[anchor=north west${opacityOpt}${rotateOpt}] at ${coord(mx!, my!)} {${wrappedContent}};`;
}

/** Sample conic curve as array of point arrays (one per branch). */
function sampleConicPaths(conic: ConicParams, viewport: Viewport): { x: number; y: number }[][] {
	const n = 100;
	const diag = Math.sqrt(
		(viewport.xMax - viewport.xMin) ** 2 + (viewport.yMax - viewport.yMin) ** 2
	);
	const paths: { x: number; y: number }[][] = [];

	const sample = (tMin: number, tMax: number): { x: number; y: number }[] => {
		const pts: { x: number; y: number }[] = [];
		for (let i = 0; i <= n; i++) {
			const t = tMin + ((tMax - tMin) * i) / n;
			const pt = conicPointFromParam(conic, t);
			if (pt) pts.push(pt);
		}
		return pts;
	};

	switch (conic.type) {
		case 'circle':
		case 'ellipse':
			paths.push(sample(0, 2 * Math.PI));
			break;
		case 'hyperbola': {
			const tMax = Math.acosh(Math.max(2, diag / conic.a + 1));
			paths.push(sample(-tMax, tMax));
			// Second branch: negate x
			const branch2: { x: number; y: number }[] = [];
			const cx = conic.center?.x ?? 0;
			const cy = conic.center?.y ?? 0;
			for (const pt of paths[0]) {
				branch2.push({ x: 2 * cx - pt.x, y: 2 * cy - pt.y });
			}
			paths.push(branch2);
			break;
		}
		case 'parabola': {
			const p = conic.p ?? conic.a;
			const tMax = Math.sqrt(diag * 2 * p);
			paths.push(sample(-tMax, tMax));
			break;
		}
	}

	return paths;
}
