/**
 * Reports bout à bout au compas (outil n° 83, chantier `outil-compas-arcs`)
 * =========================================================================
 *
 * `verifier: segment AB = DE + EF + FD sur [Ax)` : une figure est tracée (le
 * triangle DEF), avec une demi-droite [Ax) d'origine A. L'élève reporte au
 * Report les segments à la suite sur [Ax) (piqué en A, puis au point obtenu…),
 * puis trace [AB] au segment. Juste : un seul segment vu depuis A, sur [Ax), son
 * autre bout B CONSTRUIT (`constructionOf` : l'intersection d'un report construit
 * et de [Ax)) et AB = la somme des longueurs. Seule la longueur totale est jugée,
 * pas l'ordre des reports (décisions de David du 2026-11-29,
 * `docs/wip/outil-compas-arcs-progress.md` § 2 bis).
 *
 * Ordre des messages : réponse forgée (un outil hors de la palette, un trait hors
 * de la fenêtre) ; aucun segment depuis A ; plusieurs ; hors de [Ax) ; B à l'œil ;
 * trop court ; trop long.
 *
 * @module questions/construction/segment-sum
 */

import { segmentSumText, type SegmentSumCheck } from '#lib/ubumark/types/construction.ts';
import type { DrawnLine, DrawnObject } from './answer';
import {
	basePointsOf,
	constructionOf,
	intersectTraits,
	isInFrame,
	isStraight,
	type Trait
} from './instruments';
import type { ConstructionVerdict, Position } from './judge';
import { tolerance } from './polygon';
import {
	SAME_DIRECTION_ON_RAY,
	missingSegmentFeedback,
	offRayFeedback,
	onRay,
	rayOf,
	roomAlong,
	seenSegments,
	severalSegmentsFeedback
} from './segment-length';
import type { FigureShapes } from './symmetry';

export const segmentSumTooShortFeedback = () =>
	'Ton segment est trop court : as-tu reporté tous les côtés ?';
export const segmentSumTooLongFeedback = () =>
	'Ton segment est trop long : as-tu reporté un côté de trop ?';
export const segmentSumEyeballedFeedback = (a: string, ray: string) =>
	`Reporte les côtés au compas, l’un après l’autre, sur [${a}${ray}).`;

/** Erreur de l'AUTEUR, levée sous le nom de la classe du juge par l'appelant */
export class SegmentSumAuthorError extends Error {}

/**
 * Écart admis (relatif) entre un point de la figure et la somme (refus de l'auteur),
 * le même que pour le segment de longueur donnée
 */
const LENGTH_EPSILON = 1e-9;

const distance = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y);

interface SegmentSumSetting {
	a: Position;
	/** Direction (unitaire) de [Ax) */
	ray: Position;
	/** Les longueurs des segments à reporter, dans l'ordre de l'auteur */
	lengths: number[];
	/** Leur somme : la longueur de [AB] */
	length: number;
}

const atLength = (a: Position, p: Position, length: number) =>
	Math.abs(distance(a, p) - length) <= LENGTH_EPSILON * Math.max(1, length);

/**
 * Le point de départ, la demi-droite, les longueurs ; erreur d'AUTEUR si la
 * construction ne se fait pas, ou si la figure donne B sans reporter
 */
