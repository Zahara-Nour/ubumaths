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
 * Outil n° 1 (chantier `outil-figure-controles`, phase 0 validée par David le
 * 2026-11-30, § 1a) : sans liste de points, les droites, demi-droites et cercles
 * VISIBLES de la figure (sauf l'axe) se transforment aussi. La droite image se trace à
 * l'outil Droite, la demi-droite à l'outil Demi-droite, le cercle au compas. Droites
 * et cercles de l'élève qui ne sont pas une image : traits de construction, ignorés
 * (papier uni) ; ils nourrissent seulement le message quand l'image manque
 * (« une droite ne s'arrête pas », « ta figure a glissé », « même rayon », « son
 * centre »).
 *
 * Outil n° 1, § 1b (phase 0 validée par David le 2026-11-30) : `translation de A vers
 * B`, sur quadrillage, au segment ; même juge, la translation à la place de la symétrie.
 * L'image glissée dans l'autre sens, d'un autre vecteur, ou retournée a chacune son
 * message ; la flèche (vecteur, ou segment [AB]) n'est pas à transformer.
 *
 * Pur : positions et traits de la figure donnés par l'appelant (registre
 * `positions.ts`).
 *
 * @module questions/construction/symmetry
 */

import type { ConstructionTool, ImageCheck } from '#lib/ubumark/types/construction.ts';
import type { FigurePaper, FigureStep, FigureWindow } from '#lib/ubumark/types/figure.ts';
import {
	isLatticeNode,
	isTriangularPaper,
	latticeNodes,
	latticeSpans,
	paperName
} from '#lib/ubumark/utils/figure-lattice.ts';
import type { DrawnCircle, DrawnLine, DrawnObject, DrawnRay } from './answer';
import type { ResolvedEpure } from './epure';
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
/**
 * Outil 111 : sur papier triangulaire ou hexagonal, les axes obliques sont la règle ;
 * le tracé retourné par une verticale ou une horizontale reçoit ce message
 */
export const SYMMETRY_FLIPPED_LATTICE_FEEDBACK =
	'Ton tracé est retourné, mais pas par rapport à l’axe : chaque point du symétrique est à la même distance de l’axe, de l’autre côté.';
export const SYMMETRY_MISSING_FEEDBACK = 'Il manque une partie du symétrique.';
export const SYMMETRY_LINE_NOT_SEGMENT_FEEDBACK =
	'Une droite ne s’arrête pas : trace-la avec l’outil Droite.';
export const SYMMETRY_RAY_WRONG_SIDE_FEEDBACK =
	'Ta demi-droite part du bon point mais pas du bon côté.';
export const SYMMETRY_CIRCLE_RADIUS_FEEDBACK = 'Le symétrique d’un cercle a le même rayon.';
export const SYMMETRY_CIRCLE_CENTER_FEEDBACK = (center: string | null) =>
	center
		? `Ce cercle n’est pas à sa place : son centre doit être le symétrique de ${center}.`
		: 'Ce cercle n’est pas à sa place : son centre doit être le symétrique du centre du cercle de départ.';

export const TRANSLATION_NOT_IN_PLACE_FEEDBACK =
	'Ce trait n’est pas à sa place : ce n’est pas l’image par la translation.';
export const TRANSLATION_REVERSED_FEEDBACK = (from: string, to: string) =>
	`Tu as fait glisser dans le mauvais sens : la translation va de ${from} vers ${to}.`;
export const TRANSLATION_OTHER_VECTOR_FEEDBACK = (from: string, to: string) =>
	`Ta figure a bien glissé, mais pas de ${from} vers ${to} : compte les carreaux.`;
export const TRANSLATION_MISSING_FEEDBACK = 'Il manque une partie de l’image.';
export const TRANSLATION_FLIPPED_FEEDBACK =
	'Une translation fait glisser la figure sans la retourner.';
/** Décision de David (2026-11-30) : l'image de la flèche tracée en plus */
export const TRANSLATION_ARROW_MOVED_FEEDBACK =
	'La flèche montre le glissement : elle ne se déplace pas.';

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

