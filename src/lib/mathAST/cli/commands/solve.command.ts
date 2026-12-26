/**
 * Solve Command
 *
 * Solves equations symbolically with step-by-step solutions.
 * Supports linear, quadratic, and transcendental equations.
 *
 * Syntax: .solve equation[ ; variable]
 * - .solve 2x + 4 = 0        -> x = -2
 * - .solve x^2 - 4x + 3 = 0  -> x = 1, x = 3
 * - .solve ln(x) = 0         -> x = 1
 * - .solve 3 = 2t ; t        -> t = 3/2
 *
 * ⚠️ La variable est x, sauf si une autre est donnée après un POINT-VIRGULE
 * (voir `core/variable-argument.ts`). Plus de « dernier mot = variable » :
 * `.solve 3 = 2 x` arrachait le `x` et répondait « Pas de solution ».
 *
 * Options (EN TÊTE seulement, avant l'équation : `.solve -q x^2 = 4`) :
 * - --verbose or -v: Show detailed steps
 * - --quiet or -q: Show only result
 */

import { piecewiseEquationOf, solveOnPieces } from '../core/piecewise-solve';
import { piecewiseCommandMessage } from '../core/context-pieces';
import { BaseCommand, type OptionDefinition } from './base-command';
import type { CommandContext, CommandResult, ErrorCode } from '../types';
import { toCustom } from '../../custom-generator';
import {
	solutionsLatex,
	solutionsApproximationLatex,
	periodicSolutionsText,
	inequalitySolutionLatex,
	approximateInequalitySet,
	approximateSetLatex,
	approximateSetText,
	hasApproximateSolution,
	solutionQuantities,
	intervalSolutionQuantities,
	inequalityThresholdText,
	logarithmicExactLatex,
	logarithmicBounds,
	withRealLineWritten,
	solutionValueLatex,
	domainWritten,
	degreeValues,
	approximateDegreeValues,
	solutionsSetText,
	approximateSolutionsText,
	type SolutionWriting
} from './solve-latex';
import {
	anglesAsTyped,
	degreeBoundInRadians,
	familyInDegrees,
	radiansInTrigonometry,
	remarkableValuesInTrigonometry
} from '../core/angle-radians';
import { parameterIntervalRefusal, parameterSolveRefusal } from '../core/parameter-refusal';
import { hasDecimalLiteral } from '../../tidy/decimal';
import { solveInequality } from '../../solve/inequality';
import { formatInterval } from '../../domain/format';
import { parse } from '../core/pipeline';
import { explicitSequenceBody, isExplicitSequence } from '../core/session-sequences';
import {
	OTHER_LETTERS_ON_RANKS,
	RANK,
	rankSetting,
	sequencesCalledAtRank,
	solveOnRanks
} from '../core/integer-ranks';
import { solve, type SolvingVerbosity, SolveError, unwrapGroupingMembers } from '../../solve';
import { hasPeriodicFamily, isSolverFailure } from '../../solve/types';
import {
	isFunction,
	isInfinity,
	isRelation,
	isMultiplication,
	isOpposite,
	isVariable
} from '../../guards';
import type { MathNode, RelationNode } from '../../types';
import { canonicalForm, preprocess } from '../../normal';
import { number, opposite, add, subtract } from '../../factory';
import { findZerosWithStatus, getDomainBounds } from '../../sign/helpers/zeros';
import type { ZeroInfo } from '../../sign/types';
import { findNumericRoots, NUM_SAMPLES } from '../../analysis/roots';
import { annulsFunction } from '../../analysis/critical-points';
import { compile } from '../../eval/compile';
import { numericNode } from '../../common/numeric';
import { solutionPoints } from './solve-points';
import { solveSystem, systemEquations } from './solve-system';
import { closedEndpoint, interval, intervalSet, openEndpoint } from '../../domain/factory';
import { intersect, isEmpty } from '../../domain/algebra';
import { normalizeExcludedPoints } from '../../domain/compute';
import type { Domain } from '../../domain/types';
import { parseStudentDomain } from '../../domain/validation/parse-student-domain';
import { toLatex } from '../../latex-generator';

import { flattenSumShallow, unflattenSum } from '../../flatten';
import { findNodes } from '../../transforms';
import { getVariables, substitute } from '../../eval/substitute';
import { exactValueToShow } from '../../eval/exact-value';
import { evaluate } from '../../eval/evaluate';
import { approximateSolutionsLatex } from '../approximation';
import {
	bareFunctionMessage,
	bareFunctionName,
	chosenVariable,
	indexVariables,
	readCommandArguments,
	keywordCommandLabel,
	parameterLetters
} from '../core/variable-argument';

/** Les relations d'inéquation que `.solve` résout. */
const INEQUALITY_RELATIONS: ReadonlySet<string> = new Set(['<', '>', '<=', '>=']);

/** Code de l'inéquation que le moteur ne sait pas (encore) résoudre. */
export const INEQUALITY_UNSOLVED = 'INEQUALITY_UNSOLVED' satisfies ErrorCode;

/** Ce qu'on dit alors — jamais « pas su lire » : l'inéquation a été lue. */
export const INEQUALITY_UNSOLVED_MESSAGE = 'Je ne sais pas encore résoudre cette inéquation.';

/** Code d'une résolution qui dépend d'un paramètre non posé (V57). */
export const PARAMETER_DEPENDS = 'PARAMETER_DEPENDS' satisfies ErrorCode;

/** Code de l'équation lue que le moteur ne sait pas (encore) résoudre. */
export const EQUATION_UNSOLVED = 'EQUATION_UNSOLVED' satisfies ErrorCode;

/** Ce qu'on dit alors, au lieu de « Type d'equation non supporte: unknown ». */
export const EQUATION_UNSOLVED_MESSAGE = 'Je ne sais pas encore résoudre cette équation.';

/**
 * L'équation que le moteur ne sait pas résoudre exactement, SANS intervalle (PR
 * C10b-1, Q-C10b-2 (a) de David, 2026-12-04) : la méthode approchée cherche dans
 * un intervalle borné — une fenêtre choisie en douce oublierait les solutions
 * hors d'elle. La ligne à taper (`typed`), en langue interne : la porte en écrit
 * les décimaux à la française.
 */
export function unsolvedWithoutIntervalMessage(typed: string): string {
	return `Je ne sais pas la résoudre exactement : donne un intervalle pour des valeurs approchées, comme ${keywordCommandLabel('solve')} ${typed} dans [-10 ; 10].`;
}

/**
 * La méthode approchée n'a rien trouvé sur l'intervalle (PR C10b-1) : le
 * balayage ne GARANTIT pas l'absence de solution (une racine double entre deux
 * échantillons lui échappe) — on dit ce qu'on sait, jamais « Pas de solution ».
 */
export const NOTHING_FOUND_MESSAGE = 'Je n’ai trouvé aucune solution dans cet intervalle.';

/** Une famille périodique sur un ensemble non borné : les solutions ne s'énumèrent pas. */
const INFINITELY_MANY_MESSAGE =
	"Une infinité de solutions sur cet ensemble : elles ne s'énumèrent que sur un intervalle borné (dans [0 ; 10]).";

/** Une solution qui dépendrait de paramètres (`u_0·q^n = 10` en n). */
function parameterMessage(letters: readonly string[]): string {
	return `La solution dépend de ${letters.join(', ')} : je ne sais pas encore résoudre avec un paramètre.`;
}

/**
 * Un ensemble tapé en degrés, bornes converties en nombres de radians (V129) :
 * `[0 ; 360]` → `[0 ; 2π]`. `null` s'il ne se lit pas en degrés — une borne
 * porte π, ou ce n'est pas une réunion d'intervalles.
 */
function domainOfDegrees(domain: Domain): Domain | null {
	if (domain.kind !== 'interval_set') return null;
	let readable = true;
	const value = (node: MathNode): MathNode => {
		if (isInfinity(node)) return node;
		const radians = degreeBoundInRadians(node);
		if (radians === null) readable = false;
		return radians ?? node;
	};
	const converted: Domain = {
		...domain,
		intervals: domain.intervals.map((i) => ({
			...i,
			lower: { ...i.lower, value: value(i.lower.value) },
			upper: { ...i.upper, value: value(i.upper.value) }
		})),
		excludedPoints: domain.excludedPoints.map((p) => ({ ...p, value: value(p.value) }))
	};
	return readable ? converted : null;
}

/** L'inconnue est-elle un angle : figure-t-elle dans un sin, cos ou tan ? */
/** En deçà, |f(borne)| est tenue pour nulle : la borne fermée est une solution. */
const ENDPOINT_ROOT_TOLERANCE = 1e-12;

/** Écart relatif à la largeur sous lequel un zéro trouvé tombe SUR une borne. */
const ENDPOINT_RELATIVE_GAP = 1e-9;

/**
 * Le balayage complète l'exact sur UN intervalle borné (PR C10b-1, revue) : ses
 * zéros, plus ceux que l'exact n'a pas (`sin(x²)` : l'exact rend √π seul,
 * `cos(1/x)` : 2/π seul), bornes ouvertes ou fermées respectées. Un zéro du
 * balayage à moins d'un DEMI-PAS d'un zéro exact est celui-là (un zéro double
 * n'est vu qu'à l'échantillon le plus proche). Un candidat qui n'annule pas
 * l'expression à l'échelle de ses voisines est un saut, pas un zéro
 * (`floor(x) = 0.5`, `annulsFunction`). `added` : le balayage a trouvé un zéro
 * que l'exact n'avait pas — l'ensemble ne se présente plus comme complet.
 * `null` : pas un seul intervalle borné (réunion, borne infinie), ou
 * l'expression ne se calcule pas.
 */
