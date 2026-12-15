/**
 * Figure composée : plusieurs constructions dans une même figure (outil n° 45)
 * ===========================================================================
 *
 * Chantier `outil-equerre-uni`, phase 0 validée par David le 2026-11-28
 * (`docs/wip/outil-equerre-uni-progress.md` § 3). Plusieurs `verifier:` de familles
 * différentes (`isCompositeFigure`) font un programme de construction : chaque ligne
 * est une étape, jugée dans l'ordre par son juge habituel, comme si elle était seule
 * dans la figure, avec les outils de `outils:` qui lui servent.
 *
 * Points construits : une étape juste nomme ses points — le bout B de
 * `segment AB = 6 cm`, les sommets C et D du carré coté, le point placé. Ils sont
 * ajoutés à la figure de l'étape suivante (`B = point(x, y)`) : aux positions de
 * l'élève pour le juger, à celles de la correction pour la garde de l'auteur et le
 * dessin de la correction.
 *
 * Outil n° 85 (chantier `outil-demi-droite`) : la droite `droite_par A ; B`, la demi-droite
 * `demidroite [CD)` et le point sous condition `point F sur (AB) hors de [AB]` (`ray.ts`) ;
 * une figure composée faite de traits droits et de points se prend sur quadrillage.
 *
 * Outil n° 99 (chantier `outil-figure-composee-plus`) : la droite à construire
 * `droite m = mediatrice(A, B)` est une étape ; `point O = intersection(m, m')` reprend les
 * droites des étapes d'avant par leur nom (remplacé par leur expression, `resolveNamedLines`).
 * Une droite d'une autre étape n'est pas l'essai de celle-ci (`others` de `judgeLines`).
 *
 * Outil n° 98 (même chantier) : le triangle à construire `triangle ABC : …` est une étape ;
 * son sommet C, celui de l'élève (d'un côté de (AB) ou de l'autre), est un point construit
 * (`triangleSolution` du côté de ses segments). La garde de l'auteur vérifie les étapes
 * d'après pour CHAQUE C possible (`triangleVertices`).
 *
 * Verdict : celui de la PREMIÈRE étape fausse, « Étape n : … » (décision 3). Chaque
 * juge ne reçoit que les objets qu'il sait lire ; les traits des autres étapes ne sont
 * ni « de trop » ni « forgés ». Forgé : un objet dont l'outil n'est pas dans `outils:`.
 *
 * @module questions/construction/composite
 */

import {
	centeredCircleOf,
	compositeFamilyOf,
	compositeStepPalette,
	compositeStepTools,
	bissectriceOf,
	constructedLinesIntersectionOf,
	isRuledPolygonCheck,
	resolveNamedLines,
	rulerMidpointOf,
	type ConstructionCheck,
	type ConstructionTool,
	type SegmentThroughCheck
} from '#lib/ubumark/types/construction.ts';
import { isDrawnLine, parseConstructionAnswer, type DrawnLine, type DrawnObject } from './answer';
import { judgeCircles } from './circle';
import { isInFrame } from './instruments';
import { isOnLine, judgeLines } from './line';
import {
	ConstructionAuthorError,
	asAuthorError,
	assertConstructionChecks,
	judgeDroitePar,
	type ConstructionVerdict,
	type Position
} from './judge';
import {
	POINT_EXTRA_FEEDBACK,
	assertPoints,
	judgePoints,
	type SimpleCorrectionLine,
	type ExpectedPoints
} from './point';
import { coveringPiece, mergeSegments, tolerance } from './polygon';
import { constructionExpected, constructionPositions, constructionShapes } from './positions';
import { judgeRuledPolygon, ruledPolygonCorners, ruledPolygonSolution } from './ruled-polygon';
import { judgeSegmentLength, segmentLengthEnd, segmentLengthSolution } from './segment-length';
import type { FigureShapes } from './symmetry';
import {
	judgeTriangle,
	severalTrianglesFeedback,
	triangleSolution,
	triangleVertices
} from './triangle';
import {
	assertStraightIntersection,
	judgePointOn,
	judgeRay,
	pointOnPick,
	pointOnSolution
} from './ray';

