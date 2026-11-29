/**
 * Les étapes « Comment ? » de `.intégrer` et `.dériver` écrites avec les angles
 * tapés : `cos(20°)`, comme la réponse du registre (registre-reference, PR
 * `.intégrer`, 2026-11-29). Les pipelines pédagogiques calculent en radians
 * exacts (`cos(π/9)`) ; `anglesAsTyped` remet l'angle tapé dans chaque arbre
 * des étapes AVANT le rendu, de la première à la dernière — comme `.résoudre`
 * (`stepsAsShown`, PR 2c).
 *
 * @module atelier/steps-angles
 */

import type { MathNode } from '#lib/mathAST/types.ts';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import {
	anglesAsTyped,
	remarkableValuesInTrigonometry
} from '#lib/mathAST/cli/core/angle-radians.ts';
import { parse as parseCommandExpression } from '#lib/mathAST/cli/core/pipeline.ts';
import { displayUnitsInLatex } from '#lib/mathAST/units/display.ts';
import { degreeSignWritten } from '#lib/mathAST/cli/core/degrees.ts';

// =============================================================================
// Types
// =============================================================================

/** L'écriture des angles d'un arbre : `cos(π/9)` → `cos(20°)`. */
export type AngleWriting = (tree: MathNode) => MathNode;

/** Ce qu'ont en commun les étapes de dérivation et d'intégration. */
interface TreeStep<TStep> {
	readonly before: MathNode;
	readonly after: MathNode;
	readonly globalBefore?: MathNode;
	readonly globalAfter?: MathNode;
	readonly bindings?: Record<string, MathNode>;
	readonly definite?: { readonly lower: MathNode; readonly upper: MathNode };
	readonly subSteps?: readonly TStep[];
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * L'écriture des angles tapés en degrés dans l'expression de la commande
 * (`cos(20[°])*x`), ou `undefined` s'il n'y en a pas : les étapes restent
 * alors telles quelles.
 *
 * @param expression - L'argument de la commande, degrés encore écrits
 * @param variable - La variable du calcul : un angle qui la mesure (`cos(x°)`)
 *   reste en radians, comme la réponse
 */
export function typedAngleWriting(expression: string, variable: string): AngleWriting | undefined {
	if (!expression.includes('°')) return undefined;
	const ast = parseCommandExpression(expression).ast;
	if (ast === undefined) return undefined;
	return anglesAsTyped(remarkableValuesInTrigonometry(ast), variable);
}

/** Une étape et ses sous-étapes, chaque arbre réécrit par `write`. */
export function stepWithTrees<TStep extends TreeStep<TStep>>(
	step: TStep,
	write: AngleWriting
): TStep {
	return {
		...step,
		before: write(step.before),
		after: write(step.after),
		...(step.globalBefore && { globalBefore: write(step.globalBefore) }),
		...(step.globalAfter && { globalAfter: write(step.globalAfter) }),
		...(step.bindings && {
			bindings: Object.fromEntries(
				Object.entries(step.bindings).map(([key, node]) => [key, write(node)])
			)
		}),
		...(step.definite && {
			definite: { lower: write(step.definite.lower), upper: write(step.definite.upper) }
		}),
		...(step.subSteps && { subSteps: step.subSteps.map((sub) => stepWithTrees(sub, write)) })
	};
}

/** Un angle en degrés écrit pour l'écran : `20~\unit{°}` → `20{}^{\circ}`. */
export function unitsShown(latex: string): string {
	return degreeSignWritten(displayUnitsInLatex(latex));
}

/** Une étape rendue, ses angles écrits pour l'écran (titre, explication, LaTeX). */
export function renderedStepShown(step: RenderedStep): RenderedStep {
	return {
		...step,
		title: unitsShown(step.title),
		...(step.explanation !== undefined && { explanation: unitsShown(step.explanation) }),
		...(step.expressionLatex !== undefined && {
			expressionLatex: unitsShown(step.expressionLatex)
		}),
		...(step.subSteps !== undefined && { subSteps: step.subSteps.map(renderedStepShown) })
	};
}
