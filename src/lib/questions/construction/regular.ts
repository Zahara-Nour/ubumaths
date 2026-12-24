/**
 * Polygone régulier à construire dans une épure (vérification `regulier`)
 * ======================================================================
 *
 * `regulier 4 sur A ; B` : le carré de côté [AB] (déjà tracé), d'un côté ou de l'autre de (AB) ;
 * `regulier 6 dans O ; A` : l'hexagone inscrit dans le cercle de centre O, de sommet A.
 * Chantier `epures-achras`, lot 3, phase 0 validée par David le 2026-12-24.
 *
 * Juste : chaque sommet est construit et chaque côté est couvert par des segments qui ne le
 * dépassent pas (F2) ; les autres traits sont de la construction. Ordre des messages : aucun
 * côté tracé, sommet à l'œil, côté qui dépasse, autre polygone, figure pas fermée.
 *
 * @module questions/construction/regular
 */

import type { RegularCheck, RegularSides } from '#lib/ubumark/types/construction.ts';
import type { DrawnLine, DrawnObject } from './answer';
import { basePointsOf, constructionOf, isOnSomeTrait, type Trait } from './instruments';
import type { ConstructionVerdict, Position } from './judge';
import {
	NOT_CLOSED_FEEDBACK,
	carrierOf,
	coveringPiece,
	mergeSegments,
	sameLine,
	tolerance,
	type Segment
} from './polygon';
import type { FigureShapes } from './symmetry';

const REGULAR_NAMES: Record<RegularSides, { un: string; du: string }> = {
	3: { un: 'un triangle équilatéral', du: 'du triangle équilatéral' },
	4: { un: 'un carré', du: 'du carré' },
	6: { un: 'un hexagone régulier', du: 'de l’hexagone régulier' }
};

export const SIDES_OVERSHOOT_FEEDBACK = 'Tes côtés dépassent : trace-les avec l’outil Segment.';
export const REGULAR_EYEBALLED_FEEDBACK =
	'Un de tes sommets est placé à l’œil : construis-le au croisement de deux traits.';
export const regularSidesFeedback = (sides: RegularSides) =>
	`Trace les côtés ${REGULAR_NAMES[sides].du} avec l’outil Segment.`;
export const notRegularFeedback = (sides: RegularSides) =>
	`Ta figure n’est pas ${REGULAR_NAMES[sides].un}, ou n’a pas les points donnés pour sommets.`;

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class RegularAuthorError extends Error {}

const near = (p: Position, q: Position, eps: number) => Math.hypot(p.x - q.x, p.y - q.y) <= eps;

/** `p` tourné de `angle` (radians, sens direct) autour de `center` */
function rotate(p: Position, center: Position, angle: number): Position {
	const [x, y] = [p.x - center.x, p.y - center.y];
	const [cos, sin] = [Math.cos(angle), Math.sin(angle)];
	return { x: center.x + x * cos - y * sin, y: center.y + x * sin + y * cos };
}

function givenPoints(
	check: RegularCheck,
	points: ReadonlyMap<string, Position>
): [Position, Position] {
	const [p, q] = check.points.map((name) => {
		const position = points.get(name);
		if (!position)
			throw new RegularAuthorError(`verifier: le point ${name} n’existe pas dans la figure`);
		return position;
	});
	return [p, q];
}

/** Les polygones attendus : un dans le cercle, deux sur un côté (un de chaque côté de (AB)) */
function candidatesOf(check: RegularCheck, points: ReadonlyMap<string, Position>): Position[][] {
	const [p, q] = givenPoints(check, points);
	const turn = (2 * Math.PI) / check.sides;
	if (check.by === 'centre') {
		return [Array.from({ length: check.sides }, (_, k) => (k === 0 ? q : rotate(q, p, k * turn)))];
	}
	return [turn, -turn].map((angle) => {
		const vertices = [p, q];
		while (vertices.length < check.sides) {
			// Le sommet suivant : l'avant-dernier tourné autour du dernier, d'un angle intérieur
			const [before, last] = vertices.slice(-2);
			vertices.push(rotate(before, last, angle - Math.sign(angle) * Math.PI));
		}
		return vertices;
	});
}

const sidesOf = (vertices: readonly Position[]): Segment[] =>
	vertices.map((a, i) => ({ a, b: vertices[(i + 1) % vertices.length] }));

const segmentOf = (o: DrawnLine): Segment => ({ a: { x: o.x1, y: o.y1 }, b: { x: o.x2, y: o.y2 } });

/** Le segment est-il un morceau de ce côté, sans le dépasser ? */
function isWithin(segment: Segment, side: Segment, eps: number): boolean {
	const [s, c] = [carrierOf(segment), carrierOf(side)];
	return sameLine(s, c, eps) && s.t0 >= c.t0 - eps && s.t1 <= c.t1 + eps;
}

/** Le côté est-il couvert par ces segments, sans qu'aucun ne le dépasse ? */
function isTraced(side: Segment, segments: readonly Segment[], eps: number): boolean {
	const pieces = segments.filter((s) => isWithin(s, side, eps));
	return coveringPiece(side, mergeSegments(pieces, eps), eps) !== null;
}

