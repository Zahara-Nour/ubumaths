/**
 * Codes et noms à poser (vérification `codes`, outil n° 86, chantier `outil-figure-codes`)
 * ======================================================================================
 *
 * `verifier: codes AB = AC ; angle droit A` : les faits de l'énoncé sur un polygone tracé
 * (« ABC est isocèle en A »). Phase 0 validée par David le 2026-11-29
 * (`docs/wip/outil-figure-codes-progress.md`) :
 *
 * - outil `noms` : l'élève pose les lettres sur les sommets (cachées sur la figure) ; les
 *   faits doivent être vrais sur le dessin avec SES noms (B et C échangés dans un triangle
 *   isocèle en A : juste) ; les sommets se nomment en tournant autour de la figure ;
 * - outil `codes` : l'élève pose des traits sur les côtés (1, 2 ou 3 : même nombre = même
 *   longueur) et le petit carré de l'angle droit ; chaque fait doit être codé, et aucun
 *   code ne doit être faux. Un code juste que l'énoncé ne demande pas est accepté (Q1).
 *
 * Outil n° 91 (chantier `outil-codes-angles`, phase 0 validée le 2026-11-29) : les angles de
 * même mesure (`angle B = angle C`) se codent de petits arcs (1, 2 ou 3 : même nombre = même
 * mesure), jugés comme les traits. Un coin porte un seul code, le carré ou des arcs ; deux
 * angles droits dont l'énoncé dit seulement l'égalité se codent d'arcs (Q2).
 *
 * Ordre des messages : les noms (toutes les lettres, l'ordre, les faits sur le dessin),
 * puis les codes faux, puis les codes qui manquent. Tout-ou-rien.
 *
 * Réponse : `nom(A;x;y)` (une lettre sur un sommet), `trait(x1;y1;x2;y2;n)` (n traits sur
 * le côté de ces deux bouts), `droit(x;y)` (angle droit au sommet), `arc(x;y;n)` (n arcs
 * au sommet), séparés par `|`. Les
 * coordonnées sont celles des sommets de la figure (l'écran les écrit telles quelles).
 *
 * Pur : les traits de la figure (`FigureShapes.segments`) sont donnés par l'appelant.
 *
 * @module questions/construction/codes
 */

import { z } from 'zod';
import { codesText, type CodesCheck } from '#lib/ubumark/types/construction.ts';
import type { ConstructionVerdict, Position } from './judge';
import type { FigureShapes } from './symmetry';

// ============================================================================
// Types
// ============================================================================

/** Un sommet tracé de la figure : son nom (celui de l'auteur) et sa position */
export interface CodesVertex {
	name: string;
	at: Position;
}

/** Un côté tracé : ses deux sommets (noms de l'auteur) */
export interface CodesSide {
	ends: [string, string];
	a: Position;
	b: Position;
}

/** Ce que l'élève a posé */
export interface PlacedName {
	kind: 'nom';
	letter: string;
	x: number;
	y: number;
}
export interface PlacedTicks {
	kind: 'trait';
	x1: number;
	y1: number;
	x2: number;
	y2: number;
	count: 1 | 2 | 3;
}
export interface PlacedRightAngle {
	kind: 'droit';
	x: number;
	y: number;
}
export interface PlacedArcs {
	kind: 'arc';
	x: number;
	y: number;
	count: 1 | 2 | 3;
}
export type PlacedCode = PlacedName | PlacedTicks | PlacedRightAngle | PlacedArcs;

// ============================================================================
// Constantes
// ============================================================================

/** Écart relatif admis entre deux longueurs « égales » du dessin */
export const CODES_LENGTH_TOLERANCE = 0.015;
/** Écart admis (degrés) pour un angle « droit » du dessin */
export const CODES_ANGLE_TOLERANCE_DEG = 1.5;
/** Un objet posé est sur un sommet de la figure à cette distance près (unités) */
const SAME_VERTEX = 1e-3;
const MAX_ANSWER_LENGTH = 4000;
const MAX_OBJECTS = 80;