function completedZeros(
	difference: MathNode,
	variable: string,
	domain: Domain,
	exactZeros: readonly ZeroInfo[]
): { readonly zeros: ZeroInfo[]; readonly added: boolean } | null {
	if (domain.kind !== 'interval_set') return null;
	if (domain.intervals.length !== 1 || domain.excludedPoints.length > 0) return null;
	const bounds = getDomainBounds(domain);
	if (bounds === null || bounds.lower === null || bounds.upper === null) return null;
	const { lower, upper } = bounds;
	if (!Number.isFinite(lower) || !Number.isFinite(upper) || !(lower < upper)) return null;
	let compiled: ReturnType<typeof compile>;
	try {
		compiled = compile(difference);
	} catch {
		return null;
	}
	const gap = ENDPOINT_RELATIVE_GAP * Math.max(1, upper - lower);
	// Strictement à l'intérieur : une borne se décide à part, ouverte ou fermée
	const inside = findNumericRoots(compiled, variable, lower, upper)
		.map((root) => root.x)
		.filter((x) => x - lower > gap && upper - x > gap);
	const onBound = (x: number, inclusive: boolean) =>
		inclusive && Math.abs(compiled({ [variable]: x })) < ENDPOINT_ROOT_TOLERANCE ? [x] : [];
	const approximate = [
		...onBound(lower, bounds.lowerInclusive),
		...inside,
		...onBound(upper, bounds.upperInclusive)
	].filter((x) => annulsFunction(compiled, variable, x));
	const sameZero = (upper - lower) / NUM_SAMPLES / 2;
	const merged: ZeroInfo[] = [...exactZeros];
	let added = false;
	for (const x of approximate) {
		const known = merged.some(
			(zero) => zero.approximate !== undefined && Math.abs(zero.approximate - x) < sameZero
		);
		if (known) continue;
		merged.push({ value: numericNode(x), approximate: x, exact: false });
		added = true;
	}
	return {
		zeros: merged.sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0)),
		added
	};
}

/** Les facteurs d'un produit (`(x − 1)(eˣ − x − 2)` → les deux parenthèses). */
function productFactors(node: MathNode): MathNode[] {
	return isMultiplication(node)
		? [...productFactors(node.left), ...productFactors(node.right)]
		: [node];
}

/**
 * Un produit nul que le solveur ne résout pas en entier (`(x − 1)(eˣ − x − 2) = 0`) :
 * les zéros exacts des facteurs qu'il sait résoudre, là où l'expression entière
 * s'annule (définie : `x·ln(x)` n'a pas 0). Ils restent exacts dans la réponse
 * approchée (PR C10b-1, revue).
 */
function exactFactorZeros(equation: RelationNode, variable: string, domain: Domain): ZeroInfo[] {
	if (!isZeroNumber(equation.right)) return [];
	const factors = productFactors(equation.left);
	if (factors.length < 2) return [];
	let compiled: ReturnType<typeof compile>;
	try {
		compiled = compile(equation.left);
	} catch {
		return [];
	}
	return factors.flatMap((factor) =>
		findZerosWithStatus(factor, variable, domain).zeros.filter(
			(zero) =>
				zero.exact &&
				zero.approximate !== undefined &&
				annulsFunction(compiled, variable, zero.approximate)
		)
	);
}

/** Le nombre 0 écrit. */
function isZeroNumber(node: MathNode): boolean {
	return node.type === 'number' && Number(node.value) === 0;
}

function isAngleUnknown(equation: MathNode, variable: string): boolean {
	return (
		findNodes(
			equation,
			(node) =>
				isFunction(node) &&
				(node.name === 'sin' || node.name === 'cos' || node.name === 'tan') &&
				getVariables(node).has(variable)
		).length > 0
	);
}

/**
 * Negate a math node, properly handling double negatives.
 * For numbers like -4, returns 4 (not --4).
 */
function negate(node: MathNode): MathNode {
	// If it's already an opposite, return the inner operand: -(-x) = x
	if (isOpposite(node)) {
		return node.operand;
	}
	// Wrap in opposite (covers number('N') and any other expression)
	return opposite(node);
}

/**
 * Evaluate an expression numerically if possible, otherwise simplify.
 * Returns the evaluated node (e.g., 1+4 -> 5).
 */
function evalSimplify(node: MathNode): MathNode {
	try {
		const result = evaluate(node);
		if (result.status === 'value' && result.exact && result.node) {
			return result.node;
		}
	} catch {
		// Evaluation failed (e.g., contains variables), fall back to simplify
	}
	return preprocess(node);
}

/**
 * Wrap expression in braces if needed for division clarity.
 * Adds {} around expressions that start with - or contain + or -.
 */
function wrapForDivision(expr: string): string {
	// Needs braces if:
	// - starts with minus sign
	// - contains + or - operators (not at start)
	const needsBraces = expr.startsWith('-') || /[+-]/.test(expr.slice(1));
	return needsBraces ? `{${expr}}` : expr;
}

/**
 * Result of formatting all pedagogical steps with global alignment.
 */
interface GlobalAlignedSteps {
	/** Formatted header line (Equation type: ...) */
	headerText: string;
	/** Formatted step lines */
	textLines: string[];
}

/**
 * Format header and all pedagogical steps with globally aligned = signs.
 * All = signs (including header) are vertically aligned.
 * Padding is added AFTER the colon, BEFORE the equation.
 */
function formatAllStepsGloballyAligned(
	headerPrefix: string, // e.g., "Equation lineaire"
	headerEquation: string, // e.g., "-3x+4=1"
	steps: PedagogicalStep[]
): GlobalAlignedSteps {
	// Find position of = in each line to determine max
	const getEqIndex = (s: string) => s.indexOf('=');

	// Format header equation with spaces around = (e.g., "-3x+4=1" -> "-3x+4 = 1")
	const formattedHeaderEq = headerEquation.replace(/=/, ' = ');

	// Calculate = position for header: "Equation lineaire: -3x+4 = 1"
	const headerEqIndex = getEqIndex(formattedHeaderEq);
	const headerDescLen = headerPrefix.length + 2; // +2 for ": "
	let maxEqPos = headerEqIndex !== -1 ? headerDescLen + headerEqIndex : 0;

	// Calculate = position for each transformation line
	for (const step of steps) {
		const eqIndex = getEqIndex(step.transformation);
		if (eqIndex !== -1) {
			const descLen = step.description.length + 2; // +2 for ": "
			maxEqPos = Math.max(maxEqPos, descLen + eqIndex);
		}
	}

	// Format header with padding AFTER colon, BEFORE equation
	let headerText: string;
	if (headerEqIndex !== -1) {
		const headerPadding = maxEqPos - headerDescLen - headerEqIndex;
		const paddingStr = ' '.repeat(Math.max(0, headerPadding));
		headerText = `${headerPrefix}: ${paddingStr}${formattedHeaderEq}`;
	} else {
		headerText = `${headerPrefix}: ${formattedHeaderEq}`;
	}

	// Format step lines (all equations in cyan for consistency)
	const textLines: string[] = [];

	for (const step of steps) {
		const eqIndexTransform = getEqIndex(step.transformation);
		const eqIndexResult = getEqIndex(step.result);
		const descPrefix = `${step.description}: `;

		if (eqIndexTransform === -1) {
			// No = in transformation, fallback
			textLines.push(`${descPrefix}${step.transformation}`);
			textLines.push(`    ${step.result}`);
			continue;
		}

		// Padding AFTER colon, BEFORE equation (not between left and =)
		const currentEqPos = descPrefix.length + eqIndexTransform;
		const transformPadding = maxEqPos - currentEqPos;
		const paddingStr = ' '.repeat(Math.max(0, transformPadding));

		textLines.push(`${descPrefix}${paddingStr}${step.transformation}`);

		// Format result line - align = to maxEqPos (same cyan color)
		if (eqIndexResult !== -1) {
			const resultPadding = maxEqPos - eqIndexResult;
			const actualResultPadding = Math.max(4, resultPadding);
			const resultPaddingStr = ' '.repeat(actualResultPadding);

			textLines.push(`${resultPaddingStr}${step.result}`);
		} else {
			textLines.push(`    ${step.result}`);
		}
	}

	return { headerText, textLines };
}

/**
 * Format header and all pedagogical steps for summarized mode.
 * Shows description + result only (no transformation), with aligned = signs.
 */
function formatStepsSummarized(
	headerPrefix: string,
	headerEquation: string,
	steps: PedagogicalStep[]
): GlobalAlignedSteps {
	const getEqIndex = (s: string) => s.indexOf('=');

	// Format header equation with spaces around =
	const formattedHeaderEq = headerEquation.replace(/=/, ' = ');

	// Calculate = position for header
	const headerEqIndex = getEqIndex(formattedHeaderEq);
	const headerDescLen = headerPrefix.length + 2; // +2 for ": "
	let maxEqPos = headerEqIndex !== -1 ? headerDescLen + headerEqIndex : 0;

	// Calculate = position for each result line (with arrow prefix "→ ")
	for (const step of steps) {
		const eqIndex = getEqIndex(step.result);
		if (eqIndex !== -1) {
			const descLen = 2 + step.description.length + 2; // "→ " + description + ": "
			maxEqPos = Math.max(maxEqPos, descLen + eqIndex);
		}
	}

	// Format header
	let headerText: string;
	if (headerEqIndex !== -1) {
		const headerPadding = maxEqPos - headerDescLen - headerEqIndex;
		const paddingStr = ' '.repeat(Math.max(0, headerPadding));
		headerText = `${headerPrefix}: ${paddingStr}${formattedHeaderEq}`;
	} else {
		headerText = `${headerPrefix}: ${formattedHeaderEq}`;
	}

	// Format step lines (→ description: result)
	const textLines: string[] = [];

	for (const step of steps) {
		const eqIndexResult = getEqIndex(step.result);
		const descPrefix = `→ ${step.description}: `;

		if (eqIndexResult === -1) {
			// No = in result, fallback
			textLines.push(`${descPrefix}${step.result}`);
			continue;
		}

		// Align = sign
		const currentEqPos = descPrefix.length + eqIndexResult;
		const padding = maxEqPos - currentEqPos;
		const paddingStr = ' '.repeat(Math.max(0, padding));

		textLines.push(`${descPrefix}${paddingStr}${step.result}`);
	}

	return { headerText, textLines };
}

// =============================================================================
// Pedagogical Step Types
// =============================================================================

interface PedagogicalStep {
	/** Description of the operation */
	description: string;
	/** Equation with operation applied (before simplification) */
	transformation: string;
	/** Simplified result */
	result: string;
}

// =============================================================================
// Linear Equation Pedagogical Steps
// =============================================================================

/**
 * Extract coefficient from a multiplication term like 3x or -2x.
 * Returns the coefficient (e.g., 3, -2) or null if not a simple multiplication.
 */
function extractCoefficientFromTerm(term: MathNode, variable: string): MathNode | null {
	// Case: just the variable x -> coefficient is 1
	if (isVariable(term) && term.name === variable) {
		return number('1');
	}

	// Case: -x -> coefficient is -1
	if (isOpposite(term)) {
		const inner = term.operand;
		if (isVariable(inner) && inner.name === variable) {
			return opposite(number('1'));
		}
		// Case: -(3x) -> coefficient is -3
		const innerCoeff = extractCoefficientFromTerm(inner, variable);
		if (innerCoeff) {
			return opposite(innerCoeff);
		}
	}

	// Case: multiplication (3x, 3*x, etc.)
	if (isMultiplication(term)) {
		const { left, right } = term;
		// Check if one side is the variable
		if (isVariable(right) && right.name === variable) {
			return left;
		}
		if (isVariable(left) && left.name === variable) {
			return right;
		}
	}

	return null;
}

