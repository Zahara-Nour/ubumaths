/**
 * Losange à construire (vérifications `losange A ; B ; C ; D : AB = 5 cm ; AC = 8 cm`
 * et `losange A ; B ; C ; D : DAB = 60`)
 * ==================================================================================
 *
 * Outil n° 106 (lot `triangle-losange`), phase 0 validée par David le 2026-11-30
 * (`docs/wip/outil-triangle-losange-progress.md` § 2). Papier uni, seul dans la figure.
 *
 * - **Par la diagonale** : [AC] est tracée ; l'élève ouvre le compas à AB sur la
 *   règle, le pique en A puis en C, prend les deux croisements (B d'un côté de (AC),
 *   D de l'autre) et trace les quatre côtés.
 * - **Par un angle** : [AB] est tracé (sa longueur est le côté) ; l'élève trace au
 *   rapporteur le côté d'angle en A, y place D à AB (règle graduée ou compas), puis
 *   C au croisement des arcs de rayon AB centrés en B et en D.
 *
 * Le juge regarde le RÉSULTAT (Q4), comme le rectangle sans équerre : sommets
 * construits (`builtPredicate`), côtés aux bonnes longueurs, angle juste ; toute
 * méthode juste passe. Les deux côtés de la droite donnée sont justes.
 *
 * Ordre des messages : réponse forgée ; aucun côté ; figure pas fermée ; plusieurs
 * losanges ; puis, sommet par sommet : sommet à l'œil, angle faux (par un angle),
 * côtés de mauvaise longueur ; enfin trait de trop, trait qui dépasse (les
 * diagonales et le côté d'angle prolongé au-delà de D sont admis).
 *
 * @module questions/construction/losange
 */

import type { LengthUnit, LosangeCheck } from '#lib/ubumark/types/construction.ts';
import { protractorFits, protractorRadiusOf, protractorWindowError } from './angle';
import type { DrawnLine, DrawnObject, DrawnRegle, DrawnRepere } from './answer';
import { centeredRulerEyeballedFeedback, compassGraduationOf } from './circle';
import { builtPredicate, notExactSideFeedback } from './diagonal-rectangle';
import {
	angleSideVertex,
	basePointsOf,
	constructionOf,
	distanceToTrait,
	isInFrame,
	repereAt,
	traitOf
} from './instruments';
import type { ConstructionVerdict, Position } from './judge';
import {
	EXTRA_SEGMENT_FEEDBACK,
	NOT_CLOSED_FEEDBACK,
	OVERSHOOT_FEEDBACK,
	carrierOf,
	coveringPiece,
	leftoverFeedback,
	mergeSegments,
	sameLine,
	tolerance,
	type Carrier,
	type Segment
} from './polygon';
import { formatLength, rulerLengthOf } from './segment-length';
import type { FigureShapes } from './symmetry';
import {
	ruledGraduationOf,
	vertexEyeballedFeedback,
	vertexOffGraduationFeedback,
	wrongAngleTriangleFeedback,
	wrongRuledLengthFeedback,
	wrongScaleAngleFeedback,
	type TriangleCorrection
} from './triangle';

export const losangeSidesFeedback = (names: readonly string[]) =>
	`Trace les côtés du losange ${names.join('')}.`;
export const sideEyeballedAngleFeedback = (a: string, d: string) =>
	`Ton sommet ${d} est placé à l’œil : trace [${a}${d}] avec le rapporteur.`;
export const severalLosangesFeedback = (names: readonly string[]) =>
	`Trace un seul losange ${names.join('')}.`;

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class LosangeAuthorError extends Error {}

/** Un losange plus plat que ça (hauteur, en cm) est refusé à l'écriture */
const MIN_HEIGHT = 0.5;
const ANGLE_EPSILON = 1e-6;

type Length = { length: number; unit: LengthUnit };

/** Un des losanges attendus : ses quatre sommets */
interface Candidate {
	a: Position;
	b: Position;
	c: Position;
	d: Position;
}

/** Le cadre de la figure */
interface Setting {
	/** Les deux points donnés : A et C (diagonale), A et B (angle) */
	p: Position;
	q: Position;
	/** Longueur du côté, dans l'unité de la figure (1 unité = 1 cm, ADR 0036) */
	side: number;
	/** Le côté tel que l'élève le lit sur la règle */
	expected: Length;
	/** Les losanges attendus qui tiennent dans la fenêtre */
	candidates: Candidate[];
	rulerLength: number;
}