const NUMBER = '-?\\d+(?:\\.\\d+)?(?:e-?\\d+)?';
const NAME_REGEX = new RegExp(
	`^nom\\(\\s*([A-Z]'?)\\s*;\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*\\)$`
);
const TICKS_REGEX = new RegExp(
	`^trait\\(${Array.from({ length: 4 }, () => `\\s*(${NUMBER})\\s*`).join(';')};\\s*([123])\\s*\\)$`
);
const RIGHT_REGEX = new RegExp(`^droit\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*\\)$`);
const ARCS_REGEX = new RegExp(`^arc\\(\\s*(${NUMBER})\\s*;\\s*(${NUMBER})\\s*;\\s*([123])\\s*\\)$`);

const coordinate = z.number().finite().min(-1e6).max(1e6);

export const codesMissingNamesFeedback = 'Place toutes les lettres sur les sommets.';
export const CODES_ORDER_FEEDBACK =
	'Nomme les sommets dans l’ordre, en tournant autour de la figure.';
export const codesUnequalOnFigureFeedback = (s: string, t: string) =>
	`Sur la figure, [${s}] et [${t}] n’ont pas la même longueur.`;
export const codesNotRightOnFigureFeedback = (v: string) =>
	`Sur la figure, l’angle en ${v} n’est pas droit.`;
export const codesWrongRightFeedback = (v: string) =>
	`L’angle en ${v} n’est pas droit : retire son code.`;
export const codesWrongEqualFeedback = (s: string, t: string) =>
	`[${s}] et [${t}] n’ont pas la même longueur : ne les code pas de la même façon.`;
export const codesMissingEqualFeedback = (s: string, t: string) =>
	`[${s}] et [${t}] ont la même longueur : code-les de la même façon.`;
export const codesMissingEqualAloneFeedback = (s: string) =>
	`Code [${s}] : il a la même longueur qu’un autre côté.`;
export const codesMissingRightFeedback = (v: string) => `L’angle en ${v} est droit : code-le.`;
export const codesUnequalAnglesOnFigureFeedback = (v: string, w: string) =>
	`Sur la figure, les angles en ${v} et en ${w} n’ont pas la même mesure.`;
export const codesWrongEqualAnglesFeedback = (v: string, w: string) =>
	`Les angles en ${v} et en ${w} n’ont pas la même mesure : ne les code pas de la même façon.`;
export const codesMissingEqualAnglesFeedback = (v: string, w: string) =>
	`Les angles en ${v} et en ${w} ont la même mesure : code-les de la même façon.`;
/** Angles égaux codés du carré (revue de l'outil n° 91) : l'énoncé demande des arcs */
export const codesSquaresNotArcsFeedback = (v: string, w: string) =>
	`Les angles en ${v} et en ${w} ont la même mesure : code-les du même nombre de petits arcs.`;

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class CodesAuthorError extends Error {}

// ============================================================================
// Fonctions
// ============================================================================

export function isCodesCheck(check: { kind: string }): check is CodesCheck {
	return check.kind === 'codes';
}

const sideKey = (p: string, q: string) => [p, q].sort().join('|');
const distance = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);

/** Les côtés tracés de la figure (segments et côtés des polygones), une fois chacun */
export function codesSides(shapes: FigureShapes | undefined): CodesSide[] {
	const sides = new Map<string, CodesSide>();
	for (const segment of shapes?.segments ?? []) {
		const [p, q] = segment.ends;
		if (!p || !q || p === q) continue;
		const key = sideKey(p, q);
		if (!sides.has(key)) sides.set(key, { ends: [p, q], a: segment.a, b: segment.b });
	}
	return [...sides.values()];
}

/** Les sommets tracés : les bouts nommés des côtés, dans l'ordre alphabétique */
export function codesVertices(sides: readonly CodesSide[]): CodesVertex[] {
	const vertices = new Map<string, Position>();
	for (const side of sides) {
		vertices.set(side.ends[0], side.a);
		vertices.set(side.ends[1], side.b);
	}
	return [...vertices.entries()]
		.map(([name, at]) => ({ name, at }))
		.sort((u, v) => u.name.localeCompare(v.name));
}

/** Les deux côtés d'un coin ; null si le sommet n'en a pas exactement deux */
export function cornerSidesOf(
	vertex: string,
	sides: readonly CodesSide[]
): [CodesSide, CodesSide] | null {
	const own = sides.filter((side) => side.ends.includes(vertex));
	return own.length === 2 ? [own[0], own[1]] : null;
}