export const segmentThroughMissingFeedback = (points: readonly string[]) =>
	`Trace le segment [${points.join('')}].`;

/** « Étape 2 : … » */
export const stepFeedback = (index: number, feedback: string) => `Étape ${index + 1} : ${feedback}`;

/** Les objets que trace chaque outil */
const TOOL_OBJECTS: Record<ConstructionTool, readonly DrawnObject['kind'][]> = {
	droite: ['droite'],
	equerre: ['droite'],
	segment: ['segment'],
	point: ['point'],
	compas: ['cercle'],
	report: ['report'],
	rapporteur: ['repere'],
	regle: ['regle'],
	// Outil n° 82 : une région à colorier n'entre pas dans une figure composée (parseur)
	colorier: ['colorier'],
	// Outil n° 86 : rien de tracé (codes et noms posés, `codes.ts`)
	noms: [],
	codes: [],
	demidroite: ['demidroite']
};

/** Une étape, avec la figure où elle se juge (points construits avant elle compris) */
export interface CompositeStep {
	check: ConstructionCheck;
	/** Rang de l'étape (0 = la première) */
	index: number;
	/** Le bloc de l'étape : sa seule vérification, ses outils, les points construits avant */
	source: string;
	points: ReadonlyMap<string, Position>;
	shapes: FigureShapes;
	expected: ExpectedPoints;
	/**
	 * Outil n° 99 : un point qui coupe deux droites d'étapes d'avant (`intersection(m, m')`, ou
	 * leurs expressions écrites en entier) ; ces droites sont gardées à leur étape
	 */
	stepLines: boolean;
}

/** Un nombre écrit pour le langage des figures (sans notation exponentielle) */
function numberText(value: number): string {
	const rounded = Number(value.toFixed(9));
	return Object.is(rounded, -0) ? '0' : String(rounded);
}

/**
 * Le bloc d'une étape : l'en-tête sans les autres `verifier:`, `outils:` réduit aux
 * outils de l'étape, et les points construits avant elle ajoutés à la fin de la figure
 */
export function stepSource(
	source: string,
	check: ConstructionCheck,
	tools: readonly ConstructionTool[],
	built: readonly [string, Position][],
	checkLine?: string
): string {
	const lines = source.split('\n');
	const separator = lines.findIndex((l) => /^\s*---\s*$/.test(l));
	const headerEnd = separator === -1 ? lines.length : separator;
	const header = lines.slice(0, headerEnd).flatMap((line, i) => {
		if (/^\s*(verifier|vérifier)\s*:/i.test(line)) {
			return i === check.line - 1 ? [checkLine ?? line] : [];
		}
		if (/^\s*outils\s*:/i.test(line)) return [`outils: ${tools.join(', ')}`];
		return [line];
	});
	const body = lines.slice(headerEnd);
	const points = built.map(
		([name, p]) => `${name} = point(${numberText(p.x)}, ${numberText(p.y)})`
	);
	return [...header, ...body, ...points].join('\n');
}

/** Les droites à construire des étapes d'avant : nom → expression (outil n° 99) */
function linesBefore(checks: readonly ConstructionCheck[], index: number): Map<string, string> {
	return new Map(
		checks.slice(0, index).flatMap((c) => (c.kind === 'droite' ? [[c.name, c.expression]] : []))
	);
}

/**
 * L'étape avec les droites des étapes d'avant reprises par leur expression :
 * `point O = intersection(m, m')` → `intersection(mediatrice(A, B), mediatrice(A, C))`
 */
function resolvedCheck(
	check: ConstructionCheck,
	lines: ReadonlyMap<string, string>
): ConstructionCheck {
	if (check.kind !== 'point') return check;
	const expression = resolveNamedLines(check.expression, lines);
	return expression === check.expression ? check : { ...check, expression };
}

