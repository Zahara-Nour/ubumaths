/**
 * Points à placer (vérification `point`, chantier `controles-figure`, lot 2a)
 * ===========================================================================
 *
 * `point A' = symetrie(A, axe=d)` : l'élève place (outil point) un point là où
 * l'expression du langage des figures le met ; plusieurs lignes : plusieurs
 * points, NON nommés par l'élève, jugés comme un ensemble (chaque point attendu
 * touché, aucun de trop). Traits de construction : ignorés. Phase 0 validée par
 * David le 2026-11-02 (`docs/archive/wip/controles-figure-progress.md` § 5).
 *
 * Messages, dans l'ordre : point qui manque ou mal placé (symétrique par un
 * axe : « perpendiculaire » si le point est à la bonne distance de l'axe mais
 * hors de la perpendiculaire, « même distance » s'il est sur la perpendiculaire
 * mais pas à la bonne distance), point de trop.
 *
 * Lot 2a : sur quadrillage (touchers aux nœuds). Lot 2b (§ 7) : papier uni,
 * l'élève construit avec la règle, l'équerre et le compas (`instruments.ts`) ;
 * seulement un symétrique (`symetrie(A, axe=d)` ou `symetrie(A, centre=O)`) ou,
 * lot 3, un milieu (`milieu(A, B)`, par la médiatrice) ou, lot 3b, le centre
 * d'un cercle circonscrit (`centre(cercle_circonscrit(A, B, C))`) ou, lot 4,
 * le 4e sommet d'un parallélogramme (`sommet(parallelogramme(A, B, C), 4)`) ;
 * un point qui n'est ni un point de la figure ni une intersection de deux traits
 * est « placé à l'œil », faux même posé pile au bon endroit.
 *
 * Outil n° 38 (chantier `outil-equerre-uni`) : avec la règle graduée dans `outils:`,
 * le milieu se marque aussi sur une graduation de la règle posée sur [AB] (0 en A
 * ou en B) ; [AB] mesure alors un nombre pair de millimètres.
 *
 * Pur : positions de la figure et points attendus donnés par l'appelant
 * (registre `positions.ts`, qui calcule l'expression).
 *
 * @module questions/construction/point
 */

import {
	constructedLinesIntersectionOf,
	homothetyOf,
	rotationOf,
	translationOf,
	type ConstructionCheck,
	type PointCheck,
	type PointHomothety,
	type PointRotation,
	type PointTranslation
} from '#lib/ubumark/types/construction.ts';
import { isDrawnPoint, type DrawnObject } from './answer';
import { isLatticeNode, isTriangularPaper, paperName } from '#lib/ubumark/utils/figure-lattice.ts';
import { basePointsOf, constructionOf, intersectTraits, isInFrame } from './instruments';
import {
	mediatriceSupportError,
	midpointEyeballedFeedback,
	rulerMidpointError,
	usesRulerMidpoint
} from './line';
import { rulerLengthOf } from './segment-length';
import { circumcenterOf, circumcenterSupportError } from './circle';
import {
	protractorFits,
	protractorRadiusOf,
	protractorWindowError,
	type AngleCorrection
} from './angle';
import type { ConstructionVerdict, Position } from './judge';
import { dot, sub, tolerance } from './polygon';
import { plainPaperSupportError, type FigureShapes } from './symmetry';

export const POINT_EXTRA_FEEDBACK = 'Tu as placé un point de trop.';
export const POINT_MISSING_FEEDBACK = 'Il manque un point.';
export const POINT_NOT_IN_PLACE_FEEDBACK = 'Ce point n’est pas à sa place.';
export const POINT_EYEBALLED_FEEDBACK =
	'Ton point est placé à l’œil : construis-le avec tes instruments.';

/** Apostrophe typographique dans les messages (A’) */
const typographic = (name: string) => name.replaceAll("'", '’');

export const notImageFeedback = (source: string) =>
	`Ce point n’est pas le symétrique de ${typographic(source)}.`;

/** Outil n° 71a : tourné dans l'autre sens que celui de la rotation */
export const rotationSenseFeedback = (angle: number) =>
	`Tu as tourné dans le mauvais sens : la rotation tourne dans le sens ${angle > 0 ? 'inverse des' : 'des'} aiguilles d’une montre.`;

/** Outil n° 71a : à la bonne distance du centre, mais pas avec le bon angle */
export const rotationAngleFeedback = (
	source: string,
	center: string,
	name: string,
	angle: number
) =>
	`L’angle ${typographic(source)}${typographic(center)}${typographic(name)} doit mesurer ${Math.abs(angle)}°.`;

/** Outil n° 71a : dans la bonne direction, mais pas à la bonne distance du centre */
export const rotationDistanceFeedback = (center: string, source: string, name: string) =>
	`${typographic(center)}${typographic(name)} doit être égal à ${typographic(center)}${typographic(source)} : garde l’écartement du compas.`;

/** Outil n° 71b : le point n'est pas sur la droite (OA) */
export const homothetyAlignedFeedback = (center: string, source: string, name: string) =>
	`${typographic(center)}, ${typographic(source)} et ${typographic(name)} doivent être alignés.`;

