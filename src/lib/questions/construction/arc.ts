/**
 * Arcs de cercle à tracer (vérification `arc`, outil n° 84, chantier `outil-compas-arcs`)
 * =====================================================================================
 *
 * `verifier: arc(A, O, B)`, une ligne par arc : l'élève trace au compas l'arc de centre O,
 * de A à B dans le sens trigonométrique (la convention de `arc(A, O, B)` du langage des
 * figures). Plusieurs arcs font UNE forme (le cas réel : une figure faite de quarts et de
 * demi-cercles, à reproduire dans un carré vide). Phase 0 validée par David le
 * 2026-11-29 (`docs/wip/outil-compas-arcs-progress.md` § 1 et § 1 bis).
 *
 * Tout-ou-rien. Avant tout, les morceaux de l'élève sur un même cercle (même centre, même
 * rayon) qui se suivent ou se chevauchent sont fusionnés (décision 4 : un élève lève
 * parfois le compas) ; un tour complet est le cercle entier. Puis, pour le premier arc
 * attendu qui échoue (dans l'ordre des `verifier:`) :
 *
 * 1. un morceau de l'élève le couvre (même centre, mêmes extrémités dans n'importe quel
 *    sens, même côté) → bon ; le cercle entier ne compte que si la forme en fait le tour ;
 * 2. le cercle entier de centre O par A et B → « Trace seulement l'arc… » ;
 * 3. un arc de mêmes extrémités, d'un autre centre → « … n'a pas le bon centre. » ;
 * 4. bon cercle, mêmes extrémités, l'autre côté → « … passe du mauvais côté. » ;
 * 5. sinon → « Il manque l'arc de A à B. »
 *
 * Tous bons : un morceau de l'élève qui dépasse de la forme (un arc ailleurs, un cercle,
 * un arc prolongé) → « Ta forme a un arc de trop. » (décision 3). Un morceau qui satisfait
 * un AUTRE arc attendu n'est jamais pris pour l'essai raté de celui-ci.
 *
 * Pur : les positions des points de la figure sont données par l'appelant.
 *
 * @module questions/construction/arc
 */

import { arcText, type ArcCheck } from '#lib/ubumark/types/construction.ts';
import type { DrawnObject } from './answer';
import { isInFrame } from './instruments';
import type { ConstructionVerdict, Position } from './judge';
import { tolerance } from './polygon';
import type { FigureShapes } from './symmetry';

export const arcMissingFeedback = (a: string, b: string) => `Il manque l’arc de ${a} à ${b}.`;
export const arcFullCircleFeedback = (a: string, b: string) =>
	`Trace seulement l’arc de ${a} à ${b}, pas le cercle entier.`;
export const arcWrongCenterFeedback = (a: string, b: string) =>
	`Ton arc de ${a} à ${b} n’a pas le bon centre.`;
export const arcWrongSideFeedback = (a: string, b: string) =>
	`Ton arc de ${a} à ${b} passe du mauvais côté.`;
export const EXTRA_ARC_FEEDBACK = 'Ta forme a un arc de trop.';

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class ArcAuthorError extends Error {}

export function isArcCheck(check: { kind: string }): check is ArcCheck {
	return check.kind === 'arc';
}

const TAU = 2 * Math.PI;

/**
 * Un morceau de cercle : centre, rayon, angle de départ (radians, dans [0, 2π[) et angle
 * balayé dans le sens trigonométrique (radians, dans ]0, 2π] ; 2π : le cercle entier)
 */
interface Piece {
	center: Position;
	radius: number;
	start: number;
	sweep: number;
}

/** Un arc attendu, à la correction : centre, départ, arrivée, angle balayé en degrés (> 0) */
export interface ArcSolution {
	center: Position;
	from: Position;
	to: Position;
	sweep: number;
}

const distance = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);

/** Un angle ramené dans [0, 2π[ */
function turn(angle: number): number {
	const m = angle % TAU;
	return m < 0 ? m + TAU : m;
}

function sameCircle(p: Omit<Piece, 'start' | 'sweep'>, q: Omit<Piece, 'start' | 'sweep'>) {
	const eps = tolerance(p.center, q.center, { x: p.radius, y: q.radius });
	return distance(p.center, q.center) <= eps && Math.abs(p.radius - q.radius) <= eps;
}

/** La tolérance de la figure, en angle, sur ce cercle */
function angleEps(p: Omit<Piece, 'start' | 'sweep'>): number {
	return tolerance(p.center, { x: p.radius, y: p.radius }) / p.radius;
}

const isFull = (p: Piece) => p.sweep >= TAU - angleEps(p);

function samePoint(p: Position, q: Position): boolean {
	return distance(p, q) <= tolerance(p, q);
}

function pointAt(p: Omit<Piece, 'start' | 'sweep'>, angle: number): Position {
	return {
		x: p.center.x + p.radius * Math.cos(angle) + 0,
		y: p.center.y + p.radius * Math.sin(angle) + 0
	};
}