function stepAt(
	source: string,
	written: ConstructionCheck,
	index: number,
	tools: readonly ConstructionTool[],
	built: readonly [string, Position][],
	lines: ReadonlyMap<string, string> = new Map()
): CompositeStep {
	const check = resolvedCheck(written, lines);
	const checkLine =
		check !== written && check.kind === 'point'
			? `verifier: point ${check.name} = ${check.expression}`
			: undefined;
	const own = stepSource(source, check, compositeStepTools(check, tools), built, checkLine);
	const crossed = check.kind === 'point' ? constructedLinesIntersectionOf(check.expression) : null;
	const before = [...lines.values()].map((e) => e.replace(/\s+/g, ''));
	return {
		check,
		index,
		source: own,
		points: constructionPositions(own),
		shapes: constructionShapes(own),
		expected: constructionExpected(own),
		stepLines: crossed !== null && crossed.every((e) => before.includes(e.replace(/\s+/g, '')))
	};
}

/** p est-il un des points connus (de la figure, ou construit à une étape d'avant) ? */
function isKnown(p: Position, known: ReadonlyMap<string, Position>): boolean {
	return [...known.values()].some((q) => Math.hypot(p.x - q.x, p.y - q.y) <= tolerance(p, q));
}

/** Les objets qu'un juge sait lire (les autres sont ceux d'autres étapes) */
function objectsFor(
	check: ConstructionCheck,
	objects: readonly DrawnObject[],
	known: ReadonlyMap<string, Position>
): DrawnObject[] {
	const keep = (...kinds: DrawnObject['kind'][]) => objects.filter((o) => kinds.includes(o.kind));
	if (check.kind === 'segment') {
		// Un segment qui joint deux points connus est celui d'une étape `segment [AC]` (revue) :
		// ce n'est pas un essai de [AB], dont B n'est pas encore construit
		return keep('segment', 'regle').filter(
			(o) =>
				o.kind !== 'segment' ||
				!(isKnown({ x: o.x1, y: o.y1 }, known) && isKnown({ x: o.x2, y: o.y2 }, known))
		);
	}
	if (check.kind === 'segment_par') return keep('segment');
	// Outil n° 85 : la droite (AB) ; la demi-droite, avec les droites et segments qui la
	// ratent (leurs messages) ; le point sous condition, les points seuls
	if (check.kind === 'droite_par') return keep('droite');
	if (check.kind === 'demidroite_par') return keep('demidroite', 'droite', 'segment');
	if (check.kind === 'point_sur') return keep('point');
	if (isRuledPolygonCheck(check)) return keep('segment', 'droite', 'regle');
	// Outil n° 98 : les traits des outils du triangle seul (son juge refuse les autres, réponse
	// forgée) ; les cercles et droites des étapes d'après sont des traits de construction
	if (check.kind === 'triangle') {
		return keep(...compositeStepPalette(check).flatMap((t) => TOOL_OBJECTS[t]));
	}
	// Outil n° 99 : les traits de la droite seule (le repère pour une bissectrice, la règle et
	// le milieu marqué pour une médiatrice à la règle graduée)
	if (check.kind === 'droite') {
		const withRuler = rulerMidpointOf(check) !== null && objects.some((o) => o.kind === 'regle');
		return objects.filter(
			(o) =>
				o.kind === 'droite' ||
				o.kind === 'cercle' ||
				o.kind === 'report' ||
				(o.kind === 'repere' && bissectriceOf(check.expression) !== null) ||
				(withRuler && (o.kind === 'regle' || o.kind === 'point'))
		);
	}
	if (check.kind === 'cercle') {
		return centeredCircleOf(check.expression)?.kind === 'longueur'
			? keep('cercle', 'regle')
			: keep('droite', 'cercle', 'report');
	}
	// Point : tous les traits construisent (croisements) ; la règle pour un milieu marqué
	return objects.filter(
		(o) => o.kind !== 'repere' && (o.kind !== 'regle' || rulerMidpointOf(check) !== null)
	);
}