const distance = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);
const near = (p: Position, q: Position, eps: number) => distance(p, q) <= eps;
const plus = (p: Position, u: Position, k: number): Position => ({
	x: p.x + u.x * k + 0,
	y: p.y + u.y * k + 0
});

/** De quel côté de (PQ) est r : +1, -1, 0 (sur la droite) */
function sideOf(p: Position, q: Position, r: Position, eps: number): 1 | -1 | 0 {
	const h = ((q.x - p.x) * (r.y - p.y) - (q.y - p.y) * (r.x - p.x)) / distance(p, q);
	return h > eps ? 1 : h < -eps ? -1 : 0;
}

/** Angle (degrés, 0..180) entre [VW) et [VP) */
function angleBetween(v: Position, w: Position, p: Position): number {
	const u = { x: w.x - v.x, y: w.y - v.y };
	const t = { x: p.x - v.x, y: p.y - v.y };
	return (Math.atan2(Math.abs(u.x * t.y - u.y * t.x), u.x * t.x + u.y * t.y) * 180) / Math.PI;
}

function labelOf(check: LosangeCheck): string {
	return `losange ${check.points.join('')}`;
}

function settingOf(
	check: LosangeCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): Setting {
	const label = labelOf(check);
	const [nameA, nameB, nameC, nameD] = check.points;
	const byDiagonal = check.construction.by === 'diagonale';
	const [nameP, nameQ] = byDiagonal ? [nameA, nameC] : [nameA, nameB];
	const p = points.get(nameP);
	const q = points.get(nameQ);
	if (!p) throw new LosangeAuthorError(`${label} : le point ${nameP} n’existe pas dans la figure`);
	if (!q) throw new LosangeAuthorError(`${label} : le point ${nameQ} n’existe pas dans la figure`);
	for (const name of check.points.filter((n) => n !== nameP && n !== nameQ)) {
		if (points.has(name)) {
			throw new LosangeAuthorError(
				`${label} : ${name} est déjà un point de la figure (l’élève le construit : retirer ${name} de la figure)`
			);
		}
	}
	const pq = distance(p, q);
	if (pq <= tolerance(p, q)) {
		throw new LosangeAuthorError(`${label} : ${nameP} et ${nameQ} sont au même endroit`);
	}
	// [PQ] tracé : un segment de la figure de bouts P et Q
	const eps = tolerance(p, q);
	const traced = (shapes?.segments ?? []).some(
		(s) => (near(s.a, p, eps) && near(s.b, q, eps)) || (near(s.a, q, eps) && near(s.b, p, eps))
	);
	const what = byDiagonal ? 'la diagonale' : 'le côté';
	if (!traced) {
		throw new LosangeAuthorError(
			`${label} : ${what} [${nameP}${nameQ}] doit être tracé${byDiagonal ? 'e' : ''} dans la figure (« s = segment(${nameP}, ${nameQ}) »)`
		);
	}
	const window = shapes?.window ?? null;
	if (!window) throw new LosangeAuthorError(`${label} : la fenêtre est exigée (fenetre: …)`);
	const rulerLength = rulerLengthOf(window);
	const u = { x: (q.x - p.x) / pq, y: (q.y - p.y) / pq };
	const n = { x: -u.y, y: u.x };
	let side: number;
	let expected: Length;
	let candidates: Candidate[];
	if (check.construction.by === 'diagonale') {
		const { diagonal: written } = check.construction;
		if (Math.abs(pq * 10 - written.length) > 1e-6) {
			throw new LosangeAuthorError(
				`${label} : [${nameA}${nameC}] mesure ${formatLength(Math.round(pq * 10), written.unit)} dans la figure, pas ${formatLength(written.length, written.unit)} (1 unité = 1 cm)`
			);
		}
		expected = check.construction.side;
		side = expected.length / 10;
		const half = Math.sqrt(Math.max(0, side * side - (pq / 2) ** 2));
		if (half < MIN_HEIGHT) {
			throw new LosangeAuthorError(
				`${label} : losange presque plat (B et D à moins de ${formatLength(MIN_HEIGHT * 10, 'cm')} de [${nameA}${nameC}]) : allonger le côté`
			);
		}
		const o = plus(p, u, pq / 2);
		// Un seul losange : B d'un côté de (AC), D de l'autre ; les deux noms se valent
		candidates = ([1, -1] as const).map((sens) => ({
			a: p,
			b: plus(o, n, half * sens),
			c: q,
			d: plus(o, n, -half * sens)
		}));
	} else {
		const mm = Math.round(pq * 10);
		if (Math.abs(pq * 10 - mm) > 1e-6) {
			throw new LosangeAuthorError(
				`${label} : [${nameA}${nameB}] ne mesure pas un nombre entier de millimètres (1 unité = 1 cm)`
			);
		}
		const windowError = protractorWindowError(window);
		if (windowError) throw new LosangeAuthorError(`${label} : ${windowError}`);
		const { measure } = check.construction;
		side = pq;
		expected = { length: mm, unit: 'cm' };
		if (side * Math.sin((measure * Math.PI) / 180) < MIN_HEIGHT) {
			throw new LosangeAuthorError(
				`${label} : losange presque plat (hauteur de moins de ${formatLength(MIN_HEIGHT * 10, 'cm')}) : changer l’angle ou allonger [${nameA}${nameB}]`
			);
		}
		const radius = protractorRadiusOf(window);
		candidates = ([1, -1] as const)
			.filter((sens) => protractorFits(p, u, sens, radius, window))
			.map((sens) => {
				const turn = (sens * measure * Math.PI) / 180;
				const v = {
					x: u.x * Math.cos(turn) - u.y * Math.sin(turn),
					y: u.x * Math.sin(turn) + u.y * Math.cos(turn)
				};
				const d = plus(p, v, side);
				return { a: p, b: q, c: plus(q, v, side), d };
			});
		if (candidates.length === 0) {
			throw new LosangeAuthorError(
				`${label} : le rapporteur posé en ${nameA} sort de la figure, d’un côté de (${nameA}${nameB}) comme de l’autre : éloigner [${nameA}${nameB}] du bord ou agrandir la fenêtre`
			);
		}
	}
	if (Math.max(pq, side) > rulerLength + 1e-9) {
		throw new LosangeAuthorError(
			`${label} : le losange est plus grand que la règle (${rulerLength} cm) : agrandir la fenêtre`
		);
	}
	const fitting = candidates.filter((k) => [k.b, k.c, k.d].every((x) => isInFrame(x, window)));
	if (fitting.length === 0 || (byDiagonal && fitting.length < candidates.length)) {
		throw new LosangeAuthorError(
			byDiagonal
				? `${label} : les sommets ${nameB} et ${nameD} doivent tenir dans la fenêtre, de part et d’autre de (${nameA}${nameC}) : agrandir la fenêtre`
				: `${label} : les sommets ${nameC} et ${nameD} sortent de la fenêtre des deux côtés de (${nameA}${nameB}) : agrandir la fenêtre`
		);
	}
	return { p, q, side, expected, candidates: fitting, rulerLength };
}

