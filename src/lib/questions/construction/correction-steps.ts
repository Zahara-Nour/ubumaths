/**
 * Correction d'une figure à compléter : ce qu'elle dessine, écran et PDF
 * =====================================================================
 *
 * La figure entière, ou chaque étape d'une figure composée (outil n° 45), avec ses
 * points ; les points à placer ; les noms du fond d'un pavé (outil n° 102). Lu par
 * l'écran (`FigureACompleterView`, après Valider ou en correction) et par le corrigé
 * PDF d'une série d'automatismes (`figure-correction-typst.ts`, outil 112) : les deux
 * montrent la même construction.
 *
 * Les positions viennent du registre (`positions.ts`) : l'appelant a inscrit le
 * calcul (`positions-setup.ts`), et passe les points et traits de SA scène.
 *
 * @module questions/construction/correction-steps
 */

import type { ConstructionCheck, ConstructionSpec } from '#lib/ubumark/types/construction.ts';
import { isCompositeFigure } from '#lib/ubumark/types/construction.ts';
import { compositeSteps, type CompositeStep } from './composite';
import type { DrawnObject } from './answer';
import type { Position } from './judge';
import { paveBackLabels } from './pave';
import type { ExpectedPoints, PointSolution } from './point';
import { constructionExpected, constructionPositions, constructionShapes } from './positions';
import { solutionLines, solutionPoints } from './drawing';
import { regularSolution } from './regular';
import type { FigureShapes } from './symmetry';

/** Ce que dessine la correction : la figure entière, ou une étape d'une figure composée */
export interface CorrectionStep {
	checks: ConstructionCheck[];
	points: ReadonlyMap<string, Position>;
	shapes: FigureShapes;
	expected: ExpectedPoints | undefined;
	/** Épure : les traits de l'auteur, dessinés à la place de la construction ordinaire */
	epure?: readonly DrawnObject[];
}

/** La figure de la correction : ce qu'en lit chaque appelant */
export interface CorrectionFigure {
	/** Texte du bloc (entre les clôtures) */
	source: string;
	construction: ConstructionSpec;
	/** Quadrillage (`grille:`) : les points à placer vont aux nœuds */
	grid: boolean;
}

/**
 * Figure composée (outil n° 45) : les étapes de la correction, chacune avec ses points
 * (ceux construits aux étapes d'avant, du côté où l'élève a tracé) ; null sinon, ou si
 * la figure ne se construit pas (la garde de l'auteur l'aurait refusée)
 */
export function compositeCorrectionOf(
	figure: CorrectionFigure,
	drawn: readonly DrawnObject[]
): CompositeStep[] | null {
	const { checks } = figure.construction;
	if (!isCompositeFigure(checks)) return null;
	try {
		return compositeSteps(checks, figure.source, figure.construction.tools, drawn);
	} catch (error) {
		console.error('Figure composée : correction impossible', error);
		return null;
	}
}

/** Droites et points attendus (droite à construire, lot 3) ; rien si la figure ne se construit pas */
export function expectedOf(source: string): ExpectedPoints | undefined {
	try {
		return constructionExpected(source);
	} catch {
		return undefined;
	}
}

/** Épure (chantier `epures-achras`) : la solution de l'auteur ; null sinon, ou si elle ne se calcule pas */
function epureSolutionOf(figure: CorrectionFigure): readonly DrawnObject[] | null {
	if (!figure.construction.epure) return null;
	try {
		const shapes = constructionShapes(figure.source);
		const { epure } = shapes;
		if (!epure || epure.error) return null;
		// Polygone régulier (lot 3) : ses côtés sont la réponse, dessinée à part
		const regular = figure.construction.checks.find((c) => c.kind === 'regulier');
		if (regular) {
			const sides = regularSolution(regular, constructionPositions(figure.source), shapes);
			return epure.solution.filter((o) => !sides.some((side) => side === o));
		}
		// Triangle : C peut être de l'autre côté de (AB) que celui de l'auteur ; ses côtés sont
		// la réponse, dessinée à part (sinon deux triangles) ; les cercles valent des deux côtés
		return figure.construction.checks.some((c) => c.kind === 'triangle')
			? epure.solution.filter((o) => o.kind !== 'segment')
			: epure.solution;
	} catch {
		return null;
	}
}

/**
 * Les étapes de la correction ; `allPoints`, `shapes` : ceux de la scène de l'appelant
 * (figure entière)
 */
