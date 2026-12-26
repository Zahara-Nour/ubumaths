/**
 * Demi-droite à tracer et point placé sous condition (outil n° 85)
 * ================================================================
 *
 * Chantier `outil-demi-droite`, phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-demi-droite-progress.md` § 1). Étapes d'une figure composée
 * (`composite.ts`) :
 *
 * - `demidroite [CD)` : une demi-droite tracée à l'outil demi-droite part de C et passe
 *   par D (par D ou par un point au-delà : c'est la même). Faux : la droite (CD), la
 *   demi-droite [DC), le segment [CD], chacun avec son message ;
 * - `point F sur (AB) hors de [AB]` : un point placé (non nommé) qui remplit la condition,
 *   sur quadrillage ; les bouts d'un segment font partie du segment. La correction et la
 *   garde de l'auteur prennent un nœud de la fenêtre qui la remplit.
 *
 * Pur : positions de la figure données par l'appelant.
 *
 * @module questions/construction/ray
 */

import {
	straightRefText,
	type PointOnCheck,
	type RayThroughCheck,
	type StraightRef
} from '#lib/ubumark/types/construction.ts';
import { isDrawnPoint, isDrawnRay, type DrawnObject } from './answer';
import { ConstructionAuthorError, type ConstructionVerdict, type Position } from './judge';
import { dot, sub, tolerance } from './polygon';
import type { FigureShapes } from './symmetry';

type Pair = readonly [string, string];

export const rayMissingFeedback = ([c, d]: Pair) => `Trace la demi-droite [${c}${d}).`;
export const rayAsLineFeedback = ([c, d]: Pair) =>
	`Tu as tracé la droite (${c}${d}) : [${c}${d}) s’arrête en ${c}, son origine.`;
export const rayReversedFeedback = ([c, d]: Pair) =>
	`Ta demi-droite part de ${d} : [${c}${d}) part de ${c} et passe par ${d}.`;
export const rayAsSegmentFeedback = ([c, d]: Pair) =>
	`Tu as tracé le segment [${c}${d}] : la demi-droite [${c}${d}) continue après ${d}.`;

/** « la droite (AB) », « le segment [AB] », « la demi-droite [AB) » */
function refPhrase(ref: StraightRef): string {
	const text = straightRefText(ref);
	if (ref.kind === 'droite') return `la droite ${text}`;
	return ref.kind === 'segment' ? `le segment ${text}` : `la demi-droite ${text}`;
}

export const pointOnMissingFeedback = (name: string) => `Place le point ${name}.`;
/** Revue : F posé sur un point déjà nommé (de la figure) ; la correction l'écarte aussi */
export const pointOnNamedFeedback = (name: string, other: string) =>
	`${name} est un nouveau point : ne le pose pas sur le point ${other}.`;
export const pointNotOnFeedback = (name: string, on: StraightRef) =>
	`${name} n’est pas sur ${refPhrase(on)}.`;

/** Le point est sur le trait interdit : « … mais pas entre A et B » pour (AB) hors de [AB] */
export function pointInsideFeedback(name: string, on: StraightRef, off: StraightRef): string {
	const [a, b] = off.points;
	const sameLine =
		on.kind === 'droite' &&
		off.kind === 'segment' &&
		new Set([...on.points, ...off.points]).size === 2;
	const but = sameLine ? `entre ${a} et ${b}` : `sur ${refPhrase(off)}`;
	return `${name} est sur ${refPhrase(off)} : place-le sur ${refPhrase(on)}, mais pas ${but}.`;
}

function positionOf(points: ReadonlyMap<string, Position>, name: string, what: string): Position {
	const position = points.get(name);
	if (!position) {
		throw new ConstructionAuthorError(
			`${what} : le point ${name} n’existe pas (ni dans la figure, ni construit à une étape d’avant)`
		);
	}
	return position;
}

/** p sur le trait droit de `from` vers `to` : la droite, le segment, ou la demi-droite d'origine `from` */
function isOn(
	p: Position,
	from: Position,
	to: Position,
	kind: StraightRef['kind'],
	eps: number
): boolean {
	const u = sub(to, from);
	const length = Math.hypot(u.x, u.y);
	if (length <= eps) return false;
	const v = sub(p, from);
	if (Math.abs(u.x * v.y - u.y * v.x) / length > eps) return false;
	if (kind === 'droite') return true;
	const t = dot(u, v) / length;
	if (t < -eps) return false;
	return kind === 'demidroite' || t <= length + eps;
}

function near(p: Position, q: Position, eps: number): boolean {
	return Math.hypot(p.x - q.x, p.y - q.y) <= eps;
}

