/**
 * Juge d'une case « figure » (bloc ```figure-a-completer)
 * =================================================
 *
 * On juge le RÉSULTAT par des positions, jamais par des identifiants : une
 * droite tracée depuis deux points quelconques qui passe par A et B est la
 * droite (AB). Tout-ou-rien ; le message est celui de la première vérification
 * ratée (verdict du conseil, `docs/archive/wip/geometrie-validation-progress.md` § 2).
 *
 * Pur : les positions des points de la figure sont données par l'appelant
 * (registre `positions.ts`).
 *
 * @module questions/construction/judge
 */

import { isTriangularPaper, paperName } from '#lib/ubumark/utils/figure-lattice.ts';
import {
	centeredCircleOf,
	isRuledLength,
	isDiagonalRectangleCheck,
	isCompositeFigure,
	isRuledPolygonCheck,
	rulerMidpointOf,
	rotationOf,
	homothetyOf,
	triangleMeasuresOf,
	triangleTools,
	type ConstructionCheck,
	type DroiteParCheck,
	type FigureMeasureCheck,
	type PolygonCheck,
	type RegularCheck,
	type TriangleCheck
} from '#lib/ubumark/types/construction.ts';
import {
	isDrawnLine,
	parseConstructionAnswer,
	serializeConstructionAnswer,
	splitMeasuredAnswer,
	splitMeasuredAnswers,
	type DrawnLine,
	type DrawnObject
} from './answer';
import {
	PointAuthorError,
	assertPoints,
	isPointCheck,
	judgePoints,
	type ExpectedPoints
} from './point';
import {
	LineAuthorError,
	assertLines,
	bissectriceOf,
	isLineCheck,
	judgeLines,
	usesRulerMidpoint
} from './line';
import { assertComposite, judgeComposite } from './composite';
import { CircleAuthorError, assertCircles, isCircleCheck, judgeCircles } from './circle';
import { ArcAuthorError, assertArcs, isArcCheck, judgeArcs } from './arc';
import { RegionAuthorError, assertRegion, judgeRegion } from './region';
import { CodesAuthorError, assertCodes, isCodesCheck, judgeCodes } from './codes';
import { PolygonAuthorError, givenVertices, judgePolygon } from './polygon';
import { PaveAuthorError, assertPave, judgePave } from './pave';
import { RuledPolygonAuthorError, assertRuledPolygon, judgeRuledPolygon } from './ruled-polygon';
import {
	DiagonalRectangleAuthorError,
	assertDiagonalRectangle,
	judgeDiagonalRectangle
} from './diagonal-rectangle';
import { LosangeAuthorError, assertLosange, judgeLosange } from './losange';
import { RegularAuthorError, assertRegular, judgeRegular } from './regular';
import { SymmetryAuthorError, assertSymmetry, judgeSymmetry, type FigureShapes } from './symmetry';
import {
	TriangleAuthorError,
	assertTriangle,
	judgeTriangle,
	missingSidesFeedback
} from './triangle';
import {
	TriangleMeasureAuthorError,
	assertTriangleMeasures,
	judgeTriangleMeasures
} from './triangle-measures';
import { assertCopy, isCopyCheck, judgeCopy } from './triangle-copy';
import { AngleAuthorError, assertAngle, judgeAngle } from './angle';
import { MeasureAuthorError, assertMeasure, judgeMeasure } from './measure';
import {
	SegmentMeasureAuthorError,
	assertSegmentMeasure,
	judgeSegmentMeasure
} from './segment-measure';
import {
	SegmentLengthAuthorError,
	assertSegmentLength,
	judgeSegmentLength
} from './segment-length';
import {
	EpureAuthorError,
	assertEpure,
	assertNamedPoints,
	countGestures,
	startingPoints,
	tooManyGesturesFeedback
} from './epure';
import { SegmentSumAuthorError, assertSegmentSum, judgeSegmentSum } from './segment-sum';

export {
	EXTRA_SEGMENT_FEEDBACK,
	NOT_A_SQUARE_FEEDBACK,
	NOT_CLOSED_FEEDBACK,
	NOT_ON_GRID_LINES_FEEDBACK,
	OVERSHOOT_FEEDBACK,
	PART_OF_SIDE_FEEDBACK,
	PROLONGED_RECTANGLE_SIDES_FEEDBACK,
	PROLONGED_SIDE_FEEDBACK,
	SHIFTED_SIDE_FEEDBACK
} from './polygon';

