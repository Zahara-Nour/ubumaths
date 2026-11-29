/**
 * Symétrique à tracer (vérification `symetrique`, chantier `controles-figure`)
 * ===========================================================================
 *
 * `symetrique par d` : l'élève trace (outil segment, sur quadrillage ou, lot 2b,
 * sur papier uni avec les instruments, traits de construction ignorés) l'image
 * de tout ce qui est tracé dans la figure sauf l'axe ; `par O` (un point) :
 * symétrie centrale ; `symetrique A ; B ; C par d` : seulement les traits dont
 * les deux bouts sont parmi ces points. Phase 0 validée par David le
 * 2026-11-02 (`docs/archive/wip/controles-figure-progress.md` § 3).
 *
 * On juge le RÉSULTAT, comme pour le carré (`polygon.ts`) : figure de départ et
 * traits de l'élève fusionnés par droite porteuse (image en morceaux, trait
 * repassé sur la figure de départ ou sur l'axe : sans effet). Messages, dans
 * l'ordre : trait hors de l'image (« ta figure a glissé » si TOUT ce qui est
 * tracé est la figure de départ glissée ; « l'axe est oblique » si tout est
 * retourné par une verticale ou une horizontale), image incomplète, trait qui
 * dépasse.
 *
 * Pur : positions et traits de la figure donnés par l'appelant (registre
 * `positions.ts`).
 *
 * @module questions/construction/symmetry
 */

import type { ConstructionTool, SymetriqueCheck } from '#lib/ubumark/types/construction.ts';
import type { FigureStep, FigureWindow } from '#lib/ubumark/types/figure.ts';
import type { DrawnLine } from './answer';
import { isInFrame, lineCrossesFrame, type Trait } from './instruments';
import type { ConstructionVerdict, Position } from './judge';
import {
	OVERSHOOT_FEEDBACK,
	carrierOf,
	coveringPiece,
	dot,
	mergeSegments,
	sameLine,
	sub,
	tolerance,
	type Carrier,
	type Segment
} from './polygon';

export const SYMMETRY_NOT_IN_PLACE_FEEDBACK =
	'Ce trait n’est pas à sa place : ce n’est pas le symétrique.';
export const SYMMETRY_SLID_FEEDBACK =
	'Ta figure a glissé : le symétrique est retourné de l’autre côté de l’axe.';
export const SYMMETRY_SLID_CENTRAL_FEEDBACK =
	'Ta figure a glissé : le symétrique par rapport à un point fait un demi-tour autour de ce point.';
export const SYMMETRY_OBLIQUE_FEEDBACK =
	'L’axe est oblique : le symétrique n’est pas juste en face, à l’horizontale ou à la verticale.';
export const SYMMETRY_MISSING_FEEDBACK = 'Il manque une partie du symétrique.';

/** Trait de la figure de départ : un segment, ou un côté d'un polygone */
export interface FigureSegment extends Segment {
	/** Noms des deux bouts (null : point sans nom) */
	ends: [string | null, string | null];
	/** Identifiant de l'objet qui le trace (segment ou polygone) */
	owner: string;
	/** Tracé en tirets ou en pointillés (outil n° 102) */
	dashed?: true;
}

/** Droite, segment ou demi-droite NOMMÉ de la figure (un axe possible) */
export interface FigureLine extends Segment {
	/** Droite, demi-droite (d'origine `a`) ou segment */
	kind: 'line' | 'ray' | 'segment';
	owner: string;
	/** Tracé (les instruments s'y appuient) ; un axe `visible=faux` ne l'est pas */
	visible: boolean;
}

/** Ce que la figure de départ trace, pour le symétrique */
export interface FigureShapes {
	/** Traits visibles : segments et côtés des polygones (partagés : lecture seule) */
	readonly segments: readonly FigureSegment[];
	/** Objets droits, par nom (identifiant et nom affiché) */
	readonly lines: ReadonlyMap<string, FigureLine>;
	/**
	 * Traits VISIBLES (droites, demi-droites, segments, côtés, cercles) : ce sur
	 * quoi les instruments s'aimantent (papier uni, lot 2b)
	 */
	readonly traits: readonly Trait[];
	/** Noms des points VISIBLES (le compas ne se pique que sur ce qu'on voit) */
	readonly visiblePoints: ReadonlySet<string>;
	readonly grid: FigureStep | null;
	readonly window: FigureWindow | null;
	/**
	 * Palette de l'auteur (`outils:`), lue du même bloc (outil n° 38 : la règle
	 * graduée marque le milieu seulement si elle y est) ; absente : inconnue
	 */
	readonly tools?: readonly ConstructionTool[];
}

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class SymmetryAuthorError extends Error {}