/** Le côté est-il sur un trait droit de l'élève (droite, ou segment plus long) ? */
function isOverlaid(side: Segment, lines: readonly DrawnLine[], eps: number): boolean {
	const s = carrierOf(side);
	return lines.some((l) => {
		const piece = carrierOf(segmentOf(l));
		if (!sameLine(piece, s, eps)) return false;
		return l.kind === 'droite' || (piece.t0 <= s.t0 + eps && piece.t1 >= s.t1 - eps);
	});
}

/** Les segments font-ils le tour d'une figure ? Ceux à bout libre (un rayon) sont écartés */
function isClosed(segments: readonly Segment[], eps: number): boolean {
	let kept = [...segments];
	for (;;) {
		const joined = (p: Position) =>
			kept.filter((s) => near(p, s.a, eps) || near(p, s.b, eps)).length >= 2;
		const next = kept.filter((s) => joined(s.a) && joined(s.b));
		if (next.length === kept.length) return kept.length >= 3;
		kept = next;
	}
}

/** Les conditions de l'auteur ; que l'élève puisse la construire se prouve par sa solution */
export function assertRegular(
	check: RegularCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	const [p, q] = givenPoints(check, points);
	const [nameP, nameQ] = check.points;
	const eps = tolerance(p, q);
	if (near(p, q, eps)) {
		throw new RegularAuthorError(`verifier: regulier : ${nameP} et ${nameQ} sont au même endroit`);
	}
	const hidden = check.points.find((name) => shapes && !shapes.visiblePoints.has(name));
	if (hidden) {
		throw new RegularAuthorError(`verifier: regulier : le point ${hidden} est caché`);
	}
	if (check.by === 'cote' && shapes && !isTraced({ a: p, b: q }, shapes.segments, eps)) {
		throw new RegularAuthorError(
			`verifier: regulier : le côté [${nameP}${nameQ}] n’est pas tracé (ajouter « segment(${nameP}, ${nameQ}) »)`
		);
	}
}

export function judgeRegular(
	check: RegularCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const lines = objects.filter((o): o is DrawnLine => o.kind === 'droite' || o.kind === 'segment');
	// Point, demi-droite… : hors de la palette, réponse forgée
	if (objects.some((o) => !['droite', 'segment', 'cercle', 'report'].includes(o.kind))) {
		return { status: 'incorrect' };
	}
	const candidates = candidatesOf(check, points);
	const segments = lines.filter((l) => l.kind === 'segment').map(segmentOf);
	const eps = tolerance(...candidates.flat(), ...segments.flatMap((s) => [s.a, s.b]));
	const figureSegments: readonly Segment[] = shapes?.segments ?? [];
	const all = [...figureSegments, ...segments];

	const targets = candidates.flat();
	const isTarget = (p: Position) => targets.some((t) => near(p, t, tolerance(p, t)));
	// Compas ouvert au hasard (D4) : la perpendiculaire « de l'école » ; jamais sur un côté cherché
	const wanted = candidates
		.flatMap(sidesOf)
		.filter((s) => !isTraced(s, figureSegments, eps))
		.map((s): Trait => ({ kind: 'line', ...s }));
	const { isBuilt } = constructionOf(
		objects,
		basePointsOf(points, figureSegments),
		shapes?.traits ?? [],
		{
			noSquare: true,
			freeOpening: { isTarget: (p) => isOnSomeTrait(p, wanted), targets },
			freeOnCircles: { isTarget, targets }
		}
	);

	const overlaid = candidates.filter((vertices) =>
		sidesOf(vertices).every((s) => isTraced(s, all, eps) || isOverlaid(s, lines, eps))
	);
	const built = overlaid.filter((vertices) => vertices.every(isBuilt));
	if (built.some((vertices) => sidesOf(vertices).every((s) => isTraced(s, all, eps)))) {
		return { status: 'correct' };
	}
	if (overlaid.length > 0) {
		const feedback = built.length > 0 ? SIDES_OVERSHOOT_FEEDBACK : REGULAR_EYEBALLED_FEEDBACK;
		return { status: 'incorrect', feedback };
	}
	if (segments.length === 0) {
		return { status: 'incorrect', feedback: regularSidesFeedback(check.sides) };
	}
	if (!isClosed(all, eps)) return { status: 'incorrect', feedback: NOT_CLOSED_FEEDBACK };
	const feedback = segments.every((s) => isBuilt(s.a) && isBuilt(s.b))
		? notRegularFeedback(check.sides)
		: REGULAR_EYEBALLED_FEEDBACK;
	return { status: 'incorrect', feedback };
}

/**
 * Les côtés de la réponse : ceux que l'auteur a tracés (sa construction, dessinée à part, ne
 * vaut que de son côté de (AB)) ; aucun hors d'une épure ou si sa solution ne se calcule pas
 */
export function regularSolution(
	check: RegularCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): DrawnLine[] {
	let sides: Segment[];
	try {
		sides = candidatesOf(check, points).flatMap(sidesOf);
	} catch {
		return [];
	}
	return (shapes?.epure?.solution ?? []).filter((o): o is DrawnLine => {
		if (o.kind !== 'segment') return false;
		const segment = segmentOf(o);
		return sides.some((s) => isWithin(segment, s, tolerance(s.a, s.b)));
	});
}
