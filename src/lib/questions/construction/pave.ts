/**
 * Pavé en perspective cavalière à compléter (vérification `pave`, outil n° 102)
 * =============================================================================
 *
 * Sur quadrillage, la face de devant ABCD (rectangle aux bords du quadrillage) et
 * la fuyante [AE] sont tracées ; l'élève trace les sept autres arêtes au segment,
 * les cachées en tirets. Les sommets du fond : E, F, G, H derrière A, B, C, D
 * (`E = A + u`, u le vecteur de la fuyante). Le sommet caché est celui du fond qui
 * est derrière le solide : derrière le coin de la face de devant d'où la fuyante
 * part vers l'intérieur de la face (u vers le haut à droite → derrière le coin en
 * bas à gauche). Ses trois arêtes sont cachées.
 *
 * Comme pour le carré (`polygon.ts`), les segments sont fusionnés par droite
 * porteuse : une arête tracée en morceaux compte pour une. Une arête donnée
 * repassée ne compte pas (son style n'est pas jugé). Ordre des messages : trait
 * qui n'est pas une arête (fuyante de travers, diagonale, trait qui dépasse),
 * arête oubliée, arête dans le mauvais style. Phase 0 validée par David le
 * 2026-11-30 (`docs/wip/outil-perspective-tracer-progress.md`).
 *
 * @module questions/construction/pave
 */

import type { PaveCheck } from '#lib/ubumark/types/construction.ts';
import type { DrawnLine } from './answer';
import type { ConstructionVerdict, Position } from './judge';
import { coveringPiece, mergeSegments, sub, tolerance, type Segment } from './polygon';
import type { FigureShapes } from './symmetry';

export const NOT_AN_EDGE_FEEDBACK = 'Ce trait n’est pas une arête du pavé.';
export const PAVE_OVERSHOOT_FEEDBACK = 'Un de tes traits dépasse du pavé.';
export const BACK_EDGE_MISSING_FEEDBACK = 'Il manque une arête de la face du fond.';
export const HIDDEN_SOLID_FEEDBACK =
	'Une arête cachée est tracée en trait plein : trace-la en tirets.';
export const VISIBLE_DASHED_FEEDBACK =
	'Une arête qui se voit est tracée en tirets : trace-la en trait plein.';
export const FUYANTE_FEEDBACK =
	'Les arêtes qui partent vers le fond sont parallèles à la première et de la même longueur.';

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class PaveAuthorError extends Error {}

/** Les douze arêtes, par numéros de sommets (0 à 3 : A B C D ; 4 à 7 : E F G H) */
const FRONT_EDGES: readonly [number, number][] = [
	[0, 1],
	[1, 2],
	[2, 3],
	[3, 0]
];
/** Arêtes à tracer par l'élève, dans l'ordre des messages : les fuyantes, puis le fond */
const MISSING_EDGES: readonly [number, number][] = [
	[1, 5],
	[2, 6],
	[3, 7],
	[4, 5],
	[5, 6],
	[6, 7],
	[7, 4]
];

/** Une arête à tracer : ses bouts, ses numéros, cachée ou non */
interface Edge extends Segment {
	ends: [number, number];
	hidden: boolean;
}

/** Le pavé calculé : ses huit sommets, le sommet caché, ses arêtes */
interface PaveGeometry {
	vertices: Position[];
	/** Numéro du sommet caché (4 à 7) */
	hidden: number;
	/** Les arêtes données (face de devant, fuyante [AE]) */
	given: Segment[];
	/** Les sept arêtes à tracer */
	missing: Edge[];
}

const isOnGrid = (value: number, step: number, eps: number) =>
	Math.abs(value / step - Math.round(value / step)) * step <= eps;

function positionOf(points: ReadonlyMap<string, Position>, name: string): Position {
	const position = points.get(name);
	if (!position)
		throw new PaveAuthorError(`verifier: le point ${name} n’existe pas dans la figure`);
	return position;
}