/** Un trait du compas de l'élève : un arc ou un cercle (le tour complet) ; null sinon */
function pieceOf(object: DrawnObject): Piece | null {
	if (object.kind === 'cercle') {
		const radius = Math.hypot(object.x - object.cx, object.y - object.cy);
		return { center: { x: object.cx, y: object.cy }, radius, start: 0, sweep: TAU };
	}
	if (object.kind !== 'arc') return null;
	const radius = Math.hypot(object.sx - object.cx, object.sy - object.cy);
	const from = Math.atan2(object.sy - object.cy, object.sx - object.cx);
	const swept = (object.deg * Math.PI) / 180;
	// Dans le sens des aiguilles d'une montre : le même arc, parcouru depuis son arrivée
	const start = swept > 0 ? from : from + swept;
	return {
		center: { x: object.cx, y: object.cy },
		radius,
		start: turn(start),
		sweep: Math.abs(swept)
	};
}

/** Les morceaux d'un même cercle, réunis : ceux qui se suivent ou se chevauchent n'en font qu'un */
function unionOnCircle(group: readonly Piece[]): Piece[] {
	const { center, radius } = group[0];
	const full: Piece = { center, radius, start: 0, sweep: TAU };
	if (group.some(isFull)) return [full];
	const eps = angleEps(group[0]);
	const spans = group
		.map((p) => ({ start: p.start, end: p.start + p.sweep }))
		.sort((p, q) => p.start - q.start);
	const merged: { start: number; end: number }[] = [];
	for (const span of spans) {
		const last = merged.at(-1);
		if (last && span.start <= last.end + eps) last.end = Math.max(last.end, span.end);
		else merged.push({ ...span });
	}
	// Le tour : le dernier morceau, au-delà de 2π, peut rejoindre les premiers
	while (merged.length > 1) {
		const first = merged[0];
		const last = merged[merged.length - 1];
		if (last.end + eps < first.start + TAU) break;
		last.end = Math.max(last.end, first.end + TAU);
		merged.shift();
	}
	return merged.map((span) =>
		span.end - span.start >= TAU - eps
			? full
			: { center, radius, start: turn(span.start), sweep: span.end - span.start }
	);
}

/** Les morceaux réunis, cercle par cercle */
function mergePieces(pieces: readonly Piece[]): Piece[] {
	const groups: Piece[][] = [];
	for (const piece of pieces) {
		const group = groups.find((g) => sameCircle(g[0], piece));
		if (group) group.push(piece);
		else groups.push([piece]);
	}
	return groups.flatMap(unionOnCircle);
}

/** `outer` couvre-t-il `inner` (même cercle, l'intervalle d'angles de `inner` dans le sien) ? */
function covers(outer: Piece, inner: Piece): boolean {
	if (!sameCircle(outer, inner)) return false;
	if (isFull(outer)) return true;
	const eps = angleEps(outer);
	let offset = turn(inner.start - outer.start);
	if (offset > TAU - eps) offset -= TAU;
	return offset + inner.sweep <= outer.sweep + eps;
}

/** Les deux bouts du morceau sont-ils A et B, dans un sens ou dans l'autre ? */
function endsAre(piece: Piece, a: Position, b: Position): boolean {
	const s = pointAt(piece, piece.start);
	const e = pointAt(piece, piece.start + piece.sweep);
	return (samePoint(s, a) && samePoint(e, b)) || (samePoint(s, b) && samePoint(e, a));
}

function positionOf(points: ReadonlyMap<string, Position>, name: string): Position {
	const position = points.get(name);
	if (!position) throw new ArcAuthorError(`verifier: le point ${name} n’existe pas dans la figure`);
	return position;
}

/** L'arc attendu : de A à B autour de O, dans le sens trigonométrique */
function expectedPiece(check: ArcCheck, points: ReadonlyMap<string, Position>): Piece {
	const [a, o, b] = check.points.map((name) => positionOf(points, name));
	const start = Math.atan2(a.y - o.y, a.x - o.x);
	const end = Math.atan2(b.y - o.y, b.x - o.x);
	return { center: o, radius: distance(o, a), start: turn(start), sweep: turn(end - start) };
}

const isOnGrid = (value: number, step: number, eps: number) =>
	Math.abs(value / step - Math.round(value / step)) * step <= eps;

/** L'arc tient-il dans la fenêtre ? Ses bouts, et ses points les plus hauts, bas, à gauche, à droite */
function fitsInFrame(piece: Piece, window: NonNullable<FigureShapes['window']>): boolean {
	const angles = [piece.start, piece.start + piece.sweep];
	for (let k = 0; k < 4; k++) {
		const angle = (k * Math.PI) / 2;
		if (turn(angle - piece.start) <= piece.sweep) angles.push(angle);
	}
	return angles.every((angle) => isInFrame(pointAt(piece, angle), window));
}

/**
 * Les arcs sont-ils faisables ? Erreur d'AUTEUR sinon : point inconnu ou invisible,
 * centre ou extrémités confondus, A et B pas sur le même cercle de centre O, point hors
 * d'un nœud sur quadrillage (le compas s'y aimante), arc hors de la fenêtre, deux fois
 * le même arc.
 */