/** La vérification est-elle faisable ? Erreur d'AUTEUR sinon */
export function assertLosange(
	check: LosangeCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	settingOf(check, points, shapes);
}

/** Le morceau est-il dans le segment [PQ] (sur sa droite, entre ses bouts) ? */
function within(piece: Carrier, p: Position, q: Position, eps: number): boolean {
	const s = carrierOf({ a: p, b: q });
	return sameLine(piece, s, eps) && piece.t0 >= s.t0 - eps && piece.t1 <= s.t1 + eps;
}

/** Le morceau est-il sur la demi-droite [PQ) ? */
function onRay(piece: Carrier, p: Position, q: Position, eps: number): boolean {
	const s = carrierOf({ a: p, b: q });
	if (!sameLine(piece, s, eps)) return false;
	const tp = piece.u.x * p.x + piece.u.y * p.y;
	const tq = piece.u.x * q.x + piece.u.y * q.y;
	return tq > tp ? piece.t0 >= tp - eps : piece.t1 <= tp + eps;
}

/** Message d'un côté [PQ] qui n'a pas la longueur du losange ; null s'il l'a */
function sideFeedback(
	p: Position,
	q: Position,
	names: [string, string],
	setting: Setting,
	eps: number
): string | null {
	const length = distance(p, q);
	if (Math.abs(length - setting.side) <= eps) return null;
	const mm = Math.round(length * 10);
	return mm === setting.expected.length
		? notExactSideFeedback(names[0], names[1], setting.expected)
		: wrongRuledLengthFeedback(names[0], names[1], mm, setting.expected);
}