type Transform = (p: Position) => Position;

interface Setting {
	/** Traits à transformer */
	source: Segment[];
	/** Tous les traits de la figure sauf l'axe (repassés : sans effet) */
	figure: Segment[];
	expected: Segment[];
	transform: Transform;
	/** L'axe (symétrie axiale), null pour un centre */
	axis: Segment | null;
}

function reflectOver(axis: Segment): Transform {
	const u = sub(axis.b, axis.a);
	const length2 = dot(u, u);
	return (p) => {
		const t = dot(sub(p, axis.a), u) / length2;
		const foot = { x: axis.a.x + t * u.x, y: axis.a.y + t * u.y };
		return { x: 2 * foot.x - p.x + 0, y: 2 * foot.y - p.y + 0 };
	};
}

function halfTurn(center: Position): Transform {
	return (p) => ({ x: 2 * center.x - p.x + 0, y: 2 * center.y - p.y + 0 });
}

const ends = (segments: readonly Segment[]) => segments.flatMap((s) => [s.a, s.b]);

const image = (transform: Transform) => (s: Segment) => ({ a: transform(s.a), b: transform(s.b) });

/** L'axe, le centre et les traits à transformer ; erreur d'auteur sinon */
function settingOf(
	check: SymetriqueCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): Setting {
	if (!shapes) {
		throw new SymmetryAuthorError(
			'Case « figure » : traits de la figure non fournis au juge (symetrique)'
		);
	}
	const line = shapes.lines.get(check.by);
	const center = line ? null : points.get(check.by);
	if (!line && !center) {
		throw new SymmetryAuthorError(
			`verifier: symetrique : l’axe ou le centre ${check.by} n’existe pas dans la figure (droite, segment ou point)`
		);
	}
	for (const name of check.points ?? []) {
		if (!points.has(name)) {
			throw new SymmetryAuthorError(`verifier: le point ${name} n’existe pas dans la figure`);
		}
	}
	const listed = check.points ? new Set(check.points) : null;
	const outsideAxis = shapes.segments.filter((s) => s.owner !== line?.owner);
	const figure: Segment[] = outsideAxis.map(({ a, b }) => ({ a, b }));
	const source: Segment[] = outsideAxis
		.filter((s) => !listed || s.ends.every((name) => name !== null && listed.has(name)))
		.map(({ a, b }) => ({ a, b }));
	if (source.length === 0) {
		throw new SymmetryAuthorError(
			`verifier: symetrique par ${check.by} : rien à transformer (aucun segment ni polygone hors de l’axe)`
		);
	}
	const transform = line ? reflectOver(line) : halfTurn(center as Position);
	return {
		source,
		figure,
		expected: source.map(image(transform)),
		transform,
		axis: line ?? null
	};
}

const isOnGrid = (value: number, step: number, eps: number) =>
	Math.abs(value / step - Math.round(value / step)) * step <= eps;

/**
 * Le symétrique est-il traçable ? Erreur d'AUTEUR sinon : axe ou centre
 * inconnu, rien à transformer, image hors de la fenêtre ou hors des nœuds du
 * quadrillage, axe hors de la fenêtre sur papier uni (l'élève ne pourrait pas
 * l'atteindre), figure déjà symétrique
 * (rien à tracer : repasser la figure serait juste).
 */