/** Outil n° 71b : sur (OA), mais pas du côté de O que donne le signe du rapport */
export const homothetySideFeedback = (
	center: string,
	source: string,
	name: string,
	ratio: number
) =>
	ratio > 0
		? `Le rapport est positif : ${typographic(name)} est du même côté de ${typographic(center)} que ${typographic(source)}.`
		: `Le rapport est négatif : ${typographic(name)} est de l’autre côté de ${typographic(center)}.`;

/** Outil n° 71b : aligné, du bon côté, mais pas à la bonne graduation */
export const homothetyDistanceFeedback = (
	center: string,
	source: string,
	name: string,
	ratio: number
) =>
	`${typographic(center)}${typographic(name)} doit mesurer ${String(Math.abs(ratio)).replace('.', ',')} fois ${typographic(center)}${typographic(source)}.`;

/** Outil n° 71c : glissé de B vers A au lieu de A vers B (message de l'outil n° 1, § 1b) */
export const translationDirectionFeedback = (from: string, to: string) =>
	`Tu as fait glisser dans le mauvais sens : la translation va de ${typographic(from)} vers ${typographic(to)}.`;

export const notPerpendicularFeedback = (source: string, name: string) =>
	`Le segment [${typographic(source)}${typographic(name)}] doit être perpendiculaire à l’axe.`;

export const notSameDistanceFeedback = (source: string, name: string) =>
	`${typographic(name)} doit être à la même distance de l’axe que ${typographic(source)}.`;

/** Une droite attendue (vérification `droite`, lot 3), par deux de ses points */
export interface SimpleCorrectionLine {
	a: Position;
	b: Position;
}

/** Un cercle attendu (vérification `cercle`, lot 3b) : centre et rayon */
export interface ExpectedCircle {
	center: Position;
	radius: number;
}

/** Points (et droites) attendus, calculés par le registre à partir des expressions */
export interface ExpectedPoints {
	/** Position de chaque point attendu, par son nom (lecture seule) */
	readonly positions: ReadonlyMap<string, Position>;
	/** Droites des vérifications `droite m = …`, par leur nom (absent : aucune) */
	readonly lines?: ReadonlyMap<string, SimpleCorrectionLine>;
	/** Cercles des vérifications `cercle c = …`, par leur nom (absent : aucun) */
	readonly circles?: ReadonlyMap<string, ExpectedCircle>;
	/** Pourquoi une expression ne se calcule pas (erreur d'auteur), par nom */
	readonly errors: ReadonlyMap<string, string>;
}

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class PointAuthorError extends Error {}

/** Correction d'un point : où il va ; symétrique : son antécédent et le milieu de [AA'] */
export interface PointSolution {
	name: string;
	at: Position;
	/** Point d'une étape (`nommer:` d'une épure), pas la réponse : un point plein et son nom */
	step?: true;
	from?: Position;
	foot?: Position;
	/** Symétrie axiale (codage de l'angle droit), sinon centrale */
	axial?: boolean;
	/** 4e sommet (lot 4) : les côtés [CD] et [DA] à tracer en pointillés */
	sides?: [Position, Position][];
	/** 4e sommet : côtés opposés codés, `count` marques sur chaque */
	marks?: { from: Position; to: Position; count: number }[];
	/** Rotation sur papier uni (outil n° 71a) : l'arc de l'angle en son centre, codé de sa mesure */
	angle?: AngleCorrection;
}

/** Le 4e sommet pris à l'autre intersection des deux reports (lot 4) */
export const crossedParallelogramFeedback = (name: string) =>
	`Avec ce point, ${name} est croisé : prends l’autre intersection.`;

/** `sommet(parallelogramme(A, B, C), 4)` : les trois sommets donnés (lot 4, § 13) */
const PARALLELOGRAM_REGEX =
	/^sommet\(\s*parallelogramme\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)\s*,\s*4\s*\)$/;

function parallelogramOf(expression: string): [string, string, string] | null {
	const match = PARALLELOGRAM_REGEX.exec(expression.trim());
	return match ? [match[1], match[2], match[3]] : null;
}

/** `milieu(A, B)` : deux points nommés (le milieu d'un segment nommé n'est pas pris) */
export const MIDPOINT_REGEX =
	/^milieu\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*([A-Za-z][A-Za-z0-9_]*)\s*\)$/;

/** `intersection(segment(A, C), segment(B, D))` (ou `droite(…)`) : le croisement de deux traits */
const NAME = '([A-Za-z][A-Za-z0-9_]*)';
const TRAIT = String.raw`(segment|droite)\(\s*${NAME}\s*,\s*${NAME}\s*\)`;
const CROSSING_REGEX = new RegExp(String.raw`^intersection\(\s*${TRAIT}\s*,\s*${TRAIT}\s*\)$`);

