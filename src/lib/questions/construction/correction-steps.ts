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
import { solutionPoints } from './drawing';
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
		const epure = constructionShapes(figure.source).epure;
		if (!epure || epure.error) return null;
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
	return [
		{
			checks: figure.construction.checks,
			points: allPoints,
			shapes,
			expected: expectedOf(figure.source),
			...(epure && { epure })
		}
	];
}

/** Points à placer, montrés à la correction (calculés à part : jamais aimantés) */
export function correctionPoints(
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