/** `segment [AC]` : un segment tracé (ou des segments bout à bout) joint A et C */
function judgeSegmentThrough(
	check: SegmentThroughCheck,
	points: ReadonlyMap<string, Position>,
	objects: readonly DrawnObject[]
): ConstructionVerdict {
	const [a, c] = check.points.map((name) => points.get(name));
	if (!a || !c) {
		throw new ConstructionAuthorError(
			`segment [${check.points.join('')}] : un des points n’existe pas dans la figure`
		);
	}
	const drawn = objects
		.filter((o): o is DrawnLine => o.kind === 'segment')
		.map((s) => ({ a: { x: s.x1, y: s.y1 }, b: { x: s.x2, y: s.y2 } }));
	const eps = tolerance(a, c);
	const covered = coveringPiece({ a, b: c }, mergeSegments(drawn, eps), eps) !== null;
	return covered
		? { status: 'correct' }
		: { status: 'incorrect', feedback: segmentThroughMissingFeedback(check.points) };
}

/**
 * Verdict d'une étape, sur les objets que son juge sait lire ; `built` : les points construits
 * aux étapes d'avant (un point sous condition n'en reprend aucun)
 */
function judgeStep(
	step: CompositeStep,
	objects: readonly DrawnObject[],
	built: readonly [string, Position][],
	others: readonly SimpleCorrectionLine[] = []
): ConstructionVerdict {
	const { check, points, shapes, expected } = step;
	const own = objectsFor(check, objects, points);
	try {
		if (check.kind === 'segment') return judgeSegmentLength(check, points, shapes, own);
		if (check.kind === 'segment_par') return judgeSegmentThrough(check, points, own);
		if (check.kind === 'droite_par') return judgeDroitePar(check, points, own.filter(isDrawnLine));
		if (check.kind === 'droite') {
			return judgeLines([check], expected, points, shapes, own, { others });
		}
		if (check.kind === 'demidroite_par') return judgeRay(check, points, own);
		if (check.kind === 'point_sur') {
			return judgePointOn(
				check,
				points,
				own,
				built.map(([, p]) => p)
			);
		}
		if (isRuledPolygonCheck(check)) {
			return judgeRuledPolygon(check, points, shapes, own, { composite: true });
		}
		if (check.kind === 'triangle') {
			const verdict = judgeTriangle(check, points, shapes, own);
			// Revue : deux triangles tracés (un de chaque côté de (AB)) ; les étapes d'après ne
			// sauraient pas lequel reprendre
			if (verdict.status === 'correct' && drawnVertices(step, own).length > 1) {
				return { status: 'incorrect', feedback: severalTrianglesFeedback(...check.points) };
			}
			return verdict;
		}
		if (check.kind === 'cercle') {
			return judgeCircles([check], expected, points, shapes, own, { composite: true });
		}
		if (check.kind === 'point') {
			return judgePoints([check], expected, points, shapes, own, { composite: true });
		}
	} catch (error) {
		throw asAuthorError(error);
	}
	throw new ConstructionAuthorError(
		`${check.kind} ne se mêle pas à une figure composée (garanti par le parseur)`
	);
}

/** Les points qu'une étape juste construit, d'après la figure de l'ÉLÈVE */
function drawnPoints(
	step: CompositeStep,
	objects: readonly DrawnObject[],
	built: readonly [string, Position][]
): [string, Position][] {
	const { check, points, shapes, expected } = step;
	const own = objectsFor(check, objects, points);
	if (check.kind === 'point_sur') {
		const at = pointOnPick(
			check,
			points,
			own,
			built.map(([, p]) => p)
		);
		return at ? [[check.name, at]] : [];
	}
	if (check.kind === 'segment') {
		const end = segmentLengthEnd(check, points, shapes, own);
		return end ? [[check.end, end]] : [];
	}
	if (isRuledPolygonCheck(check)) {
		const corners = ruledPolygonCorners(check, points, shapes, own);
		return corners
			? [
					[check.points[2], corners.c],
					[check.points[3], corners.d]
				]
			: [];
	}
	if (check.kind === 'triangle') {
		// Revue : le C dont l'élève a tracé [AC] et [BC] (un essai laissé vers l'autre C ne compte pas)
		const [c] = drawnVertices(step, own);
		return c ? [[check.points[2], c]] : triangleVertex(step, own);
	}
	if (check.kind === 'point') {
		const at = expected.positions.get(check.name);
		return at ? [[check.name, at]] : [];
	}
	return [];
}

