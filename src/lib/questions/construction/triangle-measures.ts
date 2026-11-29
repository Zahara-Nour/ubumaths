/**
 * Construire puis mesurer sa figure (outil n° 97, lot `construire-mesurer`)
 * ========================================================================
 *
 * `verifier: triangle ABC : AC = 4 cm ; BC = 5 cm · mesure MC` : l'élève construit
 * le triangle (juge de `triangle.ts`, messages inchangés), puis tape chaque mesure
 * dans une case sous la figure. Les points d'une mesure sont des points de la figure
 * (M, donné par l'auteur) ou le sommet que l'élève construit (C). La mesure attendue
 * est CALCULÉE sur la figure de l'élève (son C), jamais écrite par l'auteur :
 * longueur arrondie au mm, juste à 1 mm près ; angle arrondi au degré, juste à 1°
 * près. Les règles et repères posés pour mesurer ne sont pas notés. Phase 0 validée
 * par David le 2026-11-29 (`docs/wip/outil-construire-mesurer-progress.md`).
 *
 * @module questions/construction/triangle-measures
 */

import type { FigureMeasureCheck, TriangleCheck } from '#lib/ubumark/types/construction.ts';
import type { AngleCorrection } from './angle';
import type { DrawnObject } from './answer';
import type { ConstructionVerdict, Position } from './judge';
import { measureWrongScaleFeedback, missingMeasureFeedback, wrongMeasureFeedback } from './measure';
import { missingSegmentMeasureFeedback, wrongSegmentMeasureFeedback } from './segment-measure';
import type { FigureShapes } from './symmetry';
import { triangleSolution } from './triangle';

/** Écart admis : une longueur (mm) ou un angle (°) tapés à la limite du « près » */
const EPSILON = 1e-9;
/** Deux points au même endroit (unités de la figure) */
const SAME_POINT = 1e-9;

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class TriangleMeasureAuthorError extends Error {}

const distance = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);

/** Angle AOB en degrés (0..180) */
function angleOf(a: Position, o: Position, b: Position): number {
	const u = { x: a.x - o.x, y: a.y - o.y };
	const v = { x: b.x - o.x, y: b.y - o.y };
	return (Math.atan2(Math.abs(u.x * v.y - u.y * v.x), u.x * v.x + u.y * v.y) * 180) / Math.PI;
}

function labelOf(check: FigureMeasureCheck): string {
	const name = check.points.join('');
	return check.kind === 'mesure_segment' && check.unit === 'mm'
		? `verifier: mesure ${name} en mm`
		: `verifier: mesure ${name}`;
}

/**
 * Les mesures se calculent-elles ? Erreur d'AUTEUR sinon : un point qui n'est ni
 * un point visible de la figure ni un sommet du triangle, deux points (connus de la
 * figure) au même endroit. Le triangle est vérifié à part (`assertTriangle`).
 */
export function assertTriangleMeasures(
	triangle: TriangleCheck,
	measures: readonly FigureMeasureCheck[],
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	const [, , nameC] = triangle.points;
	for (const check of measures) {
		const label = labelOf(check);
		const known: Position[] = [];
		for (const name of check.points) {
			if (name === nameC) continue;
			const at = points.get(name);
			if (!at) {
				throw new TriangleMeasureAuthorError(
					`${label} : le point ${name} n’existe pas dans la figure (ni sommet du triangle ${triangle.points.join('')})`
				);
			}
			if (shapes && !shapes.visiblePoints.has(name)) {
				throw new TriangleMeasureAuthorError(
					`${label} : ${name} n’est pas visible (l’élève doit voir ce qu’il mesure)`
				);
			}
			known.push(at);
		}
		const twin = known.some((p, i) => known.slice(0, i).some((q) => distance(p, q) <= SAME_POINT));
		if (twin) {
			throw new TriangleMeasureAuthorError(`${label} : deux de ses points sont au même endroit`);
		}
	}
}

/**
 * Le C de l'élève : celui de la correction, le C possible le plus proche de ses
 * traits (`triangleSolution`) ; quand son triangle est juste, c'est le sien, exact
 * (croisement construit) ; null si le triangle ne se construit pas
 */
export function studentVertexOf(
	triangle: TriangleCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	drawn: readonly DrawnObject[]
): Position | null {
	const [side] = triangleSolution(triangle, points, shapes, drawn);
	return side ? { x: side.x2, y: side.y2 } : null;
}