function settingOf(
	check: SegmentSumCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): SegmentSumSetting {
	const label = `verifier: ${segmentSumText(check)}`;
	if (!shapes) {
		throw new SegmentSumAuthorError(
			'Case « figure » : traits de la figure non fournis au juge (reports bout à bout)'
		);
	}
	if (shapes.grid) {
		throw new SegmentSumAuthorError(
			`${label} : les longueurs se reportent au compas sur papier uni (sur quadrillage, on compterait les carreaux)`
		);
	}
	const { window } = shapes;
	if (!window) {
		throw new SegmentSumAuthorError(
			`${label} : écrire la fenêtre (fenetre:) : [${check.point}${check.end}] doit y tenir`
		);
	}
	const a = points.get(check.point);
	if (!a) {
		throw new SegmentSumAuthorError(
			`${label} : le point ${check.point} n’existe pas dans la figure`
		);
	}
	if (!shapes.visiblePoints.has(check.point)) {
		throw new SegmentSumAuthorError(
			`${label} : ${check.point} n’est pas visible (l’élève ne peut pas y piquer le compas)`
		);
	}
	if (!isInFrame(a, window)) {
		throw new SegmentSumAuthorError(`${label} : ${check.point} est hors de la fenêtre`);
	}
	if (points.has(check.end)) {
		throw new SegmentSumAuthorError(
			`${label} : le point ${check.end} existe déjà dans la figure (le segment [${check.point}${check.end}] est à tracer)`
		);
	}
	const lengths = check.sides.map(([nameP, nameQ]) => {
		const [p, q] = [nameP, nameQ].map((name) => {
			const position = points.get(name);
			if (!position) {
				throw new SegmentSumAuthorError(`${label} : le point ${name} n’existe pas dans la figure`);
			}
			if (!shapes.visiblePoints.has(name)) {
				throw new SegmentSumAuthorError(
					`${label} : ${name} n’est pas visible (l’élève ne peut pas y prendre l’écartement)`
				);
			}
			return position;
		});
		const length = distance(p, q);
		if (length <= tolerance(p, q)) {
			throw new SegmentSumAuthorError(
				`${label} : [${nameP}${nameQ}] a une longueur nulle (${nameP} et ${nameQ} au même endroit)`
			);
		}
		return length;
	});
	const length = lengths.reduce((sum, l) => sum + l, 0);
	const ray = rayOf(check, check.ray, a, shapes, label);
	const rayName = `[${check.point}${check.ray})`;
	if (roomAlong(a, ray, window) < length - tolerance(a)) {
		throw new SegmentSumAuthorError(
			`${label} : le segment ne tient pas sur la demi-droite ${rayName} dans la fenêtre ; rapprocher ${check.point} du bord opposé, changer la direction de ${rayName} ou agrandir la fenêtre`
		);
	}
	// Un point visible de [Ax) à la somme de A : l'élève n'aurait qu'à tracer [AC] (cas
	// frère du segment de longueur donnée, revue de #2485)
	const eps = tolerance(a);
	for (const [name, p] of points) {
		if (name === check.point || !shapes.visiblePoints.has(name)) continue;
		if (onRay(p, a, ray, eps) && atLength(a, p, length)) {
			throw new SegmentSumAuthorError(
				`${label} : ${name} est déjà sur ${rayName} à la longueur de la somme, l’élève n’aurait qu’à tracer [${check.point}${name}] ; déplacer ${name}`
			);
		}
	}
	// … ou un croisement de traits, un bout de trait (construits : B le serait sans reporter)
	const rayTrait: Trait = { kind: 'ray', a, b: { x: a.x + ray.x, y: a.y + ray.y } };
	const others = shapes.traits.filter(
		(t) => !(t.kind === 'ray' && distance(t.a, a) <= eps && onRay(t.b, a, ray, eps))
	);
	const crossing = others
		.flatMap((t) => [
			...intersectTraits(rayTrait, t),
			...(isStraight(t) && t.kind === 'segment' ? [t.a, t.b] : [])
		])
		.find((p) => onRay(p, a, ray, eps) && atLength(a, p, length));
	if (crossing) {
		throw new SegmentSumAuthorError(
			`${label} : un croisement (ou un bout) de traits sur ${rayName} est déjà à la longueur de la somme de ${check.point}, l’élève n’aurait qu’à y arrêter son segment ; déplacer le trait`
		);
	}
	// Revue : deux points de la figure (visibles, ou bouts de segments tracés) déjà écartés
	// de la somme : l'élève prendrait cet écartement au Report, piqué en A, sans reporter
	// aucun côté (« reporte, puis compare avec [HI] » quand HI vaut la somme)
	const spanEnds = [
		...[...points].filter(([name]) => shapes.visiblePoints.has(name)).map(([, p]) => p),
		...shapes.traits.flatMap((t) => (isStraight(t) && t.kind === 'segment' ? [t.a, t.b] : []))
	];
	for (const [i, p] of spanEnds.entries()) {
		if (spanEnds.slice(i + 1).some((q) => atLength(p, q, length))) {
			throw new SegmentSumAuthorError(
				`${label} : deux points de la figure sont déjà écartés de la somme, l’élève n’aurait qu’à prendre cet écartement au compas et le piquer en ${check.point} ; changer une longueur`
			);
		}
	}
	return { a, ray, lengths, length };
}