/** Cercle VISIBLE de la figure (outil n° 1 : son image se trace au compas) */
export interface FigureCircle {
	center: Position;
	radius: number;
	owner: string;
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
	/** Cercles visibles (outil n° 1) ; absent : aucun */
	readonly circles?: readonly FigureCircle[];
	/** Vecteurs tracés par deux points (`vecteur(A, B)`, outil n° 1) ; absent : aucun */
	readonly vectors?: readonly Segment[];
	readonly grid: FigureStep | null;
	/**
	 * `papier:` (outil 111) : triangulaire ou hexagonal, les nœuds sont ceux du réseau
	 * en triangles (`figure-lattice.ts`) ; absent : quadrillé
	 */
	readonly paper?: FigurePaper;
	readonly window: FigureWindow | null;
	/**
	 * Palette de l'auteur (`outils:`), lue du même bloc (outil n° 38 : la règle
	 * graduée marque le milieu seulement si elle y est) ; absente : inconnue
	 */
	readonly tools?: readonly ConstructionTool[];
	/** Épure (`gestes:`, chantier `epures-achras`) : budget et solution ; absente : figure ordinaire */
	readonly epure?: ResolvedEpure;
}

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class SymmetryAuthorError extends Error {}

type Transform = (p: Position) => Position;

/** Droite ou demi-droite (d'origine `a`), de départ ou image */
interface Straight extends Segment {
	kind: 'line' | 'ray';
}

/** Cercle image attendu, avec le nom du centre de départ (messages) */
interface ExpectedCircle {
	center: Position;
	radius: number;
	sourceCenter: string | null;
}