export function judgeLosange(
	check: LosangeCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const setting = settingOf(check, points, shapes);
	const figure = shapes as FigureShapes;
	const names = check.points;
	const [nameA, nameB, nameC, nameD] = names;
	const byAngle = check.construction.by === 'angle';
	// Hors palette (un point, un report, une droite, un repère sans rapporteur) : réponse forgée
	const allowed: readonly DrawnObject['kind'][] = byAngle
		? ['segment', 'cercle', 'regle', 'repere']
		: ['segment', 'cercle', 'regle'];
	if (objects.some((x) => !allowed.includes(x.kind))) return { status: 'incorrect' };
	const incorrect = (feedback: string): ConstructionVerdict => ({ status: 'incorrect', feedback });
	const { p, q } = setting;
	const drawn: Segment[] = objects
		.filter((x): x is DrawnLine => x.kind === 'segment')
		.map((s) => ({ a: { x: s.x1, y: s.y1 }, b: { x: s.x2, y: s.y2 } }));
	const eps = tolerance(p, q, ...drawn.flatMap((s) => [s.a, s.b]));
	const pieces = mergeSegments(drawn, eps);
	const covered = (x: Position, y: Position) => coveringPiece({ a: x, b: y }, pieces, eps) !== null;
	const side = (x: Position) => sideOf(p, q, x, eps);

	// Les sommets possibles : bouts de segments hors de la droite donnée
	const vertices: Position[] = [];
	for (const x of drawn.flatMap((s) => [s.a, s.b])) {
		if (side(x) === 0) continue;
		if (!vertices.some((v) => near(v, x, eps))) vertices.push(x);
	}
	// Par la diagonale : A – x – C – y, x et y de part et d'autre de (AC) ; par un angle :
	// A – x (D) – y (C) – B, du même côté de (AB)
	const closed: [Position, Position][] = [];
	for (const x of vertices) {
		for (const y of vertices) {
			if (x === y) continue;
			if (byAngle) {
				if (side(x) === side(y) && covered(p, x) && covered(x, y) && covered(y, q)) {
					closed.push([x, y]);
				}
			} else if (
				side(x) === 1 &&
				side(y) === -1 &&
				covered(p, x) &&
				covered(x, q) &&
				covered(q, y) &&
				covered(y, p)
			) {
				closed.push([x, y]);
			}
		}
	}
	if (closed.length === 0) {
		const atEnd = (x: Position) => near(x, p, eps) || near(x, q, eps);
		const started = drawn.some(
			(s) => (atEnd(s.a) && side(s.b) !== 0) || (atEnd(s.b) && side(s.a) !== 0)
		);
		return incorrect(started ? NOT_CLOSED_FEEDBACK : losangeSidesFeedback(names));
	}
	// Par un angle, diagonales tracées : A – C – D – B ferme aussi ; garder, pour une même
	// paire, l'ordre le plus près du losange (AD et BC les plus près du côté)
	const score = ([u, v]: [Position, Position]) =>
		Math.abs(distance(p, u) - setting.side) + Math.abs(distance(q, v) - setting.side);
	const pairs = closed.filter(([u, v], i) =>
		closed.every(([s, t], j) => {
			if (s !== v || t !== u) return true;
			const [mine, other] = [score([u, v]), score([s, t])];
			return mine < other || (mine === other && i < j);
		})
	);
	if (pairs.length > 1) return incorrect(severalLosangesFeedback(names));
	const [x, y] = pairs[0];
	const base = basePointsOf(points, figure.segments);
	const isBuilt = builtPredicate(objects, base, figure.traits, setting.rulerLength);

	/**
	 * Sommet non construit : le compas a servi, ouvert à l'œil (un compas piqué en un des
	 * `centers` passe par le sommet, ni ouvert sur une graduation d'une règle posée avant lui,
	 * ni passant par un point de la figure), ou pas du tout
	 */
	const eyeballed = (name: string, vertex: Position, centers: readonly Position[]) =>
		objects.some((o, i) => {
			if (o.kind !== 'cercle') return false;
			const center = { x: o.cx, y: o.cy };
			const through = { x: o.x, y: o.y };
			if (!centers.some((k) => near(center, k, eps))) return false;
			if (Math.abs(distance(center, vertex) - distance(center, through)) > eps) return false;
			if (base.some((k) => near(k, through, eps))) return false;
			const rulers = objects.slice(0, i).filter((r): r is DrawnRegle => r.kind === 'regle');
			return compassGraduationOf(o, rulers, setting.rulerLength) === null;
		})
			? centeredRulerEyeballedFeedback()
			: vertexEyeballedFeedback(name);

	let vertices4: [Position, Position, Position, Position];
	if (!byAngle) {
		// B et D se valent (symétrie du losange) : le message de l'essai le plus avancé
		const attempt = (b: Position, d: Position): { rank: number; feedback: string | null } => {
			const steps: (() => string | null)[] = [
				() => (isBuilt(b) ? null : eyeballed(nameB, b, [p, q])),
				() => sideFeedback(p, b, [nameA, nameB], setting, eps),
				() => sideFeedback(b, q, [nameB, nameC], setting, eps),
				() => (isBuilt(d) ? null : eyeballed(nameD, d, [p, q])),
				() => sideFeedback(q, d, [nameC, nameD], setting, eps),
				() => sideFeedback(d, p, [nameD, nameA], setting, eps)
			];
			for (const [rank, step] of steps.entries()) {
				const feedback = step();
				if (feedback) return { rank, feedback };
			}
			return { rank: steps.length, feedback: null };
		};
		const first = attempt(x, y);
		const second = attempt(y, x);
		const best = second.rank > first.rank ? second : first;
		if (best.feedback) return incorrect(best.feedback);
		const [b, d] = best === first ? [x, y] : [y, x];
		vertices4 = [p, b, q, d];
	} else {
		const { measure } = check.construction as { measure: number };
		const [d, c] = [x, y];
		const a = p;
		const b = q;
		const construction = constructionOf(objects, base, figure.traits);
		const marks = objects.filter((o): o is DrawnRepere => o.kind === 'repere');
		// Les côtés d'angle construits partis de A qui passent par D
		const angleSides = objects.filter((o, i) => {
			if (!construction.built.has(i)) return false;
			const vertex = angleSideVertex(o, marks, construction);
			if (!vertex || !near(vertex, a, tolerance(a))) return false;
			const trait = traitOf(o);
			return trait !== null && distanceToTrait(d, trait) <= eps;
		});
		const dBuilt =
			isBuilt(d) ||
			(angleSides.length > 0 && ruledGraduationOf(d, a, objects, setting.rulerLength) !== null);
		if (!dBuilt) {
			if (angleSides.length === 0) return incorrect(sideEyeballedAngleFeedback(nameA, nameD));
			const opened = eyeballed(nameD, d, [a]);
			return incorrect(
				opened === centeredRulerEyeballedFeedback()
					? opened
					: vertexOffGraduationFeedback(nameA, nameD)
			);
		}
		const measured = angleBetween(a, b, d);
		if (Math.abs(measured - measure) > ANGLE_EPSILON) {
			const name = `${nameD}${nameA}${nameB}`;
			return incorrect(
				// Mauvaise graduation seulement si le repère qui porte [AD) est centré en A (revue : le
				// rapporteur posé en B, bien lu, donne aussi 180 − a en A, sans faute de lecture)
				Math.abs(measured - (180 - measure)) <= ANGLE_EPSILON &&
					marks.some(
						(m) =>
							near({ x: m.vx, y: m.vy }, a, tolerance(a)) && sideOf(a, d, repereAt(m), eps) === 0
					)
					? wrongScaleAngleFeedback(name, measured, measure)
					: wrongAngleTriangleFeedback(name, measured, measure)
			);
		}
		const sideAD = sideFeedback(a, d, [nameA, nameD], setting, eps);
		if (sideAD) return incorrect(sideAD);
		const isBuiltFromD = builtPredicate(objects, [...base, d], figure.traits, setting.rulerLength);
		if (!isBuiltFromD(c)) return incorrect(eyeballed(nameC, c, [b, d]));
		const sideError =
			sideFeedback(b, c, [nameB, nameC], setting, eps) ??
			sideFeedback(d, c, [nameD, nameC], setting, eps);
		if (sideError) return incorrect(sideError);
		vertices4 = [a, b, c, d];
	}

	// Traits admis en plus des côtés : les diagonales, et (par un angle) le côté d'angle
	// prolongé au-delà de D, sur la demi-droite [AD)
	const [a, b, c, d] = vertices4;
	let overshoot = false;
	const rest = pieces.filter((piece) => {
		if (byAngle && onRay(piece, a, d, eps) && sameLine(piece, carrierOf({ a, b: d }), eps)) {
			return false;
		}
		for (const [u, v] of [
			[a, c],
			[b, d]
		] as const) {
			if (!sameLine(piece, carrierOf({ a: u, b: v }), eps)) continue;
			if (!within(piece, u, v, eps)) overshoot = true;
			return false;
		}
		return true;
	});
	const leftover = leftoverFeedback([a, b, c, d], rest, eps);
	if (leftover === EXTRA_SEGMENT_FEEDBACK) return incorrect(leftover);
	if (leftover || overshoot) return incorrect(OVERSHOOT_FEEDBACK);
	return { status: 'correct' };
}