const SYMMETRY_REGEX =
	/^sym[eé]trie\(\s*([A-Za-z][A-Za-z0-9_]*)\s*,\s*(axe|centre)\s*=\s*([A-Za-z][A-Za-z0-9_]*)?/;

/** Symétrique d'un point par un objet nommé : l'antécédent, l'axe ou le centre */
function symmetryOf(
	expression: string
): { source: string; by: 'axe' | 'centre'; target: string | null } | null {
	const match = SYMMETRY_REGEX.exec(expression.trim());
	if (!match) return null;
	return { source: match[1], by: match[2] as 'axe' | 'centre', target: match[3] ?? null };
}

export function isPointCheck(check: ConstructionCheck): check is PointCheck {
	return check.kind === 'point';
}

const near = (p: Position, q: Position, eps: number) => Math.hypot(p.x - q.x, p.y - q.y) <= eps;

function expectedOf(check: PointCheck, expected: ExpectedPoints | undefined): Position {
	if (!expected) {
		throw new PointAuthorError('Case « figure » : points attendus non fournis au juge (point)');
	}
	const label = `verifier: point ${check.name} = ${check.expression}`;
	const error = expected.errors.get(check.name);
	if (error) throw new PointAuthorError(`${label} : ${error}`);
	const position = expected.positions.get(check.name);
	if (!position) throw new PointAuthorError(`${label} : l’expression ne donne pas un point`);
	return position;
}

/**
 * Papier uni (lot 2b) : seul un symétrique se construit avec les instruments du
 * lot ; par un axe, l'axe doit traverser la fenêtre (le compas s'y pique).
 */
function assertPlainPaper(
	check: PointCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes,
	{ stepLines, proven }: { stepLines: boolean; proven: boolean }
): void {
	const label = `verifier: point ${check.name}`;
	// Lot 3 (§ 9) : le milieu se construit par la médiatrice (compas, règle)
	const midpoint = MIDPOINT_REGEX.exec(check.expression.trim());
	if (midpoint) {
		const names: [string, string] = [midpoint[1], midpoint[2]];
		const message =
			mediatriceSupportError(names, points, shapes) ??
			(usesRulerMidpoint(shapes) ? rulerMidpointError(names, points, shapes) : null);
		if (message) throw new PointAuthorError(`${label} : ${message}`);
		return;
	}
	// Lot 3b (§ 11, décision 1) : le centre du cercle circonscrit, par deux médiatrices
	const circumcenter = circumcenterOf(check.expression);
	if (circumcenter) {
		const message = circumcenterSupportError(circumcenter, points, shapes);
		if (message) throw new PointAuthorError(`${label} : ${message}`);
		return;
	}
	// Lot 4 (§ 13) : le 4e sommet, par deux reports, les diagonales ou les parallèles
	const parallelogram = parallelogramOf(check.expression);
	if (parallelogram) {
		const hidden = parallelogram.find((name) => !shapes.visiblePoints.has(name));
		if (hidden) {
			throw new PointAuthorError(
				`${label} : ${hidden} n’est pas visible (l’élève ne peut pas y piquer le compas)`
			);
		}
		return;
	}
	// Outil n° 45 : le croisement de deux traits joignant des points (les diagonales du
	// carré) ; l'élève trace les traits, puis marque le point. Venu des figures composées,
	// il est admis aussi pour un point seul
	const crossing = CROSSING_REGEX.exec(check.expression.trim());
	if (crossing) {
		const names = [crossing[2], crossing[3], crossing[5], crossing[6]];
		const unknown = names.find((name) => !points.has(name));
		if (unknown) {
			throw new PointAuthorError(
				`${label} : le point ${unknown} n’existe pas (ni dans la figure, ni construit à une étape d’avant)`
			);
		}
		return;
	}
	// Outil n° 99 : le croisement de deux droites d'étapes d'avant (deux médiatrices…), chacune
	// gardée à son étape (revue : seul, ou hors des étapes, il sauterait leurs gardes) ; le
	// croisement dans la fenêtre est vérifié par l'appelant
	if (stepLines && constructedLinesIntersectionOf(check.expression)) return;
	// Outil n° 71a : l'image par une rotation, au rapporteur et au compas
	const rotation = rotationOf(check.expression);
	if (rotation) {
		const message = rotationSupportError(rotation, points, shapes);
		if (message) throw new PointAuthorError(`${label} : ${message}`);
		return;
	}
	// Outil n° 71b : l'image par une homothétie, à la règle graduée
	const homothety = homothetyOf(check.expression);
	if (homothety) {
		const message = homothetySupportError(homothety, check.name, points, shapes);
		if (message) throw new PointAuthorError(`${label} : ${message}`);
		return;
	}
	// Outil n° 71c : l'image par une translation, 4e sommet du parallélogramme ABM'M
	const translation = translationOf(check.expression);
	if (translation) {
		const message = translationSupportError(translation, points, shapes);
		if (message) throw new PointAuthorError(`${label} : ${message}`);
		return;
	}
	const symmetry = symmetryOf(check.expression);
	if (!symmetry || !symmetry.target) {
		// Épure : la solution de l'auteur prouve que le point se construit
		if (proven) return;
		throw new PointAuthorError(
			`${label} : sans quadrillage, seulement un symétrique (symetrie(A, axe=d) ou symetrie(A, centre=O)), l’image par une rotation (rotation(A, centre=O, angle=50)) ou par une homothétie (homothetie(A, centre=O, rapport=1.5)) ou par une translation (translation(M, vecteur=(A, B))), un milieu (milieu(A, B)), le centre d’un cercle circonscrit (centre(cercle_circonscrit(A, B, C))), le 4e sommet d’un parallélogramme (sommet(parallelogramme(A, B, C), 4)) ou un croisement (intersection(segment(A, C), segment(B, D))) ; sinon ajouter « grille: 1 »`
		);
	}
	const axis = symmetry.by === 'axe' ? (shapes.lines.get(symmetry.target) ?? null) : null;
	const message = plainPaperSupportError(symmetry.target, axis, points, shapes);
	if (message) throw new PointAuthorError(`${label} : ${message}`);
}

/**
 * Outil n° 71a : la rotation se fait au rapporteur (degrés entiers, au plus un demi-tour
 * dans un sens ou l'autre), son centre et l'antécédent visibles (le rapporteur s'y pose,
 * le compas s'y pique) ; null si c'est faisable
 */
function rotationSupportError(
	rotation: PointRotation,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes
): string | null {
	const { angle, center, source } = rotation;
	if (!Number.isInteger(angle)) {
		return 'l’angle d’une rotation sur papier uni se mesure au rapporteur, en degrés entiers (angle=50)';
	}
	if (angle === 0 || Math.abs(angle) > 180) {
		return 'l’angle d’une rotation sur papier uni est entre -180 et 180 (sauf 0) : au-delà, le rapporteur ne le mesure pas';
	}
	const hidden = [center, source].find((name) => !shapes.visiblePoints.has(name));
	if (hidden) {
		return `${hidden} n’est pas visible (l’élève ne peut pas y poser le rapporteur ni y piquer le compas)`;
	}
	// Demi-tour : la droite (OA) et le compas suffisent, le rapporteur n'y sert pas
	if (Math.abs(angle) === 180) return null;
	// Revue : le rapporteur, posé en O sur [OA), doit être lisible et tenir dans la fenêtre
	const windowError = protractorWindowError(shapes.window);
	if (windowError) return windowError;
	const o = points.get(center);
	const a = points.get(source);
	if (!o || !a) return null;
	const length = Math.hypot(a.x - o.x, a.y - o.y);
	if (length === 0) return null;
	const u = { x: (a.x - o.x) / length, y: (a.y - o.y) / length };
	const radius = protractorRadiusOf(shapes.window);
	if (!protractorFits(o, u, angle > 0 ? 1 : -1, radius, shapes.window)) {
		return `le rapporteur posé en ${center} sur [${center}${source}) sort de la figure : éloigner ${center} du bord ou agrandir la fenêtre`;
	}
	return null;
}

/** Outil n° 71c (revue) : distance minimale de M à (AB), en unités de la figure */
const MIN_TRANSLATION_OFFSET = 0.5;

/**
 * Outil n° 71c : la translation se fait par deux reports (AM depuis B, AB depuis M) ;
 * A, B, M visibles (le report s'y prend et s'y pique), M hors de (AB) (sinon le
 * parallélogramme ABM'M est aplati : les deux arcs se touchent à peine) ; null si c'est faisable
 */
function translationSupportError(
	translation: PointTranslation,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes
): string | null {
	const { source, from, to } = translation;
	const hidden = [from, to, source].find((name) => !shapes.visiblePoints.has(name));
	if (hidden)
		return `${hidden} n’est pas visible (l’élève ne peut pas y prendre ni y piquer le report)`;
	const [a, b, m] = [from, to, source].map((name) => points.get(name));
	if (!a || !b || !m) return null;
	const u = sub(b, a);
	const v = sub(m, a);
	const length = Math.hypot(u.x, u.y);
	// Revue : un seuil en unités de la figure, pas la seule tolérance numérique (M presque sur
	// (AB) : les deux intersections des reports se confondent à l'écran)
	if (length > 0 && Math.abs(u.x * v.y - u.y * v.x) / length < MIN_TRANSLATION_OFFSET) {
		return `${source} est sur la droite (${from}${to}) : le parallélogramme ${from}${to}${source}’${source} serait aplati (les reports ne se croisent pas) ; prendre ${source} hors de (${from}${to})`;
	}
	return null;
}

/**
 * Outil n° 71b : l'homothétie se fait à la règle graduée (mesurer OA, multiplier,
 * reporter OA' depuis O) : rapport numérique, ni 0 ni 1 ; O et A visibles ; OA et
 * OA' tombent sur un millimètre et tiennent sur la règle ; null si c'est faisable
 */
function homothetySupportError(
	homothety: PointHomothety,
	name: string,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes
): string | null {
	const { ratio, center, source } = homothety;
	if (!Number.isFinite(ratio) || ratio === 0 || ratio === 1) {
		return 'le rapport d’une homothétie sur papier uni est un nombre, ni 0 ni 1 (rapport=1.5)';
	}
	const hidden = [center, source].find((name) => !shapes.visiblePoints.has(name));
	if (hidden) {
		return `${hidden} n’est pas visible (l’élève ne peut pas y poser la règle graduée)`;
	}
	const o = points.get(center);
	const a = points.get(source);
	if (!o || !a) return null;
	const rulerLength = rulerLengthOf(shapes.window);
	const lengths: [string, number][] = [
		[`${center}${source}`, Math.hypot(a.x - o.x, a.y - o.y)],
		[`${center}${typographic(name)}`, Math.abs(ratio) * Math.hypot(a.x - o.x, a.y - o.y)]
	];
	for (const [segment, length] of lengths) {
		const mm = Math.round(length * 10);
		const shown = `${String(Math.round(length * 1000) / 1000).replace('.', ',')} cm`;
		if (Math.abs(length * 10 - mm) > 1e-6 * Math.max(1, mm)) {
			return `à la règle graduée, ${segment} doit tomber sur un millimètre (l’élève le mesure ou le reporte) ; il mesure ${shown}`;
		}
		if (length > rulerLength + 1e-9) {
			return `${segment} (${shown}) est plus long que la règle (${rulerLength} cm) : agrandir la fenêtre ou rapprocher les points`;
		}
	}
	return null;
}

/**
 * Outil n° 71b : pourquoi ce point n'est pas l'image par l'homothétie (décisions de
 * David, 2026-11-30, journal § 5) : pas sur (OA), du mauvais côté de O, ou à la
 * mauvaise distance de O
 */
function homothetyFeedback(
	check: PointCheck,
	homothety: PointHomothety,
	drawn: Position,
	points: ReadonlyMap<string, Position>
): string {
	const source = points.get(homothety.source);
	const center = points.get(homothety.center);
	if (!source || !center) return POINT_NOT_IN_PLACE_FEEDBACK;
	const u = sub(source, center);
	const v = sub(drawn, center);
	const eps = tolerance(drawn, source, center);
	const length = Math.hypot(u.x, u.y);
	const { center: o, source: a, ratio } = homothety;
	if (Math.abs(u.x * v.y - u.y * v.x) / length > eps) {
		return homothetyAlignedFeedback(o, a, check.name);
	}
	if (Math.hypot(v.x, v.y) > eps && Math.sign(dot(u, v)) !== Math.sign(ratio)) {
		return homothetySideFeedback(o, a, check.name, ratio);
	}
	return homothetyDistanceFeedback(o, a, check.name, ratio);
}

/** L'image de `p` par la rotation de centre `center` et d'angle `angle` (degrés) */
function rotated(p: Position, center: Position, angle: number): Position {
	const t = (angle * Math.PI) / 180;
	const [c, s] = [Math.cos(t), Math.sin(t)];
	const d = sub(p, center);
	return { x: center.x + c * d.x - s * d.y, y: center.y + s * d.x + c * d.y };
}

/**
 * Outil n° 71a : pourquoi ce point n'est pas l'image par la rotation (décisions de David,
 * 2026-11-30, journal § 5) : tourné dans l'autre sens, à la bonne distance mais pas au bon
 * angle, dans la bonne direction mais pas à la bonne distance ; sinon « pas à sa place »
 */
function rotationFeedback(
	check: PointCheck,
	rotation: PointRotation,
	drawn: Position,
	points: ReadonlyMap<string, Position>
): string {
	const source = points.get(rotation.source);
	const center = points.get(rotation.center);
	if (!source || !center) return POINT_NOT_IN_PLACE_FEEDBACK;
	const radius = Math.hypot(source.x - center.x, source.y - center.y);
	const distance = Math.hypot(drawn.x - center.x, drawn.y - center.y);
	const eps = tolerance(drawn, source, center);
	const sameDistance = Math.abs(distance - radius) <= eps;
	/** `drawn` est-il sur la demi-droite de `center` vers l'image de A par la rotation d'angle `angle` ? */
	const onSide = (angle: number) => {
		const u = sub(rotated(source, center, angle), center);
		const v = sub(drawn, center);
		return distance > eps && Math.abs(u.x * v.y - u.y * v.x) <= eps * radius && dot(u, v) > 0;
	};
	if (sameDistance && onSide(-rotation.angle)) return rotationSenseFeedback(rotation.angle);
	if (sameDistance) {
		return rotationAngleFeedback(rotation.source, rotation.center, check.name, rotation.angle);
	}
	if (onSide(rotation.angle)) {
		return rotationDistanceFeedback(rotation.center, rotation.source, check.name);
	}
	return POINT_NOT_IN_PLACE_FEEDBACK;
}

/**
 * Les points sont-ils faisables ? Erreur d'AUTEUR sinon : expression qui ne
 * se calcule pas ou ne donne pas un point, nom déjà pris, point déjà dans la
 * figure (rien à placer), hors de la fenêtre, hors des nœuds du quadrillage ou,
 * sans quadrillage, un point que l'élève ne peut pas construire avec ses instruments
 * (`assertPlainPaper` : symétrique, milieu, centre du cercle circonscrit, 4e sommet,
 * rotation, homothétie, translation, croisement de traits…), deux points au même endroit.
 *
 * `stepLines` (figure composée, outil n° 99) : le point coupe deux droites d'étapes d'avant,
 * gardées à leur étape ; seul ce cas accepte `intersection(<droite>, <droite>)`.
 */
export function assertPoints(
	checks: readonly PointCheck[],
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	{ stepLines = false, proven = false }: { stepLines?: boolean; proven?: boolean } = {}
): void {
	const placed: { name: string; at: Position }[] = [];
	for (const check of checks) {
		const label = `verifier: point ${check.name}`;
		if (points.has(check.name)) {
			throw new PointAuthorError(`${label} : le point ${check.name} existe déjà dans la figure`);
		}
		const at = expectedOf(check, expected);
		const eps = tolerance(at, ...points.values());
		if (!shapes) {
			throw new PointAuthorError(
				'Case « figure » : traits de la figure non fournis au juge (point)'
			);
		}
		const { grid, paper, window } = shapes;
		if (window && !isInFrame(at, window)) {
			throw new PointAuthorError(`${label} : le point attendu est hors de la fenêtre`);
		}
		if (!grid) assertPlainPaper(check, points, shapes, { stepLines, proven });
		else if (!isLatticeNode(at, grid, paper ?? 'quadrille', eps)) {
			// Outil 111 : sur papier triangulaire ou hexagonal, les nœuds du réseau
			const node = isTriangularPaper(paper)
				? `un point du ${paperName(paper)}`
				: 'un nœud du quadrillage';
			throw new PointAuthorError(
				`${label} : le point attendu n’est pas sur ${node} (l’élève ne peut pas l’atteindre)`
			);
		}
		const existing = [...points].find(([, p]) => near(p, at, eps));
		// Bout d'un trait de la figure, même sans nom (`segment(A, point(10, 5))`)
		const drawnEnd = shapes.segments.some((s) => near(s.a, at, eps) || near(s.b, at, eps));
		if (existing || drawnEnd) {
			const where = existing ? `au même endroit que ${existing[0]}` : 'au bout d’un trait';
			throw new PointAuthorError(
				`${label} : le point attendu est déjà dans la figure (${where}) : rien à placer`
			);
		}
		const twin = placed.find((p) => near(p.at, at, eps));
		if (twin) {
			throw new PointAuthorError(
				`verifier: les points ${twin.name} et ${check.name} sont au même endroit`
			);
		}
		placed.push({ name: check.name, at });
	}
}

/** Pourquoi ce point n'est pas le point attendu */
function wrongPointFeedback(
	check: PointCheck,
	drawn: Position,
	at: Position,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): string {
	const parallelogram = parallelogramOf(check.expression);
	if (parallelogram) return parallelogramFeedback(check, parallelogram, drawn, at, points);
	// Outil n° 71c : sur papier uni, M' est le 4e sommet de ABM'M (sur quadrillage, le
	// message d'avant)
	const translation = shapes?.grid ? null : translationOf(check.expression);
	if (translation) return translationFeedback(check, translation, drawn, at, points);
	// Outil n° 71a : sur quadrillage, le message d'avant (on y compte les carreaux)
	// Outil 111 : sur papier triangulaire ou hexagonal, les messages du sens et de l'angle
	// (rotation de 60° ou 120°, on n'y compte pas de carreaux)
	const rotation =
		shapes?.grid && !isTriangularPaper(shapes.paper) ? null : rotationOf(check.expression);
	if (rotation) return rotationFeedback(check, rotation, drawn, points);
	// Outil n° 71b, de même
	const homothety = shapes?.grid ? null : homothetyOf(check.expression);
	if (homothety) return homothetyFeedback(check, homothety, drawn, points);
	const symmetry = symmetryOf(check.expression);
	if (!symmetry) return POINT_NOT_IN_PLACE_FEEDBACK;
	const generic = notImageFeedback(symmetry.source);
	const source = points.get(symmetry.source);
	const axis =
		symmetry.by === 'axe' && symmetry.target ? shapes?.lines.get(symmetry.target) : undefined;
	if (!source || !axis) return generic;
	const u = sub(axis.b, axis.a);
	const length = Math.hypot(u.x, u.y);
	const eps = tolerance(drawn, source, at, axis.a, axis.b);
	// Distance (signée) à l'axe, et position le long de l'axe
	const across = (p: Position) => (u.x * (p.y - axis.a.y) - u.y * (p.x - axis.a.x)) / length;
	const perpendicular = Math.abs(dot(sub(drawn, source), u)) / length <= eps;
	const sameDistance = Math.abs(Math.abs(across(drawn)) - Math.abs(across(source))) <= eps;
	if (near(drawn, source, eps)) return generic;
	if (sameDistance && !perpendicular) return notPerpendicularFeedback(symmetry.source, check.name);
	if (perpendicular && !sameDistance) return notSameDistanceFeedback(symmetry.source, check.name);
	return generic;
}

/**
 * Outil n° 71c : pourquoi ce point n'est pas l'image par la translation (décisions de
 * David, 2026-11-30, journal § 5) : glissé de B vers A, ou l'autre intersection des
 * reports (ABM'M croisé) ; sinon « pas à sa place »
 */
function translationFeedback(
	check: PointCheck,
	{ source, from, to }: PointTranslation,
	drawn: Position,
	at: Position,
	points: ReadonlyMap<string, Position>
): string {
	const [a, b, m] = [from, to, source].map((name) => points.get(name));
	if (!a || !b || !m) return POINT_NOT_IN_PLACE_FEEDBACK;
	// M' est le 4e sommet du parallélogramme MABM' : reports AB depuis M, AM depuis B.
	// Revue : le croisé d'abord (angle ABM droit : M + BA est aussi l'autre intersection)
	const crossed = parallelogramFeedback(
		check,
		[source, from, to],
		drawn,
		at,
		points,
		`${from}${to}${check.name}${source}`
	);
	if (crossed !== POINT_NOT_IN_PLACE_FEEDBACK) return crossed;
	const backward = { x: m.x + a.x - b.x, y: m.y + a.y - b.y };
	if (near(drawn, backward, tolerance(a, b, m, drawn, at))) {
		return translationDirectionFeedback(from, to);
	}
	return POINT_NOT_IN_PLACE_FEEDBACK;
}

/**
 * 4e sommet mal placé : à l'autre intersection des reports (cercle de centre A
 * et de rayon BC, cercle de centre C et de rayon AB), ABCD est croisé ; `shown` : le
 * nom du parallélogramme dans le message (ABCD par défaut)
 */
function parallelogramFeedback(
	check: PointCheck,
	[nameA, nameB, nameC]: [string, string, string],
	drawn: Position,
	at: Position,
	points: ReadonlyMap<string, Position>,
	shown = `${nameA}${nameB}${nameC}${check.name}`
): string {
	const [a, b, c] = [nameA, nameB, nameC].map((name) => points.get(name));
	if (!a || !b || !c) return POINT_NOT_IN_PLACE_FEEDBACK;
	const length = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);
	const eps = tolerance(a, b, c, drawn, at);
	const crossed = intersectTraits(
		{ kind: 'circle', center: a, radius: length(b, c) },
		{ kind: 'circle', center: c, radius: length(a, b) }
		// Losange (AB = BC) : l'autre intersection est B lui-même, pas un ABCD croisé
	).find((p) => !near(p, at, eps) && ![a, b, c].some((q) => near(p, q, eps)));
	if (crossed && near(drawn, crossed, eps)) {
		return crossedParallelogramFeedback(typographic(shown));
	}
	return POINT_NOT_IN_PLACE_FEEDBACK;
}