/** Les points de la figure, plus le C de l'élève */
function withVertex(
	triangle: TriangleCheck,
	points: ReadonlyMap<string, Position>,
	c: Position
): Map<string, Position> {
	return new Map([...points, [triangle.points[2], c]]);
}

/** La mesure attendue, dans l'unité de la case : cm au mm, mm, ou degrés entiers */
function expectedOf(check: FigureMeasureCheck, points: ReadonlyMap<string, Position>): number {
	const at = check.points.map((name) => points.get(name) as Position);
	if (check.kind === 'mesure') return Math.round(angleOf(at[0], at[1], at[2]));
	const mm = Math.round(distance(at[0], at[1]) * 10);
	return check.unit === 'cm' ? mm / 10 : mm;
}

/** Verdict d'une mesure tapée (null : rien de tapé) */
function judgeOne(
	check: FigureMeasureCheck,
	points: ReadonlyMap<string, Position>,
	typed: number | null
): ConstructionVerdict {
	const name = check.points.join('');
	const expected = expectedOf(check, points);
	if (check.kind === 'mesure') {
		if (typed === null) return { status: 'incorrect', feedback: missingMeasureFeedback(name) };
		if (Math.abs(typed - expected) <= 1 + EPSILON) return { status: 'correct' };
		if (Math.abs(typed - (180 - expected)) <= 1 + EPSILON) {
			return { status: 'incorrect', feedback: measureWrongScaleFeedback(typed, expected) };
		}
		return { status: 'incorrect', feedback: wrongMeasureFeedback(typed, expected) };
	}
	if (typed === null) {
		return { status: 'incorrect', feedback: missingSegmentMeasureFeedback(name, check.unit) };
	}
	const perMm = check.unit === 'cm' ? 10 : 1;
	if (Math.abs(typed * perMm - expected * perMm) <= 1 + EPSILON) return { status: 'correct' };
	return {
		status: 'incorrect',
		feedback: wrongSegmentMeasureFeedback(name, typed, expected, check.unit)
	};
}

/**
 * Verdict des mesures, le triangle étant juste : chacune dans l'ordre, sur le C de
 * l'élève ; la première fausse (ou vide) donne son message
 */
export function judgeTriangleMeasures(
	triangle: TriangleCheck,
	measures: readonly FigureMeasureCheck[],
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	drawn: readonly DrawnObject[],
	typed: readonly (number | null)[]
): ConstructionVerdict {
	const c = studentVertexOf(triangle, points, shapes, drawn);
	if (!c) {
		throw new TriangleMeasureAuthorError(
			`verifier: triangle ${triangle.points.join('')} : le sommet ${triangle.points[2]} ne se construit pas (mesures)`
		);
	}
	const all = withVertex(triangle, points, c);
	for (const [i, check] of measures.entries()) {
		const verdict = judgeOne(check, all, typed[i] ?? null);
		if (verdict.status !== 'correct') return verdict;
	}
	return { status: 'correct' };
}

/** Correction : les mesures écrites sur la figure corrigée (le C de la correction) */
export interface TriangleMeasureCorrection {
	/** Longueurs, écrites le long du segment (comme `segmentMeasureCorrection`) */
	segments: { from: Position; to: Position; text: string }[];
	/** Angles : l'arc codé de sa mesure */
	angles: AngleCorrection[];
}

export function triangleMeasureCorrection(
	triangle: TriangleCheck,
	measures: readonly FigureMeasureCheck[],
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	drawn: readonly DrawnObject[]
): TriangleMeasureCorrection {
	const c = studentVertexOf(triangle, points, shapes, drawn);
	const correction: TriangleMeasureCorrection = { segments: [], angles: [] };
	if (!c) return correction;
	const all = withVertex(triangle, points, c);
	for (const check of measures) {
		const at = check.points.map((name) => all.get(name));
		if (at.some((p) => p === undefined)) continue;
		const [p, q, r] = at as Position[];
		const expected = expectedOf(check, all);
		if (check.kind === 'mesure_segment') {
			const text = `${String(expected).replace('.', ',')} ${check.unit}`;
			correction.segments.push({ from: p, to: q, text });
			continue;
		}
		// Sens de [OA) vers [OB) : 1 trigonométrique
		const cross = (p.x - q.x) * (r.y - q.y) - (p.y - q.y) * (r.x - q.x);
		correction.angles.push({
			center: q,
			from: p,
			to: r,
			measure: expected,
			sens: cross > 0 ? 1 : -1
		});
	}
	return correction;
}