/**
 * Extract coefficient and constant from a linear expression ax + b.
 * Returns { a, b } where expr = ax + b.
 */
function extractLinearParts(expr: MathNode, variable: string): { a: MathNode; b: MathNode } | null {
	const flatSum = flattenSumShallow(expr);
	const coefficients: MathNode[] = [];
	const constantTerms: MathNode[] = [];

	for (const { sign, term } of flatSum) {
		const signedTerm = sign === '-' ? opposite(term) : term;
		const vars = getVariables(signedTerm);

		if (vars.has(variable)) {
			// This term contains the variable - extract coefficient
			// Un terme en x non reconnu (`2(x-1)`, `(2x-3)`) n'est PAS ignoré :
			// l'ignorer donnait a = 0, puis « On divise les deux membres par 0 ».
			// Sans lecture fiable, on ne raconte pas d'étapes.
			const coeff = extractCoefficientFromTerm(signedTerm, variable);
			if (!coeff) return null;
			coefficients.push(coeff);
		} else {
			// Constant term
			constantTerms.push(signedTerm);
		}
	}

	// Sum all coefficients
	let a: MathNode =
		coefficients.length === 0
			? number('0')
			: coefficients.length === 1
				? coefficients[0]
				: coefficients.reduce((acc, c) => add(acc, c));
	a = preprocess(a);

	// Sum all constants
	const b =
		constantTerms.length === 0
			? number('0')
			: constantTerms.length === 1
				? constantTerms[0]
				: unflattenSum(constantTerms.map((t) => ({ sign: '+' as const, term: t })))!;

	return { a, b: preprocess(b) };
}

/**
 * Generate pedagogical steps for a linear equation.
 * Handles equations with variables on both sides: a1*x + b1 = a2*x + b2
 */
function generateLinearPedagogicalSteps(
	equation: RelationNode,
	variable: string,
	solutionValue: MathNode
): PedagogicalStep[] {
	const steps: PedagogicalStep[] = [];
	const lhs = equation.left;
	const rhs = equation.right;

	// Extract parts from both sides
	const lhsParts = extractLinearParts(lhs, variable);
	const rhsParts = extractLinearParts(rhs, variable);
	if (!lhsParts || !rhsParts) return steps;

	const { a: a1, b: b1 } = lhsParts; // LHS: a1*x + b1
	const { a: a2, b: b2 } = rhsParts; // RHS: a2*x + b2

	// Track current state as strings for display
	let currentLhsStr = toCustom(lhs);
	let currentRhsStr = toCustom(rhs);

	// Check if RHS has variable terms (a2 != 0)
	const a2Str = toCustom(preprocess(a2));
	const hasVarOnRight = a2Str !== '0';

	// Step 1: Move variable terms from RHS to LHS (if any)
	// Subtract a2*x from both sides
	if (hasVarOnRight) {
		const a2Simplified = preprocess(a2);
		const a2StrDisplay = toCustom(a2Simplified);
		const isNegative = a2StrDisplay.startsWith('-');

		let operationDesc: string;
		let transformLhs: string;
		let transformRhs: string;

		// Build variable term string for display
		const varTermStr =
			a2StrDisplay === '1'
				? variable
				: a2StrDisplay === '-1'
					? `-${variable}`
					: `${a2StrDisplay}${variable}`;
		const absVarTermStr =
			Math.abs(parseFloat(a2StrDisplay)) === 1
				? variable
				: `${toCustom(negate(a2Simplified))}${variable}`;

		if (isNegative) {
			// a2 is negative, so we add |a2|*x to both sides
			operationDesc = `On ajoute ${absVarTermStr} aux deux membres`;
			transformLhs = `${currentLhsStr} + ${absVarTermStr}`;
			transformRhs = `${currentRhsStr} + ${absVarTermStr}`;
		} else {
			// a2 is positive, so we subtract a2*x from both sides
			operationDesc = `On soustrait ${varTermStr} aux deux membres`;
			transformLhs = `${currentLhsStr} - ${varTermStr}`;
			transformRhs = `${currentRhsStr} - ${varTermStr}`;
		}

		// New coefficient: a1 - a2
		const newA = evalSimplify(add(a1, negate(a2Simplified)));
		const newAStr = toCustom(newA);
		// New LHS: (a1-a2)*x + b1
		const newLhsVarTerm =
			newAStr === '1' ? variable : newAStr === '-1' ? `-${variable}` : `${newAStr}${variable}`;
		const b1Str = toCustom(preprocess(b1));
		const newLhsStr =
			b1Str === '0'
				? newLhsVarTerm
				: b1Str.startsWith('-')
					? `${newLhsVarTerm}${b1Str}`
					: `${newLhsVarTerm}+${b1Str}`;
		// New RHS: just b2
		const newRhsStr = toCustom(preprocess(b2));

		steps.push({
			description: operationDesc,
			transformation: `${transformLhs} = ${transformRhs}`,
			result: `${newLhsStr} = ${newRhsStr}`
		});

		currentLhsStr = newLhsStr;
		currentRhsStr = newRhsStr;
	}

	// Get updated coefficient and constant after moving variables
	const finalA = hasVarOnRight ? evalSimplify(add(a1, negate(a2))) : preprocess(a1);
	const finalB = preprocess(b1);
	const finalC = preprocess(b2); // RHS constant
	const finalAStr = toCustom(finalA);

	// Step 2: Move constant from LHS to RHS (if any)
	const bStr = toCustom(finalB);
	const bIsZero = bStr === '0';

	if (!bIsZero) {
		const isNegative = bStr.startsWith('-');

		let operationDesc: string;
		let transformLhs: string;
		let transformRhs: string;

		if (isNegative) {
			// b is negative, so we add |b|
			const absB = negate(finalB);
			const absBStr = toCustom(absB);
			operationDesc = `On ajoute ${absBStr} aux deux membres`;
			transformLhs = `${currentLhsStr} + ${absBStr}`;
			transformRhs = `${currentRhsStr} + ${absBStr}`;
		} else {
			// b is positive, so we subtract b
			operationDesc = `On soustrait ${bStr} aux deux membres`;
			transformLhs = `${currentLhsStr} - ${bStr}`;
			transformRhs = `${currentRhsStr} - ${bStr}`;
		}

		// New RHS: finalC - finalB
		const newRhs = evalSimplify(add(finalC, negate(finalB)));
		const newRhsStr = toCustom(newRhs);
		// New LHS: just the variable term
		const newLhsStr =
			finalAStr === '1'
				? variable
				: finalAStr === '-1'
					? `-${variable}`
					: `${finalAStr}${variable}`;

		steps.push({
			description: operationDesc,
			transformation: `${transformLhs} = ${transformRhs}`,
			result: `${newLhsStr} = ${newRhsStr}`
		});

		currentLhsStr = newLhsStr;
		currentRhsStr = newRhsStr;
	}

	// Step 3: Divide by coefficient if a != 1 and a != -1
	const aIsOne = finalAStr === '1';
	const aIsMinusOne = finalAStr === '-1';

	if (!aIsOne) {
		if (aIsMinusOne) {
			// Multiply both sides by -1
			const operationDesc = `On multiplie les deux membres par -1`;
			const transformLhs = `${wrapForDivision(currentLhsStr)} × (-1)`;
			const transformRhs = `${wrapForDivision(currentRhsStr)} × (-1)`;

			steps.push({
				description: operationDesc,
				transformation: `${transformLhs} = ${transformRhs}`,
				result: `${variable} = ${toCustom(solutionValue)}`
			});
		} else {
			const operationDesc = `On divise les deux membres par ${finalAStr}`;
			// Wrap in braces if needed to avoid ambiguity
			const transformLhs = `${wrapForDivision(currentLhsStr)}/${wrapForDivision(finalAStr)}`;
			const transformRhs = `${wrapForDivision(currentRhsStr)}/${wrapForDivision(finalAStr)}`;

			steps.push({
				description: operationDesc,
				transformation: `${transformLhs} = ${transformRhs}`,
				result: `${variable} = ${toCustom(solutionValue)}`
			});
		}
	}

	return steps;
}

// =============================================================================
// Quadratic Equation Pedagogical Steps
// =============================================================================

/**
 * Extract coefficients a, b, c from a quadratic expression.
 * Simplified version for display purposes.
 */
function extractQuadraticCoeffsForDisplay(
	expr: MathNode,
	variable: string
): { a: string; b: string; c: string } | null {
	const flatSum = flattenSumShallow(expr);

	let aStr = '0';
	let bStr = '0';
	let cStr = '0';

	for (const { sign, term } of flatSum) {
		const signedTerm = sign === '-' ? opposite(term) : term;
		const degree = getQuadraticTermDegree(signedTerm, variable);

		if (degree === 2) {
			const coeff = extractQuadraticCoeff(signedTerm, variable, 2);
			aStr = aStr === '0' ? coeff : `${aStr}+(${coeff})`;
		} else if (degree === 1) {
			const coeff = extractQuadraticCoeff(signedTerm, variable, 1);
			bStr = bStr === '0' ? coeff : `${bStr}+(${coeff})`;
		} else if (getVariables(signedTerm).has(variable)) {
			// Terme en x de forme non reconnue (`(x^2-3x)`) : le compter dans c
			// affichait a = 0, b = 0, c = (x^2-3x). Pas d'étapes plutôt que des
			// coefficients faux.
			return null;
		} else {
			const termStr = toCustom(signedTerm);
			cStr = cStr === '0' ? termStr : `${cStr}+(${termStr})`;
		}
	}

	// Simplify coefficient strings. Chaque terme ajouté entre parenthèses : `1+-3`
	// (x² − 4x + 1 = 3) ne se relit pas, l'exception devenait « Écriture non
	// reconnue » (V189)
	aStr = toCustom(evalSimplify(parse(aStr).ast!));
	bStr = toCustom(evalSimplify(parse(bStr).ast!));
	cStr = toCustom(evalSimplify(parse(cStr).ast!));

	return { a: aStr, b: bStr, c: cStr };
}

/**
 * Get the degree of a term in the given variable.
 */
