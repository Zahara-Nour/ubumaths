/**
 * Tour d'une zone (`zone(...)` du DSL) : coins reliés tout droit ou par un
 * morceau d'arc / de cercle.
 *
 * Calcul pur, en nombres (rendu) : sur un ARC, la portion entre les deux coins
 * est celle contenue dans l'arc (sens trigo si on va du début vers la fin de
 * l'arc, horaire sinon) ; sur un CERCLE, le petit arc entre les deux coins
 * (demi-cercle exact : sens trigo). Un coin qui n'est pas sur la courbe citée
 * à côté de lui rend la zone indéfinie (`offCurve`) : erreur à la création,
 * zone non dessinée si cela arrive en bougeant un point.
 */

import type { GeoElement, GeoZone } from '../types/elements';
import { isArc, isCircle } from '../types/elements';
import type { GeoPoint } from '../types/primitives';
import type { ScalarParam } from '../types/geo-value';
import { geoToNumber } from '../compute/to-number';
import { circumcircle } from '../geometry/circumcircle';

// ─── Types ──────────────────────────────────────────────────────────────────

/** Ce dont le calcul a besoin de la figure (pas d'import de `Figure` : pas de cycle). */
export interface ZoneContourSource {
	getElementById(id: string): GeoElement | undefined;
	getPosition(id: string): GeoPoint | null;
	resolveParam(param: ScalarParam): number;
}

export interface ZonePoint {
	readonly x: number;
	readonly y: number;
}

/**
 * Un morceau du tour, du point courant jusqu'à `to`. Arc : centre, rayon,
 * angle de départ (radians) et balayage SIGNÉ (> 0 : sens trigo).
 */
export type ZoneContourPiece =
	| { readonly kind: 'line'; readonly to: ZonePoint }
	| {
			readonly kind: 'arc';
			readonly to: ZonePoint;
			readonly cx: number;
			readonly cy: number;
			readonly r: number;
			readonly startAngle: number;
			readonly sweep: number;
	  };

/** Tour fermé : on part de `start`, on suit les morceaux, on revient à `start`. */
export interface ZoneContour {
	readonly start: ZonePoint;
	readonly pieces: readonly ZoneContourPiece[];
}

export type ZoneContourResult =
	| { readonly ok: true; readonly contour: ZoneContour }
	/** Un coin ou une courbe sans position (intersection disparue, rayon nul…). */
	| { readonly ok: false; readonly reason: 'undefined' }
	/** Le coin `cornerId` n'est pas sur la courbe `curveId` citée à côté de lui. */
	| {
			readonly ok: false;
			readonly reason: 'offCurve';
			readonly cornerId: string;
			readonly curveId: string;
	  };

/** Cercle porteur ; `span` = balayage trigo de l'arc depuis `start`, `null` pour un cercle entier. */
interface CurveGeometry {
	readonly cx: number;
	readonly cy: number;
	readonly r: number;
	readonly start: number;
	readonly span: number | null;
}

// ─── Constantes ─────────────────────────────────────────────────────────────

const TWO_PI = 2 * Math.PI;

/**
 * Écart toléré entre un coin et sa courbe, relatif au rayon : 10⁻³ × r laisse
 * passer un coin écrit à la main avec 3 ou 4 décimales (`point(0, 5.196)` sur
 * un rayon 6), invisible au dessin, et reste juste sur un petit cercle.
 */
export const ZONE_ON_CURVE_TOLERANCE = 1e-3;

/** Plancher absolu de la tolérance (rayons minuscules). */
const ZONE_ON_CURVE_TOLERANCE_FLOOR = 1e-9;

/** Pas angulaire maximal de l'échantillonnage d'un arc (exports en polygone). */
const SAMPLE_STEP = Math.PI / 90;

// ─── Calcul ─────────────────────────────────────────────────────────────────

/** Angle ramené dans [0 ; 2π). */
function normalizeAngle(a: number): number {
	const m = a % TWO_PI;
	return m < 0 ? m + TWO_PI : m;
}

function numericPoint(src: ZoneContourSource, id: string): ZonePoint | null {
	const p = src.getPosition(id);
	if (!p) return null;
	const x = geoToNumber(p.x);
	const y = geoToNumber(p.y);
	return Number.isFinite(x) && Number.isFinite(y) ? { x, y } : null;
}