export function assertArcs(
	checks: readonly ArcCheck[],
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	if (!shapes) {
		throw new ArcAuthorError('Case « figure » : traits de la figure non fournis au juge (arc)');
	}
	const seen: { check: ArcCheck; piece: Piece }[] = [];
	for (const check of checks) {
		const label = `verifier: ${arcText(check.points)}`;
		const [a, o, b] = check.points;
		const [pa, po, pb] = check.points.map((name) => positionOf(points, name));
		const hidden = check.points.find((name) => !shapes.visiblePoints.has(name));
		if (hidden) {
			throw new ArcAuthorError(
				`${label} : ${hidden} n’est pas visible (l’élève ne peut pas y piquer le compas)`
			);
		}
		for (const [p, q, np, nq] of [
			[po, pa, o, a],
			[po, pb, o, b],
			[pa, pb, a, b]
		] as const) {
			if (samePoint(p, q))
				throw new ArcAuthorError(`${label} : ${np} et ${nq} sont au même endroit`);
		}
		const eps = tolerance(po, pa, pb);
		if (Math.abs(distance(po, pa) - distance(po, pb)) > eps) {
			throw new ArcAuthorError(
				`${label} : ${a} et ${b} ne sont pas sur le même cercle de centre ${o} (${o}${a} ≠ ${o}${b})`
			);
		}
		const { grid, window } = shapes;
		if (grid) {
			const off = check.points.find((name) => {
				const p = positionOf(points, name);
				return !(isOnGrid(p.x, grid.x, eps) && isOnGrid(p.y, grid.y, eps));
			});
			if (off) {
				throw new ArcAuthorError(
					`${label} : ${off} n’est pas sur un nœud du quadrillage (le compas s’y aimante)`
				);
			}
		}
		const piece = expectedPiece(check, points);
		if (window && !fitsInFrame(piece, window)) {
			throw new ArcAuthorError(
				`${label} : l’arc sort de la fenêtre (l’élève doit le voir en entier) : agrandir la fenêtre`
			);
		}
		const twin = seen.find((other) => covers(other.piece, piece) && covers(piece, other.piece));
		if (twin) {
			throw new ArcAuthorError(
				`verifier: ${arcText(twin.check.points)} et ${arcText(check.points)} sont le même arc`
			);
		}
		seen.push({ check, piece });
	}
}

/**
 * Verdict (voir l'en-tête). Une réponse avec autre chose qu'un arc ou un cercle (outils
 * absents de la palette, qui n'a que le compas) est forgée.
 */
export function judgeArcs(
	checks: readonly ArcCheck[],
	points: ReadonlyMap<string, Position>,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	if (objects.some((o) => o.kind !== 'arc' && o.kind !== 'cercle')) return { status: 'incorrect' };
	const drawn = mergePieces(objects.flatMap((o) => pieceOf(o) ?? []));
	const expected = checks.map((check) => ({ check, piece: expectedPiece(check, points) }));
	const form = mergePieces(expected.map((e) => e.piece));
	/** Le morceau est-il dans la forme (il ne dépasse d'aucun arc attendu) ? */
	const inForm = (p: Piece) => form.some((f) => covers(f, p));
	for (const { check, piece } of expected) {
		const [a, , b] = check.points;
		const pa = positionOf(points, a);
		const pb = positionOf(points, b);
		const onCircle = drawn.filter((p) => sameCircle(p, piece));
		// Le cercle entier ne vaut l'arc que si la forme fait le tour du cercle
		if (onCircle.some((p) => covers(p, piece) && (!isFull(p) || inForm(p)))) continue;
		if (onCircle.some(isFull)) {
			return { status: 'incorrect', feedback: arcFullCircleFeedback(a, b) };
		}
		// Un morceau qui est dans la forme est celui d'un AUTRE arc attendu, pas un essai de celui-ci
		const tries = drawn.filter((p) => !isFull(p) && !inForm(p) && endsAre(p, pa, pb));
		if (tries.some((p) => !sameCircle(p, piece))) {
			return { status: 'incorrect', feedback: arcWrongCenterFeedback(a, b) };
		}
		if (tries.length > 0) return { status: 'incorrect', feedback: arcWrongSideFeedback(a, b) };
		return { status: 'incorrect', feedback: arcMissingFeedback(a, b) };
	}
	if (drawn.some((p) => !inForm(p))) return { status: 'incorrect', feedback: EXTRA_ARC_FEEDBACK };
	return { status: 'correct' };
}

/** Les arcs attendus, pour la correction (un point inconnu : l'arc est omis) */
export function arcSolution(
	checks: readonly ArcCheck[],
	points: ReadonlyMap<string, Position>
): ArcSolution[] {
	return checks.flatMap((check): ArcSolution[] => {
		const [a, o, b] = check.points.map((name) => points.get(name));
		if (!a || !o || !b || samePoint(a, o)) return [];
		const piece = expectedPiece(check, points);
		return [{ center: o, from: a, to: b, sweep: (piece.sweep * 180) / Math.PI }];
	});
}