function getQuadraticTermDegree(term: MathNode, variable: string): number {
	const vars = getVariables(term);
	if (!vars.has(variable)) return 0;

	// x^2 term
	if (term.type === 'superscript' && term.base.type === 'variable' && term.base.name === variable) {
		const exp = term.superscript;
		if (exp.type === 'number' && exp.value === '2') return 2;
		if (exp.type === 'number' && exp.value === '1') return 1;
	}

	// c * x^2 term (multiplication)
	if (term.type === 'multiplication') {
		const checkSide = (side: MathNode): number => {
			if (
				side.type === 'superscript' &&
				side.base.type === 'variable' &&
				side.base.name === variable
			) {
				const exp = side.superscript;
				if (exp.type === 'number' && exp.value === '2') return 2;
			}
			if (side.type === 'variable' && side.name === variable) return 1;
			return 0;
		};
		const leftDeg = checkSide(term.left);
		const rightDeg = checkSide(term.right);
		if (leftDeg > 0 || rightDeg > 0) return Math.max(leftDeg, rightDeg);
	}

	// Simple variable x (degree 1)
	if (term.type === 'variable' && term.name === variable) return 1;

	// Opposite term
	if (term.type === 'opposite') {
		return getQuadraticTermDegree(term.operand, variable);
	}

	return 0;
}

/**
 * Extract coefficient from a term of given degree.
 */
function extractQuadraticCoeff(term: MathNode, variable: string, degree: number): string {
	// Simple cases
	if (term.type === 'variable' && term.name === variable && degree === 1) {
		return '1';
	}
	if (
		term.type === 'superscript' &&
		term.base.type === 'variable' &&
		term.base.name === variable &&
		degree === 2
	) {
		return '1';
	}
	if (term.type === 'opposite') {
		const inner = extractQuadraticCoeff(term.operand, variable, degree);
		return inner === '1' ? '-1' : `-${inner}`;
	}
	if (term.type === 'multiplication') {
		// Find which side has the variable
		const leftDeg = getQuadraticTermDegree(term.left, variable);
		const rightDeg = getQuadraticTermDegree(term.right, variable);
		if (leftDeg === degree) return toCustom(term.right);
		if (rightDeg === degree) return toCustom(term.left);
	}
	return toCustom(term);
}

/**
 * Les deux premières étapes du second degré quand un paramètre s'appelle a, b
 * ou c (V96) : coefficients nommés par leur rôle, Δ calculé avec leurs
 * valeurs. Le signe de Δ dépend alors du paramètre : on s'arrête à Δ, comme
 * pour tout Δ littéral.
 */
function quadraticStepsWithoutLetterNames(
	standardExpr: MathNode,
	variable: string,
	{ a, b, c }: { a: string; b: string; c: string }
): PedagogicalStep[] {
	const formula = `(${b})^2 - 4*(${a})*(${c})`;
	const parsed = parse(formula).ast;
	const value = parsed ? toCustom(canonicalForm(parsed)) : null;
	return [
		{
			description: 'On identifie les coefficients',
			transformation: `${toCustom(standardExpr)} = 0`,
			result: `coefficient de ${variable}^2 : ${a}, coefficient de ${variable} : ${b}, terme constant : ${c}`
		},
		{
			description: 'On calcule le discriminant',
			transformation: `Delta = ${formula}`,
			result: value === null ? `Delta = ${formula}` : `Delta = ${formula} = ${value}`
		}
	];
}

/**
 * Generate pedagogical steps for a quadratic equation.
 * Shows: identify coefficients, compute discriminant, interpret, apply formula.
 */
function generateQuadraticPedagogicalSteps(
	equation: RelationNode,
	variable: string,
	solutions: readonly { value: MathNode; approximate?: number }[]
): PedagogicalStep[] {
	const steps: PedagogicalStep[] = [];
	const lhs = equation.left;
	const rhs = equation.right;

	// Get left - right to have standard form = 0
	const standardExpr =
		toCustom(rhs) === '0' ? lhs : { type: 'addition' as const, left: lhs, right: opposite(rhs) };

	// Extract coefficients
	const coeffs = extractQuadraticCoeffsForDisplay(standardExpr, variable);
	if (!coeffs) return steps;

	const { a, b, c } = coeffs;

	// V96 : un paramètre qui s'appelle a, b ou c (x² − ab = 0) se confondrait
	// avec les coefficients (« a = 1, b = 0, c = -ab ») : on les nomme alors par
	// leur rôle, et Δ s'écrit avec leurs valeurs, jamais avec les lettres.
	const parameters = getVariables(standardExpr);
	parameters.delete(variable);
	if (['a', 'b', 'c'].some((letter) => parameters.has(letter))) {
		return quadraticStepsWithoutLetterNames(standardExpr, variable, { a, b, c });
	}

	// Step 1: Identify coefficients
	steps.push({
		description: 'On identifie les coefficients',
		transformation: `a${variable}^2 + b${variable} + c = 0`,
		result: `a = ${a}, b = ${b}, c = ${c}`
	});

	// Step 2: Compute discriminant
	// Delta = b^2 - 4ac
	const bSquaredVal = evalSimplify(parse(`(${b})^2`).ast!);
	const fourACVal = evalSimplify(parse(`4*${a}*${c}`).ast!);
	const deltaVal = evalSimplify(parse(`(${b})^2 - 4*${a}*${c}`).ast!);
	const deltaStr = toCustom(deltaVal);

	const bSquaredStr = toCustom(bSquaredVal);
	const fourACStr = toCustom(fourACVal);
	// Handle the subtraction display: if 4ac is negative, show as + |4ac|
	const fourACNum = parseFloat(fourACStr);
	const discriminantCalc =
		fourACNum < 0
			? `Delta = ${bSquaredStr} + ${toCustom(negate(fourACVal))} = ${deltaStr}`
			: `Delta = ${bSquaredStr} - ${fourACStr} = ${deltaStr}`;

	steps.push({
		description: 'On calcule le discriminant',
		transformation: `Delta = b^2 - 4ac`,
		result: discriminantCalc
	});

	// Step 3: Interpret discriminant
	const deltaNum = parseFloat(deltaStr);
	// Δ littéral (x² = a : Δ = 4a) : son signe dépend du paramètre. `parseFloat`
	// rendait NaN, lu comme « Δ < 0, pas de solution reelle » juste au-dessus
	// de x = ±√a (2026-10-13). On s'arrête au calcul de Δ.
	if (Number.isNaN(deltaNum)) return steps;
	let interpretation: string;
	if (deltaNum > 0) {
		interpretation = `Delta = ${deltaStr} > 0, deux solutions reelles`;
	} else if (deltaNum === 0) {
		interpretation = `Delta = ${deltaStr} = 0, une solution double`;
	} else {
		interpretation = `Delta = ${deltaStr} < 0, pas de solution reelle`;
		steps.push({
			description: 'On interprete le discriminant',
			transformation: `Delta = ${deltaStr}`,
			result: interpretation
		});
		return steps;
	}

	steps.push({
		description: 'On interprete le discriminant',
		transformation: `Delta = ${deltaStr}`,
		result: interpretation
	});

	// Step 4: Apply quadratic formula
	// Handle -b display: if b is negative, -b is positive
	const bNum = parseFloat(b);
	const negBStr = bNum < 0 ? toCustom(negate(parse(b).ast!)) : `-${b}`;

	if (deltaNum === 0) {
		// Double solution: x = -b / (2a)
		const solutionStr = solutions.length > 0 ? toCustom(solutions[0].value) : `${negBStr}/(2×${a})`;
		steps.push({
			description: 'On applique la formule',
			transformation: `${variable} = -b / (2a)`,
			result: `${variable} = ${solutionStr}`
		});
	} else {
		// Two solutions: x = (-b ± sqrt(Delta)) / (2a)
		const sqrtDelta = `sqrt(${deltaStr})`;
		steps.push({
			description: 'On applique la formule quadratique',
			transformation: `${variable} = (-b ± sqrt(Delta)) / (2a)`,
			result: `${variable} = (${negBStr} ± ${sqrtDelta}) / (2×${a})`
		});

		// Show both solutions
		if (solutions.length >= 2) {
			const sol1Str = toCustom(solutions[0].value);
			const sol2Str = toCustom(solutions[1].value);
			steps.push({
				description: 'On simplifie les solutions',
				transformation: `${variable} = (${negBStr} + ${sqrtDelta}) / (2×${a}), ${variable} = (${negBStr} - ${sqrtDelta}) / (2×${a})`,
				result: `${variable} = ${sol1Str} ou ${variable} = ${sol2Str}`
			});
		}
	}

	return steps;
}

/** Les options de `.solve`, reconnues seulement comme mots entiers, en tête. */
const SOLVE_FLAGS: ReadonlySet<string> = new Set(['--verbose', '-v', '--quiet', '-q']);

// =============================================================================
// Solve Command
// =============================================================================

/**
 * Solve command - solves equations symbolically.
 *
 * Parses the input equation and computes its solutions
 * with step-by-step explanations in French.
 *
 * @example
 * ```
 * > .solve 2x + 4 = 0
 * Equation lineaire: 2x + 4 = 0
 * Solution: x = -2
 *
 * > .solve --verbose x^2 - 5x + 6 = 0
 * Equation quadratique: x^2 - 5x + 6 = 0
 * Coefficients: a = 1, b = -5, c = 6
 * Discriminant: Delta = 25 - 24 = 1 > 0
 * Deux solutions reelles distinctes
 * x_1 = (5 - 1) / 2 = 2
 * x_2 = (5 + 1) / 2 = 3
 * ```
 */
export class SolveCommand extends BaseCommand {
	readonly name = 'solve';
	readonly aliases = ['s', 'resoudre'] as const;
	readonly description = 'Solve equation: .solve [--verbose|-v] [--quiet|-q] equation[ ; variable]';
	readonly usage = 'solve [options] <equation>[ ; <variable>]';
	readonly requiresAst = false;

	override getOptionDefinitions(): readonly OptionDefinition[] {
		return [
			{ flag: '--verbose', description: 'Show detailed steps' },
			{ flag: '-v', description: 'Short for --verbose' },
			{ flag: '--quiet', description: 'Show only the result' },
			{ flag: '-q', description: 'Short for --quiet' }
		];
	}

	/**
	 * La réponse brute de `.solve` est son LaTeX (`S = …`, `x = …`), écrit par
	 * chaque chemin du solveur depuis ses données structurées.
	 */
	execute(ctx: CommandContext): CommandResult {
		const result = this.solveInput(ctx);
		return result.success && result.latex !== undefined
			? { ...result, answer: result.latex }
			: result;
	}