/** Outil n° 98 : les C possibles où l'élève a tracé [AC] et [BC] (un segment de chaque sommet) */
function drawnVertices(step: CompositeStep, drawn: readonly DrawnObject[]): Position[] {
	const { check, points, shapes } = step;
	if (check.kind !== 'triangle') return [];
	const [a, b] = check.points.slice(0, 2).map((name) => points.get(name));
	if (!a || !b) return [];
	const segments = drawn.filter((o): o is DrawnLine => o.kind === 'segment');
	const near = (p: Position, q: Position) => Math.hypot(p.x - q.x, p.y - q.y) <= tolerance(p, q);
	const joins = (p: Position, c: Position) =>
		segments.some((s) => {
			const [u, v] = [
				{ x: s.x1, y: s.y1 },
				{ x: s.x2, y: s.y2 }
			];
			return (near(u, p) && near(v, c)) || (near(u, c) && near(v, p));
		});
	return triangleVertices(check, points, shapes).filter((c) => joins(a, c) && joins(b, c));
}

/**
 * Outil n° 98 : le C du triangle, le C possible le plus proche des bouts des segments de
 * `drawn` (l'élève : son C, son triangle étant juste ; sans tracé, le plus haut)
 */
function triangleVertex(step: CompositeStep, drawn: readonly DrawnObject[]): [string, Position][] {
	const { check, points, shapes } = step;
	if (check.kind !== 'triangle') return [];
	const [, bc] = triangleSolution(check, points, shapes, drawn);
	return bc ? [[check.points[2], { x: bc.x2, y: bc.y2 }]] : [];
}

/**
 * Les points qu'une étape construit dans la CORRECTION (la figure juste, du côté où
 * l'élève a tracé : `drawn`) ; garde de l'auteur et dessin de la correction
 */
function solutionPoints(step: CompositeStep, drawn: readonly DrawnObject[]): [string, Position][] {
	const { check, points, shapes, expected } = step;
	if (check.kind === 'point_sur') return [[check.name, pointOnSolution(check, points, shapes)]];
	if (check.kind === 'segment') {
		const [line] = segmentLengthSolution(check, points, shapes, drawn);
		return line ? [[check.end, { x: line.x2, y: line.y2 }]] : [];
	}
	if (isRuledPolygonCheck(check)) {
		const [bc, cd] = ruledPolygonSolution(check, points, shapes, drawn);
		if (!bc || !cd) return [];
		return [
			[check.points[2], { x: bc.x2, y: bc.y2 }],
			[check.points[3], { x: cd.x2, y: cd.y2 }]
		];
	}
	if (check.kind === 'triangle') return triangleVertex(step, drawn);
	if (check.kind === 'point') {
		const at = expected.positions.get(check.name);
		return at ? [[check.name, at]] : [];
	}
	return [];
}

/**
 * Les étapes de la correction, chacune avec sa figure (points de la correction des
 * étapes d'avant) ; `drawn` : la figure de l'élève, pour prendre son côté
 */
export function compositeSteps(
	checks: readonly ConstructionCheck[],
	source: string,
	tools: readonly ConstructionTool[],
	drawn: readonly DrawnObject[] = []
): CompositeStep[] {
	const built: [string, Position][] = [];
	return checks.map((check, index) => {
		const step = stepAt(source, check, index, tools, built, linesBefore(checks, index));
		const own = solutionPoints(step, drawn);
		built.push(...own);
		// Outil n° 85 : le point sous condition de la correction, avec les points attendus
		if (check.kind !== 'point_sur') return step;
		const positions = new Map([...step.expected.positions, ...own]);
		return { ...step, expected: { ...step.expected, positions } };
	});
}

const isOnGrid = (value: number, step: number, eps: number) =>
	Math.abs(value / step - Math.round(value / step)) * step <= eps;

/**
 * Revue : sur quadrillage, les touchers vont aux nœuds ; les points d'un trait droit à tracer
 * sont dans la fenêtre et sur un nœud, sinon l'élève ne peut pas les atteindre
 */