export function assertSymmetry(
	check: SymetriqueCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	const { expected, figure, axis } = settingOf(check, points, shapes);
	const { grid, window } = shapes as FigureShapes;
	// Papier uni (lot 2b) : construit aux instruments, sur l'axe ou le centre qu'on voit
	if (!grid) {
		const message = plainPaperSupportError(
			check.by,
			axis ? (axis as FigureLine) : null,
			points,
			shapes as FigureShapes
		);
		if (message) throw new SymmetryAuthorError(`verifier: symetrique par ${check.by} : ${message}`);
	}
	for (const p of expected.flatMap((s) => [s.a, s.b])) {
		const eps = tolerance(p);
		if (
			window &&
			(p.x < window.xMin - eps ||
				p.x > window.xMax + eps ||
				p.y < window.yMin - eps ||
				p.y > window.yMax + eps)
		) {
			throw new SymmetryAuthorError(
				`verifier: symetrique par ${check.by} : le symétrique sort de la fenêtre`
			);
		}
		if (grid && (!isOnGrid(p.x, grid.x, eps) || !isOnGrid(p.y, grid.y, eps))) {
			throw new SymmetryAuthorError(
				`verifier: symetrique par ${check.by} : un sommet du symétrique n’est pas sur un nœud du quadrillage`
			);
		}
	}
	const eps = tolerance(...ends(figure), ...ends(expected));
	const figurePieces = mergeSegments(figure, eps);
	if (expected.every((s) => coveringPiece(s, figurePieces, eps) !== null)) {
		throw new SymmetryAuthorError(
			`verifier: symetrique par ${check.by} : la figure est déjà symétrique, il n’y a rien à tracer`
		);
	}
}

/**
 * Papier uni : l'axe ou le centre doit se voir dans la fenêtre (l'équerre longe
 * l'axe, le compas s'y pique) ; le message, null s'il n'y a rien à redire
 */
export function plainPaperSupportError(
	by: string,
	axis: FigureLine | null,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes
): string | null {
	const { window } = shapes;
	if (axis) {
		if (!axis.visible)
			return `l’axe ${by} n’est pas tracé (visible=faux) : rien à longer ni où piquer le compas`;
		if (window && !lineCrossesFrame(axis.a, axis.b, window))
			return `l’axe ${by} est hors de la fenêtre`;
		return null;
	}
	const center = points.get(by);
	if (!center) return null;
	if (!shapes.visiblePoints.has(by))
		return `le centre ${by} n’est pas visible : le compas ne peut pas s’y piquer`;
	if (window && !isInFrame(center, window)) return `le centre ${by} est hors de la fenêtre`;
	return null;
}

/** Longueur du morceau `c` couverte par les morceaux de sa droite */
function overlap(c: Carrier, pieces: readonly Carrier[], eps: number): number {
	return pieces
		.filter((p) => sameLine(p, c, eps))
		.reduce((sum, p) => sum + Math.max(0, Math.min(p.t1, c.t1) - Math.max(p.t0, c.t0)), 0);
}

/** Un morceau fusionné, rendu en segment (p(t) = t·u + c·n, n = quart de tour de u) */
function pieceSegment(piece: Carrier): Segment {
	const at = (t: number) => ({
		x: t * piece.u.x - piece.c * piece.u.y + 0,
		y: t * piece.u.y + piece.c * piece.u.x + 0
	});
	return { a: at(piece.t0), b: at(piece.t1) };
}

function samePieces(p: readonly Carrier[], q: readonly Carrier[], eps: number): boolean {
	return (
		p.length === q.length &&
		p.every((a) =>
			q.some(
				(b) => sameLine(a, b, eps) && Math.abs(a.t0 - b.t0) <= eps && Math.abs(a.t1 - b.t1) <= eps
			)
		)
	);
}

/**
 * Le tracé est-il l'image de la figure par une des transformations candidates ?
 * Une transformation (translation, retournement) envoie les morceaux fusionnés
 * sur les morceaux fusionnés : on compare des morceaux (au plus 20 côté élève),
 * et un bout du tracé est forcément l'image d'un bout de la figure — d'où les
 * candidates, construites depuis CE bout (coût borné, quelle que soit la figure).
 */
function isImageOf(
	drawn: readonly Segment[],
	source: readonly Segment[],
	candidates: (target: Position, from: Position) => Transform[],
	eps: number
): boolean {
	const drawnPieces = mergeSegments(drawn, eps);
	const sourcePieces = mergeSegments(source, eps);
	if (drawnPieces.length === 0 || drawnPieces.length !== sourcePieces.length) return false;
	const base = sourcePieces.map(pieceSegment);
	const target = pieceSegment(drawnPieces[0]).a;
	for (const from of ends(base)) {
		for (const transform of candidates(target, from)) {
			if (samePieces(drawnPieces, mergeSegments(base.map(image(transform)), eps), eps)) {
				return true;
			}
		}
	}
	return false;
}