/**
 * Le losange de la correction : celui dont un sommet à construire est le plus près
 * d'un bout tracé par l'élève, sinon le plus haut ; null si rien ne tient
 */
function solutionCandidate(
	check: LosangeCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	drawn: readonly DrawnObject[]
): Candidate | null {
	let setting: Setting;
	try {
		setting = settingOf(check, points, shapes);
	} catch {
		return null;
	}
	const ends = drawn.flatMap((o) =>
		o.kind === 'segment'
			? [
					{ x: o.x1, y: o.y1 },
					{ x: o.x2, y: o.y2 }
				]
			: []
	);
	const free = (k: Candidate) => (check.construction.by === 'diagonale' ? k.b : k.d);
	const closest = (k: Candidate) => Math.min(...ends.map((e) => distance(e, free(k))));
	const sorted = [...setting.candidates].sort((k, l) =>
		ends.length > 0 ? closest(k) - closest(l) : free(l).y - free(k).y
	);
	return sorted[0] ?? null;
}

const segmentOf = (p: Position, q: Position): DrawnLine => ({
	kind: 'segment',
	x1: p.x,
	y1: p.y,
	x2: q.x,
	y2: q.y
});

/** Les côtés à tracer : les quatre (par la diagonale), [BC], [CD], [DA] (par un angle) */
export function losangeSolution(
	check: LosangeCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	drawn: readonly DrawnObject[]
): DrawnLine[] {
	const k = solutionCandidate(check, points, shapes, drawn);
	if (!k) return [];
	const sides = [segmentOf(k.b, k.c), segmentOf(k.c, k.d), segmentOf(k.d, k.a)];
	return check.construction.by === 'diagonale' ? [segmentOf(k.a, k.b), ...sides] : sides;
}

/**
 * Correction, en plus des côtés : les arcs du compas (centrés en A et en C par la
 * diagonale, en B et en D par un angle), l'arc codé de l'angle en A, et les quatre
 * côtés codés de même longueur
 */
export function losangeCorrection(
	check: LosangeCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	drawn: readonly DrawnObject[]
): TriangleCorrection | null {
	const k = solutionCandidate(check, points, shapes, drawn);
	if (!k) return null;
	const radius = distance(k.a, k.b);
	const centers = check.construction.by === 'diagonale' ? [k.a, k.c] : [k.b, k.d];
	const cross = (k.b.x - k.a.x) * (k.d.y - k.a.y) - (k.b.y - k.a.y) * (k.d.x - k.a.x);
	return {
		arcs: centers.map((center) => ({ center, radius })),
		marks: [
			[k.a, k.b],
			[k.b, k.c],
			[k.c, k.d],
			[k.d, k.a]
		].map(([from, to]) => ({ from, to, count: 1 })),
		angles:
			check.construction.by === 'angle'
				? [
						{
							center: k.a,
							from: k.b,
							to: k.d,
							measure: check.construction.measure,
							sens: cross > 0 ? 1 : -1
						}
					]
				: [],
		rightAngles: [],
		guides: []
	};
}