interface Setting {
	/** Traits à transformer */
	source: Segment[];
	/** Droites et demi-droites à transformer (outil n° 1) */
	sourceStraights: Straight[];
	expectedStraights: Straight[];
	/** Cercles à transformer et leurs images (outil n° 1) */
	sourceCircles: FigureCircle[];
	expectedCircles: ExpectedCircle[];
	/** Tous les traits de la figure sauf l'axe (repassés : sans effet) */
	figure: Segment[];
	expected: Segment[];
	transform: Transform;
	/** L'axe (symétrie axiale), null pour un centre ou une translation */
	axis: Segment | null;
	/** Translation (§ 1b) : son vecteur ; null pour une symétrie */
	vector: Position | null;
	/** Translation : l'image de la flèche (décision de David du 2026-11-30, § 3) */
	arrow?: Segment;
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

/** La ligne de l'auteur, pour les messages d'erreur */
function checkText(check: ImageCheck): string {
	return check.kind === 'translation'
		? `translation de ${check.from} vers ${check.to}`
		: `symetrique par ${check.by}`;
}

/** L'axe, le centre ou le vecteur, et les traits à transformer ; erreur d'auteur sinon */
function settingOf(
	check: ImageCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): Setting {
	if (!shapes) {
		throw new SymmetryAuthorError(
			`Case « figure » : traits de la figure non fournis au juge (${check.kind})`
		);
	}
	if (check.kind === 'translation') return translationSettingOf(check, points, shapes);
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
	// Outil n° 1 : droites, demi-droites et cercles visibles, sans liste de points
	const sourceStraights: Straight[] = listed ? [] : straightsOf(shapes, line?.owner ?? null);
	const sourceCircles: FigureCircle[] = listed ? [] : [...(shapes.circles ?? [])];
	if (source.length + sourceStraights.length + sourceCircles.length === 0) {
		throw new SymmetryAuthorError(
			`verifier: symetrique par ${check.by} : rien à transformer (aucun segment, polygone, droite ni cercle hors de l’axe)`
		);
	}
	const transform = line ? reflectOver(line) : halfTurn(center as Position);
	return {
		source,
		figure,
		expected: source.map(image(transform)),
		sourceStraights,
		expectedStraights: sourceStraights.map((s) => ({ ...image(transform)(s), kind: s.kind })),
		sourceCircles,
		expectedCircles: sourceCircles.map((c) => ({
			center: transform(c.center),
			radius: c.radius,
			sourceCenter: nameAt(c.center, points, shapes.visiblePoints)
		})),
		transform,
		axis: line ?? null,
		vector: null
	};
}

/**
 * Translation (§ 1b) : segments et côtés de polygones seulement ; la flèche de A vers B
 * (un segment [AB] de l'auteur, ou la flèche d'un vecteur) se repasse sans effet
 */
function translationSettingOf(
	check: Extract<ImageCheck, { kind: 'translation' }>,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes
): Setting {
	const text = checkText(check);
	for (const name of [check.from, check.to, ...(check.points ?? [])]) {
		if (!points.has(name)) {
			throw new SymmetryAuthorError(`verifier: le point ${name} n’existe pas dans la figure`);
		}
	}
	const from = points.get(check.from) as Position;
	const to = points.get(check.to) as Position;
	const arrow: Segment = { a: from, b: to };
	const eps = tolerance(from, to);
	const isArrow = (s: Segment) =>
		(near(s.a, from, eps) && near(s.b, to, eps)) || (near(s.a, to, eps) && near(s.b, from, eps));
	const listed = check.points ? new Set(check.points) : null;
	if (!listed && (straightsOf(shapes, null).length > 0 || (shapes.circles ?? []).length > 0)) {
		throw new SymmetryAuthorError(
			`verifier: ${text} : la translation ne transforme que des segments et des polygones (la figure a une droite, une demi-droite ou un cercle ; lister les points : translation E ; F ; G de ${check.from} vers ${check.to})`
		);
	}
	// Revue : seulement un segment seul de l'auteur, jamais un côté de polygone (triangle ABC
	// par la translation de A vers B : [AB] se transforme)
	const sides = (owner: string) => shapes.segments.filter((s) => s.owner === owner).length;
	const traced = shapes.segments.filter((s) => !isArrow(s) || sides(s.owner) > 1);
	const source: Segment[] = traced
		.filter((s) => !listed || s.ends.every((name) => name !== null && listed.has(name)))
		.map(({ a, b }) => ({ a, b }));
	if (source.length === 0) {
		throw new SymmetryAuthorError(
			`verifier: ${text} : rien à transformer (aucun segment ni polygone hors de la flèche)`
		);
	}
	const vector = sub(to, from);
	const transform: Transform = (p) => ({ x: p.x + vector.x + 0, y: p.y + vector.y + 0 });
	// Revue : le message de la flèche déplacée seulement si la flèche est tracée
	const arrowDrawn =
		shapes.segments.some((s) => isArrow(s) && sides(s.owner) === 1) ||
		(shapes.vectors ?? []).some((v) => near(v.a, from, eps) && near(v.b, to, eps));
	return {
		source,
		figure: [...traced.map(({ a, b }) => ({ a, b })), arrow],
		expected: source.map(image(transform)),
		sourceStraights: [],
		expectedStraights: [],
		sourceCircles: [],
		expectedCircles: [],
		transform,
		axis: null,
		vector,
		...(arrowDrawn && { arrow: image(transform)(arrow) })
	};
}

/** Droites et demi-droites visibles de la figure, une fois chacune, sauf l'axe */
function straightsOf(shapes: FigureShapes, axisOwner: string | null): Straight[] {
	const seen = new Set<string>();
	const straights: Straight[] = [];
	for (const l of shapes.lines.values()) {
		if (l.kind === 'segment' || !l.visible || l.owner === axisOwner || seen.has(l.owner)) continue;
		seen.add(l.owner);
		straights.push({ kind: l.kind, a: l.a, b: l.b });
	}
	return straights;
}

/** Les nœuds du quadrillage dans la fenêtre (au plus quelques milliers) */

/** Le nom d'un point de la figure à cette position (centre d'un cercle), null sinon */
function nameAt(
	p: Position,
	points: ReadonlyMap<string, Position>,
	visible: ReadonlySet<string>
): string | null {
	const eps = tolerance(p);
	for (const [name, q] of points) {
		// Revue : jamais un point caché (l'élève ne le voit pas)
		if (!visible.has(name)) continue;
		if (Math.hypot(p.x - q.x, p.y - q.y) <= eps) return name;
	}
	return null;
}

const near = (p: Position, q: Position, eps: number) => Math.hypot(p.x - q.x, p.y - q.y) <= eps;

/** Deux directions parallèles (vecteurs quelconques non nuls) */
function parallel(u: Position, v: Position): boolean {
	const cross = u.x * v.y - u.y * v.x;
	return Math.abs(cross) <= 1e-9 * Math.hypot(u.x, u.y) * Math.hypot(v.x, v.y);
}

/** Même demi-droite : même origine, même sens */
function sameRay(p: Straight, q: Straight, eps: number): boolean {
	const u = sub(p.b, p.a);
	const v = sub(q.b, q.a);
	return near(p.a, q.a, eps) && parallel(u, v) && dot(u, v) > 0;
}

const sameCircle = (
	p: { center: Position; radius: number },
	q: { center: Position; radius: number },
	eps: number
) => near(p.center, q.center, eps) && Math.abs(p.radius - q.radius) <= eps;

/** Outils de la palette qui manquent pour tracer les images (outil n° 1) */
function missingTools(setting: Setting, tools: readonly ConstructionTool[]): ConstructionTool[] {
	const needed: ConstructionTool[] = [];
	if (setting.expectedStraights.some((s) => s.kind === 'line')) needed.push('droite');
	if (setting.expectedStraights.some((s) => s.kind === 'ray')) needed.push('demidroite');
	if (setting.expectedCircles.length > 0) needed.push('compas');
	return needed.filter((t) => !tools.includes(t));
}

/**
 * Le symétrique est-il traçable ? Erreur d'AUTEUR sinon : axe ou centre
 * inconnu, rien à transformer, image hors de la fenêtre ou hors des nœuds du
 * quadrillage, axe hors de la fenêtre sur papier uni (l'élève ne pourrait pas
 * l'atteindre), figure déjà symétrique
 * (rien à tracer : repasser la figure serait juste).
 */
export function assertSymmetry(
	check: ImageCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	const setting = settingOf(check, points, shapes);
	const { expected, figure, axis, expectedStraights, sourceStraights } = setting;
	const { expectedCircles, sourceCircles } = setting;
	const { grid, paper, window, tools } = shapes as FigureShapes;
	const text = checkText(check);
	const missing = tools ? missingTools(setting, tools) : [];
	if (missing.length > 0) {
		throw new SymmetryAuthorError(
			`verifier: ${text} : la figure a une droite, une demi-droite ou un cercle dont l’image se trace avec l’outil ${missing.join(', ')} (outils: ${[...(tools ?? []), ...missing].join(', ')})`
		);
	}
	// Papier uni (lot 2b) : construit aux instruments, sur l'axe ou le centre qu'on voit
	if (!grid && check.kind === 'symetrique') {
		const message = plainPaperSupportError(
			check.by,
			axis ? (axis as FigureLine) : null,
			points,
			shapes as FigureShapes
		);
		if (message) throw new SymmetryAuthorError(`verifier: ${text} : ${message}`);
	}
	// Droite image : elle doit traverser la fenêtre ; demi-droite, cercle : origine et centre
	// dedans (et sur un nœud du quadrillage, comme les sommets)
	for (const s of expectedStraights) {
		if (s.kind === 'line' && window && !lineCrossesFrame(s.a, s.b, window)) {
			throw new SymmetryAuthorError(
				`verifier: ${text} : ${check.kind === 'translation' ? 'l’image' : 'le symétrique'} sort de la fenêtre`
			);
		}
	}
	const anchors = [
		...expected.flatMap((s) => [s.a, s.b]),
		...expectedStraights.flatMap((s) => (s.kind === 'ray' ? [s.a] : [])),
		...expectedCircles.map((c) => c.center)
	];
	for (const p of anchors) {
		const eps = tolerance(p);
		if (
			window &&
			(p.x < window.xMin - eps ||
				p.x > window.xMax + eps ||
				p.y < window.yMin - eps ||
				p.y > window.yMax + eps)
		) {
			throw new SymmetryAuthorError(
				`verifier: ${text} : ${check.kind === 'translation' ? 'l’image' : 'le symétrique'} sort de la fenêtre`
			);
		}
		if (grid && !isLatticeNode(p, grid, paper ?? 'quadrille', eps)) {
			const node = isTriangularPaper(paper)
				? `un point du ${paperName(paper)}`
				: 'un nœud du quadrillage';
			throw new SymmetryAuthorError(
				`verifier: ${text} : un sommet ${check.kind === 'translation' ? 'de l’image' : 'du symétrique'} n’est pas sur ${node}`
			);
		}
	}
	// Revue : sur quadrillage, la Règle et le Compas vont aux nœuds ; la droite image passe
	// par deux nœuds de la fenêtre, la demi-droite par un nœud après son origine, le cercle
	// image par un nœud (son rayon se prend de nœud à nœud)
	if (grid && window) {
		const spans = latticeSpans(grid, paper ?? 'quadrille', window);
		// Garde : un pas minuscule ne fait pas calculer des millions de nœuds
		const nodes =
			(spans.x + 1) * (spans.y + 1) > 20_000
				? []
				: latticeNodes(grid, paper ?? 'quadrille', window);
		const traceable = (ok: boolean) => {
			if (!ok) {
				throw new SymmetryAuthorError(
					`verifier: ${text} : l’image d’une droite, d’une demi-droite ou d’un cercle ne passe pas assez par les ${isTriangularPaper(paper) ? `points du ${paperName(paper)}` : 'nœuds du quadrillage'} (la règle et le compas y vont)`
				);
			}
		};
		for (const s of expectedStraights) {
			const u = sub(s.b, s.a);
			const on = nodes.filter((n) => {
				const v = sub(n, s.a);
				const e = tolerance(n, s.a);
				return (
					Math.abs(u.x * v.y - u.y * v.x) <= e * Math.hypot(u.x, u.y) &&
					(s.kind === 'line' || dot(u, v) > e)
				);
			});
			traceable(on.length >= (s.kind === 'line' ? 2 : 1));
		}
		for (const c of expectedCircles) {
			traceable(
				nodes.some(
					(n) =>
						Math.abs(Math.hypot(n.x - c.center.x, n.y - c.center.y) - c.radius) <=
						tolerance(n, c.center)
				)
			);
		}
	}
	const eps = tolerance(...ends(figure), ...ends(expected));
	const figurePieces = mergeSegments(figure, eps);
	const straightsThere = expectedStraights.every((s) =>
		sourceStraights.some((t) =>
			s.kind === 'line'
				? t.kind === 'line' && sameLine(carrierOf(s), carrierOf(t), eps)
				: t.kind === 'ray' && sameRay(s, t, eps)
		)
	);
	const circlesThere = expectedCircles.every((c) =>
		sourceCircles.some((t) => sameCircle(c, t, tolerance(c.center, t.center)))
	);
	if (
		expected.every((s) => coveringPiece(s, figurePieces, eps) !== null) &&
		straightsThere &&
		circlesThere
	) {
		throw new SymmetryAuthorError(
			`verifier: ${text} : la figure est déjà ${check.kind === 'translation' ? 'son image' : 'symétrique'}, il n’y a rien à tracer`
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

/** Le trait `s` est-il tout entier sur le segment `piece` ? */
function within(s: Segment, piece: Segment, eps: number): boolean {
	const c = carrierOf(s);
	return c.t1 - c.t0 - overlap(c, [carrierOf(piece)], eps) <= eps;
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
function imageBy(
	drawn: readonly Segment[],
	source: readonly Segment[],
	candidates: (target: Position, from: Position) => Transform[],
	eps: number
): Transform | null {
	const drawnPieces = mergeSegments(drawn, eps);
	const sourcePieces = mergeSegments(source, eps);
	if (drawnPieces.length === 0 || drawnPieces.length !== sourcePieces.length) return null;
	const base = sourcePieces.map(pieceSegment);
	const target = pieceSegment(drawnPieces[0]).a;
	for (const from of ends(base)) {
		for (const transform of candidates(target, from)) {
			if (samePieces(drawnPieces, mergeSegments(base.map(image(transform)), eps), eps)) {
				return transform;
			}
		}
	}
	return null;
}

const isImageOf = (...args: Parameters<typeof imageBy>) => imageBy(...args) !== null;

/** Le vecteur dont tout ce qui est tracé est la figure de départ glissée ; null sinon */
function slideOf(
	drawn: readonly Segment[],
	source: readonly Segment[],
	eps: number
): Position | null {
	const transform = imageBy(
		drawn,
		source,
		(target, from) => {
			const v = sub(target, from);
			if (Math.hypot(v.x, v.y) <= eps) return [];
			return [(m) => ({ x: m.x + v.x + 0, y: m.y + v.y + 0 })];
		},
		eps
	);
	return transform ? transform({ x: 0, y: 0 }) : null;
}

/** Tout ce qui est tracé est la figure de départ glissée (translation non nulle) */
const isSlid = (drawn: readonly Segment[], source: readonly Segment[], eps: number) =>
	slideOf(drawn, source, eps) !== null;

/** Retournements par un axe vertical, horizontal ou diagonal passant par l'origine */
const FLIPS: readonly Transform[] = [
	(m) => ({ x: -m.x + 0, y: m.y }),
	(m) => ({ x: m.x, y: -m.y + 0 }),
	(m) => ({ x: m.y, y: m.x }),
	(m) => ({ x: -m.y + 0, y: -m.x + 0 })
];

/**
 * Translation (§ 1b) : tout ce qui est tracé est la figure retournée, par une symétrie
 * axiale d'axe quelconque, par un demi-tour, ou retournée puis glissée (le geste de
 * l'élève : il retourne, puis pose ailleurs ; axe vertical, horizontal ou diagonal du
 * quadrillage)
 */
function isFlipped(drawn: readonly Segment[], source: readonly Segment[], eps: number): boolean {
	return isImageOf(
		drawn,
		source,
		(target, from) => {
			const glides = FLIPS.map((flip): Transform => {
				const t = sub(target, flip(from));
				return (m) => {
					const q = flip(m);
					return { x: q.x + t.x + 0, y: q.y + t.y + 0 };
				};
			});
			const u = sub(target, from);
			if (Math.hypot(u.x, u.y) <= eps) return glides;
			// L'axe qui envoie `from` sur `target` : la médiatrice
			const middle = { x: (target.x + from.x) / 2, y: (target.y + from.y) / 2 };
			const bisector = { a: middle, b: { x: middle.x - u.y, y: middle.y + u.x } };
			return [reflectOver(bisector), halfTurn(middle), ...glides];
		},
		eps
	);
}

/** Translation (§ 1b) : le message d'un tracé hors de l'image */
function translationFeedback(
	check: Extract<ImageCheck, { kind: 'translation' }>,
	vector: Position,
	drawings: readonly (readonly Segment[])[],
	source: readonly Segment[],
	eps: number
): string {
	for (const drawn of drawings) {
		const slide = slideOf(drawn, source, eps);
		if (!slide) continue;
		return near(slide, { x: -vector.x, y: -vector.y }, eps)
			? TRANSLATION_REVERSED_FEEDBACK(check.from, check.to)
			: TRANSLATION_OTHER_VECTOR_FEEDBACK(check.from, check.to);
	}
	if (drawings.some((drawn) => isFlipped(drawn, source, eps))) return TRANSLATION_FLIPPED_FEEDBACK;
	return TRANSLATION_NOT_IN_PLACE_FEEDBACK;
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

const segmentOf = (l: DrawnLine | DrawnRay): Segment => ({
	a: { x: l.x1, y: l.y1 },
	b: { x: l.x2, y: l.y2 }
});

const circleOfDrawn = (c: DrawnCircle) => ({
	center: { x: c.cx, y: c.cy },
	radius: Math.hypot(c.x - c.cx, c.y - c.cy)
});

/**
 * Ce que l'élève a tracé : segments (l'image des traits), droites, demi-droites et
 * cercles (images de l'outil n° 1, ou traits de construction) ; le Report et les
 * autres instruments : construction, ignorés
 */
export function judgeSymmetry(
	check: ImageCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const setting = settingOf(check, points, shapes);
	const { source, figure, expected, axis } = setting;
	const { sourceStraights, expectedStraights, expectedCircles, sourceCircles } = setting;
	const drawn: Segment[] = objects
		.filter((o): o is DrawnLine => o.kind === 'segment')
		.map(segmentOf);
	const droites = objects.filter((o): o is DrawnLine => o.kind === 'droite').map(segmentOf);
	const rays: Straight[] = objects
		.filter((o): o is DrawnRay => o.kind === 'demidroite')
		.map((r) => ({ ...segmentOf(r), kind: 'ray' }));
	const circles = objects.filter((o): o is DrawnCircle => o.kind === 'cercle').map(circleOfDrawn);
	const eps = tolerance(
		...ends(source),
		...ends(expected),
		...ends(drawn),
		...ends(expectedStraights),
		...ends(droites),
		...ends(rays),
		...expectedCircles.map((c) => c.center),
		...circles.map((c) => c.center)
	);

	// Un trait repassé sur l'axe ne compte pas
	const axisCarrier = axis ? carrierOf(axis) : null;
	const expectedLines = expectedStraights.filter((s) => s.kind === 'line').map(carrierOf);
	// Outil n° 1 : un segment posé sur une droite image dit « une droite ne s'arrête pas »
	const onImageLine = (s: Segment) => expectedLines.some((c) => sameLine(carrierOf(s), c, eps));
	const useful = drawn.filter((s) => !axisCarrier || !sameLine(carrierOf(s), axisCarrier, eps));
	const segmentsOnLines = useful.filter(onImageLine);
	// Trait repassé sur la figure de départ (même hors de la liste) : sans effet
	const allowed = mergeSegments([...expected, ...figure], eps);

	const misplacedTraits: Segment[] = [];
	let overshoot = false;
	// Segments posés sur une droite image, hors de l'image des segments : « une droite ne
	// s'arrête pas » si la droite manque, sinon « symétrique pas à sa place »
	// (SYMMETRY_NOT_IN_PLACE_FEEDBACK ; revue : comme sur une demi-droite)
	const onLineOnly: Segment[] = [];
	for (const s of useful) {
		const c = carrierOf(s);
		const covered = overlap(c, allowed, eps);
		if (segmentsOnLines.includes(s) && covered <= eps) {
			onLineOnly.push(s);
			continue;
		}
		if (covered <= eps) misplacedTraits.push(s);
		else if (c.t1 - c.t0 - covered > eps) overshoot = true;
	}

	if (misplacedTraits.length > 0) {
		// Les traits repassés sur la figure de départ ne disent rien de l'erreur
		const figurePieces = mergeSegments(figure, eps);
		const own = useful.filter((s) => coveringPiece(s, figurePieces, eps) === null);
		if (check.kind === 'translation' && setting.vector) {
			// Décision de David (2026-11-30) : l'image de la flèche, seul trait faux
			const moved = (s: Segment) => setting.arrow !== undefined && within(s, setting.arrow, eps);
			if (misplacedTraits.every(moved)) {
				return { status: 'incorrect', feedback: TRANSLATION_ARROW_MOVED_FEEDBACK };
			}
			const kept = (traits: readonly Segment[]) => traits.filter((s) => !moved(s));
			return {
				status: 'incorrect',
				feedback: translationFeedback(check, setting.vector, [kept(useful), kept(own)], source, eps)
			};
		}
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
			// Outil 111 : « l'axe est oblique » ne se dit pas sur un réseau en triangles
			const feedback = isTriangularPaper(shapes?.paper)
				? SYMMETRY_FLIPPED_LATTICE_FEEDBACK
				: SYMMETRY_OBLIQUE_FEEDBACK;
			return { status: 'incorrect', feedback };
		}
		return { status: 'incorrect', feedback: SYMMETRY_NOT_IN_PLACE_FEEDBACK };
	}

	// Outil n° 1 : demi-droites (seul l'outil Demi-droite en trace : jamais de construction)
	const expectedRays = expectedStraights.filter((s) => s.kind === 'ray');
	const sourceRays = sourceStraights.filter((s) => s.kind === 'ray');
	for (const r of rays) {
		if ([...expectedRays, ...sourceRays].some((e) => sameRay(r, e, eps))) continue;
		const wrongSide = expectedRays.some(
			(e) => near(r.a, e.a, eps) && parallel(sub(r.b, r.a), sub(e.b, e.a))
		);
		return {
			status: 'incorrect',
			feedback: wrongSide ? SYMMETRY_RAY_WRONG_SIDE_FEEDBACK : SYMMETRY_NOT_IN_PLACE_FEEDBACK
		};
	}
	// … droites : celle qui manque, le segment posé dessus, ou une parallèle (glissée)
	const lineFeedback = missingLineFeedback(setting, droites, onLineOnly, eps);
	if (lineFeedback) return { status: 'incorrect', feedback: lineFeedback };
	if (onLineOnly.length > 0) {
		return { status: 'incorrect', feedback: SYMMETRY_NOT_IN_PLACE_FEEDBACK };
	}
	// Revue : une image déjà tracée par la figure (invariante) compte comme tracée
	if (expectedRays.some((e) => ![...rays, ...sourceRays].some((r) => sameRay(r, e, eps)))) {
		return { status: 'incorrect', feedback: SYMMETRY_MISSING_FEEDBACK };
	}
	// … cercles : même centre et autre rayon, ou même rayon et autre centre
	for (const e of expectedCircles) {
		if ([...circles, ...sourceCircles].some((c) => sameCircle(c, e, eps))) continue;
		const others = circles.filter((c) => !sourceCircles.some((s) => sameCircle(c, s, eps)));
		if (others.some((c) => near(c.center, e.center, eps))) {
			return { status: 'incorrect', feedback: SYMMETRY_CIRCLE_RADIUS_FEEDBACK };
		}
		if (others.some((c) => Math.abs(c.radius - e.radius) <= eps)) {
			return { status: 'incorrect', feedback: SYMMETRY_CIRCLE_CENTER_FEEDBACK(e.sourceCenter) };
		}
		return { status: 'incorrect', feedback: SYMMETRY_MISSING_FEEDBACK };
	}

	const pieces = mergeSegments([...figure, ...useful], eps);
	if (expected.some((s) => coveringPiece(s, pieces, eps) === null)) {
		return {
			status: 'incorrect',
			feedback:
				check.kind === 'translation' ? TRANSLATION_MISSING_FEEDBACK : SYMMETRY_MISSING_FEEDBACK
		};
	}
	if (overshoot) return { status: 'incorrect', feedback: OVERSHOOT_FEEDBACK };
	return { status: 'correct' };
}

/** Une droite image qui manque : le message, null si toutes sont tracées */
function missingLineFeedback(
	setting: Setting,
	droites: readonly Segment[],
	segmentsOnLines: readonly Segment[],
	eps: number
): string | null {
	const { expectedStraights, sourceStraights, axis } = setting;
	for (const [i, e] of expectedStraights.entries()) {
		if (e.kind !== 'line') continue;
		const carrier = carrierOf(e);
		// Revue : une droite invariante (déjà tracée par la figure) compte comme tracée
		const there = [...droites, ...sourceStraights.filter((t) => t.kind === 'line')];
		if (there.some((d) => sameLine(carrierOf(d), carrier, eps))) continue;
		if (segmentsOnLines.some((s) => sameLine(carrierOf(s), carrier, eps))) {
			return SYMMETRY_LINE_NOT_SEGMENT_FEEDBACK;
		}
		// Une parallèle à la droite de départ, ni elle ni l'image : la droite a glissé
		const from = sourceStraights[i];
		const slid = droites.some(
			(d) =>
				parallel(sub(d.b, d.a), sub(from.b, from.a)) &&
				!sameLine(carrierOf(d), carrierOf(from), eps)
		);
		if (slid) return axis ? SYMMETRY_SLID_FEEDBACK : SYMMETRY_SLID_CENTRAL_FEEDBACK;
		return SYMMETRY_MISSING_FEEDBACK;
	}
	return null;
}

/** Les cercles images (outil n° 1), sans ceux que la figure de départ trace déjà */
export function symmetryCircles(
	check: ImageCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): { center: Position; radius: number }[] {
	let setting: Setting;
	try {
		setting = settingOf(check, points, shapes);
	} catch {
		return [];
	}
	return setting.expectedCircles
		.filter(
			(c) => !setting.sourceCircles.some((s) => sameCircle(c, s, tolerance(c.center, s.center)))
		)
		.map(({ center, radius }) => ({ center, radius }));
}

/** La bonne figure : l'image, sans ce que la figure de départ trace déjà */
export function symmetrySolution(
	check: ImageCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): (DrawnLine | DrawnRay)[] {
	let setting: Setting;
	try {
		setting = settingOf(check, points, shapes);
	} catch {
		return [];
	}
	const { figure, expected, expectedStraights, sourceStraights } = setting;
	const eps = tolerance(...ends(figure), ...ends(expected), ...ends(expectedStraights));
	const figurePieces = mergeSegments(figure, eps);
	const segments: DrawnLine[] = expected
		.filter((s) => coveringPiece(s, figurePieces, eps) === null)
		.map((s) => ({ kind: 'segment', x1: s.a.x, y1: s.a.y, x2: s.b.x, y2: s.b.y }));
	// Outil n° 1 : droites et demi-droites images, sauf celles déjà tracées
	const straights = expectedStraights
		.filter(
			(s) =>
				!sourceStraights.some((t) =>
					s.kind === 'line'
						? t.kind === 'line' && sameLine(carrierOf(s), carrierOf(t), eps)
						: t.kind === 'ray' && sameRay(s, t, eps)
				)
		)
		.map((s): DrawnLine | DrawnRay => ({
			kind: s.kind === 'line' ? 'droite' : 'demidroite',
			x1: s.a.x,
			y1: s.a.y,
			x2: s.b.x,
			y2: s.b.y
		}));
	return [...segments, ...straights];
}