/** Les sommets, le sommet caché et les arêtes ; erreur d'auteur si ce n'est pas un pavé */
function paveGeometry(check: PaveCheck, points: ReadonlyMap<string, Position>): PaveGeometry {
	const front = check.points.slice(0, 4).map((name) => positionOf(points, name));
	const e = positionOf(points, check.points[4]);
	const [a, b, c, d] = front;
	const eps = tolerance(...front, e);
	const name = `pave ${check.points.join(' ; ')}`;
	const ab = sub(b, a);
	const bc = sub(c, b);
	const horizontal = (p: Position) => Math.abs(p.y) <= eps && Math.abs(p.x) > eps;
	const vertical = (p: Position) => Math.abs(p.x) <= eps && Math.abs(p.y) > eps;
	const sides = (horizontal(ab) && vertical(bc)) || (vertical(ab) && horizontal(bc));
	const closes = Math.hypot(d.x - (a.x + bc.x), d.y - (a.y + bc.y)) <= eps;
	if (!sides || !closes) {
		throw new PaveAuthorError(
			`verifier: ${name} : ${check.points.slice(0, 4).join('')} doit être un rectangle aux bords du quadrillage, ses sommets dans l’ordre`
		);
	}
	const u = sub(e, a);
	if (Math.abs(u.x) <= eps || Math.abs(u.y) <= eps) {
		throw new PaveAuthorError(
			`verifier: ${name} : la fuyante [${check.points[0]}${check.points[4]}] doit être oblique (ni horizontale ni verticale)`
		);
	}
	// Fuyante aussi large ou aussi haute que la face : une arête du fond tombe sur une de devant
	const width = Math.abs(ab.x) + Math.abs(bc.x);
	const height = Math.abs(ab.y) + Math.abs(bc.y);
	if (Math.abs(Math.abs(u.x) - width) <= eps || Math.abs(Math.abs(u.y) - height) <= eps) {
		throw new PaveAuthorError(
			`verifier: ${name} : la fuyante [${check.points[0]}${check.points[4]}] fait se chevaucher deux arêtes ; la raccourcir ou l’allonger`
		);
	}
	const vertices = [...front, ...front.map((p) => ({ x: p.x + u.x + 0, y: p.y + u.y + 0 }))];
	// Le coin de devant d'où la fuyante entre dans la face : son sommet du fond est caché
	const xMin = Math.min(...front.map((p) => p.x));
	const yMin = Math.min(...front.map((p) => p.y));
	const xMax = Math.max(...front.map((p) => p.x));
	const yMax = Math.max(...front.map((p) => p.y));
	const cornerX = u.x > 0 ? xMin : xMax;
	const cornerY = u.y > 0 ? yMin : yMax;
	const corner = front.findIndex(
		(p) => Math.abs(p.x - cornerX) <= eps && Math.abs(p.y - cornerY) <= eps
	);
	const hidden = corner + 4;
	const segment = ([i, j]: [number, number]): Segment => ({ a: vertices[i], b: vertices[j] });
	return {
		vertices,
		hidden,
		given: [...FRONT_EDGES.map(segment), segment([0, 4])],
		missing: MISSING_EDGES.map((ends) => ({
			...segment(ends),
			ends,
			hidden: ends.includes(hidden)
		}))
	};
}

/**
 * La vérification est-elle faisable ? Erreur d'auteur sinon : pas un rectangle,
 * fuyante droite, sommet hors des nœuds ou de la fenêtre, face ou fuyante non
 * tracées, fuyante donnée dans le mauvais style, F, G, H dans la figure
 */
export function assertPave(
	check: PaveCheck,
	points: ReadonlyMap<string, Position>,
	shapes?: FigureShapes
): void {
	const { vertices, hidden, given } = paveGeometry(check, points);
	const name = `pave ${check.points.join(' ; ')}`;
	for (const back of check.back ?? []) {
		if (points.has(back)) {
			throw new PaveAuthorError(
				`verifier: ${name} : ${back} est un sommet à trouver, il ne doit pas être dans la figure`
			);
		}
	}
	if (!shapes) return;
	const eps = tolerance(...vertices);
	const { grid, window } = shapes;
	if (!grid) {
		throw new PaveAuthorError(`verifier: ${name} : la perspective se complète sur quadrillage`);
	}
	if (vertices.some((p) => !isOnGrid(p.x, grid.x, eps) || !isOnGrid(p.y, grid.y, eps))) {
		throw new PaveAuthorError(
			`verifier: ${name} : les sommets du pavé doivent tomber sur les nœuds du quadrillage`
		);
	}
	if (
		window &&
		vertices.some(
			(p) =>
				p.x < window.xMin - eps ||
				p.x > window.xMax + eps ||
				p.y < window.yMin - eps ||
				p.y > window.yMax + eps
		)
	) {
		throw new PaveAuthorError(`verifier: ${name} : le pavé complété sort de la fenêtre`);
	}
	const fuyante = `[${check.points[0]}${check.points[4]}]`;
	given.forEach((side, i) => {
		const drawn = shapes.segments.filter((s) => coveringPiece(side, mergeSegments([s], eps), eps));
		const what = i < 4 ? `le côté [${check.points[i]}${check.points[(i + 1) % 4]}]` : fuyante;
		if (drawn.length === 0) {
			throw new PaveAuthorError(`verifier: ${name} : ${what} doit être tracé dans la figure`);
		}
		const dashedWanted = i === 4 && hidden === 4;
		if (drawn.some((s) => Boolean(s.dashed) !== dashedWanted)) {
			throw new PaveAuthorError(
				dashedWanted
					? `verifier: ${name} : ${fuyante} est cachée, la tracer en tirets : segment(${check.points[0]}, ${check.points[4]}, trait="tirets")`
					: i === 4
						? `verifier: ${name} : ${fuyante} se voit, la tracer en trait plein`
						: `verifier: ${name} : la face de devant se voit, la tracer en trait plein`
			);
		}
	});
}

