/**
 * Pedagogical Solve — Linear equations
 *
 * Generates pedagogical step-by-step explanations for solving a linear
 * equation `ax + b = cx + d`. The narrative follows what a student does on
 * paper:
 *
 *   1. (optional) Identify the equation as linear.
 *   2. Move x-terms to the left: add `−(x-terms on right)` to both sides.
 *   3. Move constants to the right: add `−(constants on left)` to both sides.
 *   4. Divide both sides by the coefficient of x.
 *   5. Read the solution `x = …`.
 *
 * Per-level granularity is controlled by `STRATEGIES` (see `./types`):
 * - `college` produces a flat list of micro-steps.
 * - `lycee` groups regroupement into a single top-level step with `subSteps`.
 * - `superieur` further groups everything under `reduce-to-canonical`.
 * - `primaire` falls back to college (algebra is out of curriculum).
 *
 * @module mathAST/pedagogical-solve/linear
 */

import type { MathNode, RelationNode } from '../types';
import {
	type EquationStep,
	type LinearEquationStepsOptions,
	type GenerationStrategy,
	STRATEGIES
} from './types';
import { add, divide, opposite, variable as varNode } from '../factory';
import { flattenSumShallow, unflattenSum } from '../flatten';
import type { SignedTerm } from '../flatten';
import { containsVariable } from '../common/contains-variable';
import { detectVariable, getPolynomialDegree, unwrapGroupingMembers } from '../solve/classify';
import {
	addToBothSides,
	groupedCoefficient,
	chooseAddOrSubtract,
	movedTerm,
	divideBothSides,
	inverseFactor,
	isOne,
	isZero,
	makeStep,
	prepareLinearRelation,
	renumberSteps
} from './_helpers';
import { canonicalForm } from '../normal';
import { tidy } from '../tidy';
import { unwrapLinearRelation } from './linear-unwrap';

// =============================================================================
// Linear-specific helpers
// =============================================================================

/**
 * Split a side of an equation into (x-terms-sum, constant-terms-sum).
 * Either part may be `null` when no such terms exist on that side.
 *
 * Exported so the renderer (`linear-renderer`) can compute the "remainders"
 * displayed in the `transpose-terms` LaTeX form (LEFT remainder = x-part of
 * LEFT, RIGHT remainder = constant-part of RIGHT).
 */
export function splitSide(
	side: MathNode,
	variable: string
): { xPart: MathNode | null; constPart: MathNode | null } {
	const flat = flattenSumShallow(side);
	const xTerms: SignedTerm[] = [];
	const constTerms: SignedTerm[] = [];
	for (const item of flat) {
		if (containsVariable(item.term, variable)) xTerms.push(item);
		else constTerms.push(item);
	}
	return {
		xPart: xTerms.length === 0 ? null : unflattenSum(xTerms),
		constPart: constTerms.length === 0 ? null : unflattenSum(constTerms)
	};
}

/**
 * Extract the coefficient of x from a node of the form `ax` (after
 * regroupement). Returns null if the node does not contain the variable.
 */
function extractCoefficientOfX(node: MathNode, variable: string): MathNode | null {
	if (!containsVariable(node, variable)) return null;
	// Coefficient somme regroupé (`groupVariableTerms`, V52) : gardé tel qu'écrit, `9 - \pi`
	// (canonicalForm le rendrait `-\pi + 9` dans la division)
	const grouped = groupedCoefficient(node, variable);
	if (grouped !== null) return grouped;
	// Rangé par `tidy` : le titre et le diviseur écrivent `cos(π/5)`, pas
	// `cos(1/5 π)` de `canonicalForm` (V91)
	return tidy(canonicalForm(divide(node, varNode(variable), 'fraction')));
}

// =============================================================================
// Main entry point
// =============================================================================

/**
 * Generate pedagogical steps for solving a linear equation.
 *
 * @throws if the equation is not first-degree in the chosen variable.
 */
