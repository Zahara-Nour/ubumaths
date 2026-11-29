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
 * Outil n° 92 (même chantier, phase 0 validée le 2026-11-29) : un sommet de plus de deux côtés
 * (pied H d'une hauteur, deux segments qui se croisent) a plusieurs COINS, chacun entre deux
 * côtés voisins ; l'énoncé les nomme par trois lettres (`angle droit AHB`, `angle BAD = angle
 * DAC`). Un sommet posé sur un côté le coupe en deux pour ses coins (pas pour les traits). Un
 * angle droit de l'énoncé est codé par un carré dans n'importe quel coin droit du même sommet
 * entre les deux mêmes droites (Q1). Un angle coupé par un autre côté (BAC quand la hauteur
 * part de A) ne se code pas (Q3).
 *
 * Ordre des messages : les noms (toutes les lettres, l'ordre, les faits sur le dessin),
 * puis les codes faux, puis les codes qui manquent. Tout-ou-rien.
 *
 * Réponse : `nom(A;x;y)` (une lettre sur un sommet), `trait(x1;y1;x2;y2;n)` (n traits sur
 * le côté de ces deux bouts), `droit(x;y)` (angle droit au sommet), `arc(x;y;n)` (n arcs
 * au sommet), séparés par `|`. Au sommet de plusieurs coins, le coin se dit par les deux autres
 * bouts de ses côtés : `droit(x;y;x1;y1;x2;y2)`, `arc(x;y;x1;y1;x2;y2;n)`. Les
 * coordonnées sont celles des sommets de la figure (l'écran les écrit telles quelles).
 *
 * Outil n° 94 (chantier `outil-codes-symetrique`, phase 0 validée le 2026-11-29) : `codes
 * symetrique A ; B par d`, la construction du symétrique donnée sur la figure (A', [AA']).
 * [AA'] se code en deux moitiés (`CodesSide.half`), séparées par son pied sur l'axe, un sommet
 * sans nom (`footName`) ; l'axe y ajoute deux bouts de côté (`CodesSide.axis`) qui ne portent
 * aucun trait, pour les quatre coins droits du pied. L'élève code le carré dans un de ces coins
 * et le même nombre de traits sur les deux moitiés ; deux paires à la même distance de l'axe
 * codées pareil : juste (Q2).
 *
 * Pur : les traits de la figure (`FigureShapes.segments`) sont donnés par l'appelant.
 *
 * @module questions/construction/codes
 */

import { z } from 'zod';
import { codesText, type CodesCheck } from '#lib/ubumark/types/construction.ts';
import type { LabelPosition } from '#lib/geometry-core/types/elements.ts';
import type { ConstructionVerdict, Position } from './judge';
import type { FigureLine, FigureShapes } from './symmetry';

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
	/** Outil n° 94 : une moitié de [PP'] (P : le point de la symétrie) */
	half?: string;
	/** Outil n° 94 : un bout de l'axe au pied de [PP'] (des coins, jamais de trait) */
	axis?: boolean;
}

/** Un côté vu depuis un sommet : son autre bout (nom de l'auteur, position) */
export interface CodesRay {
	name: string;
	to: Position;
}

/**
 * Un coin : un sommet et deux côtés voisins autour de lui (outil n° 92) ; `alone` quand c'est
 * le seul coin du sommet (deux côtés : il se dit par la lettre du sommet)
 */
export interface CodesCorner {
	vertex: string;
	at: Position;
	rays: [CodesRay, CodesRay];
	key: string;
	degrees: number;
	alone: boolean;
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
	/** Les autres bouts des deux côtés du coin, au sommet de plusieurs coins (outil n° 92) */
	rays?: [Position, Position];
}
export interface PlacedArcs {
	kind: 'arc';
	x: number;
	y: number;
	count: 1 | 2 | 3;
	rays?: [Position, Position];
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
const COORDINATES = (n: number) => Array.from({ length: n }, () => `\\s*(${NUMBER})\\s*`).join(';');
const RIGHT_REGEX = new RegExp(`^droit\\(${COORDINATES(2)}\\)$`);
const RIGHT_RAYS_REGEX = new RegExp(`^droit\\(${COORDINATES(6)}\\)$`);
const ARCS_REGEX = new RegExp(`^arc\\(${COORDINATES(2)};\\s*([123])\\s*\\)$`);
const ARCS_RAYS_REGEX = new RegExp(`^arc\\(${COORDINATES(6)};\\s*([123])\\s*\\)$`);
/** Deux côtés d'un sommet dans la même direction (degrés) : un seul côté pour ses coins */
const SAME_DIRECTION_DEG = 0.5;

const coordinate = z.number().finite().min(-1e6).max(1e6);

export const codesMissingNamesFeedback = 'Place toutes les lettres sur les sommets.';
export const CODES_ORDER_FEEDBACK =
	'Nomme les sommets dans l’ordre, en tournant autour de la figure.';
export const codesUnequalOnFigureFeedback = (s: string, t: string) =>
	`Sur la figure, [${s}] et [${t}] n’ont pas la même longueur.`;
/** « en B » pour un angle dit par son sommet, « AHB » pour un angle à trois lettres */
const angleWords = (angle: string) =>
	angle.startsWith('au pied')
		? angle
		: (angle.match(/[A-Z]/g)?.length ?? 0) === 3
			? angle
			: `en ${angle}`;
export const codesNotRightOnFigureFeedback = (v: string) =>
	`Sur la figure, l’angle ${angleWords(v)} n’est pas droit.`;
export const codesWrongRightFeedback = (v: string) =>
	`L’angle ${angleWords(v)} n’est pas droit : retire son code.`;
export const codesWrongEqualFeedback = (s: string, t: string) =>
	codesWrongEqualSidesFeedback(`[${s}]`, `[${t}]`);
export const codesMissingEqualFeedback = (s: string, t: string) =>
	`[${s}] et [${t}] ont la même longueur : code-les de la même façon.`;
export const codesMissingEqualAloneFeedback = (s: string) =>
	`Code [${s}] : il a la même longueur qu’un autre côté.`;
export const codesMissingRightFeedback = (v: string) =>
	`L’angle ${angleWords(v)} est droit : code-le.`;
export const codesUnequalAnglesOnFigureFeedback = (v: string, w: string) =>
	`Sur la figure, les angles ${angleWords(v)} et ${angleWords(w)} n’ont pas la même mesure.`;
export const codesWrongEqualAnglesFeedback = (v: string, w: string) =>
	`Les angles ${angleWords(v)} et ${angleWords(w)} n’ont pas la même mesure : ne les code pas de la même façon.`;
export const codesMissingEqualAnglesFeedback = (v: string, w: string) =>
	`Les angles ${angleWords(v)} et ${angleWords(w)} ont la même mesure : code-les de la même façon.`;
/** Angles égaux codés du carré (revue de l'outil n° 91) : l'énoncé demande des arcs */
export const codesSquaresNotArcsFeedback = (v: string, w: string) =>
	`Les angles ${angleWords(v)} et ${angleWords(w)} ont la même mesure : code-les du même nombre de petits arcs.`;

/**
 * Deux côtés de même code inégaux, chacun dit par ses mots (`[AB]`, `la moitié de [AA']`,
 * outil n° 94)
 */
export const codesWrongEqualSidesFeedback = (s: string, t: string) =>
	`${s.charAt(0).toUpperCase()}${s.slice(1)} et ${t} n’ont pas la même longueur : ne les code pas de la même façon.`;
export const codesMissingHalvesFeedback = (p: string) =>
	`Les deux moitiés de [${p}${p}'] ont la même longueur : code-les de la même façon.`;
export const codesMissingFootRightFeedback = (p: string) =>
	`[${p}${p}'] coupe l’axe à angle droit : code cet angle droit.`;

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

/** Outil n° 94 : le nom (caché) du pied de [PP'] sur l'axe ; il ne s'écrit jamais à l'élève */
export const footName = (point: string) => `⊥${point}`;
/** Le point P dont ce sommet est le pied de [PP'] ; null sinon */
export function footOf(vertex: string): string | null {
	return /^⊥[A-Z]$/.test(vertex) ? vertex.slice(1) : null;
}

/** Le pied de la perpendiculaire à l'axe passant par p */
function footOn(axis: FigureLine, p: Position): Position {
	const u = { x: axis.b.x - axis.a.x, y: axis.b.y - axis.a.y };
	const t = ((p.x - axis.a.x) * u.x + (p.y - axis.a.y) * u.y) / (u.x * u.x + u.y * u.y);
	return { x: axis.a.x + t * u.x, y: axis.a.y + t * u.y };
}

/**
 * Les côtés tracés de la figure (segments et côtés des polygones), une fois chacun. Avec une
 * symétrie à coder (outil n° 94), [PP'] est remplacé par ses deux moitiés, et l'axe donne au
 * pied deux bouts de côté
 */
export function codesSides(
	shapes: FigureShapes | undefined,
	check?: Pick<CodesCheck, 'symmetric'> | null
): CodesSide[] {
	const sides = new Map<string, CodesSide>();
	for (const segment of shapes?.segments ?? []) {
		const [p, q] = segment.ends;
		if (!p || !q || p === q) continue;
		const key = sideKey(p, q);
		if (!sides.has(key)) sides.set(key, { ends: [p, q], a: segment.a, b: segment.b });
	}
	const symmetric = check?.symmetric;
	const axis = symmetric ? shapes?.lines.get(symmetric.by) : undefined;
	if (!symmetric || !axis || distance(axis.a, axis.b) === 0) return [...sides.values()];
	const along = {
		x: (axis.b.x - axis.a.x) / distance(axis.a, axis.b),
		y: (axis.b.y - axis.a.y) / distance(axis.a, axis.b)
	};
	for (const point of symmetric.points) {
		const image = `${point}'`;
		const whole = sides.get(sideKey(point, image));
		if (!whole) continue;
		const [from, to] = whole.ends[0] === point ? [whole.a, whole.b] : [whole.b, whole.a];
		const at = footOn(axis, from);
		// Un point sur l'axe : pas de pied (la garde de l'auteur le refuse)
		if (distance(at, from) <= SAME_VERTEX) continue;
		const foot = footName(point);
		sides.delete(sideKey(point, image));
		sides.set(sideKey(point, foot), { ends: [point, foot], a: from, b: at, half: point });
		sides.set(sideKey(foot, image), { ends: [foot, image], a: at, b: to, half: point });
		for (const sign of [1, -1]) {
			const end = `${foot}${sign > 0 ? '+' : '-'}`;
			const b = { x: at.x + sign * along.x, y: at.y + sign * along.y };
			sides.set(sideKey(foot, end), { ends: [foot, end], a: at, b, axis: true });
		}
	}
	return [...sides.values()];
}

/** Les sommets tracés : les bouts nommés des côtés, dans l'ordre alphabétique */
export function codesVertices(sides: readonly CodesSide[]): CodesVertex[] {
	const vertices = new Map<string, Position>();
	for (const side of sides) {
		vertices.set(side.ends[0], side.a);
		// Le bout d'un morceau d'axe (outil n° 94) n'est pas un sommet
		if (!side.axis) vertices.set(side.ends[1], side.b);
	}
	return [...vertices.entries()]
		.map(([name, at]) => ({ name, at }))
		.sort((u, v) => u.name.localeCompare(v.name));
}

/** Le sommet est-il sur ce côté, ailleurs qu'à ses bouts ? */
function strictlyInside(p: Position, side: CodesSide): boolean {
	const length = distance(side.a, side.b);
	if (length === 0) return false;
	const cross = (side.b.x - side.a.x) * (p.y - side.a.y) - (side.b.y - side.a.y) * (p.x - side.a.x);
	if (Math.abs(cross) / length > SAME_VERTEX) return false;
	const dot = (side.b.x - side.a.x) * (p.x - side.a.x) + (side.b.y - side.a.y) * (p.y - side.a.y);
	return (
		dot > 0 &&
		dot < length * length &&
		distance(p, side.a) > SAME_VERTEX &&
		distance(p, side.b) > SAME_VERTEX
	);
}

/** Direction (degrés, de 0 à 360) de `at` vers `to` */
function heading(at: Position, to: Position): number {
	return ((Math.atan2(to.y - at.y, to.x - at.x) * 180) / Math.PI + 360) % 360;
}

/** Écart (degrés, de 0 à 180) entre deux directions */
function headingGap(u: number, v: number): number {
	const gap = Math.abs(u - v) % 360;
	return gap > 180 ? 360 - gap : gap;
}

/**
 * Les côtés d'un sommet, vus depuis lui : ceux dont il est un bout, et les deux moitiés d'un côté
 * qui passe par lui (le pied d'une hauteur) ; une direction prise deux fois ne compte qu'une fois
 */
function raysAt(vertex: CodesVertex, sides: readonly CodesSide[]): CodesRay[] {
	const rays: CodesRay[] = [];
	for (const side of sides) {
		if (side.ends[0] === vertex.name) rays.push({ name: side.ends[1], to: side.b });
		else if (side.ends[1] === vertex.name) rays.push({ name: side.ends[0], to: side.a });
		else if (strictlyInside(vertex.at, side)) {
			rays.push({ name: side.ends[0], to: side.a }, { name: side.ends[1], to: side.b });
		}
	}
	rays.sort((r, t) => distance(vertex.at, r.to) - distance(vertex.at, t.to));
	const kept: CodesRay[] = [];
	for (const ray of rays) {
		const h = heading(vertex.at, ray.to);
		if (!kept.some((k) => headingGap(heading(vertex.at, k.to), h) <= SAME_DIRECTION_DEG)) {
			kept.push(ray);
		}
	}
	return kept;
}

const cornerKey = (vertex: string, rays: readonly CodesRay[]) =>
	`${vertex}|${rays
		.map((r) => r.name)
		.sort()
		.join('|')}`;

/**
 * Les coins de la figure. Un sommet de deux côtés : un coin (mesuré sous 180°, comme avant
 * l'outil n° 92). Plus de deux : un coin entre chaque paire de côtés voisins, sauf un coin
 * plat ou rentrant (les deux moitiés d'un côté)
 */
export function codesCorners(sides: readonly CodesSide[]): CodesCorner[] {
	const corners: CodesCorner[] = [];
	for (const vertex of codesVertices(sides)) {
		const rays = raysAt(vertex, sides);
		const own: Omit<CodesCorner, 'alone'>[] = [];
		if (rays.length === 2) {
			const [p, q] = rays;
			own.push({
				vertex: vertex.name,
				at: vertex.at,
				rays: [p, q],
				key: cornerKey(vertex.name, rays),
				degrees: headingGap(heading(vertex.at, p.to), heading(vertex.at, q.to))
			});
		} else if (rays.length > 2) {
			const around = [...rays].sort((r, t) => heading(vertex.at, r.to) - heading(vertex.at, t.to));
			around.forEach((ray, i) => {
				const next = around[(i + 1) % around.length];
				const gap = (heading(vertex.at, next.to) - heading(vertex.at, ray.to) + 360) % 360;
				if (gap <= SAME_DIRECTION_DEG || gap >= 180 - CODES_ANGLE_TOLERANCE_DEG) return;
				own.push({
					vertex: vertex.name,
					at: vertex.at,
					rays: [ray, next],
					key: cornerKey(vertex.name, [ray, next]),
					degrees: gap
				});
			});
		}
		for (const corner of own) corners.push({ ...corner, alone: own.length === 1 });
	}
	return corners;
}

/** Les huit côtés d'un nom (`etiquette=`), de 45° en 45° depuis la droite, sens direct */
const NAME_SIDES: readonly LabelPosition[] = [
	'right',
	'top-right',
	'top',
	'top-left',
	'left',
	'bottom-left',
	'bottom',
	'bottom-right'
];

/**
 * Où écrire le nom de chaque sommet, en degrés (chantier `etiquettes-codes`) : au milieu du plus
 * grand vide entre ses côtés, pour ne toucher ni le carré ni les arcs. Un coin que la correction
 * code n'est pris que s'il n'y a pas d'autre vide (point où se croisent deux segments)
 */
export function codesNameHeadings(
	check: CodesCheck | null,
	shapes: FigureShapes | undefined
): Map<string, number> {
	const sides = codesSides(shapes);
	const vertices = codesVertices(sides);
	const corners = codesCorners(sides);
	const at = new Map(vertices.map((v) => [v.name, v.at]));
	const coded = new Set<string>();
	for (const angle of [...(check?.rightAngles ?? []), ...(check?.equalAngles.flat() ?? [])]) {
		const corner = cornerNamed(corners, at, angle);
		if (corner) coded.add(corner.key);
	}
	const headings = new Map<string, number>();
	for (const vertex of vertices) {
		const around = raysAt(vertex, sides)
			.map((ray) => ({ ray, h: heading(vertex.at, ray.to) }))
			.sort((r, t) => r.h - t.h);
		if (around.length === 0) continue;
		const gaps = around.map((r, i) => {
			const next = around[(i + 1) % around.length];
			const width = around.length === 1 ? 360 : (next.h - r.h + 360) % 360;
			// Un vide de plus de 180° n'est pas un coin : l'extérieur d'un polygone
			const isCoded = width < 180 && coded.has(cornerKey(vertex.name, [r.ray, next.ray]));
			return { middle: (r.h + width / 2) % 360, width, isCoded };
		});
		const free = gaps.filter((g) => !g.isCoded);
		const best = (free.length > 0 ? free : gaps).reduce((u, v) => (v.width > u.width ? v : u));
		headings.set(vertex.name, best.middle);
	}
	return headings;
}

/** Les mêmes directions, arrondies au côté le plus proche des noms de la figure (écran et PDF) */
export function codesNamePositions(
	check: CodesCheck | null,
	shapes: FigureShapes | undefined
): Map<string, LabelPosition> {
	const positions = new Map<string, LabelPosition>();
	for (const [name, deg] of codesNameHeadings(check, shapes)) {
		positions.set(name, NAME_SIDES[Math.round(deg / 45) % 8]);
	}
	return positions;
}

/** Le coin d'un sommet dont les côtés vont vers ces deux positions ; null sinon */
function cornerToward(
	corners: readonly CodesCorner[],
	vertex: string,
	p: Position,
	q: Position
): CodesCorner | null {
	return (
		corners.find((corner) => {
			if (corner.vertex !== vertex) return false;
			const [u, v] = corner.rays.map((r) => heading(corner.at, r.to));
			const [hp, hq] = [heading(corner.at, p), heading(corner.at, q)];
			const close = (a: number, b: number) => headingGap(a, b) <= SAME_DIRECTION_DEG;
			return (close(u, hp) && close(v, hq)) || (close(u, hq) && close(v, hp));
		}) ?? null
	);
}

/**
 * Le coin que nomme un angle de l'énoncé (`B` ou `AHB`), avec les noms `rename` (ceux de
 * l'élève, outil noms) ; null s'il n'y en a pas
 */
function cornerNamed(
	corners: readonly CodesCorner[],
	at: ReadonlyMap<string, Position>,
	angle: string,
	rename: (letter: string) => string | undefined = (letter) => letter
): CodesCorner | null {
	const letters = angle.match(/[A-Z]'?/g) ?? [];
	const names = letters.map(rename);
	if (names.some((n) => n === undefined)) return null;
	if (names.length === 1) {
		const own = corners.filter((c) => c.vertex === names[0]);
		return own.length === 1 ? own[0] : null;
	}
	const [p, v, q] = names as string[];
	const [pp, pq] = [at.get(p), at.get(q)];
	return pp && pq ? cornerToward(corners, v, pp, pq) : null;
}

/** Les deux coins sont-ils entre les deux mêmes droites ? (carré d'un autre coin, Q1 du n° 92) */
function sameLines(c: CodesCorner, k: CodesCorner): boolean {
	if (c.vertex !== k.vertex) return false;
	const lines = c.rays.map((r) => heading(c.at, r.to) % 180);
	return k.rays.every((r) => {
		const h = heading(k.at, r.to) % 180;
		return lines.some(
			(l) => Math.min(headingGap(l, h), 180 - headingGap(l, h)) <= SAME_DIRECTION_DEG
		);
	});
}

/** Le nom d'un coin dans un message : la lettre du sommet, ou ses trois lettres (n° 92) */
function cornerWords(corner: CodesCorner, letterOf: (name: string) => string): string {
	if (corner.alone) return letterOf(corner.vertex);
	const [p, q] = corner.rays.map((r) => letterOf(r.name)).sort();
	return `${p}${letterOf(corner.vertex)}${q}`;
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
		const right = RIGHT_REGEX.exec(part) ?? RIGHT_RAYS_REGEX.exec(part);
		const arcs = right ? null : (ARCS_REGEX.exec(part) ?? ARCS_RAYS_REGEX.exec(part));
		const corner = right ?? arcs;
		if (corner) {
			// Sommet, puis (n° 92) les autres bouts des deux côtés du coin, puis le nombre d'arcs
			const numbers = corner.slice(1, arcs ? -1 : undefined).map(Number);
			if (!numbers.every((n) => coordinate.safeParse(n).success)) return null;
			const [x, y, x1, y1, x2, y2] = numbers;
			const rays: [Position, Position] | undefined =
				numbers.length === 6
					? [
							{ x: x1, y: y1 },
							{ x: x2, y: y2 }
						]
					: undefined;
			if (arcs) {
				const count = Number(arcs[arcs.length - 1]) as 1 | 2 | 3;
				placed.push(rays ? { kind: 'arc', x, y, count, rays } : { kind: 'arc', x, y, count });
			} else placed.push(rays ? { kind: 'droit', x, y, rays } : { kind: 'droit', x, y });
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
			const rays = p.rays ? `;${p.rays.map((r) => `${r.x};${r.y}`).join(';')}` : '';
			if (p.kind === 'arc') return `arc(${p.x};${p.y}${rays};${p.count})`;
			return `droit(${p.x};${p.y}${rays})`;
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
	if (check.symmetric) assertSymmetryCodes(check, check.symmetric, shapes);
	const sides = codesSides(shapes, check);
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
	const corners = codesCorners(sides);
	const taken = new Map<string, string>();
	/** Le coin d'un angle de l'énoncé, ou l'erreur de l'auteur qui dit pourquoi il n'y en a pas */
	const cornerOf = (angle: string): CodesCorner => {
		const letters = angle.match(/[A-Z]'?/g) ?? [];
		const unknown = letters.find((letter) => !at.has(letter));
		if (unknown) {
			// Un point de la figure qui n'est le bout d'aucun côté : deux segments qui se croisent
			// sans être coupés (revue de l'outil n° 92)
			const hint = shapes?.visiblePoints.has(unknown)
				? ` ; un point où se croisent deux segments doit en être un bout (écrire « segment(${unknown}, …) » pour chaque moitié)`
				: '';
			throw new CodesAuthorError(
				`${name} : ${unknown} n’est pas un sommet tracé de la figure${hint}`
			);
		}
		const [first = '', middle, last] = letters;
		const vertex = middle ?? first;
		const corner = cornerNamed(corners, at, angle);
		if (!corner) {
			if (middle === undefined || last === undefined) {
				const own = corners.filter((c) => c.vertex === vertex).length;
				throw new CodesAuthorError(
					own > 1
						? `${name} : le sommet ${vertex} a plusieurs coins ; nommer l’angle par trois lettres, le sommet au milieu (« angle droit ${exampleAngle(corners, vertex)} »)`
						: `${name} : le sommet ${vertex} doit avoir deux côtés tracés`
				);
			}
			const origin = at.get(vertex) ?? { x: 0, y: 0 };
			const rays = raysAt({ name: vertex, at: origin }, sides);
			const toward = (end: string) => {
				const target = at.get(end) ?? origin;
				return rays.some(
					(r) => headingGap(heading(origin, r.to), heading(origin, target)) <= SAME_DIRECTION_DEG
				);
			};
			const missing = [first, last].find((end) => !toward(end));
			throw new CodesAuthorError(
				missing
					? `${name} : [${vertex}${missing}] n’est pas un côté tracé de la figure`
					: `${name} : l’angle ${angle} n’est pas un coin de la figure (angle plat, ou coupé en deux par un autre côté)`
			);
		}
		// Un coin porte un seul code, et un angle ne s'écrit qu'une fois (`H` et `AHB`, `AHB` et `BHA`)
		const before = taken.get(corner.key);
		if (before) {
			throw new CodesAuthorError(
				`${name} : l’angle ${angle} est aussi écrit « ${before} » ; un coin porte un seul code`
			);
		}
		taken.set(corner.key, angle);
		return corner;
	};
	for (const group of check.equalAngles) {
		const degrees = group.map((angle) => cornerOf(angle).degrees);
		const differs = degrees.findIndex((deg) => !sameAngle(deg, degrees[0]));
		if (differs > 0) {
			throw new CodesAuthorError(
				`${name} : sur la figure, les angles ${angleWords(group[0])} et ${angleWords(group[differs])} n’ont pas la même mesure`
			);
		}
	}
	for (const angle of check.rightAngles) {
		if (!isRight(cornerOf(angle).degrees)) {
			throw new CodesAuthorError(
				`${name} : sur la figure, l’angle ${angleWords(angle)} n’est pas droit`
			);
		}
	}
}

/** Écart admis entre A' et le symétrique de A (unités de la figure) */
const SAME_IMAGE = 1e-6;

/**
 * Garde de l'auteur de l'outil n° 94 : l'axe tracé, chaque [PP'] tracé, P hors de l'axe et P'
 * son symétrique
 */
function assertSymmetryCodes(
	check: CodesCheck,
	symmetric: NonNullable<CodesCheck['symmetric']>,
	shapes: FigureShapes | undefined
): void {
	const name = codesText(check);
	const axis = shapes?.lines.get(symmetric.by);
	if (!axis || distance(axis.a, axis.b) === 0) {
		throw new CodesAuthorError(
			`${name} : l’axe ${symmetric.by} n’est pas une droite de la figure (écrire par exemple « ${symmetric.by} = droite(P, Q) »)`
		);
	}
	if (!axis.visible) {
		throw new CodesAuthorError(`${name} : l’axe ${symmetric.by} doit être tracé (visible)`);
	}
	// Une droite seulement : un segment ou une demi-droite serait un côté touchable, et le pied
	// pourrait tomber hors du trait (revue de l'outil n° 94)
	if (axis.kind !== 'line') {
		throw new CodesAuthorError(
			`${name} : l’axe ${symmetric.by} doit être une droite (« ${symmetric.by} = droite(P, Q) »)`
		);
	}
	const plain = codesSides(shapes);
	const plainVertices = codesVertices(plain);
	const feet: { point: string; at: Position }[] = [];
	for (const point of symmetric.points) {
		const image = `${point}'`;
		const whole = plain.find((side) => sideKey(...side.ends) === sideKey(point, image));
		if (!whole) {
			throw new CodesAuthorError(
				`${name} : [${point}${image}] n’est pas tracé (écrire « segment(${point}, ${image}) », en pointillés au besoin)`
			);
		}
		const [from, to] = whole.ends[0] === point ? [whole.a, whole.b] : [whole.b, whole.a];
		const at = footOn(axis, from);
		if (distance(at, from) <= SAME_VERTEX) {
			throw new CodesAuthorError(
				`${name} : ${point} est sur l’axe ${symmetric.by} ; il est son propre symétrique, il n’y a rien à coder`
			);
		}
		const expected = { x: 2 * at.x - from.x, y: 2 * at.y - from.y };
		if (distance(expected, to) > SAME_IMAGE * Math.max(1, distance(from, at))) {
			throw new CodesAuthorError(
				`${name} : ${image} n’est pas le symétrique de ${point} par rapport à ${symmetric.by}`
			);
		}
		// Deux [PP'] sur la même perpendiculaire se superposent : un seul pied, rien ne se lit
		const shared = feet.find((foot) => distance(foot.at, at) <= SAME_VERTEX);
		if (shared) {
			throw new CodesAuthorError(
				`${name} : [${shared.point}${shared.point}'] et [${point}${image}] ont le même pied sur l’axe ; ils se superposent`
			);
		}
		// Un sommet de la figure au pied serait caché par lui
		const onFoot = plainVertices.find((v) => distance(v.at, at) <= SAME_VERTEX);
		if (onFoot) {
			throw new CodesAuthorError(
				`${name} : le point ${onFoot.name} est au pied de [${point}${image}] sur l’axe ; le pied se code sans point tracé`
			);
		}
		feet.push({ point, at });
	}
}

/** Un angle à trois lettres d'un sommet, pour l'exemple du message à l'auteur */
function exampleAngle(corners: readonly CodesCorner[], vertex: string): string {
	const corner = corners.find((c) => c.vertex === vertex);
	return corner ? cornerWords({ ...corner, alone: false }, (n) => n) : `A${vertex}B`;
}

/** Le coin où l'élève a posé un code ; null si ce n'est pas un coin de la figure */
export function placedCorner(
	corners: readonly CodesCorner[],
	p: PlacedRightAngle | PlacedArcs
): CodesCorner | null {
	const own = corners.filter((c) => distance(c.at, p) <= SAME_VERTEX);
	if (!p.rays) return own.length === 1 && own[0].alone ? own[0] : null;
	if (own.length === 0) return null;
	return cornerToward(own, own[0].vertex, p.rays[0], p.rays[1]);
}

/** Le code d'un coin à poser : la lettre du sommet suffit au coin seul de son sommet */
export function cornerPlacement(corner: CodesCorner): {
	x: number;
	y: number;
	rays?: [Position, Position];
} {
	const { x, y } = corner.at;
	return corner.alone ? { x, y } : { x, y, rays: [corner.rays[0].to, corner.rays[1].to] };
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
	const sides = codesSides(shapes, check);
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
	/** Un côté dans un message : `[AB]`, ou la moitié de [AA'] (outil n° 94) */
	const sideWords = (side: CodesSide) =>
		side.half ? `la moitié de [${side.half}${side.half}']` : `[${lettered(side)}]`;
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
	const corners = codesCorners(sides);
	/** Le coin du dessin que l'élève appelle `B` ou `AHB` (ses lettres) */
	const cornerOfAngle = (angle: string) =>
		cornerNamed(corners, at, angle, (letter) => vertexOf.get(letter));
	const angleAtLetter = (angle: string) => cornerOfAngle(angle)?.degrees ?? null;
	const words = (corner: CodesCorner) => {
		const point = footOf(corner.vertex);
		return point
			? `au pied de [${point}${point}']`
			: cornerWords(corner, (n) => letterOf.get(n) ?? n);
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
	const rightCorners = new Map<string, CodesCorner>();
	const arcsOf = new Map<string, number>();
	const arcCorners = new Map<string, CodesCorner>();
	for (const p of placed) {
		if (p.kind === 'trait') {
			const side = sideAt(vertices, sides, p);
			// Côté codé deux fois : réponse forgée (l'écran remplace le code). Un trait sur un bout
			// d'axe (outil n° 94) n'arrive pas jusqu'ici (ses bouts ne sont pas des sommets) : gardé
			// par prudence
			if (!side || side.axis || ticksOf.has(sideKey(...side.ends))) {
				return { status: 'incorrect' };
			}
			ticksOf.set(sideKey(...side.ends), p.count);
		} else if (p.kind === 'droit' || p.kind === 'arc') {
			const corner = placedCorner(corners, p);
			// Un coin porte un seul code (carré ou arcs) : sinon réponse forgée
			if (!corner || rightCorners.has(corner.key) || arcsOf.has(corner.key)) {
				return { status: 'incorrect' };
			}
			if (p.kind === 'droit') rightCorners.set(corner.key, corner);
			else {
				arcsOf.set(corner.key, p.count);
				arcCorners.set(corner.key, corner);
			}
		}
	}
	const byKey = (u: CodesCorner, v: CodesCorner) => u.key.localeCompare(v.key);
	// Codes faux d'abord : un angle droit qui ne l'est pas, des côtés de même code inégaux
	for (const corner of [...rightCorners.values()].sort(byKey)) {
		if (!isRight(corner.degrees)) {
			return { status: 'incorrect', feedback: codesWrongRightFeedback(words(corner)) };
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
				feedback: codesWrongEqualSidesFeedback(sideWords(same[0]), sideWords(same[differs]))
			};
		}
	}
	for (const count of [1, 2, 3]) {
		const same = [...arcCorners.values()]
			.filter((corner) => arcsOf.get(corner.key) === count)
			.sort(byKey);
		const differs = same.findIndex((corner) => !sameAngle(corner.degrees, same[0].degrees));
		if (differs > 0) {
			return {
				status: 'incorrect',
				feedback: codesWrongEqualAnglesFeedback(words(same[0]), words(same[differs]))
			};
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
		const own = group.map(cornerOfAngle);
		const counts = own.map((corner) => (corner ? arcsOf.get(corner.key) : undefined));
		const first = counts[0];
		const broken = counts.findIndex((count) => count === undefined || count !== first);
		if (first === undefined || broken > 0) {
			const other = group[broken > 0 ? broken : 1];
			const squares = own.every((corner) => corner !== null && rightCorners.has(corner.key));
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
		const corner = cornerOfAngle(letter);
		// Le carré d'un autre coin droit du même sommet, entre les deux mêmes droites, dit la
		// même perpendicularité (Q1 du n° 92)
		const coded =
			corner !== null &&
			[...rightCorners.values()].some((k) => k.key === corner.key || sameLines(corner, k));
		if (!coded) {
			return { status: 'incorrect', feedback: codesMissingRightFeedback(letter) };
		}
	}
	// Outil n° 94 : pour chaque [PP'], ses deux moitiés du même code, puis le carré au pied
	for (const point of check.symmetric?.points ?? []) {
		const counts = sides
			.filter((side) => side.half === point)
			.map((side) => ticksOf.get(sideKey(...side.ends)));
		if (counts.length !== 2 || counts[0] === undefined || counts[0] !== counts[1]) {
			return { status: 'incorrect', feedback: codesMissingHalvesFeedback(point) };
		}
		const foot = footName(point);
		if (![...rightCorners.values()].some((corner) => corner.vertex === foot)) {
			return { status: 'incorrect', feedback: codesMissingFootRightFeedback(point) };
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
	const sides = codesSides(shapes, check);
	const vertices = codesVertices(sides);
	const at = new Map(vertices.map((v) => [v.name, v.at]));
	const corners = codesCorners(sides);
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
		for (const angle of group) {
			const corner = cornerNamed(corners, at, angle);
			if (corner) placed.push({ kind: 'arc', ...cornerPlacement(corner), count });
		}
	});
	for (const angle of check.rightAngles) {
		const corner = cornerNamed(corners, at, angle);
		if (corner) placed.push({ kind: 'droit', ...cornerPlacement(corner) });
	}
	// Outil n° 94 : 1, 2, 3 traits sur les moitiés de chaque [PP'], le carré dans un coin du pied
	check.symmetric?.points.forEach((point, index) => {
		const count = (Math.min(index, 2) + 1) as 1 | 2 | 3;
		for (const side of sides.filter((s) => s.half === point)) {
			placed.push({ kind: 'trait', x1: side.a.x, y1: side.a.y, x2: side.b.x, y2: side.b.y, count });
		}
		const corner = corners.find((c) => c.vertex === footName(point));
		if (corner) placed.push({ kind: 'droit', ...cornerPlacement(corner) });
	});
	return placed;
}