export interface Position {
	x: number;
	y: number;
}

export interface ConstructionVerdict {
	status: 'correct' | 'incorrect' | 'empty';
	/** Pourquoi c'est faux ; ou, sur une épure juste, qu'on peut faire plus court */
	feedback?: string;
}

/** Erreur de l'AUTEUR (vérification impossible) : jamais un verdict pour l'élève */
export class ConstructionAuthorError extends Error {}

/**
 * Tolérance relative à la position du POINT de la figure (jamais aux points
 * tracés, que l'élève choisit) : les points aimantés arrivent exacts, au calcul
 * flottant près.
 */
const ON_LINE_EPSILON = 1e-9;

export const EXTRA_LINE_FEEDBACK = 'Tu as tracé une droite de trop.';

function passesThrough(line: DrawnLine, p: Position): boolean {
	const dx = line.x2 - line.x1;
	const dy = line.y2 - line.y1;
	const cross = dx * (p.y - line.y1) - dy * (p.x - line.x1);
	const scale = Math.max(1, Math.abs(p.x), Math.abs(p.y));
	return Math.abs(cross) / Math.hypot(dx, dy) <= ON_LINE_EPSILON * scale;
}

function positionOf(points: ReadonlyMap<string, Position>, name: string): Position {
	const position = points.get(name);
	if (!position) {
		throw new ConstructionAuthorError(`verifier: le point ${name} n’existe pas dans la figure`);
	}
	return position;
}

function satisfies(
	line: DrawnLine,
	check: DroiteParCheck,
	points: ReadonlyMap<string, Position>
): boolean {
	return (
		passesThrough(line, positionOf(points, check.points[0])) &&
		passesThrough(line, positionOf(points, check.points[1]))
	);
}

/** Pourquoi la droite la plus proche du but ne convient pas */
function droiteParFeedback(
	check: DroiteParCheck,
	unused: DrawnLine[],
	others: readonly DroiteParCheck[],
	points: ReadonlyMap<string, Position>
): string {
	const [a, b] = check.points;
	// Une droite qui satisfait une AUTRE vérification n'est pas celle que l'élève a ratée
	const candidates = unused.filter((l) => !others.some((other) => satisfies(l, other, points)));
	if (candidates.length === 0) return `Il manque la droite qui passe par ${a} et ${b}.`;
	const pa = positionOf(points, a);
	const pb = positionOf(points, b);
	// La droite qui touche au moins un des deux points, sinon la première
	const line =
		candidates.find((l) => passesThrough(l, pa) || passesThrough(l, pb)) ?? candidates[0];
	const throughA = passesThrough(line, pa);
	const throughB = passesThrough(line, pb);
	if (!throughA && !throughB) {
		return `Ta droite ne passe ni par le point ${a}, ni par le point ${b}.`;
	}
	const [kept, missed] = throughA ? [a, b] : [b, a];
	const other = [...points.keys()].find(
		(name) => name !== a && name !== b && passesThrough(line, positionOf(points, name))
	);
	return other
		? `Ta droite passe par ${kept} et ${other}, pas par ${missed}.`
		: `Ta droite ne passe pas par le point ${missed}.`;
}

/**
 * `droite_par A ; B` comme étape d'une figure composée (outil n° 85) : une des droites
 * tracées passe par A et B ; les autres sont celles d'autres étapes
 */
export function judgeDroitePar(
	check: DroiteParCheck,
	points: ReadonlyMap<string, Position>,
	lines: DrawnLine[]
): ConstructionVerdict {
	return lines.some((l) => satisfies(l, check, points))
		? { status: 'correct' }
		: { status: 'incorrect', feedback: droiteParFeedback(check, lines, [], points) };
}

function isPolygonCheck(check: ConstructionCheck): check is PolygonCheck {
	// Carré / rectangle cotés sur papier uni (PR 6 de `regle-graduee`) : `ruled-polygon.ts`
	// … et le rectangle sans équerre (chantier `rectangle-sans-equerre`) : `diagonal-rectangle.ts`
	return (
		(check.kind === 'carre' || check.kind === 'rectangle') &&
		!isRuledPolygonCheck(check) &&
		!isDiagonalRectangleCheck(check)
	);
}