/** Le nom d'un sommet (null : sans nom pour l'élève) */
function vertexName(check: PaveCheck, index: number, named: boolean): string | null {
	if (!named) return null;
	if (index < 4) return check.points[index];
	if (index === 4) return check.points[4];
	return check.back?.[index - 5] ?? null;
}

/** « en haut à droite » : la place d'un coin de la face de devant */
function cornerPlace(vertices: readonly Position[], index: number): string {
	const front = vertices.slice(0, 4);
	const p = vertices[index];
	const top = p.y >= Math.max(...front.map((q) => q.y));
	const right = p.x >= Math.max(...front.map((q) => q.x));
	return `${top ? 'en haut' : 'en bas'} à ${right ? 'droite' : 'gauche'}`;
}

function edgeName(check: PaveCheck, [i, j]: [number, number], named: boolean): string | null {
	const p = vertexName(check, i, named);
	const q = vertexName(check, j, named);
	return p && q ? `[${p}${q}]` : null;
}

function missingFeedback(
	check: PaveCheck,
	edge: Edge,
	vertices: readonly Position[],
	named: boolean
): string {
	const [i] = edge.ends;
	if (i < 4) {
		const from = vertexName(check, i, named);
		return from
			? `Il manque une arête : celle qui part de ${from}.`
			: `Il manque une arête : celle qui part du coin ${cornerPlace(vertices, i)} de la face de devant.`;
	}
	const name = edgeName(check, edge.ends, named);
	return name ? `Il manque l’arête ${name}.` : BACK_EDGE_MISSING_FEEDBACK;
}

function styleFeedback(check: PaveCheck, edge: Edge, named: boolean): string {
	const name = edgeName(check, edge.ends, named);
	if (edge.hidden) return name ? `${name} est cachée : trace-la en tirets.` : HIDDEN_SOLID_FEEDBACK;
	return name ? `${name} se voit : trace-la en trait plein.` : VISIBLE_DASHED_FEEDBACK;
}

/** Le segment [PQ] est-il sur l'arête (même droite, entre ses bouts) ? */
function liesOn(s: Segment, edge: Segment, eps: number): boolean {
	return coveringPiece(s, mergeSegments([edge], eps), eps) !== null;
}

/** Le segment est-il sur la droite de l'arête (même droite, peut-être plus long) ? */
function sameCarrier(s: Segment, edge: Segment, eps: number): boolean {
	const d = sub(edge.b, edge.a);
	const crossOf = (p: Position) => {
		const w = sub(p, edge.a);
		return Math.abs(d.x * w.y - d.y * w.x) / Math.hypot(d.x, d.y);
	};
	return crossOf(s.a) <= eps && crossOf(s.b) <= eps;
}

const near = (p: Position, q: Position, eps: number) => Math.hypot(p.x - q.x, p.y - q.y) <= eps;

/** Un trait qui n'est pas une arête : le message qui le dit */
function strayFeedback(
	check: PaveCheck,
	s: Segment,
	geometry: PaveGeometry,
	named: boolean,
	eps: number
): string {
	const { vertices, given, missing } = geometry;
	const onVertex = (p: Position) => vertices.findIndex((v) => near(v, p, eps));
	const [i, j] = [onVertex(s.a), onVertex(s.b)];
	// Une diagonale : entre deux sommets, pas une arête (même sur la droite d'une fuyante)
	if (i !== -1 && j !== -1) return NOT_AN_EDGE_FEEDBACK;
	const edges: Edge[] = [
		...given.map((g, k): Edge => ({ ...g, ends: k < 4 ? FRONT_EDGES[k] : [0, 4], hidden: false })),
		...missing
	];
	const overlapped = edges.filter((edge) => overlaps(s, edge, eps));
	// Une fuyante de travers, trop longue : elle part d'un coin de devant (B, C ou D) et
	// ne recouvre aucune autre arête (sinon elle prolonge un côté de la face)
	const from = [i, j].find((k) => k >= 1 && k <= 3);
	if (from !== undefined && overlapped.every((edge) => isFuyanteOf(edge, from))) {
		return fuyanteFeedback(check, from, named);
	}
	if (edges.some((edge) => sameCarrier(s, edge, eps))) return PAVE_OVERSHOOT_FEEDBACK;
	return NOT_AN_EDGE_FEEDBACK;
}