/** `demidroite [CD)` : la demi-droite tracée ; sinon l'erreur la plus probable */
export function judgeRay(
	check: RayThroughCheck,
	points: ReadonlyMap<string, Position>,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const what = `demidroite [${check.points.join('')})`;
	const [c, d] = check.points.map((name) => positionOf(points, name, what));
	const eps = tolerance(c, d);
	const rays = objects.filter(isDrawnRay).map((r) => ({
		origin: { x: r.x1, y: r.y1 },
		through: { x: r.x2, y: r.y2 }
	}));
	const along = (origin: Position, through: Position, target: Position) =>
		isOn(target, origin, through, 'demidroite', eps) && !near(target, origin, eps);
	if (rays.some((r) => near(r.origin, c, eps) && along(r.origin, r.through, d))) {
		return { status: 'correct' };
	}
	const incorrect = (feedback: string): ConstructionVerdict => ({ status: 'incorrect', feedback });
	if (rays.some((r) => near(r.origin, d, eps) && along(r.origin, r.through, c))) {
		return incorrect(rayReversedFeedback(check.points));
	}
	const straight = objects.flatMap((o) =>
		o.kind === 'droite' || o.kind === 'segment'
			? [{ kind: o.kind, a: { x: o.x1, y: o.y1 }, b: { x: o.x2, y: o.y2 } }]
			: []
	);
	if (
		straight.some(
			(l) =>
				l.kind === 'droite' && isOn(c, l.a, l.b, 'droite', eps) && isOn(d, l.a, l.b, 'droite', eps)
		)
	) {
		return incorrect(rayAsLineFeedback(check.points));
	}
	const joins = (l: { a: Position; b: Position }) =>
		(near(l.a, c, eps) && near(l.b, d, eps)) || (near(l.a, d, eps) && near(l.b, c, eps));
	if (straight.some((l) => l.kind === 'segment' && joins(l))) {
		return incorrect(rayAsSegmentFeedback(check.points));
	}
	return incorrect(rayMissingFeedback(check.points));
}

/** La condition d'un point sous condition, prête à tester une position */
function conditionOf(
	check: PointOnCheck,
	points: ReadonlyMap<string, Position>
): { onLine: (p: Position) => boolean; offLine: (p: Position) => boolean } {
	const what = `point ${check.name}`;
	const test = (ref: StraightRef) => {
		const [a, b] = ref.points.map((name) => positionOf(points, name, what));
		const eps = tolerance(a, b);
		return (p: Position) => isOn(p, a, b, ref.kind, Math.max(eps, tolerance(p)));
	};
	const off = check.off;
	return { onLine: test(check.on), offLine: off ? test(off) : () => false };
}

/** Le nom du point de la figure (ou construit avant) posé en p ; undefined sinon */
function namedAt(p: Position, points: ReadonlyMap<string, Position>): string | undefined {
	for (const [name, q] of points) if (near(p, q, tolerance(p, q))) return name;
	return undefined;
}

/**
 * Le point de l'élève qui remplit la condition, parmi ceux qu'aucune étape d'avant n'a pris
 * (`taken`) et qui ne sont pas un point nommé (`points`) ; null sinon
 */
export function pointOnPick(
	check: PointOnCheck,
	points: ReadonlyMap<string, Position>,
	objects: readonly DrawnObject[],
	taken: readonly Position[]
): Position | null {
	const { onLine, offLine } = conditionOf(check, points);
	return (
		candidatesOf(objects, taken).find(
			(p) => onLine(p) && !offLine(p) && namedAt(p, points) === undefined
		) ?? null
	);
}

function candidatesOf(objects: readonly DrawnObject[], taken: readonly Position[]): Position[] {
	return objects
		.filter(isDrawnPoint)
		.map(({ x, y }) => ({ x, y }))
		.filter((p) => !taken.some((q) => near(p, q, tolerance(p, q))));
}

/**
 * `point F sur (AB) hors de [AB]` : un point placé remplit la condition ; F est un nouveau
 * point, posé sur un point nommé il ne compte pas (revue : comme la correction)
 */
export function judgePointOn(
	check: PointOnCheck,
	points: ReadonlyMap<string, Position>,
	objects: readonly DrawnObject[],
	taken: readonly Position[]
): ConstructionVerdict {
	const { onLine, offLine } = conditionOf(check, points);
	const candidates = candidatesOf(objects, taken);
	const fitting = candidates.filter((p) => onLine(p) && !offLine(p));
	if (fitting.some((p) => namedAt(p, points) === undefined)) return { status: 'correct' };
	if (candidates.length === 0) {
		return { status: 'incorrect', feedback: pointOnMissingFeedback(check.name) };
	}
	const named = fitting.map((p) => namedAt(p, points)).find((n) => n !== undefined);
	if (named) return { status: 'incorrect', feedback: pointOnNamedFeedback(check.name, named) };
	// Un point sur le bon trait, mais sur le trait interdit : l'essai le plus probable
	const inside = check.off && candidates.some(onLine);
	return {
		status: 'incorrect',
		feedback:
			inside && check.off
				? pointInsideFeedback(check.name, check.on, check.off)
				: pointNotOnFeedback(check.name, check.on)
	};
}