/** Erreur d'auteur d'un module de vérification → celle du juge ; le reste passe */
export function asAuthorError(error: unknown): unknown {
	if (
		error instanceof PolygonAuthorError ||
		error instanceof PaveAuthorError ||
		error instanceof RuledPolygonAuthorError ||
		error instanceof DiagonalRectangleAuthorError ||
		error instanceof LosangeAuthorError ||
		error instanceof RegularAuthorError ||
		error instanceof SymmetryAuthorError ||
		error instanceof PointAuthorError ||
		error instanceof LineAuthorError ||
		error instanceof CircleAuthorError ||
		error instanceof ArcAuthorError ||
		error instanceof RegionAuthorError ||
		error instanceof CodesAuthorError ||
		error instanceof TriangleAuthorError ||
		error instanceof AngleAuthorError ||
		error instanceof MeasureAuthorError ||
		error instanceof SegmentLengthAuthorError ||
		error instanceof SegmentSumAuthorError ||
		error instanceof SegmentMeasureAuthorError ||
		error instanceof TriangleMeasureAuthorError ||
		error instanceof EpureAuthorError
	) {
		return new ConstructionAuthorError(error.message);
	}
	return error;
}

/** Ce que le papier triangulaire ou hexagonal permet (outil 111, phase 0 du 2026-12-01) */
const LATTICE_CHECKS: ReadonlySet<ConstructionCheck['kind']> = new Set(['point', 'symetrique']);
const LATTICE_TOOLS: ReadonlySet<string> = new Set([
	'segment',
	'point',
	'droite',
	'demidroite',
	'compas'
]);

/**
 * Papier triangulaire ou hexagonal : points à placer (symétrie, rotation…) et
 * symétrique d'une figure, au segment, au point, à la droite, à la demi-droite ou au
 * compas ; le reste n'a pas encore son juge sur ce réseau. Erreur d'AUTEUR sinon.
 */
function assertLatticePaper(
	checks: readonly ConstructionCheck[],
	shapes: FigureShapes | undefined
): void {
	if (!isTriangularPaper(shapes?.paper)) return;
	const paper = paperName(shapes?.paper);
	const allowed = 'seulement « point A’ = … » et « symetrique par … »';
	for (const check of checks) {
		if (!LATTICE_CHECKS.has(check.kind)) {
			throw new ConstructionAuthorError(
				`verifier: ${check.kind} : pas encore sur ${paper} (${allowed})`
			);
		}
	}
	const tool = shapes?.tools?.find((t) => !LATTICE_TOOLS.has(t));
	if (tool) {
		throw new ConstructionAuthorError(
			`outils: ${tool} : pas encore sur ${paper} (segment, point, droite, demidroite, compas)`
		);
	}
}

/**
 * Les vérifications sont-elles faisables sur cette figure ? Erreur d'AUTEUR
 * sinon (point inconnu, sommets confondus…) : `check-template` l'appelle à
 * chaque tirage, pour ne pas l'apprendre au premier élève. `shapes` : les
 * traits de la figure (vérification `symetrique`) ; `expected` : les points
 * attendus (vérification `point`), les droites (`droite`) et les cercles
 * attendus (`cercle`). `proven` : appel interne d'une épure, dont la solution, jugée
 * ensuite, prouve la faisabilité.
 */