const isFuyanteOf = (edge: Edge, from: number) =>
	edge.ends[0] === from && edge.ends[1] === from + 4;

function fuyanteFeedback(check: PaveCheck, from: number, named: boolean): string {
	const name = edgeName(check, [from, from + 4], named);
	const first = edgeName(check, [0, 4], named);
	return name && first
		? `${name} doit être parallèle à ${first} et de la même longueur.`
		: FUYANTE_FEEDBACK;
}

/** Le segment recouvre-t-il une partie (de longueur non nulle) de l'arête ? */
function overlaps(s: Segment, edge: Segment, eps: number): boolean {
	if (!sameCarrier(s, edge, eps)) return false;
	const d = sub(edge.b, edge.a);
	const length = Math.hypot(d.x, d.y);
	const along = (p: Position) => ((p.x - edge.a.x) * d.x + (p.y - edge.a.y) * d.y) / length;
	const [t0, t1] = [along(s.a), along(s.b)].sort((x, y) => x - y);
	return Math.min(t1, length) - Math.max(t0, 0) > eps;
}

/**
 * Verdict. `named` : les sommets A à E sont écrits sur la figure (les messages les
 * nomment) ; sans lui, les messages disent où est l'arête.
 */
export function judgePave(
	check: PaveCheck,
	points: ReadonlyMap<string, Position>,
	lines: readonly DrawnLine[],
	named = true
): ConstructionVerdict {
	const geometry = paveGeometry(check, points);
	if (lines.some((l) => l.kind !== 'segment')) return { status: 'incorrect' };
	const drawn = lines.map((l) => ({
		a: { x: l.x1, y: l.y1 },
		b: { x: l.x2, y: l.y2 },
		dashed: l.dashed === true
	}));
	const { vertices, given, missing } = geometry;
	const eps = tolerance(...vertices, ...drawn.flatMap((s) => [s.a, s.b]));

	// 1. Chaque trait est sur une arête (donnée ou à tracer)
	for (const s of drawn) {
		if (![...given, ...missing].some((edge) => liesOn(s, edge, eps))) {
			return { status: 'incorrect', feedback: strayFeedback(check, s, geometry, named, eps) };
		}
	}
	// 2. Chaque arête à tracer est couverte (morceaux compris)
	const pieces = mergeSegments([...given, ...drawn], eps);
	for (const edge of missing) {
		if (!coveringPiece(edge, pieces, eps)) {
			// Une fuyante commencée mais trop courte : sa longueur, pas « il manque »
			const [from] = edge.ends;
			const started = from < 4 && drawn.some((s) => liesOn(s, edge, eps));
			const feedback = started
				? fuyanteFeedback(check, from, named)
				: missingFeedback(check, edge, vertices, named);
			return { status: 'incorrect', feedback };
		}
	}
	// 3. Le style : les cachées en tirets, les autres en trait plein
	for (const edge of missing) {
		const own = drawn.filter((s) => liesOn(s, edge, eps));
		if (own.some((s) => s.dashed !== edge.hidden)) {
			return { status: 'incorrect', feedback: styleFeedback(check, edge, named) };
		}
	}
	return { status: 'correct' };
}

/** La bonne figure : les sept arêtes à tracer, les cachées en tirets */
export function paveSolution(check: PaveCheck, points: ReadonlyMap<string, Position>): DrawnLine[] {
	let geometry: PaveGeometry;
	try {
		geometry = paveGeometry(check, points);
	} catch {
		return [];
	}
	return geometry.missing.map((edge) => ({
		kind: 'segment',
		x1: edge.a.x,
		y1: edge.a.y,
		x2: edge.b.x,
		y2: edge.b.y,
		...(edge.hidden && { dashed: true as const })
	}));
}

/** Les sommets du fond F, G, H (et E) à nommer dans la correction, s'ils ont un nom */
export function paveBackLabels(
	check: PaveCheck,
	points: ReadonlyMap<string, Position>
): { name: string; at: Position }[] {
	if (!check.back) return [];
	let geometry: PaveGeometry;
	try {
		geometry = paveGeometry(check, points);
	} catch {
		return [];
	}
	return check.back.map((name, i) => ({ name, at: geometry.vertices[5 + i] }));
}