function curveGeometry(src: ZoneContourSource, el: GeoElement): CurveGeometry | null {
	let geom: CurveGeometry | null = null;
	if (el.type === 'arcByAngles') {
		const c = numericPoint(src, el.centerId);
		if (!c) return null;
		const start = src.resolveParam(el.startAngle);
		const span = normalizeAngle(src.resolveParam(el.endAngle) - start);
		geom = { cx: c.x, cy: c.y, r: src.resolveParam(el.radius), start, span };
	} else if (el.type === 'arcByPoints') {
		const c = numericPoint(src, el.centerId);
		const s = numericPoint(src, el.startId);
		const e = numericPoint(src, el.endId);
		if (!c || !s || !e) return null;
		const start = Math.atan2(s.y - c.y, s.x - c.x);
		const span = normalizeAngle(Math.atan2(e.y - c.y, e.x - c.x) - start);
		geom = { cx: c.x, cy: c.y, r: Math.hypot(s.x - c.x, s.y - c.y), start, span };
	} else if (el.type === 'circleByRadius') {
		const c = numericPoint(src, el.centerId);
		if (!c) return null;
		geom = { cx: c.x, cy: c.y, r: src.resolveParam(el.radius), start: 0, span: null };
	} else if (el.type === 'circleByPoint') {
		const c = numericPoint(src, el.centerId);
		const e = numericPoint(src, el.edgePointId);
		if (!c || !e) return null;
		geom = { cx: c.x, cy: c.y, r: Math.hypot(e.x - c.x, e.y - c.y), start: 0, span: null };
	} else if (el.type === 'circleBy3Points') {
		const p1 = numericPoint(src, el.point1Id);
		const p2 = numericPoint(src, el.point2Id);
		const p3 = numericPoint(src, el.point3Id);
		if (!p1 || !p2 || !p3) return null;
		const cc = circumcircle(p1.x, p1.y, p2.x, p2.y, p3.x, p3.y);
		if (!cc) return null;
		geom = { cx: cc.ux, cy: cc.uy, r: cc.r, start: 0, span: null };
	}
	if (!geom) return null;
	const { cx, cy, r, start } = geom;
	if (![cx, cy, r, start].every(Number.isFinite) || r < 1e-12) return null;
	// Arc « plein » (début = fin, comme `arc(O, rayon=r)` qui va de 0 à 360°) :
	// un cercle entier, comme `point_sur` le lit
	if (geom.span !== null && geom.span < 1e-12) return { ...geom, span: null };
	return geom;
}

/**
 * Position angulaire du coin `p` le long de la courbe : `u` ∈ [0 ; span] pour
 * un arc, l'angle polaire pour un cercle ; `null` si le coin n'est pas dessus.
 */
function locateOnCurve(g: CurveGeometry, p: ZonePoint): { theta: number; u: number } | null {
	const tol = Math.max(ZONE_ON_CURVE_TOLERANCE * g.r, ZONE_ON_CURVE_TOLERANCE_FLOOR);
	const d = Math.hypot(p.x - g.cx, p.y - g.cy);
	if (Math.abs(d - g.r) > tol) return null;
	const theta = Math.atan2(p.y - g.cy, p.x - g.cx);
	if (g.span === null) return { theta, u: theta };
	const angTol = tol / g.r;
	let u = normalizeAngle(theta - g.start);
	if (u > g.span + angTol) {
		// Juste avant le début de l'arc (2π − ε) : c'est le début
		if (TWO_PI - u <= angTol) u = 0;
		else return null;
	}
	return { theta, u: Math.min(u, g.span) };
}

export function computeZoneContour(zone: GeoZone, src: ZoneContourSource): ZoneContourResult {
	const n = zone.cornerIds.length;
	const corners: ZonePoint[] = [];
	for (const id of zone.cornerIds) {
		const p = numericPoint(src, id);
		if (!p) return { ok: false, reason: 'undefined' };
		corners.push(p);
	}
	const pieces: ZoneContourPiece[] = [];
	for (let i = 0; i < n; i++) {
		const from = corners[i];
		const to = corners[(i + 1) % n];
		const curveId = zone.edgeCurveIds[i] ?? null;
		if (curveId === null) {
			pieces.push({ kind: 'line', to });
			continue;
		}
		const curveEl = src.getElementById(curveId);
		if (!curveEl || !(isArc(curveEl) || isCircle(curveEl)))
			return { ok: false, reason: 'undefined' };
		const g = curveGeometry(src, curveEl);
		if (!g) return { ok: false, reason: 'undefined' };
		const a = locateOnCurve(g, from);
		if (!a) return { ok: false, reason: 'offCurve', cornerId: zone.cornerIds[i], curveId };
		const b = locateOnCurve(g, to);
		if (!b) {
			return { ok: false, reason: 'offCurve', cornerId: zone.cornerIds[(i + 1) % n], curveId };
		}
		let sweep: number;
		if (g.span === null) {
			// Cercle : le petit arc (demi-cercle exact : sens trigo)
			sweep = normalizeAngle(b.theta - a.theta);
			if (sweep > Math.PI + 1e-12) sweep -= TWO_PI;
		} else {
			// Arc : la seule portion contenue dans l'arc
			sweep = b.u - a.u;
		}
		pieces.push({ kind: 'arc', to, cx: g.cx, cy: g.cy, r: g.r, startAngle: a.theta, sweep });
	}
	return { ok: true, contour: { start: corners[0], pieces } };
}

/**
 * Le tour en polygone (exports sans arc natif) : coins compris, arcs
 * échantillonnés au plus tous les 2°. Le dernier point n'est pas répété.
 */
export function sampleZoneContour(contour: ZoneContour, maxStep = SAMPLE_STEP): ZonePoint[] {
	const pts: ZonePoint[] = [contour.start];
	for (const piece of contour.pieces) {
		if (piece.kind === 'arc') {
			const steps = Math.max(1, Math.ceil(Math.abs(piece.sweep) / maxStep));
			for (let k = 1; k < steps; k++) {
				const t = piece.startAngle + (piece.sweep * k) / steps;
				pts.push({ x: piece.cx + piece.r * Math.cos(t), y: piece.cy + piece.r * Math.sin(t) });
			}
		}
		pts.push(piece.to);
	}
	// Le dernier morceau revient au départ : ne pas le répéter
	pts.pop();
	return pts;
}