/**
 * La correction : le nœud du quadrillage, dans la fenêtre, qui remplit la condition, le plus
 * près du second point du trait (au-delà de B pour (AB) hors de [AB]), hors des points de la
 * figure ; erreur d'auteur s'il n'y en a aucun
 */
export function pointOnSolution(
	check: PointOnCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): Position {
	const text = `point ${check.name} sur ${straightRefText(check.on)}${check.off ? ` hors de ${straightRefText(check.off)}` : ''}`;
	const grid = shapes?.grid;
	const window = shapes?.window;
	if (!grid || !window) {
		throw new ConstructionAuthorError(`${text} : un point sous condition se place sur quadrillage`);
	}
	const { onLine, offLine } = conditionOf(check, points);
	const anchor = positionOf(points, check.on.points[1], text);
	const named = [...points.values()];
	let best: Position | null = null;
	let bestDistance = Infinity;
	for (let i = Math.ceil(window.xMin / grid.x); i * grid.x <= window.xMax; i++) {
		for (let j = Math.ceil(window.yMin / grid.y); j * grid.y <= window.yMax; j++) {
			const node = { x: i * grid.x + 0, y: j * grid.y + 0 };
			if (!onLine(node) || offLine(node)) continue;
			if (named.some((p) => near(p, node, tolerance(p, node)))) continue;
			const distance = Math.hypot(node.x - anchor.x, node.y - anchor.y);
			if (distance < bestDistance) {
				best = node;
				bestDistance = distance;
			}
		}
	}
	if (!best) {
		throw new ConstructionAuthorError(
			`${text} : aucun nœud du quadrillage, dans la fenêtre, ne remplit la condition`
		);
	}
	return best;
}

const STRAIGHT_ARG = String.raw`(droite|segment|demidroite)\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)`;
/** `intersection(droite(A, B), demidroite(C, D))` : deux traits droits nommés par leurs points */
const STRAIGHT_INTERSECTION_REGEX = new RegExp(
	String.raw`^intersection\(\s*${STRAIGHT_ARG}\s*,\s*${STRAIGHT_ARG}\s*\)$`
);

/** `x = demidroite(C, D)` : une ligne de la figure qui nomme un trait droit */
const NAMED_STRAIGHT_REGEX = new RegExp(
	String.raw`^\s*([A-Za-z][A-Za-z0-9_]*)\s*=\s*${STRAIGHT_ARG}\s*$`
);

/**
 * Revue : `intersection(droite(A, B), x)` avec `x = demidroite(C, D)` dans la figure → les
 * traits nommés remplacés par leur définition (un nom suivi de « ( » est une fonction)
 */
function namedStraightsResolved(expression: string, source: string): string {
	const named = new Map<string, string>();
	for (const line of source.split('\n')) {
		const match = NAMED_STRAIGHT_REGEX.exec(line);
		if (match) named.set(match[1], `${match[2]}(${match[3]}, ${match[4]})`);
	}
	if (named.size === 0) return expression;
	return expression.replace(
		/\b([A-Za-z][A-Za-z0-9_]*)\b(?!\s*\()/g,
		(word: string) => named.get(word) ?? word
	);
}

/**
 * Garde de l'auteur (outil n° 85) : le langage des figures coupe les droites qui portent
 * une demi-droite ou un segment ; le point d'intersection doit être sur les deux traits
 * eux-mêmes (une demi-droite qui part dans l'autre sens ne coupe rien)
 */
export function assertStraightIntersection(
	name: string,
	expression: string,
	at: Position | undefined,
	points: ReadonlyMap<string, Position>,
	source = ''
): void {
	const match = STRAIGHT_INTERSECTION_REGEX.exec(namedStraightsResolved(expression, source).trim());
	if (!match || !at) return;
	const refs: StraightRef[] = [
		{ kind: match[1] as StraightRef['kind'], points: [match[2], match[3]] },
		{ kind: match[4] as StraightRef['kind'], points: [match[5], match[6]] }
	];
	for (const ref of refs) {
		const a = points.get(ref.points[0]);
		const b = points.get(ref.points[1]);
		if (!a || !b) return;
		if (!isOn(at, a, b, ref.kind, tolerance(a, b, at))) {
			throw new ConstructionAuthorError(
				`point ${name} : ${refPhrase(ref)} ne coupe pas l’autre trait (leurs droites se coupent hors de ${straightRefText(ref)})`
			);
		}
	}
}