export function assertConstructionChecks(
	checks: readonly ConstructionCheck[],
	points: ReadonlyMap<string, Position>,
	shapes?: FigureShapes,
	expected?: ExpectedPoints,
	source?: string,
	{ proven = false }: { proven?: boolean } = {}
): void {
	// Épure (chantier `epures-achras`) : la vérification est faisable, puis la solution de
	// l'auteur passe au juge de l'élève
	if (shapes?.epure) {
		const { epure, ...plain } = shapes;
		assertConstructionChecks(checks, points, plain, expected, source, { proven: true });
		try {
			assertEpure(epure, shapes.window);
			assertNamedPoints(
				epure,
				startingPoints(points, shapes.visiblePoints),
				new Set(checks.flatMap((c) => (c.kind === 'point' ? [c.name] : []))),
				shapes.window
			);
		} catch (error) {
			throw asAuthorError(error);
		}
		const answer = serializeConstructionAnswer([
			...epure.solution,
			...solutionMarks(checks, expected)
		]);
		const { status, feedback } = judgeConstruction(
			checks,
			points,
			answer,
			shapes,
			expected,
			source
		);
		if (status !== 'correct') {
			throw new ConstructionAuthorError(
				`tracer: la solution n’est pas juste${feedback ? ` (${feedback})` : ''}`
			);
		}
		return;
	}
	// Outil 111 : papier triangulaire ou hexagonal, seulement des points et des symétriques
	assertLatticePaper(checks, shapes);
	// Figure composée (outil n° 45) : chaque étape sur sa figure, points construits compris
	if (source !== undefined && isCompositeFigure(checks)) {
		assertComposite(checks, source, shapes?.tools ?? []);
		return;
	}
	// Outil n° 97 : un triangle, puis ses mesures (un seul triangle, garanti par le parseur)
	const triangleMeasures = triangleMeasuresOf({ checks });
	if (triangleMeasures?.triangle) {
		const { triangle, measures } = triangleMeasures;
		try {
			assertTriangle(triangle, points, shapes);
			assertTriangleMeasures(triangle, measures, points, shapes);
		} catch (error) {
			throw asAuthorError(error);
		}
		return;
	}
	const pointChecks = checks.filter(isPointCheck);
	if (pointChecks.length > 0) {
		try {
			assertPoints(pointChecks, expected, points, shapes, { proven });
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const lineChecks = checks.filter(isLineCheck);
	if (lineChecks.length > 0) {
		try {
			assertLines(lineChecks, expected, points, shapes, { proven });
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const circleChecks = checks.filter(isCircleCheck);
	if (circleChecks.length > 0) {
		try {
			assertCircles(circleChecks, expected, points, shapes);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Pavé en perspective (outil n° 102) : seul dans la figure (garanti par le parseur)
	const paveCheck = checks.find((c) => c.kind === 'pave');
	if (paveCheck) {
		try {
			assertPave(paveCheck, points, shapes);
		} catch (error) {
			throw asAuthorError(error);
		}
		return;
	}
	// Région à colorier (outil n° 82) : seule dans la figure (garanti par le parseur)
	const regionCheck = checks.find((c) => c.kind === 'colorier');
	if (regionCheck) {
		try {
			assertRegion(regionCheck, expected, points, shapes);
		} catch (error) {
			throw asAuthorError(error);
		}
		return;
	}
	// Codes et noms à poser (outil n° 86) : seuls dans la figure (garanti par le parseur)
	const codesCheck = checks.find(isCodesCheck);
	if (codesCheck) {
		try {
			assertCodes(codesCheck, shapes);
		} catch (error) {
			throw asAuthorError(error);
		}
		return;
	}
	// Arcs de cercle (outil n° 84) : seuls dans la figure (garanti par le parseur)
	const arcChecks = checks.filter(isArcCheck);
	if (arcChecks.length > 0) {
		try {
			assertArcs(arcChecks, points, shapes);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	for (const check of checks) {
		if (
			check.kind === 'point' ||
			check.kind === 'droite' ||
			check.kind === 'cercle' ||
			check.kind === 'arc' ||
			check.kind === 'codes'
		) {
			continue;
		}
		if (check.kind === 'mesure') {
			try {
				assertMeasure(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'mesure_segment') {
			try {
				assertSegmentMeasure(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'segment') {
			try {
				assertSegmentLength(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		// Reports bout à bout (outil n° 83) : seul dans la figure (garanti par le parseur)
		if (check.kind === 'segment_somme') {
			try {
				assertSegmentSum(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'angle') {
			try {
				assertAngle(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'losange') {
			try {
				assertLosange(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'regulier') {
			try {
				assertRegular(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (isDiagonalRectangleCheck(check)) {
			try {
				assertDiagonalRectangle(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (isRuledPolygonCheck(check)) {
			try {
				assertRuledPolygon(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'triangle') {
			try {
				if (isCopyCheck(check)) assertCopy(check, points, shapes);
				else assertTriangle(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		if (check.kind === 'symetrique' || check.kind === 'translation') {
			try {
				assertSymmetry(check, points, shapes);
			} catch (error) {
				throw asAuthorError(error);
			}
			continue;
		}
		// Outil n° 85 : seulement dans une figure composée (`assertComposite`)
		if (check.kind === 'point_sur') continue;
		if (check.kind === 'colorier') continue;
		if (!isPolygonCheck(check)) {
			// Deux points confondus : toute droite par l'un passerait pour juste
			const [a, b] = check.points.map((name) => positionOf(points, name));
			const scale = Math.max(1, Math.abs(a.x), Math.abs(a.y));
			if (Math.hypot(a.x - b.x, a.y - b.y) <= ON_LINE_EPSILON * scale) {
				throw new ConstructionAuthorError(
					`verifier: droite_par ${check.points.join(' ; ')} : ${check.points[0]} et ${check.points[1]} sont au même endroit`
				);
			}
			continue;
		}
		try {
			givenVertices(check, points);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
}

/**
 * Verdict d'une réponse. Droites : chaque vérification prend SA droite parmi
 * celles tracées ; une droite qu'aucune vérification ne prend est de trop.
 * Carré / rectangle (une seule vérification, garantie par le parseur) :
 * `polygon.ts` ; symétrique (seul aussi) : `symmetry.ts`, avec les traits de
 * la figure (`shapes`) ; points à placer : `point.ts`, avec les points
 * attendus (`expected`).
 */
export function judgeConstruction(
	checks: readonly ConstructionCheck[],
	points: ReadonlyMap<string, Position>,
	answer: string,
	shapes?: FigureShapes,
	expected?: ExpectedPoints,
	source?: string
): ConstructionVerdict {
	const epure = shapes?.epure;
	if (!epure) return judgeFigure(checks, points, answer, shapes, expected, source);
	// Épure : seuls les points visibles sont un départ (D3) ; juste mais trop longue, un message
	const objects = parseConstructionAnswer(answer) ?? [];
	// Rapporteur ou règle graduée : jamais dans la palette d'une épure, réponse forgée
	if (objects.some((o) => o.kind === 'repere' || o.kind === 'regle'))
		return { status: 'incorrect' };
	const starts = startingPoints(points, shapes.visiblePoints);
	// Polygone régulier (lot 3) : son centre peut être caché, la réponse se calcule sur tous les points
	const regular = checks.find((c) => c.kind === 'regulier');
	const verdict =
		regular && objects.length > 0
			? judgeRegularFigure(regular, starts, points, shapes, objects)
			: judgeFigure(checks, starts, answer, shapes, expected, source);
	if (verdict.status !== 'correct') return verdict;
	const count = countGestures(objects);
	return count > epure.budget
		? { status: 'correct', feedback: tooManyGesturesFeedback(count, epure.budget) }
		: verdict;
}

/**
 * Les points à placer d'une épure (`point M = milieu(A, B)`), posés après les traits de
 * l'auteur : le juge vérifie qu'ils sont à un croisement construit
 */
function solutionMarks(
	checks: readonly ConstructionCheck[],
	expected: ExpectedPoints | undefined
): DrawnObject[] {
	return checks.flatMap((check): DrawnObject[] => {
		const at = check.kind === 'point' ? expected?.positions.get(check.name) : undefined;
		return at ? [{ kind: 'point', x: at.x, y: at.y }] : [];
	});
}

function judgeRegularFigure(
	check: RegularCheck,
	starts: ReadonlyMap<string, Position>,
	points: ReadonlyMap<string, Position>,
	shapes: FigureShapes,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	try {
		return judgeRegular(check, starts, shapes, objects, points);
	} catch (error) {
		throw asAuthorError(error);
	}
}

/** `judgeConstruction`, sans le compte des gestes d'une épure */
function judgeFigure(
	allChecks: readonly ConstructionCheck[],
	points: ReadonlyMap<string, Position>,
	answer: string,
	shapes?: FigureShapes,
	expected?: ExpectedPoints,
	source?: string
): ConstructionVerdict {
	// Figure composée (outil n° 45) : un programme d'étapes, `composite.ts`
	if (source !== undefined && isCompositeFigure(allChecks)) {
		return judgeComposite(allChecks, source, shapes?.tools ?? [], answer);
	}
	// Codes et noms à poser (outil n° 86) : seuls dans la figure (garanti par le parseur) ;
	// sa réponse n'est pas un tracé (`codes.ts`)
	const codesCheck = allChecks.find(isCodesCheck);
	if (codesCheck) {
		try {
			return judgeCodes(codesCheck, shapes, answer);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Outil n° 97 : un triangle à construire, puis ses mesures
	const triangleMeasures = triangleMeasuresOf({ checks: allChecks });
	if (triangleMeasures?.triangle) {
		return judgeTriangleWithMeasures(
			triangleMeasures.triangle,
			triangleMeasures.measures,
			points,
			answer,
			shapes,
			expected,
			source
		);
	}
	// Angle à mesurer (lot 6) : seul dans la figure (garanti par le parseur) ; les repères ne
	// sont pas notés, la mesure tapée l'est
	const measure = allChecks.find((c) => c.kind === 'mesure');
	if (measure) {
		if (answer.trim() === '') return { status: 'empty' };
		const split = splitMeasuredAnswer(answer);
		const drawn = split ? parseConstructionAnswer(split.drawn) : null;
		// Le rapporteur seul dans la palette : autre chose qu'un repère est une réponse forgée
		if (!split || !drawn || drawn.some((o) => o.kind !== 'repere')) return { status: 'incorrect' };
		try {
			return judgeMeasure(measure, points, shapes, split.measure);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Segment à mesurer (n° 26) : seul dans la figure (garanti par le parseur) ; les règles
	// posées ne sont pas notées, la longueur tapée l'est
	const segmentMeasure = allChecks.find((c) => c.kind === 'mesure_segment');
	if (segmentMeasure) {
		if (answer.trim() === '') return { status: 'empty' };
		const split = splitMeasuredAnswer(answer);
		const drawn = split ? parseConstructionAnswer(split.drawn) : null;
		// La règle graduée seule dans la palette : autre chose qu'une règle est une réponse forgée
		if (!split || !drawn || drawn.some((o) => o.kind !== 'regle')) return { status: 'incorrect' };
		try {
			return judgeSegmentMeasure(segmentMeasure, points, shapes, drawn, split.measure);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const objects = parseConstructionAnswer(answer);
	if (objects === null) return { status: 'incorrect' };
	if (objects.length === 0) return { status: 'empty' };
	// Losange à construire (outil n° 106) : seul dans la figure (garanti par le parseur) ; le
	// juge refuse lui-même ce qui est hors de sa palette
	const losange = allChecks.find((c) => c.kind === 'losange');
	if (losange) {
		try {
			return judgeLosange(losange, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Repère du rapporteur (lot 5) hors d'un angle à construire (ou d'un triangle à angle
	// donné, lot 7, ou d'une bissectrice, lot 9) : sans son outil, réponse forgée
	const angle = allChecks.find((c) => c.kind === 'angle');
	const protractor =
		angle !== undefined ||
		allChecks.some(
			(c) =>
				(c.kind === 'triangle' && c.angles.length > 0) ||
				(c.kind === 'droite' && bissectriceOf(c.expression) !== null) ||
				// Outil n° 71a : l'image d'un point par une rotation, sur papier uni
				// (revue : seulement si la palette a le rapporteur)
				(c.kind === 'point' &&
					!shapes?.grid &&
					shapes?.tools?.includes('rapporteur') === true &&
					rotationOf(c.expression) !== null)
		);
	if (!protractor && objects.some((o) => o.kind === 'repere')) return { status: 'incorrect' };
	// Règle graduée posée (chantier `regle-graduee`) hors d'un segment de longueur donnée :
	// sans son outil, réponse forgée ; le segment est seul dans la figure (garanti par le parseur)
	const segmentLength = allChecks.find((c) => c.kind === 'segment');
	// … ou d'un cercle de rayon donné en cm (PR 3), seul avec d'autres cercles (garanti par le
	// parseur), ou d'une région à colorier dont le disque a un rayon en cm (outil n° 82)
	const regionCheck = allChecks.find((c) => c.kind === 'colorier');
	const rulerCircle = allChecks.some(
		(c) =>
			(c.kind === 'cercle' && centeredCircleOf(c.expression)?.kind === 'longueur') ||
			(c.kind === 'colorier' && centeredCircleOf(c.disc.expression)?.kind === 'longueur')
	);
	// Le pot de peinture hors d'une région à colorier : sans son outil, réponse forgée
	if (!regionCheck && objects.some((o) => o.kind === 'colorier')) return { status: 'incorrect' };
	// Revue (outil n° 85) : une demi-droite ne se trace que dans une figure composée (une seule
	// demi-droite en est une d'une étape) ou dans un symétrique (outil n° 1 : image d'une
	// demi-droite, jugée par `symmetry.ts`) ; ailleurs, réponse forgée
	const rayAllowed = allChecks.some((c) => c.kind === 'symetrique');
	if (!rayAllowed && objects.some((o) => o.kind === 'demidroite')) return { status: 'incorrect' };
	// … ou d'un triangle rectangle coté en cm (PR 4), seul dans la figure (garanti par le parseur)
	const rulerTriangle = allChecks.some(
		(c) => c.kind === 'triangle' && c.lengths.some(isRuledLength)
	);
	// … ou d'un carré / rectangle coté (PR 6), seul dans la figure (garanti par le parseur)
	const rulerPolygon = allChecks.find(isRuledPolygonCheck);
	// … ou d'un rectangle sans équerre, seul dans la figure (garanti par le parseur)
	const diagonalRectangle = allChecks.find(isDiagonalRectangleCheck);
	// … ou d'une médiatrice ou d'un milieu (outil n° 38), si l'auteur l'a mise dans outils:
	const rulerMidpoint =
		usesRulerMidpoint(shapes) && allChecks.some((c) => rulerMidpointOf(c) !== null);
	// … ou de l'image d'un point par une homothétie, sur papier uni (outil n° 71b), si la
	// palette a la règle graduée
	const rulerHomothety =
		usesRulerMidpoint(shapes) &&
		allChecks.some((c) => c.kind === 'point' && homothetyOf(c.expression) !== null);
	if (
		!rulerMidpoint &&
		!rulerHomothety &&
		!segmentLength &&
		!rulerCircle &&
		!rulerTriangle &&
		!rulerPolygon &&
		!diagonalRectangle &&
		objects.some((o) => o.kind === 'regle')
	) {
		return { status: 'incorrect' };
	}
	if (diagonalRectangle) {
		try {
			return judgeDiagonalRectangle(diagonalRectangle, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	if (rulerPolygon) {
		try {
			return judgeRuledPolygon(rulerPolygon, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	if (segmentLength) {
		try {
			return judgeSegmentLength(segmentLength, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Reports bout à bout (outil n° 83) : seul dans la figure (garanti par le parseur) ; une
	// règle graduée y est déjà une réponse forgée (ci-dessus), le juge refuse le reste
	const segmentSum = allChecks.find((c) => c.kind === 'segment_somme');
	if (segmentSum) {
		try {
			return judgeSegmentSum(segmentSum, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Angle à construire (lot 5) : seul dans la figure (garanti par le parseur)
	if (angle) {
		try {
			return judgeAngle(angle, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}

	// Région à colorier (outil n° 82) : seule dans la figure (garanti par le parseur)
	if (regionCheck) {
		try {
			return judgeRegion(regionCheck, expected, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Arcs de cercle (outil n° 84) : seuls dans la figure (garanti par le parseur)
	const arcChecks = allChecks.filter(isArcCheck);
	if (arcChecks.length > 0) {
		try {
			return judgeArcs(arcChecks, points, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const pointChecks = allChecks.filter(isPointCheck);
	if (pointChecks.length > 0) {
		try {
			return judgePoints(pointChecks, expected, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Droites à construire (lot 3) : seules dans la figure (garanti par le parseur)
	const lineChecks = allChecks.filter(isLineCheck);
	if (lineChecks.length > 0) {
		try {
			return judgeLines(lineChecks, expected, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Cercles à construire (lot 3b) : seuls dans la figure (garanti par le parseur)
	const circleChecks = allChecks.filter(isCircleCheck);
	if (circleChecks.length > 0) {
		try {
			return judgeCircles(circleChecks, expected, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Triangle à construire (lot 4) : seul dans la figure (garanti par le parseur)
	const triangle = allChecks.find((c) => c.kind === 'triangle');
	if (triangle) {
		try {
			return isCopyCheck(triangle)
				? judgeCopy(triangle, points, shapes, objects)
				: judgeTriangle(triangle, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Outil n° 1 (§ 1b) : la translation, au segment seul (sur quadrillage, garanti par le
	// parseur) ; tout autre trait : réponse forgée
	const translation = allChecks.find((c) => c.kind === 'translation');
	if (translation) {
		if (objects.some((o) => o.kind !== 'segment')) return { status: 'incorrect' };
		try {
			return judgeSymmetry(translation, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const symmetry = allChecks.find((c) => c.kind === 'symetrique');
	if (symmetry) {
		// Papier uni (lot 2b) : droites de la règle et de l'équerre, cercles du compas = construction
		// (ou images, outil n° 1) ; Report (revue du lot 4) : construction aussi, si l'auteur l'a
		// mis dans la palette ; demi-droite : image (outil n° 1)
		const traced = objects.filter(
			(o) =>
				o.kind === 'segment' ||
				o.kind === 'droite' ||
				o.kind === 'demidroite' ||
				o.kind === 'cercle' ||
				o.kind === 'report'
		);
		// Un point placé sans outil point : réponse forgée
		if (traced.length !== objects.length) return { status: 'incorrect' };
		try {
			return judgeSymmetry(symmetry, points, shapes, objects);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	// Un point ou un cercle sans leur outil : réponse forgée
	const lines = objects.filter(isDrawnLine);
	if (lines.length !== objects.length) return { status: 'incorrect' };

	// Pavé en perspective (outil n° 102) : seul dans la figure (garanti par le parseur) ;
	// sommets écrits sur la figure → les messages les nomment
	const pave = allChecks.find((c) => c.kind === 'pave');
	if (pave) {
		const named = !shapes || pave.points.every((name) => shapes.visiblePoints.has(name));
		try {
			return judgePave(pave, points, lines, named);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const polygon = allChecks.find(isPolygonCheck);
	if (polygon) {
		try {
			return judgePolygon(polygon, points, lines);
		} catch (error) {
			throw asAuthorError(error);
		}
	}
	const checks = allChecks.filter((c): c is DroiteParCheck => c.kind === 'droite_par');
	if (lines.some((l) => l.kind !== 'droite')) return { status: 'incorrect' };

	const unused = [...lines];
	for (const check of checks) {
		const index = unused.findIndex((l) => satisfies(l, check, points));
		if (index === -1) {
			const others = checks.filter((other) => other !== check);
			return { status: 'incorrect', feedback: droiteParFeedback(check, unused, others, points) };
		}
		unused.splice(index, 1);
	}
	if (unused.length > 0) return { status: 'incorrect', feedback: EXTRA_LINE_FEEDBACK };
	return { status: 'correct' };
}

/**
 * Outil n° 97 : le triangle d'abord, jugé comme seul (ses messages) ; faux, son verdict
 * (les mesures ne sont pas jugées) ; juste, chaque mesure dans l'ordre, sur le C de
 * l'élève. Les règles et repères posés pour mesurer ne sont pas notés : ceux d'un outil
 * que le triangle n'a pas sont retirés avant de juger le triangle.
 */
function judgeTriangleWithMeasures(
	triangle: TriangleCheck,
	measures: readonly FigureMeasureCheck[],
	points: ReadonlyMap<string, Position>,
	answer: string,
	shapes: FigureShapes | undefined,
	expected: ExpectedPoints | undefined,
	source: string | undefined
): ConstructionVerdict {
	if (answer.trim() === '') return { status: 'empty' };
	const split = splitMeasuredAnswers(answer, measures.length);
	const drawn = split ? parseConstructionAnswer(split.drawn) : null;
	if (!split || !drawn) return { status: 'incorrect' };
	const own = triangleTools(triangle, Boolean(shapes?.grid));
	const kept = drawn.filter(
		(o) =>
			!(o.kind === 'regle' && !own.includes('regle')) &&
			!(o.kind === 'repere' && !own.includes('rapporteur'))
	);
	const verdict = judgeConstruction(
		[triangle],
		points,
		serializeConstructionAnswer(kept),
		shapes,
		expected,
		source
	);
	if (verdict.status === 'empty') {
		const [a, b, c] = triangle.points;
		return { status: 'incorrect', feedback: missingSidesFeedback(a, b, c) };
	}
	if (verdict.status !== 'correct') return verdict;
	try {
		return judgeTriangleMeasures(triangle, measures, points, shapes, kept, split.measures);
	} catch (error) {
		throw asAuthorError(error);
	}
}