/** Tout ce qui est tracé est la figure de départ glissée (translation non nulle) */
function isSlid(drawn: readonly Segment[], source: readonly Segment[], eps: number): boolean {
	return isImageOf(
		drawn,
		source,
		(target, from) => {
			const v = sub(target, from);
			if (Math.hypot(v.x, v.y) <= eps) return [];
			return [(m) => ({ x: m.x + v.x + 0, y: m.y + v.y + 0 })];
		},
		eps
	);
}

/** Tout ce qui est tracé est la figure retournée par une verticale ou une horizontale */
function isFlippedStraight(
	drawn: readonly Segment[],
	source: readonly Segment[],
	eps: number
): boolean {
	return isImageOf(
		drawn,
		source,
		(target, from) => {
			const vertical = target.x + from.x;
			const horizontal = target.y + from.y;
			return [
				(m) => ({ x: vertical - m.x + 0, y: m.y }),
				(m) => ({ x: m.x, y: horizontal - m.y + 0 })
			];
		},
		eps
	);
}

function isAxisAligned(axis: Segment, eps: number): boolean {
	return Math.abs(axis.a.x - axis.b.x) <= eps || Math.abs(axis.a.y - axis.b.y) <= eps;
}

export function judgeSymmetry(
	check: SymetriqueCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	lines: readonly DrawnLine[]
): ConstructionVerdict {
	const { source, figure, expected, axis } = settingOf(check, points, shapes);
	if (lines.some((l) => l.kind !== 'segment')) return { status: 'incorrect' };
	const drawn: Segment[] = lines.map((l) => ({ a: { x: l.x1, y: l.y1 }, b: { x: l.x2, y: l.y2 } }));
	const eps = tolerance(...ends(source), ...ends(expected), ...ends(drawn));

	// Un trait repassé sur l'axe ne compte pas
	const axisCarrier = axis ? carrierOf(axis) : null;
	const useful = drawn.filter((s) => !axisCarrier || !sameLine(carrierOf(s), axisCarrier, eps));
	// Trait repassé sur la figure de départ (même hors de la liste) : sans effet
	const allowed = mergeSegments([...expected, ...figure], eps);

	let misplaced = false;
	let overshoot = false;
	for (const s of useful) {
		const c = carrierOf(s);
		const covered = overlap(c, allowed, eps);
		if (covered <= eps) misplaced = true;
		else if (c.t1 - c.t0 - covered > eps) overshoot = true;
	}

	if (misplaced) {
		// Les traits repassés sur la figure de départ ne disent rien de l'erreur
		const figurePieces = mergeSegments(figure, eps);
		const own = useful.filter((s) => coveringPiece(s, figurePieces, eps) === null);
		// Figure glissée sur elle-même (un côté commun) : tout le tracé ; sinon sans les traits repassés
		if (isSlid(useful, source, eps) || isSlid(own, source, eps)) {
			return {
				status: 'incorrect',
				feedback: axis ? SYMMETRY_SLID_FEEDBACK : SYMMETRY_SLID_CENTRAL_FEEDBACK
			};
		}
		if (
			axis &&
			!isAxisAligned(axis, eps) &&
			(isFlippedStraight(useful, source, eps) || isFlippedStraight(own, source, eps))
		) {
			return { status: 'incorrect', feedback: SYMMETRY_OBLIQUE_FEEDBACK };
		}
		return { status: 'incorrect', feedback: SYMMETRY_NOT_IN_PLACE_FEEDBACK };
	}

	const pieces = mergeSegments([...figure, ...useful], eps);
	if (expected.some((s) => coveringPiece(s, pieces, eps) === null)) {
		return { status: 'incorrect', feedback: SYMMETRY_MISSING_FEEDBACK };
	}
	if (overshoot) return { status: 'incorrect', feedback: OVERSHOOT_FEEDBACK };
	return { status: 'correct' };
}

/** La bonne figure : l'image, sans ce que la figure de départ trace déjà */
export function symmetrySolution(
	check: SymetriqueCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): DrawnLine[] {
	let setting: Setting;
	try {
		setting = settingOf(check, points, shapes);
	} catch {
		return [];
	}
	const { figure, expected } = setting;
	const eps = tolerance(...ends(figure), ...ends(expected));
	const figurePieces = mergeSegments(figure, eps);
	return expected
		.filter((s) => coveringPiece(s, figurePieces, eps) === null)
		.map((s) => ({ kind: 'segment', x1: s.a.x, y1: s.a.y, x2: s.b.x, y2: s.b.y }));
}