export function generateLinearEquationSteps(
	input: RelationNode,
	options: LinearEquationStepsOptions
): readonly EquationStep[] {
	const { level, includeSubSteps = true, variable: varOpt } = options;
	const strategy: GenerationStrategy = STRATEGIES[level];

	const variable = varOpt ?? detectVariable(input);
	if (variable === null) {
		throw new Error('generateLinearEquationSteps: cannot detect a single variable');
	}
	// Membre parenthésé déballé : `(2x-4)=0` se raconte comme `2x-4=0` (#860)
	const typed = unwrapGroupingMembers(input);

	// Sanity check: must be linear in the chosen variable
	// Use the standard form to compute degree (matches solver's classify.ts)
	const standardForm = canonicalForm(add(typed.left, opposite(typed.right))); // f(x) − g(x) for degree probe
	const degree = getPolynomialDegree(standardForm, variable);
	if (degree !== 1 && degree !== 0) {
		// degree 0 happens for `x = 5` after standardize (x − 5), still linear-equivalent
		throw new Error(
			`generateLinearEquationSteps: equation is not linear in '${variable}' (degree=${degree})`
		);
	}

	let nextId = 1;
	const id = () => nextId++;

	// Build per-phase step lists; assemble at the end based on strategy.
	const identifyStep: EquationStep | null = strategy.includeIdentify
		? makeStep({
				id: id(),
				rule: 'identify-equation',
				description: 'Équation du premier degré',
				before: typed,
				after: typed,
				operation: { kind: 'identify-equation', equationType: 'linear', variable }
			})
		: null;

	// Membre non développé défait d'abord (`0,5(x+1) = 2` → `x + 1 = 4`, Q52) ;
	// une forme qu'on ne sait pas défaire → UndevelopedLinearForm
	const unwrapped = unwrapLinearRelation(typed, variable, id);
	const equation = prepareLinearRelation(unwrapped.relation, variable);

	let current: RelationNode = equation;
	const regroupementSteps: EquationStep[] = [...unwrapped.steps];

	// Compute the two regroupement operands once (shared by atomic + combined modes)
	const rightSplit = splitSide(current.right, variable);
	const leftSplit = splitSide(current.left, variable);
	const xMoveRaw = movedTerm(rightSplit.xPart, variable);
	const constMoveRaw = movedTerm(leftSplit.constPart, variable);

	if (strategy.regroupementMode === 'combined') {
		// Combined: ONE transpose-terms step showing both moves simultaneously
		if (xMoveRaw !== null || constMoveRaw !== null) {
			let after = current;
			if (xMoveRaw !== null) after = addToBothSides(after, xMoveRaw, variable);
			if (constMoveRaw !== null) after = addToBothSides(after, constMoveRaw, variable);
			regroupementSteps.push(
				makeStep({
					id: id(),
					rule: 'transpose-terms',
					description: `On isole les termes en ${variable} dans le membre de gauche`,
					before: current,
					after,
					operation: {
						kind: 'transpose-terms',
						variableOperand: xMoveRaw,
						constantOperand: constMoveRaw
					}
				})
			);
			current = after;
		}
	} else {
		// Atomic: one add-both-sides per move (college style)
		if (xMoveRaw !== null) {
			const choice = chooseAddOrSubtract(xMoveRaw);
			const after = addToBothSides(current, xMoveRaw, variable);
			regroupementSteps.push(
				makeStep({
					id: id(),
					rule: choice.kind,
					description:
						choice.kind === 'add-both-sides'
							? `On ajoute ${operandPretty(choice.displayOperand)} aux deux membres`
							: `On soustrait ${operandPretty(choice.displayOperand)} aux deux membres`,
					before: current,
					after,
					operation: { kind: choice.kind, operand: choice.displayOperand }
				})
			);
			current = after;
		}
		if (constMoveRaw !== null) {
			const choice = chooseAddOrSubtract(constMoveRaw);
			const after = addToBothSides(current, constMoveRaw, variable);
			regroupementSteps.push(
				makeStep({
					id: id(),
					rule: choice.kind,
					description:
						choice.kind === 'add-both-sides'
							? `On ajoute ${operandPretty(choice.displayOperand)} aux deux membres`
							: `On soustrait ${operandPretty(choice.displayOperand)} aux deux membres`,
					before: current,
					after,
					operation: { kind: choice.kind, operand: choice.displayOperand }
				})
			);
			current = after;
		}
	}

	// Step 3 — Division (skip when coefficient is 1, 0 or absent)
	// `coefficient === 0` happens for degenerate cases like `0x = 0` or `0x = 5`
	// — we must NOT divide by 0. The pipeline currently leaves these without
	// a division step ; a future "no-solution" / "infinite-solutions" branch
	// could produce a more pedagogical narrative.
	let divisionStep: EquationStep | null = null;
	const coefficient = extractCoefficientOfX(current.left, variable);
	if (coefficient !== null && !isOne(coefficient) && !isZero(coefficient)) {
		const after = divideBothSides(current, coefficient);
		// `x/4 = 0,5` : on multiplie par 4 plutôt que diviser par 1/4 (Q51)
		const inverse = inverseFactor(coefficient, equation, variable);
		if (strategy.divisionMode === 'compact') {
			divisionStep = makeStep({
				id: id(),
				rule: 'simplify-coefficient',
				description: `On termine en simplifiant le coefficient de ${variable}`,
				before: current,
				after,
				operation: { kind: 'simplify-coefficient', coefficient }
			});
		} else if (inverse !== null) {
			divisionStep = makeStep({
				id: id(),
				rule: 'multiply-both-sides',
				description: `On multiplie les deux membres par ${operandPretty(inverse)}`,
				before: current,
				after,
				operation: { kind: 'multiply-both-sides', operand: inverse }
			});
		} else {
			divisionStep = makeStep({
				id: id(),
				rule: 'divide-both-sides',
				description: `On divise les deux membres par ${operandPretty(coefficient)}`,
				before: current,
				after,
				operation: { kind: 'divide-both-sides', operand: coefficient }
			});
		}
		current = after;
	}

	// Step 4 — Read solution
	const solutionValue = readSolutionValue(current, variable);
	const solutionStep: EquationStep | null =
		solutionValue !== null
			? makeStep({
					id: id(),
					rule: 'read-solution',
					description: `Solution : $${variable} = ${operandLatex(solutionValue)}$`,
					before: current,
					after: current,
					operation: { kind: 'read-solution', variable, value: solutionValue },
					verbosityLevel: 'summarized'
				})
			: null;

	// -----------------------------------------------------------------------
	// Assemble top-level steps based on strategy
	// -----------------------------------------------------------------------
	const result: EquationStep[] = [];

	if (identifyStep) result.push(identifyStep);

	// `mergeAll`: collapse regroupement + division + solution into ONE step
	// with everything as substeps. Used for the legacy supérieur layout.
	if (strategy.mergeAll) {
		const allMicro: EquationStep[] = [...regroupementSteps];
		if (divisionStep) allMicro.push(divisionStep);
		if (solutionStep) allMicro.push(solutionStep);
		if (allMicro.length > 0) {
			const before = allMicro[0].before;
			const after = solutionStep ? solutionStep.before : allMicro[allMicro.length - 1].after;
			result.push(
				makeStep({
					id: id(),
					rule: 'reduce-to-canonical',
					description: solutionStep
						? `On isole ${variable} → ${solutionStep.description.replace(/^Solution : /, '')}`
						: `On isole ${variable}`,
					before,
					after,
					operation: { kind: 'reduce-to-canonical' },
					subSteps: includeSubSteps ? allMicro : undefined
				})
			);
		} else if (solutionStep) {
			result.push(solutionStep);
		}
		return renumberSteps(result);
	}

	// Flat assembly (college, lycée): each step is its own top-level entry.
	// At lycée the combined transpose-terms + simplify-coefficient already
	// reduce the count; no wrapper step is needed.
	result.push(...regroupementSteps);
	if (divisionStep) result.push(divisionStep);
	if (solutionStep) result.push(solutionStep);

	// Final pass: renumber so top-level IDs are 1, 2, 3, … and substeps
	// restart at 1 within each parent. (The `id()` counter is global, so the
	// wrapping group steps end up with the highest IDs even though they
	// appear first.)
	return renumberSteps(result);
}

// =============================================================================
// Pretty-printing helpers
// =============================================================================

import { toLatex } from '../latex-generator';

/** Un opérande dans la prose (titres de repli) : en LaTeX entre `$…$` (V25) */
function operandPretty(node: MathNode): string {
	return `$${operandLatex(node)}$`;
}

function operandLatex(node: MathNode): string {
	// `toLatex` emits a literal space for implicit multiplication (`5 x`) for
	// LaTeX source readability. In our pedagogical operand strings (terminal
	// demos, plain-text titles) we want the tighter `5x`. Strip the space
	// only between a digit/closing-brace and a letter (the implicit-multiply
	// case) — leave `\dfrac{...}{...}` etc. untouched.
	return toLatex(node).replace(/(\d|\})\s+([a-zA-Z\\])/g, '$1$2');
}

/**
 * Extract the solution value from `x = value` or `value = x`.
 */
function readSolutionValue(eq: RelationNode, variable: string): MathNode | null {
	if (eq.left.type === 'variable' && eq.left.name === variable) return eq.right;
	if (eq.right.type === 'variable' && eq.right.name === variable) return eq.left;
	return null;
}