function assertReachable(text: string, names: readonly string[], step: CompositeStep): void {
	const { grid, window } = step.shapes;
	if (!grid) return;
	for (const name of names) {
		const at = step.points.get(name);
		if (!at) continue;
		if (window && !isInFrame(at, window)) {
			throw new ConstructionAuthorError(
				`${text} : ${name} est hors de la fenêtre (l’élève ne peut pas l’atteindre)`
			);
		}
		const eps = tolerance(at);
		if (!(isOnGrid(at.x, grid.x, eps) && isOnGrid(at.y, grid.y, eps))) {
			throw new ConstructionAuthorError(
				`${text} : ${name} n’est pas sur un nœud du quadrillage (l’élève ne peut pas l’atteindre)`
			);
		}
	}
}

/** Garde de l'auteur : chaque étape, sur la figure de la correction ; « Étape n : … » */
export function assertComposite(
	checks: readonly ConstructionCheck[],
	source: string,
	tools: readonly ConstructionTool[]
): void {
	assertStepsFrom(checks, source, tools, 0, [], []);
}

/**
 * Garde de l'auteur à partir de l'étape `start` ; après un triangle (outil n° 98), les étapes
 * d'après pour chacun des C possibles (l'élève peut construire l'un ou l'autre)
 */
function assertStepsFrom(
	checks: readonly ConstructionCheck[],
	source: string,
	tools: readonly ConstructionTool[],
	start: number,
	built: [string, Position][],
	lines: { name: string; line: SimpleCorrectionLine }[]
): void {
	for (const [index, written] of checks.entries()) {
		if (index < start) continue;
		const step = stepAt(source, written, index, tools, built, linesBefore(checks, index));
		const { check } = step;
		try {
			if (
				check.kind === 'segment_par' ||
				check.kind === 'demidroite_par' ||
				check.kind === 'droite_par'
			) {
				const text =
					check.kind === 'segment_par'
						? `segment [${check.points.join('')}]`
						: check.kind === 'demidroite_par'
							? `demidroite [${check.points.join('')})`
							: `droite_par ${check.points.join(' ; ')}`;
				if (check.kind !== 'droite_par') {
					const missing = check.points.find((name) => !step.points.has(name));
					if (missing) {
						throw new ConstructionAuthorError(
							`${text} : le point ${missing} n’existe pas (ni dans la figure, ni construit à une étape d’avant)`
						);
					}
				}
				assertReachable(text, check.points, step);
				if (check.kind === 'droite_par') {
					assertConstructionChecks([check], step.points, step.shapes, step.expected);
				}
			} else if (check.kind === 'point_sur') {
				if (step.points.has(check.name)) {
					throw new ConstructionAuthorError(
						`point ${check.name} sur … : le point ${check.name} existe déjà dans la figure`
					);
				}
				// Un nœud qui remplit la condition (sinon : erreur d'auteur), `solutionPoints` ci-dessous
				pointOnSolution(check, step.points, step.shapes);
			} else if (check.kind === 'point' && step.stepLines) {
				// Outil n° 99 : le croisement de deux droites d'étapes d'avant (gardées à leur étape)
				assertPoints([check], step.expected, step.points, step.shapes, { stepLines: true });
			} else {
				assertConstructionChecks([check], step.points, step.shapes, step.expected);
				// Outil n° 99 : deux étapes pour la même droite
				const line = check.kind === 'droite' ? step.expected.lines?.get(check.name) : undefined;
				if (check.kind === 'droite' && line) {
					const twin = lines.find((o) => isOnLine(line.a, o.line) && isOnLine(line.b, o.line));
					if (twin) {
						throw new ConstructionAuthorError(
							`les droites ${twin.name} et ${check.name} sont la même droite`
						);
					}
					lines.push({ name: check.name, line });
				}
				if (check.kind === 'point') {
					const at = step.expected.positions.get(check.name);
					assertStraightIntersection(check.name, check.expression, at, step.points, source);
				}
			}
		} catch (error) {
			if (error instanceof ConstructionAuthorError) {
				throw new ConstructionAuthorError(stepFeedback(index, error.message));
			}
			throw error;
		}
		if (check.kind === 'triangle' && index < checks.length - 1) {
			const [nameA, nameB, nameC] = check.points;
			for (const c of triangleVertices(check, step.points, step.shapes)) {
				try {
					assertStepsFrom(checks, source, tools, index + 1, [...built, [nameC, c]], [...lines]);
				} catch (error) {
					if (!(error instanceof ConstructionAuthorError)) throw error;
					const a = step.points.get(nameA);
					const b = step.points.get(nameB);
					const side = a && b && (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x) > 0;
					throw new ConstructionAuthorError(
						`${error.message} (avec ${nameC} ${side ? 'à gauche' : 'à droite'} de (${nameA}${nameB}), vu de ${nameA} vers ${nameB} : l’élève peut construire ${nameC} d’un côté ou de l’autre)`
					);
				}
			}
			return;
		}
		built.push(...solutionPoints(step, []));
	}
}