/**
 * Verdict : chaque point attendu prend un point de l'élève à sa place ; parmi
 * les points attendus sans preneur et les points de l'élève qu'aucun n'a pris,
 * la paire la plus proche est expliquée ; un point que personne ne prend est
 * de trop.
 */
export function judgePoints(
	checks: readonly PointCheck[],
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	objects: readonly DrawnObject[],
	{ composite = false }: { composite?: boolean } = {}
): ConstructionVerdict {
	const targets = checks.map((check) => ({ check, at: expectedOf(check, expected) }));
	const unused = objects.filter(isDrawnPoint).map(({ x, y }) => ({ x, y }));
	// Papier uni : chaque point doit être CONSTRUIT (point de la figure ou intersection de deux
	// traits eux-mêmes construits, de proche en proche), même posé pile au bon endroit
	// (décisions de David, 2026-11-02, § 8, et 2026-11-03, § 14)
	if (shapes && !shapes.grid && unused.length > 0) {
		const base = basePointsOf(points, shapes.segments);
		// Outil n° 38 : un milieu marqué sur une graduation de la règle graduée
		const midpoints = checks.flatMap((check) => {
			const match = MIDPOINT_REGEX.exec(check.expression.trim());
			return match ? [[match[1], match[2]] as [string, string]] : [];
		});
		const ruled = usesRulerMidpoint(shapes) && midpoints.length > 0;
		// Outil n° 71b : l'image par une homothétie, marquée sur une graduation
		const homothety =
			usesRulerMidpoint(shapes) && checks.some((c) => homothetyOf(c.expression) !== null);
		const { isBuilt } = constructionOf(objects, base, shapes.traits, {
			noSquare: shapes.epure !== undefined,
			...(shapes.epure && {
				freeOnCircles: {
					isTarget: (p: Position) => targets.some((t) => near(p, t.at, tolerance(p, t.at))),
					targets: targets.map((t) => t.at)
				}
			}),
			...((ruled || homothety) && { rulerLength: rulerLengthOf(shapes.window) })
		});
		const eyeballed = unused.find((p) => !isBuilt(p));
		if (eyeballed) {
			// Revue de 71b : le message du milieu seulement si le point à l'œil est plus près d'un
			// milieu attendu que de tout autre point attendu
			const nearest = ruled
				? targets.reduce((best, t) =>
						Math.hypot(t.at.x - eyeballed.x, t.at.y - eyeballed.y) <
						Math.hypot(best.at.x - eyeballed.x, best.at.y - eyeballed.y)
							? t
							: best
					)
				: undefined;
			const midpoint = nearest ? MIDPOINT_REGEX.exec(nearest.check.expression.trim()) : null;
			const feedback = midpoint
				? midpointEyeballedFeedback(midpoint[1], midpoint[2])
				: POINT_EYEBALLED_FEEDBACK;
			return { status: 'incorrect', feedback };
		}
	}
	const eps = tolerance(...targets.map((t) => t.at), ...unused);
	const missed: typeof targets = [];
	for (const target of targets) {
		const index = unused.findIndex((p) => near(p, target.at, eps));
		if (index === -1) missed.push(target);
		else unused.splice(index, 1);
	}
	if (missed.length === 0) {
		// Figure composée (outil n° 45) : les points des autres étapes ne sont pas de trop
		return unused.length > 0 && !composite
			? { status: 'incorrect', feedback: POINT_EXTRA_FEEDBACK }
			: { status: 'correct' };
	}
	if (unused.length === 0) return { status: 'incorrect', feedback: POINT_MISSING_FEEDBACK };
	// Le point de l'élève et le point attendu les plus proches : l'essai le plus probable
	let best = { target: missed[0], drawn: unused[0], distance: Infinity };
	for (const target of missed) {
		for (const drawn of unused) {
			const distance = Math.hypot(drawn.x - target.at.x, drawn.y - target.at.y);
			if (distance < best.distance) best = { target, drawn, distance };
		}
	}
	return {
		status: 'incorrect',
		feedback: wrongPointFeedback(best.target.check, best.drawn, best.target.at, points, shapes)
	};
}