/** La vérification est-elle faisable ? Erreur d'AUTEUR sinon */
export function assertSegmentSum(
	check: SegmentSumCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): void {
	settingOf(check, points, shapes);
}

/**
 * Verdict, sur le segment que l'élève voit depuis A (`seenSegments`, des morceaux qui
 * se suivent n'en font qu'un) : sur [Ax), bout construit, à la somme des longueurs.
 * Un compas libre, une règle graduée, un point (hors de la palette), un trait hors de
 * la fenêtre : réponse forgée.
 */
export function judgeSegmentSum(
	check: SegmentSumCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const { a, ray, length } = settingOf(check, points, shapes);
	const figure = shapes as FigureShapes;
	if (objects.some((obj) => obj.kind !== 'segment' && obj.kind !== 'report')) {
		return { status: 'incorrect' };
	}
	const segments = objects.filter((obj): obj is DrawnLine => obj.kind === 'segment');
	const window = figure.window;
	if (
		window &&
		segments.some(
			(s) => !isInFrame({ x: s.x1, y: s.y1 }, window) || !isInFrame({ x: s.x2, y: s.y2 }, window)
		)
	) {
		return { status: 'incorrect' };
	}
	const eps = tolerance(a);
	const seen = seenSegments(segments, a, eps, SAME_DIRECTION_ON_RAY).filter((s) => !s.throughA);
	if (seen.length === 0) {
		return { status: 'incorrect', feedback: missingSegmentFeedback(check.point, check.end) };
	}
	if (seen.length > 1) {
		return { status: 'incorrect', feedback: severalSegmentsFeedback(check.point, check.end) };
	}
	const [{ end }] = seen;
	if (!onRay(end, a, ray, eps)) {
		return { status: 'incorrect', feedback: offRayFeedback(check.point, check.ray) };
	}
	const construction = constructionOf(
		objects,
		basePointsOf(points, figure.segments),
		figure.traits
	);
	if (!construction.isBuilt(end)) {
		return { status: 'incorrect', feedback: segmentSumEyeballedFeedback(check.point, check.ray) };
	}
	const measured = distance(a, end);
	if (Math.abs(measured - length) <= tolerance(a, end)) return { status: 'correct' };
	return {
		status: 'incorrect',
		feedback: measured < length ? segmentSumTooShortFeedback() : segmentSumTooLongFeedback()
	};
}

/** La correction : [AB] le long de [Ax), de la somme des longueurs ; vide si impossible */
export function segmentSumSolution(
	check: SegmentSumCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): DrawnLine[] {
	let setting: SegmentSumSetting;
	try {
		setting = settingOf(check, points, shapes);
	} catch {
		return [];
	}
	const { a, ray, length } = setting;
	return [
		{
			kind: 'segment',
			x1: a.x,
			y1: a.y,
			x2: a.x + length * ray.x + 0,
			y2: a.y + length * ray.y + 0
		}
	];
}

/**
 * Les cercles de report de la correction, dans l'ordre de l'auteur : le premier piqué
 * en A, chacun des suivants au point où le précédent coupe [Ax) ; vide si impossible
 */
export function segmentSumReports(
	check: SegmentSumCheck,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes | undefined
): { center: Position; radius: number }[] {
	let setting: SegmentSumSetting;
	try {
		setting = settingOf(check, points, shapes);
	} catch {
		return [];
	}
	const { a, ray, lengths } = setting;
	let reached = 0;
	return lengths.map((radius) => {
		const center = { x: a.x + reached * ray.x + 0, y: a.y + reached * ray.y + 0 };
		reached += radius;
		return { center, radius };
	});
}