/** Verdict d'une figure composée : la première étape fausse, ou juste */
export function judgeComposite(
	checks: readonly ConstructionCheck[],
	source: string,
	tools: readonly ConstructionTool[],
	answer: string
): ConstructionVerdict {
	const objects = parseConstructionAnswer(answer);
	if (objects === null) return { status: 'incorrect' };
	if (objects.length === 0) return { status: 'empty' };
	// Un objet sans son outil dans outils: : réponse forgée
	const allowed = new Set(tools.flatMap((t) => TOOL_OBJECTS[t]));
	if (objects.some((o) => !allowed.has(o.kind))) return { status: 'incorrect' };
	const built: [string, Position][] = [];
	// Outil n° 99 : les droites attendues de chaque étape droite, du côté où l'élève a tracé (une
	// droite qui en recouvre une n'est pas l'essai d'une autre étape) ; les milieux marqués sur
	// la règle graduée d'une médiatrice (revue) : ni l'essai d'un point, ni un point de trop
	const correction = compositeSteps(checks, source, tools, objects);
	const expectedLines = correction.flatMap((s) => {
		const line = s.check.kind === 'droite' ? s.expected.lines?.get(s.check.name) : undefined;
		return line ? [{ index: s.index, line }] : [];
	});
	const marks = correction.flatMap((s): [string, Position][] => {
		const ends = rulerMidpointOf(s.check);
		if (s.check.kind !== 'droite' || !ends) return [];
		if (!compositeStepTools(s.check, tools).includes('regle')) return [];
		const [a, b] = ends.map((name) => s.points.get(name));
		return a && b ? [[`milieu ${ends.join('')}`, { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 }]] : [];
	});
	const markSet = new Map(marks);
	const notMark = (o: DrawnObject) => o.kind !== 'point' || !isKnown({ x: o.x, y: o.y }, markSet);
	for (const [index, check] of checks.entries()) {
		if (!compositeFamilyOf(check)) return { status: 'incorrect' };
		const step = stepAt(source, check, index, tools, built, linesBefore(checks, index));
		const others = expectedLines.filter((l) => l.index !== index).map((l) => l.line);
		const seen = check.kind === 'droite' ? objects : objects.filter(notMark);
		const verdict = judgeStep(step, seen, built, others);
		if (verdict.status !== 'correct') {
			// Une seule étape (une demi-droite seule, outil n° 85) : pas de « Étape 1 : »
			const feedback =
				verdict.feedback && checks.length > 1
					? stepFeedback(index, verdict.feedback)
					: verdict.feedback;
			return { status: 'incorrect', ...(feedback && { feedback }) };
		}
		built.push(...drawnPoints(step, objects, built));
	}
	// Points en trop (revue) : un point marqué qui n'est ni un point de la figure, ni un point
	// construit (B, C, D, le point d'une étape) ; les autres juges ne les voient pas
	const known = new Map([...constructionPositions(source), ...built, ...marks]);
	const stray = objects.some((o) => o.kind === 'point' && !isKnown({ x: o.x, y: o.y }, known));
	return stray ? { status: 'incorrect', feedback: POINT_EXTRA_FEEDBACK } : { status: 'correct' };
}