/** La correction : chaque point attendu ; symétrique : [AA'] et son milieu */
export function pointSolution(
	checks: readonly PointCheck[],
	expected: ExpectedPoints | undefined,
	points: ReadonlyMap<string, Position>,
	{ grid = false }: { grid?: boolean } = {}
): PointSolution[] {
	return checks.flatMap((check): PointSolution[] => {
		const at = expected?.positions.get(check.name);
		if (!at) return [];
		const parallelogram = parallelogramOf(check.expression);
		const vertices = parallelogram?.map((name) => points.get(name));
		if (vertices?.every((p) => p !== undefined)) {
			const [a, b, c] = vertices as [Position, Position, Position];
			return [
				{
					name: check.name,
					at,
					sides: [
						[c, at],
						[at, a]
					],
					marks: [
						{ from: a, to: b, count: 1 },
						{ from: c, to: at, count: 1 },
						{ from: b, to: c, count: 2 },
						{ from: at, to: a, count: 2 }
					]
				}
			];
		}
		// Outil n° 71a, papier uni : [OA] et [OA'] en pointillés, codés égaux, et l'arc de
		// l'angle (sur quadrillage, le point seul, comme avant)
		const rotation = grid ? null : rotationOf(check.expression);
		const center = rotation ? points.get(rotation.center) : undefined;
		const source = rotation ? points.get(rotation.source) : undefined;
		if (rotation && center && source) {
			return [
				{
					name: check.name,
					at,
					sides: [
						[center, source],
						[center, at]
					],
					marks: [
						{ from: center, to: source, count: 1 },
						{ from: center, to: at, count: 1 }
					],
					angle: {
						center,
						from: source,
						to: at,
						measure: Math.abs(rotation.angle),
						sens: rotation.angle > 0 ? 1 : -1
					}
				}
			];
		}
		// Outil n° 71c, papier uni : le parallélogramme ABM'M, [AM], [BM'] et [MM'] en
		// pointillés, côtés opposés codés (sur quadrillage, le point seul)
		const translation = grid ? null : translationOf(check.expression);
		const corners = translation
			? [translation.from, translation.to, translation.source].map((name) => points.get(name))
			: [];
		if (translation && corners.every((p) => p !== undefined)) {
			const [ta, tb, tm] = corners as [Position, Position, Position];
			return [
				{
					name: check.name,
					at,
					sides: [
						[ta, tm],
						[tb, at],
						[tm, at]
					],
					marks: [
						{ from: ta, to: tb, count: 1 },
						{ from: tm, to: at, count: 1 },
						{ from: ta, to: tm, count: 2 },
						{ from: tb, to: at, count: 2 }
					]
				}
			];
		}
		// Outil n° 71b, papier uni : [OA] et [OA'] en pointillés (sur quadrillage, le point seul)
		const homothety = grid ? null : homothetyOf(check.expression);
		const o = homothety ? points.get(homothety.center) : undefined;
		const a = homothety ? points.get(homothety.source) : undefined;
		if (homothety && o && a) {
			return [
				{
					name: check.name,
					at,
					sides: [
						[o, a],
						[o, at]
					]
				}
			];
		}
		const symmetry = symmetryOf(check.expression);
		const from = symmetry ? points.get(symmetry.source) : undefined;
		if (!symmetry || !from) return [{ name: check.name, at }];
		const foot = { x: (from.x + at.x) / 2 + 0, y: (from.y + at.y) / 2 + 0 };
		return [{ name: check.name, at, from, foot, axial: symmetry.by === 'axe' }];
	});
}
