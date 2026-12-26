/**
 * Corrigé d'une figure à compléter → lignes cetz (série d'automatismes, outil 112)
 * ===============================================================================
 *
 * Bloc ```figure-a-completer à `solution: oui` : la construction attendue, en vert,
 * par-dessus la figure de départ. Ce que dessine l'écran en correction
 * (`FigureACompleterView`, mêmes fonctions `solution*` de `drawing.ts` et mêmes étapes,
 * `correction-steps.ts`), redessiné en unités du repère :
 *
 * - la réponse (droites, segments, cercles, arcs, points) en trait plein vert ;
 * - les traits de construction (médiatrices d'un cercle, arcs de report, perpendiculaire
 *   à l'équerre…) en tirets fins : « Une construction possible » (décision B de David,
 *   2026-12-01) ;
 * - les codages (angles droits, marques, arcs d'angle et leur mesure) en vert.
 *
 * Pas de règle graduée ni de rapporteur : sur papier, l'élève tient les siens.
 *
 * Tailles fixes (codages, arcs d'angle, écarts des textes) : celles de l'écran en
 * pixels, à `PX_CM` cm le pixel, rapportées au repère par `cm` (unités par cm).
 *
 * @module ubumark/generators/figure-correction-typst
 */

import type { FigureNode } from '../types/figure';
import type { FigureScene } from '../utils/figure-scene';
import {
	clipLineToWindow,
	solutionAngle,
	solutionArcs,
	solutionBissectrices,
	solutionCircles,
	solutionCodages,
	solutionLines,
	solutionSegmentMeasure,
	solutionThroughLines,
	solutionTriangle,
	solutionTriangleMeasures
} from '#lib/questions/construction/drawing.ts';
import { traitOf } from '#lib/questions/construction/instruments.ts';
import type { DrawnLine, DrawnRay } from '#lib/questions/construction/answer.ts';
import { formatLength } from '#lib/questions/construction/segment-length.ts';
import type { AngleCorrection } from '#lib/questions/construction/angle.ts';
import type { Position } from '#lib/questions/construction/judge.ts';
import type { PointSolution } from '#lib/questions/construction/point.ts';
import {
	compositeCorrectionOf,
	correctionPaveLabels,
	correctionPoints,
	correctionSteps,
	type CorrectionFigure
} from '#lib/questions/construction/correction-steps.ts';
import {
	allNamedPointPositions,
	figureShapes
} from '#lib/questions/construction/positions-setup.ts';
import { namedColorTypst } from '#lib/theme/named-colors.ts';

/** Un pixel de l'écran, en cm sur la page */
const PX_CM = 0.03;
/** Tailles de l'écran (`FigureACompleterView`), en pixels */
const PX = {
	mark: 8,
	angleArc: 30,
	angleLabel: 16,
	halfAngleTick: 5,
	tickSpacing: 4,
	segmentLabel: 14,
	centerDot: 3.5,
	pointCircle: 6,
	pointName: 9,
	paveName: 7
} as const;
/** Points d'un arc tracé en ligne brisée, par tour complet */
const ARC_STEPS_PER_TURN = 120;

const GREEN = namedColorTypst('vert');
/** La réponse : trait plein */
const ANSWER = `1pt + ${GREEN}`;
/** Arête cachée d'un pavé (outil n° 102) */
const ANSWER_DASHED = `(paint: ${GREEN}, thickness: 1pt, dash: "dashed")`;
/** Traits de construction : tirets fins */
const TRACE = `(paint: ${GREEN}, thickness: 0.4pt, dash: "dashed")`;
/** Côtés d'un 4e sommet, [AA'] d'un symétrique : tirets */
const POINT_SEGMENT = `(paint: ${GREEN}, thickness: 0.6pt, dash: "dashed")`;
/** Codages : angles droits, marques, arcs d'angle */
const CODAGE = `0.6pt + ${GREEN}`;

function num(n: number): string {
	const s = (Math.round(n * 1000) / 1000).toString();
	return s === '-0' ? '0' : s;
}

const p = (q: Position) => `(${num(q.x)}, ${num(q.y)})`;