/** L'autre bout d'un côté, vu depuis `vertex` */
function otherEnd(side: CodesSide, vertex: string): Position {
	return side.ends[0] === vertex ? side.b : side.a;
}

/** Angle (degrés) du coin de `vertex` ; null sans coin */
export function cornerAngleDeg(
	vertex: string,
	at: Position,
	sides: readonly CodesSide[]
): number | null {
	const corner = cornerSidesOf(vertex, sides);
	if (!corner) return null;
	const [p, q] = corner.map((side) => otherEnd(side, vertex));
	const u = { x: p.x - at.x, y: p.y - at.y };
	const v = { x: q.x - at.x, y: q.y - at.y };
	const cos = (u.x * v.x + u.y * v.y) / (Math.hypot(u.x, u.y) * Math.hypot(v.x, v.y));
	return (Math.acos(Math.max(-1, Math.min(1, cos))) * 180) / Math.PI;
}

const isRight = (deg: number | null) =>
	deg !== null && Math.abs(deg - 90) <= CODES_ANGLE_TOLERANCE_DEG;

/** Deux mesures d'angle « égales » du dessin (même écart que l'angle droit) */
function sameAngle(u: number | null, v: number | null): boolean {
	return u !== null && v !== null && Math.abs(u - v) <= CODES_ANGLE_TOLERANCE_DEG;
}

function sameLength(u: number, v: number): boolean {
	return Math.abs(u - v) <= CODES_LENGTH_TOLERANCE * Math.max(u, v);
}

/** Lecture de la réponse ; null si illisible (bornée avant toute lecture) */
export function parseCodesAnswer(value: string): PlacedCode[] | null {
	if (value.length > MAX_ANSWER_LENGTH) return null;
	const parts = value
		.split('|')
		.map((part) => part.trim())
		.filter((part) => part !== '');
	if (parts.length > MAX_OBJECTS) return null;
	const placed: PlacedCode[] = [];
	for (const part of parts) {
		const name = NAME_REGEX.exec(part);
		if (name) {
			const [x, y] = [Number(name[2]), Number(name[3])];
			if (!coordinate.safeParse(x).success || !coordinate.safeParse(y).success) return null;
			placed.push({ kind: 'nom', letter: name[1], x, y });
			continue;
		}
		const ticks = TICKS_REGEX.exec(part);
		if (ticks) {
			const [x1, y1, x2, y2] = ticks.slice(1, 5).map(Number);
			if (![x1, y1, x2, y2].every((n) => coordinate.safeParse(n).success)) return null;
			placed.push({ kind: 'trait', x1, y1, x2, y2, count: Number(ticks[5]) as 1 | 2 | 3 });
			continue;
		}
		const right = RIGHT_REGEX.exec(part);
		if (right) {
			const [x, y] = [Number(right[1]), Number(right[2])];
			if (!coordinate.safeParse(x).success || !coordinate.safeParse(y).success) return null;
			placed.push({ kind: 'droit', x, y });
			continue;
		}
		const arcs = ARCS_REGEX.exec(part);
		if (arcs) {
			const [x, y] = [Number(arcs[1]), Number(arcs[2])];
			if (!coordinate.safeParse(x).success || !coordinate.safeParse(y).success) return null;
			placed.push({ kind: 'arc', x, y, count: Number(arcs[3]) as 1 | 2 | 3 });
			continue;
		}
		return null;
	}
	return placed;
}

export function serializeCodesAnswer(placed: readonly PlacedCode[]): string {
	return placed
		.map((p) => {
			if (p.kind === 'nom') return `nom(${p.letter};${p.x};${p.y})`;
			if (p.kind === 'trait') return `trait(${p.x1};${p.y1};${p.x2};${p.y2};${p.count})`;
			if (p.kind === 'arc') return `arc(${p.x};${p.y};${p.count})`;
			return `droit(${p.x};${p.y})`;
		})
		.join('|');
}

/**
 * Le contour de chaque polygone de la figure : ses sommets dans l'ordre du tracé (côtés
 * d'un même objet qui se suivent et se referment)
 */