export function correctionSteps(
	figure: CorrectionFigure,
	composite: readonly CompositeStep[] | null,
	allPoints: ReadonlyMap<string, Position>,
	shapes: FigureShapes
): CorrectionStep[] {
	if (composite) {
		return composite.map((step) => ({
			checks: [step.check],
			points: step.points,
			shapes: step.shapes,
			expected: step.expected
		}));
	}
	const epure = epureSolutionOf(figure);
	// Polygone régulier (lot 3) : ses côtés se lisent dans la solution, absente de la scène
	const regular = epure && figure.construction.checks.some((c) => c.kind === 'regulier');
	return [
		{
			checks: figure.construction.checks,
			points: allPoints,
			shapes: regular ? { ...shapes, epure: constructionShapes(figure.source).epure } : shapes,
			expected: expectedOf(figure.source),
			...(epure && { epure })
		}
	];
}

/**
 * Épure : les points que le texte de la correction cite (`nommer:`, V366). Le sommet d'un
 * triangle à construire va sur le triangle dessiné, du côté où l'élève a tracé (`drawn`)
 */
function epureNamedPoints(
	figure: CorrectionFigure,
	drawn: readonly DrawnObject[]
): PointSolution[] {
	if (!figure.construction.epure?.named.length) return [];
	try {
		const shapes = constructionShapes(figure.source);
		if (!shapes.epure || shapes.epure.error) return [];
		const { checks } = figure.construction;
		const triangle = checks.find((c) => c.kind === 'triangle');
		return shapes.epure.named.flatMap(({ name, at }): PointSolution[] => {
			const apex = triangle?.points.includes(name) && triangleApex(figure, triangle, shapes, drawn);
			const position = apex || at;
			return position ? [{ name, at: position, step: true }] : [];
		});
	} catch {
		return [];
	}
}

/** Le bout commun des deux côtés à tracer d'un triangle ; null s'il en manque un */
function triangleApex(
	figure: CorrectionFigure,
	triangle: ConstructionCheck,
	shapes: FigureShapes,
	drawn: readonly DrawnObject[]
): Position | null {
	const points = constructionPositions(figure.source);
	const [first, second] = solutionLines([triangle], points, drawn, shapes);
	if (!first || !second) return null;
	const ends = (l: typeof first): Position[] => [
		{ x: l.x1, y: l.y1 },
		{ x: l.x2, y: l.y2 }
	];
	const others = ends(second);
	return (
		ends(first).find((p) => others.some((q) => Math.hypot(p.x - q.x, p.y - q.y) < 1e-6)) ?? null
	);
}

/**
 * Points nommés d'une épure, et points à placer, montrés à la correction (calculés à part :
 * jamais aimantés) ; `drawn` : les traits de l'élève
 */
export function correctionPoints(
	figure: CorrectionFigure,
	composite: readonly CompositeStep[] | null,
	drawn: readonly DrawnObject[] = []
): PointSolution[] {
	const answers = pointsToPlace(figure, composite);
	// Brouillon qui nomme sa réponse (refusé à la vérification) : jamais deux fois le même nom
	const named = epureNamedPoints(figure, drawn).filter(
		({ name }) => !answers.some((a) => a.name === name)
	);
	return [...named, ...answers];
}

function pointsToPlace(
	figure: CorrectionFigure,
	composite: readonly CompositeStep[] | null
): PointSolution[] {
	const { checks } = figure.construction;
	if (!checks.some((c) => c.kind === 'point' || c.kind === 'point_sur')) return [];
	if (composite) {
		return composite.flatMap((step): PointSolution[] => {
			const { check } = step;
			if (check.kind === 'point') {
				return solutionPoints([check], step.expected, step.points, { grid: figure.grid });
			}
			// Outil n° 85 : un nœud qui remplit la condition (`compositeSteps`)
			const at = check.kind === 'point_sur' ? step.expected.positions.get(check.name) : undefined;
			return at && check.kind === 'point_sur' ? [{ name: check.name, at }] : [];
		});
	}
	try {
		return solutionPoints(
			checks,
			constructionExpected(figure.source),
			constructionPositions(figure.source),
			{ grid: figure.grid }
		);
	} catch {
		// Figure qui ne se construit pas : l'erreur est celle de la figure
		return [];
	}
}

/** Outil n° 102 : les noms des sommets du fond (F, G, H), écrits à la correction */
export function correctionPaveLabels(figure: CorrectionFigure): { name: string; at: Position }[] {
	const check = figure.construction.checks.find((c) => c.kind === 'pave');
	if (!check) return [];
	try {
		return paveBackLabels(check, constructionPositions(figure.source));
	} catch {
		return [];
	}
}