	private solveInput(ctx: CommandContext): CommandResult {
		const options = this.parseOptions(ctx);
		const { verbosity } = options;
		// Langue interne (ADR 0046) : la virgule décimale est traduite par la porte
		const input = options.input;

		if (!input) {
			return {
				success: false,
				output: '',
				// Tapée seule : un refus écrit pour l'élève (V247)
				error: {
					code: 'INPUT_REFUSED',
					message:
						'Rien à résoudre : écris une équation après « résoudre », comme résoudre x^2-3x+1=0.'
				}
			};
		}

		// `sin x` sans parenthèses : refusé, jamais lu s·i·n·x (décision de David)
		const bare = bareFunctionName(input);
		if (bare !== null) {
			return {
				success: false,
				output: '',
				error: { code: 'BARE_FUNCTION', message: bareFunctionMessage(bare) }
			};
		}

		// Variable explicite après un point-virgule, sinon x
		const reading = readCommandArguments('solve', input);
		if (!reading.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'COMMAND_SYNTAX', message: reading.message }
			};
		}
		// Deux équations, séparées par « et » ou « ; » : un système (K9b). Ses
		// inconnues sont ses deux lettres libres : une variable tapée est ignorée
		const system = systemEquations(reading.args.expression);
		if (system !== null) return solveSystem(system, reading.args.interval, ctx);
		const { variable: explicitVariable } = reading.args;
		// `<-` est l'affectation du terminal (`x <- 5`, lue par le REPL avant le
		// parseur) : dans une inéquation, c'est « < » suivi d'un moins. Sans ça,
		// `sqrt(x)<-1` répondait « Je n'ai pas su lire » (2026-10-08).
		const expression = reading.args.expression.replace(/<-/g, '< -');

		// Une fonction par morceaux de l'appelant : morceau par morceau, ou le refus (PR C6a)
		const onPieces = this.solveOnPiecewise(expression, reading.args.interval, ctx);
		if (onPieces !== null) return onPieces;

		// Parse the expression with state-aware parser options
		const parserOptions = ctx.evalState
			? { evalState: ctx.evalState, expandFunctions: true }
			: undefined;
		const parseResult = parse(expression, parserOptions);

		if (parseResult.errors.length > 0 || !parseResult.ast) {
			const errorMsg = parseResult.errors[0]?.message ?? 'Failed to parse equation';
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: errorMsg }
			};
		}

		// Les degrés lus comme par les autres commandes du registre (PR 2c) : une
		// valeur remarquable est calculée (`cos(60°)x = 1` → `½x = 1`), un angle
		// quelconque reste écrit (`cos(20°)`) — le solveur ne lisait que `ctx.input`
		const read = remarkableValuesInTrigonometry(parseResult.ast);

		// Une inéquation est résolue elle aussi (plus bas, `solveInequalityRelation`) :
		// toute inéquation tapée dans l'atelier répondait « Je n'ai pas su lire
		// cette expression » (2026-10-08), alors que `solveInequality` sait faire
		if (!isRelation(read) || (read.relation !== '=' && !INEQUALITY_RELATIONS.has(read.relation))) {
			return {
				success: false,
				output: '',
				// Un refus écrit pour l'élève, montré tel quel par la conduite (V216)
				error: {
					code: 'INPUT_REFUSED',
					message: 'L’entrée doit être une équation, comme 2x + 3 = 0.'
				}
			};
		}

		// Les inconnues indicées (`u_n`, `x_1`, `u_{n+1}`) deviennent des variables
		// ordinaires, nommées comme `chosenVariable` les nomme. Sans ça, la
		// variable était devinée sur l'arbre réécrit (`u_n`) et le solveur
		// recevait l'arbre BRUT, où `u_n` est un indice de base `u` : `.résoudre
		// u_n+1=3` répondait « Type d'equation non supporte » (2026-10-08).
		const flattened = indexVariables(read).node;
		let relation: RelationNode = isRelation(flattened) ? flattened : read;

		const chosen = chosenVariable(explicitVariable, parserOptions, {
			node: relation,
			bound: ctx.evalState?.bindings.keys(),
			label: keywordCommandLabel('solve')
		});
		if (!chosen.ok) {
			// Une suite appelée au rang n, et une autre lettre (`u(n) > b`) : « précise la
			// variable … pour n » menait au refus des rangs — on le dit tout de suite
			const state = ctx.evalState;
			const onRanks =
				explicitVariable === null &&
				state !== undefined &&
				sequencesCalledAtRank(expression, (name) => isExplicitSequence(state, name)).length > 0;
			return onRanks
				? {
						success: false,
						output: '',
						error: { code: EQUATION_UNSOLVED, message: OTHER_LETTERS_ON_RANKS },
						onRanks: true
					}
				: {
						success: false,
						output: '',
						error: { code: 'AMBIGUOUS_VARIABLE', message: chosen.message }
					};
		}
		// Variable tapée absente d'une équation qui en contient d'autres : on ne
		// résout pas « en t » ce qui n'a pas de t (revue #962)
		if (explicitVariable !== null) {
			const present = getVariables(relation);
			if (present.size > 0 && !present.has(chosen.variable)) {
				return {
					success: false,
					output: '',
					error: {
						code: 'COMMAND_SYNTAX',
						message: `« ${explicitVariable} » n’apparaît pas dans l’équation.`
					}
				};
			}
		}
		// Plus d'indication « Calcul par rapport à x » : sans variable tapée, elle
		// est devinée ou exigée (décision de David, 2026-10-08, Q1)
		const hint: string | null = null;

		// Une lettre posée (`a := 2`) est une valeur : `a x = 4` se résout en
		// `2x = 4` (PR 2c ; l'Atelier remplace ses noms avant d'appeler le registre)
		const values = Object.fromEntries(
			[...(ctx.evalState?.bindings ?? [])].filter(([name]) => name !== chosen.variable)
		);
		const given = substitute(relation, values);
		if (isRelation(given)) relation = given;
		const writing: SolutionWriting = {
			decimal: hasDecimalLiteral(relation),
			angles: anglesAsTyped(relation),
			// E54 : la ligne TAPÉE (`cos(60°)` y est encore un angle en degrés)
			degrees: familyInDegrees(parseResult.ast, relation)
		};
		// Le solveur calcule en radians (V127) : il lisait la valeur de `cos(20°)`
		// comme le cosinus de 20 radians — `cos(x) = 2cos(20°)` avait des solutions.
		// L'écriture (`writing`) rend ensuite aux angles leurs degrés
		const inRadians = radiansInTrigonometry(relation);
		const solvable: RelationNode = isRelation(inRadians) ? inRadians : relation;
		// Une ligne qui appelle une suite explicite (`u(n) = 11`, `u_n > 100`) : n est
		// un rang entier (PR « n entier ») ; `null` — la réponse sur ℝ, comme avant
		// Décidé par la ligne (une suite appelée au rang n), pas par la lettre devinée :
		// `u(n) = 5` avec u constante n'a plus de lettre
		const ranked =
			explicitVariable === null || explicitVariable === RANK
				? this.solveOnSequenceRanks(expression, solvable, reading.args.interval, ctx)
				: null;
		if (ranked !== null) return ranked;
		const solved = this.solveRead(solvable, chosen.variable, reading.args.interval, {
			parserOptions,
			verbosity,
			ctx,
			hint,
			writing,
			typed: explicitVariable === null ? expression : `${expression} ; ${explicitVariable}`
		});
		return this.refusedForParameter(solved, relation, chosen.variable, ctx, {
			inInterval: reading.args.interval !== null
		});
	}

	/**
	 * `.résoudre f(x) = 4` quand f est par morceaux chez l'appelant : la réponse,
	 * morceau par morceau (`piecewise-solve.ts`), ou le refus de ce qui ne se résout
	 * pas ainsi ; `null` : la ligne ne cite aucune fonction par morceaux.
	 */
	private solveOnPiecewise(
		expression: string,
		interval: string | null,
		ctx: CommandContext
	): CommandResult | null {
		const piecewise = ctx.evalState?.piecewise;
		if (piecewise === undefined) return null;
		const label = keywordCommandLabel('solve');
		const typed = interval === null ? expression : `${expression} dans ${interval}`;
		const equation = piecewiseEquationOf(piecewise, typed, label);
		if (equation.kind === 'none') return null;
		const refused = (message: string): CommandResult => ({
			success: false,
			output: '',
			error: { code: EQUATION_UNSOLVED, message }
		});
		if (equation.kind === 'refusal') return refused(equation.message);
		const pieces = piecewise.get(equation.name)?.pieces;
		const tree = parse(expression, { evalState: ctx.evalState }).ast;
		if (pieces === undefined || tree === undefined) {
			return refused(piecewiseCommandMessage({ name: equation.name, itself: true }, label));
		}
		const solved = solveOnPieces(tree, equation, pieces, EQUATION_UNSOLVED_MESSAGE);
		if (!solved.ok) return refused(solved.message);
		return { success: true, output: solved.solved.text, latex: solved.solved.latex };
	}

	/**
	 * `.résoudre` d'une ligne qui appelle une suite explicite de la session, sur
	 * les rangs entiers (`integer-ranks.ts`, partagé avec l'Atelier) ; `null` pour
	 * toute autre ligne, ou quand la réponse du moteur reste (seuil en ln, refus).
	 */
	private solveOnSequenceRanks(
		typed: string,
		relation: RelationNode,
		interval: string | null,
		ctx: CommandContext
	): CommandResult | null {
		const state = ctx.evalState;
		if (state === undefined) return null;
		const sequences = sequencesCalledAtRank(typed, (name) => isExplicitSequence(state, name)).map(
			(name) => ({ name, body: explicitSequenceBody(state, name) })
		);
		if (sequences.length === 0) return null;
		const refused = (message: string): CommandResult => ({
			success: false,
			output: '',
			error: { code: EQUATION_UNSOLVED, message },
			onRanks: true
		});
		const bodies = sequences.flatMap(({ name, body }) =>
			body === null ? [] : [{ name, body, startsAt: state.firstRanks?.get(name) ?? 0 }]
		);
		const setting = rankSetting(bodies, interval);
		if (!setting.ok) return refused(setting.message);
		const answer = solveOnRanks(relation, setting.value);
		// Un seuil en ln : la réponse (ou le refus) du moteur
		if (answer === 'threshold') return null;
		if (answer === 'letters') return refused(OTHER_LETTERS_ON_RANKS);
		if (!answer.ok) return refused(answer.message);
		return {
			success: true,
			onRanks: true,
			output: answer.text,
			latex: answer.latex,
			...(answer.note !== undefined && { note: answer.note })
		};
	}

	/** La relation lue, résolue : dans un intervalle, inéquation, équation. */
	private solveRead(
		relation: RelationNode,
		variable: string,
		interval: string | null,
		how: {
			readonly parserOptions: Parameters<typeof parse>[1];
			readonly verbosity: SolvingVerbosity;
			readonly ctx: CommandContext;
			readonly hint: string | null;
			readonly writing: SolutionWriting;
			/** L'équation tapée (variable comprise), citée par le refus sans intervalle */
			readonly typed: string;
		}
	): CommandResult {
		const { parserOptions, verbosity, ctx, hint, writing, typed } = how;
		// `dans [a ; b]` : les solutions dans l'intervalle (décision de David, 2026-10-08)
		if (interval !== null) {
			return this.solveInInterval(relation, variable, interval, parserOptions, writing);
		}

		if (relation.relation !== '=') {
			return this.withHint(this.solveInequalityRelation(relation, variable, writing), hint);
		}

		try {
			// Solve the equation
			const result = solve(relation, {
				variable: variable,
				verbosity
			});

			// Échec du solveur (aucun ne s'applique) : un refus en français, jamais
			// « Type d'equation non supporte: unknown » montré tel quel (revue,
			// 2026-10-09 : `.résoudre u_0*q^n=10 pour n`). Une absence de solution
			// DÉMONTRÉE n'est pas un échec (`isSolverFailure`).
			if (isSolverFailure(result)) {
				const letters = parameterLetters(relation, variable, ctx.evalState?.bindings.keys());
				return {
					success: false,
					output: '',
					error: {
						code: EQUATION_UNSOLVED,
						message:
							letters.length > 0 ? parameterMessage(letters) : unsolvedWithoutIntervalMessage(typed)
					}
				};
			}

			// Une identité sur un domaine qu'on n'a pas su déterminer
			// (`\frac{x^5-x+1}{x^5-x+1}=1`) : « S = ℝ » serait faux, on le dit
			if (result.status === 'infinite' && result.domainUnresolved !== undefined) {
				return {
					success: false,
					output: '',
					error: { code: EQUATION_UNSOLVED, message: EQUATION_UNSOLVED_MESSAGE }
				};
			}

			// Format output with toggle support
			const formatted = this.formatOutputWithToggle(relation, result, verbosity, ctx, writing);
			// Les solutions en LaTeX, bâties sur le résultat STRUCTURÉ : le texte
			// (`{1/2}sqrt(2)`) ne se relit pas, et `ast` ne porte que la première
			const latex = solutionsLatex(result, writing);
			// Leurs valeurs approchées, pour le bouton ≈ de l'atelier
			const approximateLatex = latex === null ? null : solutionsApproximationLatex(result);
			// Les solutions rangées, à pleine précision (C10a-N4)
			const quantities = latex === null ? null : solutionQuantities(result);
			// Et leurs points, abscisse et ordonnée (C10b-1) : un ensemble fini, comme
			// les grandeurs ; pas en degrés (l'abscisse calculée est en radians)
			const points =
				quantities === null || writing.degrees === true
					? null
					: solutionPoints(relation, variable, result.solutions, writing.decimal);
			return this.withHint(
				latex === null
					? formatted
					: {
							...formatted,
							latex,
							...(approximateLatex !== null && { approximateLatex }),
							...(quantities !== null && { quantities }),
							...(points !== null && { points })
						},
				hint
			);
		} catch (err) {
			if (err instanceof SolveError) {
				const message = err.details ? `${err.message}: ${err.details}` : err.message;
				return {
					success: false,
					output: '',
					error: { code: 'PARSE_ERROR', message }
				};
			}

			const message = err instanceof Error ? err.message : 'Erreur inconnue lors de la resolution';
			return {
				success: false,
				output: '',
				error: { code: 'UNKNOWN_ERROR', message }
			};
		}
	}

	/**
	 * V57 (Q5, David, 2026-10-14) : la résolution qui DIVISE par un paramètre
	 * non posé est refusée — `a x = 4` ne répond pas `4/a`, faux pour a = 0.
	 * Après le moteur, ses refus d'abord ; une inéquation qu'il ne sait pas
	 * résoudre (`a x > 1`) reçoit ce refus-là, qui dit pourquoi. Descendu de
	 * l'Atelier le 2026-11-09 (registre-reference, PR 2c).
	 */
	private refusedForParameter(
		result: CommandResult,
		relation: RelationNode,
		variable: string,
		ctx: CommandContext,
		where: { readonly inInterval: boolean }
	): CommandResult {
		if (!result.success && result.error?.code !== INEQUALITY_UNSOLVED) return result;
		if (isRelation(relation.left)) return result;
		const parameters = parameterLetters(relation, variable, ctx.evalState?.bindings.keys());
		// Dans un intervalle : une solution qui dépend d'un paramètre ne s'y place pas
		const placed = where.inInterval
			? parameterIntervalRefusal(relation, variable, parameters)
			: null;
		if (placed !== null) {
			return { success: false, output: '', error: { code: PARAMETER_DEPENDS, message: placed } };
		}
		const message = parameterSolveRefusal(
			relation,
			variable,
			parameters,
			result.success ? result.latex : undefined
		);
		return message === null
			? result
			: { success: false, output: '', error: { code: PARAMETER_DEPENDS, message } };
	}

	/**
	 * Une inéquation : l'ensemble de `solveInequality` (tableau de signes, domaine
	 * de définition compris — √x < 2 donne [0 ; 4[, pas ]-∞ ; 4[). Un signe
	 * qu'on n'a pas pu établir sur un morceau : on le DIT, sans ensemble faux.
	 */
	private solveInequalityRelation(
		inequality: RelationNode,
		variable: string,
		writing: SolutionWriting
	): CommandResult {
		const unsolved: CommandResult = {
			success: false,
			output: '',
			error: { code: INEQUALITY_UNSOLVED, message: INEQUALITY_UNSOLVED_MESSAGE }
		};
		try {
			const result = solveInequality(inequality, { variable });
			if (result.status === 'partial') return unsolved;
			// Une borne seulement approchée : l'ensemble en valeurs décimales (V190)
			const approximate = approximateInequalitySet(
				result.solution,
				result.signTable?.zeros ?? [],
				variable,
				writing
			);
			if (approximate !== null) {
				return { success: true, output: approximate.text, latex: approximate.latex };
			}
			const latex = inequalitySolutionLatex(result.solution, variable, writing);
			if (latex === null) return unsolved;
			// Un seuil en ln (`0.8^n < 0.1`) : `n > ln(0.1)/ln(0.8) ≈ 10.32`, comme le LaTeX
			const threshold = inequalityThresholdText(result.solution, variable);
			return {
				success: true,
				output:
					threshold ??
					`S = ${formatInterval(domainWritten(withRealLineWritten(result.solution), writing))}`,
				latex
			};
		} catch {
			return unsolved;
		}
	}

	/**
	 * `.résoudre 0,8^n < 0,1 dans [0 ; 100]` : l'ensemble de l'inéquation (celui
	 * de `solveInequalityRelation`) intersecté avec l'intervalle. Non résolue sur
	 * ℝ (`tan x ⩾ 0`, `sin x > 0`, périodiques) : résolue sur l'intervalle seul
	 * (L181). Une borne en ln reçoit sa valeur approchée, comme un seuil (#980) :
	 * `S = ]\dfrac{\ln(0.1)}{\ln(0.8)} ; 100] \text{ avec } … \approx 10.32`.
	 */
	private solveInequalityInInterval(
		inequality: RelationNode,
		variable: string,
		domain: Domain,
		writing: SolutionWriting
	): CommandResult {
		const unsolved: CommandResult = {
			success: false,
			output: '',
			error: { code: INEQUALITY_UNSOLVED, message: INEQUALITY_UNSOLVED_MESSAGE }
		};
		try {
			const whole = solveInequality(inequality, { variable });
			const result =
				whole.status === 'partial' ? solveInequality(inequality, { variable, domain }) : whole;
			if (result.status === 'partial') return unsolved;
			const restricted = intersect(result.solution, domain);
			// Une borne seulement approchée : en valeurs décimales (V190, revue de C10a)
			const approximate = approximateInequalitySet(
				restricted,
				result.signTable?.zeros ?? [],
				undefined,
				writing
			);
			if (approximate !== null) {
				return { success: true, output: approximate.text, latex: approximate.latex };
			}
			const set = inequalitySolutionLatex(restricted, undefined, writing);
			if (set === null) return unsolved;
			if (isEmpty(restricted)) {
				return { success: true, output: 'Pas de solution dans cet intervalle', latex: set };
			}
			const bounds = logarithmicBounds(restricted);
			return {
				success: true,
				output: `S = ${formatInterval(domainWritten(restricted, writing))}${bounds.map((b) => ` avec ${b.text}`).join('')}`,
				latex: `${set}${bounds.map((b) => ` \\text{ avec } ${b.latex}`).join('')}`
			};
		} catch {
			return unsolved;
		}
	}

	/**
	 * Le solveur a trouvé une famille périodique, gardée ou écartée (`cos x/√x`) :
	 * ses solutions ne se cherchent pas par balayage (PR C10b-1), ni ne
	 * s'énumèrent sur un ensemble non borné (`√(x − 2) cos x = 0 dans
	 * [0 ; +∞[` rendait {2 ; 3π/2}, revue de la PR 2 d'ecarts-mathast-solveur).
	 */
	private hasPeriodicFamily(equation: RelationNode, variable: string): boolean {
		try {
			const result = solve(equation, { variable });
			return (
				result.periodicSolutions !== undefined || result.droppedPeriodicSolutions !== undefined
			);
		} catch {
			return false;
		}
	}

	/**
	 * L'ensemble écrit après `dans`. Un intervalle BORNÉ à la française
	 * (`[0 ; 2\pi]`) garde son écriture ; sinon, tout ce que lit le parseur
	 * des réponses d'élève : borne infinie (`[0 ; +∞[`), réunion, `ℝ \ {0}` —
	 * l'ensemble d'une fonction de l'atelier (lot 2 de
	 * `docs/archive/wip/atelier-intervalle-phase0.md`).
	 */
	private readSolvingDomain(
		asked: string,
		variable: string,
		parserOptions: Parameters<typeof parse>[1]
	):
		| {
				ok: true;
				domain: Domain;
				intervalLatex: string;
				intervalText: string;
				/** Toutes les bornes finies : une famille périodique s'y énumère */
				bounded: boolean;
		  }
		| { ok: false; message: string } {
		const text = asked;
		const typed = asked.trim();
		// Langue interne (ADR 0046) : le point est décimal et « ; » sépare les bornes.
		// Une virgule COLLÉE entre deux chiffres n'est ni l'un ni l'autre — le parseur
		// des ensembles d'élève, plus bas, la lirait à la française. Suivie d'une
		// espace (`[0, 2]`), elle sépare : même règle que la virgule décimale de la porte
		if (/\d,\d/.test(text)) {
			return {
				ok: false,
				message: `Écris l'intervalle avec des crochets et « ; » : dans [0 ; 2π], pas « ${typed} ».`
			};
		}
		const written = /^([[\]])\s*(.+?)\s*;\s*(.+?)\s*([[\]])$/s.exec(text.trim());
		const lower = written === null ? undefined : parse(written[2], parserOptions).ast;
		const upper = written === null ? undefined : parse(written[3], parserOptions).ast;
		const finite = (node: MathNode | undefined): node is MathNode => {
			if (node === undefined) return false;
			const value = evaluate(node, { mode: 'decimal' });
			return (
				value.status === 'value' && typeof value.value === 'number' && Number.isFinite(value.value)
			);
		};
		if (written === null || !finite(lower) || !finite(upper)) {
			// Pas un intervalle borné : le parseur des ensembles d'élève
			const student = parseStudentDomain(text, variable);
			if (student.success && !isEmpty(student.domain) && student.domain.kind !== 'universal') {
				const set = inequalitySolutionLatex(student.domain);
				if (set !== null) {
					return {
						ok: true,
						domain: student.domain,
						intervalLatex: set.replace(/^S = /, ''),
						intervalText: formatInterval(student.domain),
						bounded:
							student.domain.kind === 'interval_set' &&
							student.domain.intervals.every(
								(i) => i.lower.value.type !== 'infinity' && i.upper.value.type !== 'infinity'
							)
					};
				}
			}
			return {
				ok: false,
				message:
					written === null
						? `Écris l'intervalle avec des crochets et « ; » : dans [0 ; 2π], pas « ${typed} ».`
						: `Les bornes de l'intervalle doivent être des nombres : « ${typed} ».`
			};
		}
		const lowerNumber = evaluate(lower, { mode: 'decimal' });
		const upperNumber = evaluate(upper, { mode: 'decimal' });
		const lowerValue = lowerNumber.status === 'value' ? Number(lowerNumber.value) : NaN;
		const upperValue = upperNumber.status === 'value' ? Number(upperNumber.value) : NaN;
		const closed = written[1] === '[' && written[4] === ']';
		if (lowerValue > upperValue || (lowerValue === upperValue && !closed)) {
			return {
				ok: false,
				message: `Intervalle inversé ou vide : la plus petite borne d'abord, comme dans [${written[3]} ; ${written[2]}].`
			};
		}
		return {
			ok: true,
			domain: intervalSet([
				interval(
					written[1] === '[' ? closedEndpoint(lower) : openEndpoint(lower),
					written[4] === ']' ? closedEndpoint(upper) : openEndpoint(upper)
				)
			]),
			intervalLatex: `\\left${written[1]}${toLatex(lower)} ; ${toLatex(upper)}\\right${written[4]}`,
			intervalText: `${written[1]}${written[2]} ; ${written[3]}${written[4]}`,
			bounded: true
		};
	}

	/**
	 * Résoudre dans un intervalle (`[0 ; 2\pi]`, `]0 ; 1]`, `[0 ; +∞[`, une
	 * réunion — `readSolvingDomain`). Les zéros de `gauche − droite` sur ce domaine, familles
	 * périodiques comprises (`findZerosWithStatus`, celui des tableaux de signes).
	 */
	private solveInInterval(
		equation: RelationNode,
		variable: string,
		asked: string,
		parserOptions: Parameters<typeof parse>[1],
		writing: SolutionWriting
	): CommandResult {
		const fail = (message: string): CommandResult => ({
			success: false,
			output: '',
			error: { code: 'COMMAND_SYNTAX', message }
		});
		const read = this.readSolvingDomain(asked, variable, parserOptions);
		if (!read.ok) return fail(read.message);
		const { intervalLatex, intervalText, bounded } = read;
		// V129 (David, 2026-11-26) : quand la réponse s'écrit en degrés, l'intervalle
		// se lit en degrés lui aussi — `dans [0;360]` est un tour, pas 360 radians.
		// Le calcul reste en radians : les bornes y sont converties
		// Seulement si l'inconnue est un angle (dans un sin, cos, tan) : `x^2 =
		// cos(20°) dans [0;5]` cherche un nombre entre 0 et 5. Une équation seulement :
		// l'ensemble d'une inéquation s'écrit en radians, son intervalle se lit de même
		const degreeDomain =
			writing.degrees === true && equation.relation === '=' && isAngleUnknown(equation, variable)
				? domainOfDegrees(read.domain)
				: null;
		const domain = degreeDomain ?? read.domain;
		// Une inéquation : son ensemble solution, restreint à l'intervalle
		if (equation.relation !== '=') {
			return this.solveInequalityInInterval(equation, variable, domain, writing);
		}
		// Identité (`x = x`, `0 = 0`) : tout l'intervalle ; impossible : ∅ — comme
		// sans `dans`, puis restreint à l'intervalle
		try {
			const whole = solve(equation, { variable });
			if (whole.status === 'infinite') {
				// Tout le DOMAINE dans l'intervalle, pas tout l'intervalle :
				// `\frac{|x|-2}{|x|-2}=1 dans [-5;5]` rendait [-5 ; 5] (écart V43)
				// Exclusion périodique, condition : `intersect` la perdrait en silence
				// (sin x / sin x = 1 dans [-1 ; 3] gardait 0) ; domaine non déterminé
				// (x⁵ − x + 1 ≠ 0) : trop grand. On ne sait pas, on le dit
				const definedOn = whole.domain ?? { kind: 'universal' };
				if (
					whole.domainUnresolved !== undefined ||
					(definedOn.kind !== 'universal' &&
						definedOn.kind !== 'interval_set' &&
						definedOn.kind !== 'empty')
				) {
					return {
						success: false,
						output: '',
						error: { code: EQUATION_UNSOLVED, message: EQUATION_UNSOLVED_MESSAGE }
					};
				}
				// Un point interdit hors de l'intervalle disparaît, sur une borne il l'ouvre
				const restricted = normalizeExcludedPoints(intersect(definedOn, domain));
				if (formatInterval(restricted) === formatInterval(domain)) {
					return {
						success: true,
						output: `Tous les nombres de ${intervalText}`,
						latex: `S = ${intervalLatex}`
					};
				}
				const set = inequalitySolutionLatex(restricted, undefined, writing) ?? 'S = \\emptyset';
				return isEmpty(restricted)
					? { success: true, output: 'Pas de solution dans cet intervalle', latex: set }
					: { success: true, output: `S = ${formatInterval(restricted)}`, latex: set };
			}
			if (whole.status === 'no-solution' && !isSolverFailure(whole)) {
				return { success: true, output: 'Pas de solution', latex: 'S = \\emptyset' };
			}
		} catch {
			// Le solveur ne sait pas : les zéros sur l'intervalle prennent le relais
		}
		// Une famille périodique sur un ensemble NON borné (`sin(x) = 0` sur
		// [0 ; +∞[) : `findZeros` n'en rendrait que les premiers termes — une
		// réponse finie, donc fausse (revue du lot 2 de l'intervalle)
		if (!bounded && this.hasPeriodicFamily(equation, variable)) {
			return {
				success: false,
				output: '',
				error: { code: EQUATION_UNSOLVED, message: INFINITELY_MANY_MESSAGE }
			};
		}
		const difference = subtract(equation.left, equation.right);
		const found = findZerosWithStatus(difference, variable, domain);
		let zeros: readonly ZeroInfo[] = found.zeros;
		// Une lettre libre (`a e^x = x + 2`) : le refus du paramètre, comme sans
		// `dans` ; le balayage n'y verrait que des NaN (revue de C10b-1)
		const letters = parameterLetters(equation, variable);
		// Sur UN intervalle borné, le balayage complète toujours l'exact (PR
		// C10b-1) ; en degrés, sur une réunion, un intervalle non borné, avec un
		// paramètre : la réponse ou le refus d'avant. Une famille périodique trop
		// nombreuse (énumération tronquée) : 200 échantillons n'en verraient
		// qu'une partie. Un échec de RÉSOLUTION, pas de lecture — l'atelier
		// changeait un PARSE_ERROR en « Je n'ai pas su lire cette expression »
		const completed =
			degreeDomain !== null ||
			letters.length > 0 ||
			(!found.resolved && this.hasPeriodicFamily(equation, variable))
				? null
				: completedZeros(
						difference,
						variable,
						domain,
						found.resolved
							? found.zeros
							: [...found.zeros, ...exactFactorZeros(equation, variable, domain)]
					);
		if (!found.resolved && completed === null) {
			return {
				success: false,
				output: '',
				error: {
					code: EQUATION_UNSOLVED,
					message: letters.length > 0 ? parameterMessage(letters) : EQUATION_UNSOLVED_MESSAGE
				}
			};
		}
		// L'ensemble ne se dit complet que si l'exact l'a résolu ET que le
		// balayage n'y a rien ajouté
		const approached = completed !== null && (!found.resolved || completed.added);
		if (completed !== null) {
			if (!found.resolved && completed.zeros.length === 0) {
				return {
					success: false,
					output: '',
					error: { code: EQUATION_UNSOLVED, message: NOTHING_FOUND_MESSAGE }
				};
			}
			zeros = completed.zeros;
		}
		// Les points de la réponse (C10b-1) : pas en degrés, comme sans `dans`
		const points =
			degreeDomain === null ? solutionPoints(equation, variable, zeros, writing.decimal) : null;
		// Et les solutions rangées (K9, demande de la calculatrice) : un ensemble
		// fini, en radians comme les points, sans lettre libre
		const quantities =
			degreeDomain === null && letters.length === 0
				? intervalSolutionQuantities(zeros, variable)
				: null;
		const withPoints = (result: CommandResult): CommandResult => ({
			...result,
			...(points !== null && { points }),
			...(quantities !== null && { quantities })
		});
		// Un zéro seulement approché, ou trouvé par la méthode approchée : l'ensemble
		// en valeurs décimales, comme sans `dans` (V190, revue de la PR C10a)
		if (degreeDomain === null && (approached || hasApproximateSolution(zeros))) {
			const latex = approximateSetLatex(zeros);
			const text = approximateSetText(zeros);
			if (latex !== null && text !== null) {
				return withPoints({ success: true, output: text, latex });
			}
		}
		const values = [...zeros]
			.sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0))
			.map((zero) => zero.value);
		// Les solutions en ln : décimaux gardés, comme sans `dans` ; l'ensemble des
		// solutions toujours (Q2), la valeur approchée au bouton ≈
		const written = (v: MathNode) => logarithmicExactLatex(v) ?? solutionValueLatex(v, writing);
		// Intervalle lu en degrés : solutions en degrés (tout ou rien, comme une famille)
		const inDegrees =
			degreeDomain === null || values.length === 0 ? null : degreeValues(values, writing);
		if (inDegrees !== null) {
			return {
				success: true,
				output: `S = {${inDegrees.text.join(' ; ')}}`,
				latex: `S = \\left\\{ ${inDegrees.latex.join(' \\,;\\, ')} \\right\\}`
			};
		}
		// Pas de mesure simple en degrés (`arcsin(2sin(10°))`) : l'intervalle est en
		// degrés, la réponse aussi, approchée (V136, David, 2026-12-04)
		const approximated =
			degreeDomain === null || values.length === 0 ? null : approximateDegreeValues(values);
		if (approximated !== null) {
			return {
				success: true,
				output: `S ≈ {${approximated.text.join(' ; ')}}`,
				latex: `S \\approx \\left\\{ ${approximated.latex.join(' \\,;\\, ')} \\right\\}`
			};
		}
		const latex =
			values.length === 0
				? 'S = \\emptyset'
				: `S = \\left\\{ ${values.map(written).join(' \\,;\\, ')} \\right\\}`;
		const output =
			values.length === 0
				? 'Pas de solution dans cet intervalle'
				: `S = {${values.map((v) => toCustom(exactValueToShow(writing.angles(v), { decimal: writing.decimal }))).join(' ; ')}}`;
		// Leurs valeurs approchées, pour le bouton ≈ de l'atelier
		const approximateLatex = approximateSolutionsLatex(values);
		return withPoints({
			success: true,
			output,
			latex,
			...(approximateLatex !== null && { approximateLatex })
		});
	}

	/**
	 * Lire les options (`--verbose`/`-v`, `--quiet`/`-q`) et rendre le reste.
	 *
	 * ⚠️ **Une option ne mange jamais l'expression.** L'ancien découpage
	 * cherchait `-v` n'importe où : `.solve 3-v=1 ; v` devenait « 3=1 ; v » et
	 * répondait « contradictoire » au lieu de v = 2. Une option n'est reconnue
	 * que comme MOT entier (séparé par des espaces), connu de la commande, et
	 * seulement EN TÊTE, avant l'expression (`.solve -q x^2=1`) ; partout
	 * ailleurs, c'est de l'expression — en fin, `.solve x = -v` perdait son
	 * `-v` (revue #888).
	 */
	private parseOptions(ctx: CommandContext): { input: string; verbosity: SolvingVerbosity } {
		const words = ctx.input
			.trim()
			.split(/\s+/)
			.filter((word) => word !== '');
		const flags: string[] = [];
		while (words.length > 0 && SOLVE_FLAGS.has(words[0])) flags.push(words.shift() as string);

		const verbose =
			Boolean(ctx.options['verbose'] || ctx.options['v']) ||
			flags.some((flag) => flag === '--verbose' || flag === '-v');
		const quiet =
			Boolean(ctx.options['quiet'] || ctx.options['q']) ||
			flags.some((flag) => flag === '--quiet' || flag === '-q');
		// Comme avant : « quiet » l'emporte sur « verbose »
		const verbosity: SolvingVerbosity = quiet ? 'result' : verbose ? 'detailed' : 'summarized';

		return { input: words.join(' '), verbosity };
	}

	/**
	 * Ajouter l'indication de variable (`otherVariableHint`) à la fin de chaque
	 * sortie du résultat — texte, exacte et décimale : la bascule de la
	 * console ne doit pas la faire disparaître.
	 */
	private withHint(result: CommandResult, hint: string | null): CommandResult {
		if (hint === null) return result;
		const text = (output: string | undefined) =>
			output === undefined ? undefined : output === '' ? hint : `${output}\n${hint}`;
		return {
			...result,
			output: text(result.output) ?? hint,
			...(result.exactOutput !== undefined && { exactOutput: text(result.exactOutput) }),
			...(result.decimalOutput !== undefined && { decimalOutput: text(result.decimalOutput) })
		};
	}

	/**
	 * Format output with toggle support (exact/decimal like eval).
	 */
	private formatOutputWithToggle(
		equation: import('../../types').MathNode,
		result: import('../../solve').SolveResult,
		verbosity: SolvingVerbosity,
		ctx: CommandContext,
		writing: SolutionWriting
	): CommandResult {
		// Check current mode from eval state
		const currentMode = ctx.evalState?.mode ?? 'exact';
		const eqCustom = toCustom(equation);

		// Header with equation type
		const typeLabels: Record<string, string> = {
			linear: 'lineaire',
			quadratic: 'quadratique',
			polynomial: 'polynomiale',
			exponential: 'exponentielle',
			logarithmic: 'logarithmique',
			trigonometric: 'trigonometrique',
			rational: 'rationnelle',
			mixed: 'mixte',
			constant: 'constante',
			unknown: 'inconnue'
		};

		const typeLabel = typeLabels[result.equationType] ?? result.equationType;
		const headerPrefix = `Equation ${typeLabel}`;

		// Build header lines (for detailed/summarized verbosity)
		const headerLines: string[] = [];

		// Generate pedagogical steps based on equation type
		let pedagogicalSteps: PedagogicalStep[] = [];
		if (verbosity !== 'result' && result.solutions.length > 0 && isRelation(equation)) {
			// Un membre parenthésé se raconte comme son contenu, comme le
			// solveur le lit : `(2x-3) = 0` a les étapes de `2x-3 = 0`.
			const unwrapped = unwrapGroupingMembers(equation);
			if (result.equationType === 'linear' && result.status === 'unique') {
				const solutionValue = result.solutions[0].value;
				pedagogicalSteps = generateLinearPedagogicalSteps(
					unwrapped,
					result.variable,
					solutionValue
				);
			} else if (
				result.equationType === 'quadratic' &&
				(result.status === 'unique' || result.status === 'multiple')
			) {
				pedagogicalSteps = generateQuadraticPedagogicalSteps(
					unwrapped,
					result.variable,
					result.solutions
				);
			}
		}

		// Format output based on verbosity
		if (verbosity === 'detailed' && pedagogicalSteps.length > 0) {
			// Detailed: full steps with transformations and aligned equations
			const globalAligned = formatAllStepsGloballyAligned(headerPrefix, eqCustom, pedagogicalSteps);
			headerLines.push(globalAligned.headerText);
			headerLines.push(...globalAligned.textLines);
		} else if (verbosity === 'summarized' && pedagogicalSteps.length > 0) {
			// Summarized: description + result only (no transformation), with aligned =
			const summarized = formatStepsSummarized(headerPrefix, eqCustom, pedagogicalSteps);
			headerLines.push(summarized.headerText);
			headerLines.push(...summarized.textLines);
		} else if (verbosity !== 'result') {
			// Fallback: just header
			headerLines.push(`${headerPrefix}: ${eqCustom}`);
		}

		// Handle different result statuses
		switch (result.status) {
			case 'unique':
			case 'multiple': {
				// L'ensemble des solutions, comme le LaTeX (Q2 ; texte du terminal
				// compris, David, 2026-11-04) : `S = {-2 ; 2}`, `S = {ln(3)}` ; la
				// valeur approchée au mode décimal, `S ≈ {1.0986}` (PR 2c)
				const exactSet = solutionsSetText(result.solutions, writing);
				const approximateSet = approximateSolutionsText(result.solutions);
				const periodicText = periodicSolutionsText(result, writing);
				// Une famille qui ne s'écrit pas (`sin x / (x − π)` : kπ privé de π)
				// n'est pas la liste d'une période : `S = {0}` passait pour toutes
				// les solutions (V149). Refus honnête, l'intervalle borné les énumère.
				if (periodicText === null && hasPeriodicFamily(result)) {
					return {
						success: false,
						output: '',
						error: { code: EQUATION_UNSOLVED, message: INFINITELY_MANY_MESSAGE }
					};
				}
				const exactText = periodicText ?? exactSet;
				const decimalText = periodicText ?? approximateSet ?? exactSet;
				const canToggle = periodicText === null && approximateSet !== null;

				// Build full output strings
				const headerPrefix = headerLines.length > 0 ? headerLines.join('\n') + '\n\n' : '';

				const exactOutput = headerPrefix + exactText;
				const decimalOutput = headerPrefix + decimalText;

				// Use current mode to determine initial display
				const useDecimal = currentMode === 'decimal';

				return {
					success: true,
					output: useDecimal ? decimalOutput : exactOutput,
					ast: result.solutions[0]?.value,
					exactOutput,
					decimalOutput,
					canToggle,
					showDecimalInitially: useDecimal
				};
			}

			case 'infinite': {
				// Une identité sur un domaine (`x²/x = x`) : tout le domaine
				const msg =
					result.domain === undefined || result.domain.kind === 'universal'
						? 'Solutions infinies: toute valeur est solution'
						: `Solutions infinies: toute valeur du domaine est solution, S = ${formatInterval(withRealLineWritten(result.domain))}`;
				const headerPrefix = headerLines.length > 0 ? headerLines.join('\n') + '\n\n' : '';

				return {
					success: true,
					output: headerPrefix + msg
				};
			}

			case 'no-solution': {
				// Check if this is an unsupported equation type vs truly contradictory
				const msg = result.error ? result.error : "Pas de solution: l'equation est contradictoire";
				const headerPrefix = headerLines.length > 0 ? headerLines.join('\n') + '\n\n' : '';

				return {
					success: true,
					output: headerPrefix + msg
				};
			}

			case 'no-real-solution': {
				const msg = 'Pas de solution reelle';
				const headerPrefix = headerLines.length > 0 ? headerLines.join('\n') + '\n\n' : '';

				return {
					success: true,
					output: headerPrefix + msg
				};
			}

			default: {
				const msg = result.error ? `Erreur: ${result.error}` : 'Resolution non supportee';
				const headerPrefix = headerLines.length > 0 ? headerLines.join('\n') + '\n\n' : '';

				return {
					success: true,
					output: headerPrefix + msg
				};
			}
		}
	}
}