export function codesContours(shapes: FigureShapes | undefined): string[][] {
	const byOwner = new Map<string, (string | null)[][]>();
	for (const segment of shapes?.segments ?? []) {
		const own = byOwner.get(segment.owner) ?? [];
		own.push([...segment.ends]);
		byOwner.set(segment.owner, own);
	}
	const contours: string[][] = [];
	for (const ends of byOwner.values()) {
		if (ends.length < 3) continue;
		const closed = ends.every((e, i) => e[1] !== null && e[1] === ends[(i + 1) % ends.length][0]);
		if (closed) contours.push(ends.map((e) => e[0] as string));
	}
	return contours;
}

/** `named` est-il `contour` tourné ou retourné (mêmes sommets, mêmes voisins) ? */
function sameCycle(contour: readonly string[], named: readonly string[]): boolean {
	const n = contour.length;
	const start = named.indexOf(contour[0]);
	if (start < 0 || named.length !== n) return false;
	const forward = contour.every((v, i) => named[(start + i) % n] === v);
	const backward = contour.every((v, i) => named[(start - i + n) % n] === v);
	return forward || backward;
}

/** Le sommet de la figure à cette position ; null sinon */
function vertexAt(vertices: readonly CodesVertex[], x: number, y: number): string | null {
	const found = vertices.find((v) => distance(v.at, { x, y }) <= SAME_VERTEX);
	return found ? found.name : null;
}

/** Le côté tracé entre ces deux positions ; null sinon */
function sideAt(
	vertices: readonly CodesVertex[],
	sides: readonly CodesSide[],
	ticks: PlacedTicks
): CodesSide | null {
	const p = vertexAt(vertices, ticks.x1, ticks.y1);
	const q = vertexAt(vertices, ticks.x2, ticks.y2);
	if (!p || !q) return null;
	return sides.find((side) => sideKey(...side.ends) === sideKey(p, q)) ?? null;
}

/**
 * Garde de l'auteur : chaque sommet nommé est un sommet tracé, chaque côté un côté
 * tracé, chaque angle droit un coin de deux côtés ; les faits sont vrais sur le dessin
 */