function typstString(text: string): string {
	return `"${text.replace(/\\/g, '\\\\').replace(/"/g, '\\"')}"`;
}

function unit(from: Position, to: Position): Position | null {
	const length = Math.hypot(to.x - from.x, to.y - from.y);
	return length === 0 ? null : { x: (to.x - from.x) / length, y: (to.y - from.y) / length };
}

const at = (o: Position, u: Position, r: number): Position => ({
	x: o.x + u.x * r,
	y: o.y + u.y * r
});

/**
 * Lignes cetz du corrigé, en unités du repère ; `unitCm` : longueur d'une unité sur la
 * page. Rien si le bloc n'est pas une figure à compléter à `solution: oui`.
 */
export function figureCorrectionTypst(
	node: FigureNode,
	scene: FigureScene,
	unitCm: number
): string[] {
	const construction = node.construction;
	if (!construction?.solution || construction.work) return [];
	/** Une taille de l'écran (pixels), en unités du repère */
	const px = (n: number) => (n * PX_CM) / unitCm;
	const out: string[] = [];
	const line = (a: Position, b: Position, stroke: string) =>
		out.push(`  line(${p(a)}, ${p(b)}, stroke: ${stroke})`);
	const polyline = (points: Position[], stroke: string) => {
		if (points.length >= 2) out.push(`  line(${points.map(p).join(', ')}, stroke: ${stroke})`);
	};
	const text = (q: Position, content: string, { italic = false, anchor = '' } = {}) =>
		out.push(
			`  content(${p(q)}${anchor ? `, anchor: "${anchor}"` : ''}, text(size: 9pt, fill: ${GREEN}${italic ? ', style: "italic"' : ''}, ${typstString(content)}))`
		);
	/** Droite ou demi-droite découpée à la fenêtre, segment tel quel */
	const straight = (l: DrawnLine | DrawnRay, stroke: string) => {
		const c = l.kind === 'segment' ? l : clipLineToWindow(l, scene.viewport);
		if (c) line({ x: c.x1, y: c.y1 }, { x: c.x2, y: c.y2 }, stroke);
	};
	/** Arc de centre `c`, de `from`, balayant `sweep` degrés (sens trigonométrique si > 0) */
	const arc = (c: Position, from: Position, sweep: number, stroke: string) => {
		const r = Math.hypot(from.x - c.x, from.y - c.y);
		const start = Math.atan2(from.y - c.y, from.x - c.x);
		const steps = Math.max(8, Math.ceil((Math.abs(sweep) / 360) * ARC_STEPS_PER_TURN));
		const points = Array.from({ length: steps + 1 }, (_, k) => {
			const t = start + ((sweep * Math.PI) / 180) * (k / steps);
			return { x: c.x + r * Math.cos(t), y: c.y + r * Math.sin(t) };
		});
		polyline(points, stroke);
	};
	const circle = (c: Position, radius: number, stroke: string) =>
		out.push(`  circle(${p(c)}, radius: ${num(radius)}, stroke: ${stroke}, fill: none)`);
	/** Balayage (degrés) de [c u) vers [c v), dans le sens `sens` */
	const sweepOf = (u: Position, v: Position, sens: 1 | -1) => {
		const a = Math.atan2(u.y, u.x);
		const b = Math.atan2(v.y, v.x);
		const ccw = (((b - a) % (2 * Math.PI)) + 2 * Math.PI) % (2 * Math.PI);
		const deg = (ccw * 180) / Math.PI;
		return sens === 1 ? deg : deg - 360;
	};
	/** Arc codé d'un angle et sa mesure (`angleArc` de l'écran) */
	const angleArc = (angle: AngleCorrection, label: boolean) => {
		const u = unit(angle.center, angle.from);
		const v = unit(angle.center, angle.to);
		if (!u || !v) return;
		const r = px(PX.angleArc);
		arc(angle.center, at(angle.center, u, r), sweepOf(u, v, angle.sens), CODAGE);
		if (!label) return;
		const mid = unit({ x: 0, y: 0 }, { x: u.x + v.x, y: u.y + v.y }) ?? u;
		text(at(angle.center, mid, r + px(PX.angleLabel)), `${angle.measure}°`);
	};
	/** Petit carré d'un angle droit en `center` */
	const rightCorner = (corner: { center: Position; from: Position; to: Position }) => {
		const u = unit(corner.center, corner.from);
		const v = unit(corner.center, corner.to);
		if (!u || !v) return;
		const m = px(PX.mark);
		const o = corner.center;
		polyline([at(o, u, m), at(at(o, u, m), v, m), at(o, v, m)], CODAGE);
	};
	/** `count` petits traits au milieu d'un segment (même longueur) */
	const lengthTicks = (mark: { from: Position; to: Position; count: number }) => {
		const u = unit(mark.from, mark.to);
		if (!u) return;
		const v = { x: -u.y, y: u.x };
		const middle = { x: (mark.from.x + mark.to.x) / 2, y: (mark.from.y + mark.to.y) / 2 };
		for (let k = 0; k < mark.count; k++) {
			const m = at(middle, u, (k - (mark.count - 1) / 2) * px(PX.tickSpacing));
			line(at(m, v, -px(PX.mark) / 2), at(m, v, px(PX.mark) / 2), CODAGE);
		}
	};
	/** Longueur écrite le long d'un segment, du côté gauche de [from to) */
	const segmentText = (s: { from: Position; to: Position; text: string }) => {
		const u = unit(s.from, s.to);
		if (!u) return;
		const middle = { x: (s.from.x + s.to.x) / 2, y: (s.from.y + s.to.y) / 2 };
		text(at(middle, { x: -u.y, y: u.x }, px(PX.segmentLabel)), s.text);
	};
	/**
	 * Codage d'un symétrique (`codage` de l'écran) : angle droit au pied sur l'axe (symétrie
	 * axiale), une marque sur chaque moitié ; `segment` : [AA'] en tirets
	 */
	const symmetryCodage = (
		s: { from: Position; foot: Position; at: Position; axial?: boolean },
		segment: boolean
	) => {
		if (segment) line(s.from, s.at, POINT_SEGMENT);
		const u = unit(s.foot, s.from);
		if (!u) return;
		if (s.axial)
			rightCorner({ center: s.foot, from: s.from, to: at(s.foot, { x: -u.y, y: u.x }, 1) });
		lengthTicks({ from: s.from, to: s.foot, count: 1 });
		lengthTicks({ from: s.foot, to: s.at, count: 1 });
	};
	/** Point à placer : son codage (symétrique, 4e sommet, rotation), le point et son nom */
	const pointSolution = (solution: PointSolution) => {
		for (const [from, to] of solution.sides ?? []) line(from, to, POINT_SEGMENT);
		for (const mark of solution.marks ?? []) lengthTicks(mark);
		if (solution.angle) angleArc(solution.angle, true);
		const { from, foot } = solution;
		if (from && foot) symmetryCodage({ ...solution, from, foot }, true);
		if (solution.step) {
			out.push(
				`  circle(${p(solution.at)}, radius: ${num(px(PX.centerDot))}, fill: ${GREEN}, stroke: none)`
			);
		} else circle(solution.at, px(PX.pointCircle), CODAGE);
		text(
			{ x: solution.at.x + px(PX.pointName), y: solution.at.y + px(PX.pointName) },
			solution.name.replaceAll("'", '’'),
			{ italic: true, anchor: 'south-west' }
		);
	};

	const figure: CorrectionFigure = {
		source: node.source,
		construction,
		grid: Boolean(node.header.grid)
	};
	const composite = compositeCorrectionOf(figure, []);
	const steps = correctionSteps(
		figure,
		composite,
		allNamedPointPositions(scene),
		figureShapes(scene, node.header)
	);
	const pave = construction.checks.some((c) => c.kind === 'pave');
	for (const step of steps) {
		const { checks, points, shapes, expected, epure } = step;
		// Traits de construction d'abord, la réponse par-dessus
		// Épure (chantier `epures-achras`) : ceux de l'auteur, à la place de la construction ordinaire
		for (const trait of epure ?? []) {
			if (trait.kind === 'droite' || trait.kind === 'segment') straight(trait, TRACE);
			const drawn = traitOf(trait);
			if (drawn?.kind === 'circle') circle(drawn.center, drawn.radius, TRACE);
		}
		for (const solution of epure ? [] : solutionThroughLines(checks, points, shapes)) {
			for (const guide of solution.guides) straight(guide, TRACE);
			for (const corner of solution.rightAngles) rightCorner(corner);
		}
		for (const solution of solutionCircles(checks, expected, points, shapes)) {
			for (const mediatrice of epure ? [] : solution.mediatrices) straight(mediatrice, TRACE);
			circle(solution.center, solution.radius, ANSWER);
			out.push(
				`  circle(${p(solution.center)}, radius: ${num(px(PX.centerDot))}, fill: ${GREEN}, stroke: none)`
			);
		}
		const triangle = solutionTriangle(checks, points, shapes, []);
		if (triangle) {
			for (const report of epure ? [] : triangle.arcs) circle(report.center, report.radius, TRACE);
			for (const guide of triangle.guides) straight(guide, TRACE);
			for (const mark of triangle.marks) lengthTicks(mark);
			for (const angle of triangle.angles) angleArc(angle, true);
			for (const corner of triangle.rightAngles) rightCorner(corner);
		}
		for (const solution of solutionBissectrices(checks, points)) {
			for (const report of epure ? [] : solution.arcs) circle(report.center, report.radius, TRACE);
			for (const [from, to] of [
				[solution.from, solution.middle],
				[solution.middle, solution.to]
			]) {
				angleArc({ center: solution.center, from, to, sens: solution.sens, measure: 0 }, false);
				const u = unit(solution.center, from);
				const v = unit(solution.center, to);
				const m = u && v ? unit({ x: 0, y: 0 }, { x: u.x + v.x, y: u.y + v.y }) : null;
				if (m) {
					const r = px(PX.angleArc);
					const d = px(PX.halfAngleTick);
					line(at(solution.center, m, r - d), at(solution.center, m, r + d), CODAGE);
				}
			}
		}
		for (const l of solutionLines(checks, points, [], shapes, expected)) {
			straight(l, pave && l.kind === 'segment' && l.dashed ? ANSWER_DASHED : ANSWER);
		}
		// Segment de longueur donnée : son bout nommé et sa longueur (le long d'une demi-droite
		// tracée, le trait vert ne se verrait pas)
		for (const check of checks) {
			if (check.kind !== 'segment') continue;
			const [s] = solutionLines([check], points, [], shapes, expected);
			if (s?.kind !== 'segment') continue;
			const from = { x: s.x1, y: s.y1 };
			const to = { x: s.x2, y: s.y2 };
			pointSolution({ name: check.end, at: to });
			segmentText({ from, to, text: formatLength(check.length, check.unit) });
		}
		// Médiatrice : l'angle droit au milieu et les moitiés égales, sans [AB] (déjà tracé)
		for (const m of solutionCodages(checks, points)) {
			symmetryCodage({ from: m.from, foot: m.foot, at: m.to, axial: true }, false);
		}
		for (const solution of solutionArcs(checks, points)) {
			arc(solution.center, solution.from, solution.sweep, ANSWER);
		}
		const measured = solutionSegmentMeasure(checks, points, shapes);
		if (measured) segmentText(measured);
		const triangleMeasured = solutionTriangleMeasures(checks, points, shapes, []);
		for (const s of triangleMeasured.segments) {
			line(s.from, s.to, POINT_SEGMENT);
			segmentText(s);
		}
		for (const angle of triangleMeasured.angles) angleArc(angle, true);
		const angle = solutionAngle(checks, points, shapes, []);
		if (angle) angleArc(angle, true);
	}
	for (const label of correctionPaveLabels(figure)) {
		text(
			{ x: label.at.x + px(PX.paveName), y: label.at.y + px(PX.paveName) },
			label.name.replaceAll("'", '’'),
			{ italic: true, anchor: 'south-west' }
		);
	}
	for (const solution of correctionPoints(figure, composite)) pointSolution(solution);
	return out;
}