export function assertCodes(check: CodesCheck, shapes: FigureShapes | undefined): void {
	const sides = codesSides(shapes);
	const vertices = codesVertices(sides);
	const name = codesText(check);
	if (sides.length === 0) {
		throw new CodesAuthorError(
			`${name} : la figure n’a aucun côté tracé (écrire par exemple « polygone(A, B, C) »)`
		);
	}
	// Outil noms : les étiquettes sont les noms des sommets, une lettre (prime admis) ; un
	// autre point visible perdrait son nom (caché) sans que l'élève puisse le poser
	if (shapes?.tools?.includes('noms')) {
		const odd = vertices.find((v) => !/^[A-Z]'?$/.test(v.name));
		if (odd) {
			throw new CodesAuthorError(
				`${name} : le sommet « ${odd.name} » doit s’appeler d’une lettre majuscule (l’élève pose les lettres)`
			);
		}
		const names = new Set(vertices.map((v) => v.name));
		const lone = [...(shapes.visiblePoints ?? [])].find((point) => !names.has(point));
		if (lone) {
			throw new CodesAuthorError(
				`${name} : le point ${lone} n’est pas un sommet ; avec l’outil noms, son nom serait caché sans que l’élève puisse le poser`
			);
		}
	}
	const at = new Map(vertices.map((v) => [v.name, v.at]));
	const sideOf = (p: string, q: string) =>
		sides.find((side) => sideKey(...side.ends) === sideKey(p, q));
	for (const group of check.equal) {
		const lengths = group.map(([p, q]) => {
			const side = sideOf(p, q);
			if (!side) {
				throw new CodesAuthorError(`${name} : [${p}${q}] n’est pas un côté tracé de la figure`);
			}
			return distance(side.a, side.b);
		});
		const differs = lengths.findIndex((length) => !sameLength(length, lengths[0]));
		if (differs > 0) {
			const [s, t] = [group[0], group[differs]].map((side) => side.join(''));
			throw new CodesAuthorError(
				`${name} : sur la figure, [${s}] et [${t}] n’ont pas la même longueur`
			);
		}
	}
	for (const group of check.equalAngles) {
		const degrees = group.map((vertex) => {
			const position = at.get(vertex);
			if (!position) {
				throw new CodesAuthorError(`${name} : ${vertex} n’est pas un sommet tracé de la figure`);
			}
			if (!cornerSidesOf(vertex, sides)) {
				throw new CodesAuthorError(
					`${name} : le sommet ${vertex} doit avoir exactement deux côtés tracés`
				);
			}
			return cornerAngleDeg(vertex, position, sides);
		});
		const differs = degrees.findIndex((deg) => !sameAngle(deg, degrees[0]));
		if (differs > 0) {
			throw new CodesAuthorError(
				`${name} : sur la figure, les angles en ${group[0]} et en ${group[differs]} n’ont pas la même mesure`
			);
		}
	}
	for (const vertex of check.rightAngles) {
		const position = at.get(vertex);
		if (!position) {
			throw new CodesAuthorError(`${name} : ${vertex} n’est pas un sommet tracé de la figure`);
		}
		if (!cornerSidesOf(vertex, sides)) {
			throw new CodesAuthorError(
				`${name} : le sommet ${vertex} doit avoir exactement deux côtés tracés`
			);
		}
		if (!isRight(cornerAngleDeg(vertex, position, sides))) {
			throw new CodesAuthorError(`${name} : sur la figure, l’angle en ${vertex} n’est pas droit`);
		}
	}
}

/** Le verdict ; `tools` : la palette de l'auteur (noms, codes) */
export function judgeCodes(
	check: CodesCheck,
	shapes: FigureShapes | undefined,
	answer: string
): ConstructionVerdict {
	const tools = shapes?.tools ?? ['codes'];
	const withNames = tools.includes('noms');
	const withCodes = tools.includes('codes');
	if (answer.trim() === '') return { status: 'empty' };
	const placed = parseCodesAnswer(answer);
	if (!placed) return { status: 'incorrect' };
	const sides = codesSides(shapes);
	const vertices = codesVertices(sides);
	const letters = new Set(vertices.map((v) => v.name));

	// Les noms : lettre (de l'élève) de chaque sommet (de l'auteur)
	const letterOf = new Map<string, string>();
	if (withNames) {
		for (const p of placed) {
			if (p.kind !== 'nom') continue;
			const vertex = vertexAt(vertices, p.x, p.y);
			// Lettre hors des étiquettes, sommet inconnu ou nommé deux fois : réponse forgée
			if (!vertex || !letters.has(p.letter) || letterOf.has(vertex)) {
				return { status: 'incorrect' };
			}
			letterOf.set(vertex, p.letter);
		}
		const used = new Set(letterOf.values());
		if (used.size !== letterOf.size) return { status: 'incorrect' };
		if (letterOf.size < vertices.length) {
			return { status: 'incorrect', feedback: codesMissingNamesFeedback };
		}
	} else {
		if (placed.some((p) => p.kind === 'nom')) return { status: 'incorrect' };
		for (const v of vertices) letterOf.set(v.name, v.name);
	}
	if (!withCodes && placed.some((p) => p.kind !== 'nom')) return { status: 'incorrect' };

	const vertexOf = new Map([...letterOf.entries()].map(([vertex, letter]) => [letter, vertex]));
	const authorSides = new Set(sides.map((side) => sideKey(...side.ends)));
	const lettered = (side: CodesSide) => side.ends.map((end) => letterOf.get(end) ?? end).join('');
	// Les côtés de l'élève sont ceux de l'énoncé : les sommets se suivent autour de la figure
	// (le contour de chaque polygone, tourné ou retourné : les diagonales tracées relient
	// sinon tous les sommets entre eux, revue de l'outil n° 86)
	if (withNames) {
		const inOrder =
			sides.every((side) => {
				const [p, q] = side.ends.map((end) => letterOf.get(end) ?? end);
				return authorSides.has(sideKey(p, q));
			}) &&
			codesContours(shapes).every((contour) =>
				sameCycle(
					contour,
					contour.map((v) => letterOf.get(v) ?? v)
				)
			);
		if (!inOrder) return { status: 'incorrect', feedback: CODES_ORDER_FEEDBACK };
	}
	/** Le côté du dessin que l'élève appelle [PQ] (P, Q : ses lettres) */
	const sideNamed = (p: string, q: string): CodesSide | null => {
		const [u, v] = [vertexOf.get(p), vertexOf.get(q)];
		if (!u || !v) return null;
		return sides.find((side) => sideKey(...side.ends) === sideKey(u, v)) ?? null;
	};
	const at = new Map(vertices.map((v) => [v.name, v.at]));
	const angleAtLetter = (letter: string) => {
		const vertex = vertexOf.get(letter);
		const position = vertex ? at.get(vertex) : undefined;
		return vertex && position ? cornerAngleDeg(vertex, position, sides) : null;
	};

	// Les faits, vrais sur le dessin avec les noms de l'élève (garantis sans l'outil noms)
	for (const group of check.equal) {
		const own = group.map(([p, q]) => sideNamed(p, q));
		if (own.some((side) => side === null)) {
			return { status: 'incorrect', feedback: CODES_ORDER_FEEDBACK };
		}
		const lengths = own.map((side) => (side ? distance(side.a, side.b) : 0));
		const differs = lengths.findIndex((length) => !sameLength(length, lengths[0]));
		if (differs > 0) {
			const [s, t] = [group[0], group[differs]].map((side) => side.join(''));
			return { status: 'incorrect', feedback: codesUnequalOnFigureFeedback(s, t) };
		}
	}
	for (const group of check.equalAngles) {
		const degrees = group.map(angleAtLetter);
		const differs = degrees.findIndex((deg) => !sameAngle(deg, degrees[0]));
		if (differs > 0 || degrees[0] === null) {
			const other = group[differs > 0 ? differs : 1];
			return {
				status: 'incorrect',
				feedback: codesUnequalAnglesOnFigureFeedback(group[0], other)
			};
		}
	}
	for (const letter of check.rightAngles) {
		if (!isRight(angleAtLetter(letter))) {
			return { status: 'incorrect', feedback: codesNotRightOnFigureFeedback(letter) };
		}
	}
	if (!withCodes) return { status: 'correct' };

	// Les codes de l'élève, lus sur les côtés et les coins
	const ticksOf = new Map<string, number>();
	const rightCorners = new Set<string>();
	const arcsOf = new Map<string, number>();
	/** Un coin de deux côtés, pas encore codé */
	const freeCorner = (vertex: string | null): vertex is string =>
		vertex !== null &&
		cornerSidesOf(vertex, sides) !== null &&
		!rightCorners.has(vertex) &&
		!arcsOf.has(vertex);
	for (const p of placed) {
		if (p.kind === 'trait') {
			const side = sideAt(vertices, sides, p);
			// Côté codé deux fois : réponse forgée (l'écran remplace le code)
			if (!side || ticksOf.has(sideKey(...side.ends))) return { status: 'incorrect' };
			ticksOf.set(sideKey(...side.ends), p.count);
		} else if (p.kind === 'droit') {
			const vertex = vertexAt(vertices, p.x, p.y);
			// Un coin porte un seul code (carré ou arcs) : sinon réponse forgée
			if (!freeCorner(vertex)) return { status: 'incorrect' };
			rightCorners.add(vertex);
		} else if (p.kind === 'arc') {
			const vertex = vertexAt(vertices, p.x, p.y);
			if (!freeCorner(vertex)) return { status: 'incorrect' };
			arcsOf.set(vertex, p.count);
		}
	}
	const angleOf = (vertex: string) => {
		const position = at.get(vertex);
		return position ? cornerAngleDeg(vertex, position, sides) : null;
	};
	// Codes faux d'abord : un angle droit qui ne l'est pas, des côtés de même code inégaux
	for (const vertex of [...rightCorners].sort()) {
		const position = at.get(vertex);
		if (!position || !isRight(cornerAngleDeg(vertex, position, sides))) {
			return {
				status: 'incorrect',
				feedback: codesWrongRightFeedback(letterOf.get(vertex) ?? vertex)
			};
		}
	}
	for (const count of [1, 2, 3]) {
		const same = sides.filter((side) => ticksOf.get(sideKey(...side.ends)) === count);
		const differs = same.findIndex(
			(side) => !sameLength(distance(side.a, side.b), distance(same[0].a, same[0].b))
		);
		if (differs > 0) {
			return {
				status: 'incorrect',
				feedback: codesWrongEqualFeedback(lettered(same[0]), lettered(same[differs]))
			};
		}
	}
	for (const count of [1, 2, 3]) {
		const same = vertices.filter((v) => arcsOf.get(v.name) === count).map((v) => v.name);
		const differs = same.findIndex((vertex) => !sameAngle(angleOf(vertex), angleOf(same[0])));
		if (differs > 0) {
			const [v, w] = [same[0], same[differs]].map((vertex) => letterOf.get(vertex) ?? vertex);
			return { status: 'incorrect', feedback: codesWrongEqualAnglesFeedback(v, w) };
		}
	}
	// Puis ce qui manque : chaque égalité codée d'un même nombre de traits (d'arcs), chaque angle droit
	for (const group of check.equal) {
		const own = group.map(([p, q]) => sideNamed(p, q)).filter((s): s is CodesSide => s !== null);
		const counts = own.map((side) => ticksOf.get(sideKey(...side.ends)));
		const first = counts[0];
		const broken = counts.findIndex((count) => count === undefined || count !== first);
		if (first === undefined || broken > 0) {
			const [s, t] = [group[0], group[broken > 0 ? broken : 1]].map((side) => side.join(''));
			return { status: 'incorrect', feedback: codesMissingEqualFeedback(s, t) };
		}
	}
	for (const group of check.equalAngles) {
		const counts = group.map((letter) => {
			const vertex = vertexOf.get(letter);
			return vertex ? arcsOf.get(vertex) : undefined;
		});
		const first = counts[0];
		const broken = counts.findIndex((count) => count === undefined || count !== first);
		if (first === undefined || broken > 0) {
			const other = group[broken > 0 ? broken : 1];
			const squares = group.every((letter) => {
				const vertex = vertexOf.get(letter);
				return vertex !== undefined && rightCorners.has(vertex);
			});
			return {
				status: 'incorrect',
				feedback: (squares ? codesSquaresNotArcsFeedback : codesMissingEqualAnglesFeedback)(
					group[0],
					other
				)
			};
		}
	}
	for (const letter of check.rightAngles) {
		const vertex = vertexOf.get(letter);
		if (!vertex || !rightCorners.has(vertex)) {
			return { status: 'incorrect', feedback: codesMissingRightFeedback(letter) };
		}
	}
	return { status: 'correct' };
}

/**
 * La correction, une réponse juste : avec l'outil noms, les noms de l'auteur ; avec l'outil
 * codes, les codes des faits (une égalité = un nombre de traits ou d'arcs, dans l'ordre des
 * égalités)
 */
export function codesSolution(check: CodesCheck, shapes: FigureShapes | undefined): PlacedCode[] {
	const tools = shapes?.tools ?? ['codes'];
	const sides = codesSides(shapes);
	const vertices = codesVertices(sides);
	const at = new Map(vertices.map((v) => [v.name, v.at]));
	const placed: PlacedCode[] = tools.includes('noms')
		? vertices.map((v) => ({ kind: 'nom', letter: v.name, x: v.at.x, y: v.at.y }))
		: [];
	if (!tools.includes('codes')) return placed;
	check.equal.forEach((group, index) => {
		const count = (Math.min(index, 2) + 1) as 1 | 2 | 3;
		for (const [p, q] of group) {
			const side = sides.find((s) => sideKey(...s.ends) === sideKey(p, q));
			if (side)
				placed.push({
					kind: 'trait',
					x1: side.a.x,
					y1: side.a.y,
					x2: side.b.x,
					y2: side.b.y,
					count
				});
		}
	});
	check.equalAngles.forEach((group, index) => {
		const count = (Math.min(index, 2) + 1) as 1 | 2 | 3;
		for (const vertex of group) {
			const position = at.get(vertex);
			if (position) placed.push({ kind: 'arc', x: position.x, y: position.y, count });
		}
	});
	for (const vertex of check.rightAngles) {
		const position = at.get(vertex);
		if (position) placed.push({ kind: 'droit', x: position.x, y: position.y });
	}
	return placed;
}
