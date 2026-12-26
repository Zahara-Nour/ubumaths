/**
 * Function Analysis for Grapheur
 *
 * Provides numerical algorithms for detecting:
 * - Roots (zeros) where f(x) = 0
 * - Local extrema (minima and maxima)
 * - Vertical asymptotes
 * - Horizontal asymptotes
 * - Oblique (slant) asymptotes
 *
 * @module grapheur/analysis
 */

import type {
	Viewport,
	Root,
	Extremum,
	VerticalAsymptote,
	HorizontalAsymptote,
	ObliqueAsymptote,
	PolynomialAsymptote,
	FunctionAnalysis
} from './types';
import type { Plottable } from './types';
import type { SampledCurve } from '#lib/geometry-core/viewport/index.ts';
import { sampleFunction } from '#lib/geometry-core/viewport/index.ts';
import { isExplicitFunction } from './types';
import type { ExplicitFunction } from './types';
import { createEvaluator } from './evaluator';
import type { VariableBindings } from './evaluator';
import type { MathNode } from '#lib/mathAST/types.ts';
import type { AnswerAsymptote } from '#lib/mathAST/cli/web/types.ts';
import type { CompiledFn } from '#lib/mathAST/eval/compile.ts';
import { compile } from '#lib/mathAST/eval/compile.ts';
import { differentiate } from '#lib/mathAST/differentiation/index.ts';
import { visitAST } from '#lib/mathAST/visitor.ts';
import {
	DEFAULT_SAMPLES,
	determineBehavior,
	NO_SINGULARITIES,
	numericHorizontalAsymptotes,
	numericObliqueAsymptotes,
	numericPolynomialAsymptotes,
	numericVerticalAsymptotes,
	type Singularities
} from '#lib/mathAST/analysis/asymptotes-numeric.ts';
import {
	askRegistryAnswer,
	integralLine,
	registryAsymptotes,
	tangentLine,
	type RegistryAnswer
} from './registry-questions';
import { containsPiecewise, extremaOf, zerosOf, type PieceQuestions } from './piecewise-points';
import { touchesZero } from '#lib/mathAST/analysis/near-zero.ts';
import { restrictAnalysis, type Restriction } from './restriction';
import { substitute } from '#lib/mathAST/eval/substitute.ts';
import type {
	DifferentiableCurve,
	OsculatingCircleData
} from '#lib/geometry-core/graph/parametric-calculus.ts';
import {
	computeArcLength,
	computeCurvature,
	computeOsculatingCircle
} from '#lib/geometry-core/graph/parametric-calculus.ts';

// =============================================================================
// Constants
// =============================================================================

/** Maximum iterations for bisection refinement */
const MAX_ITERATIONS = 50;

/** Tolerance for bisection convergence */
const TOLERANCE = 1e-10;

/** Step size for numerical derivative */
const DERIVATIVE_H = 1e-8;

/** Threshold for detecting large jumps (asymptotes) */
const JUMP_THRESHOLD = 100;

// =============================================================================
// Root Detection
// =============================================================================

/**
 * Find roots (zeros) of a function within the viewport.
 *
 * Algorithm:
 * 1. Sample f(x) across the viewport
 * 2. Detect sign changes (potential roots)
 * 3. Refine each using bisection method
 * 4. Filter out false positives (asymptotes mistaken as roots)
 *
 * @param evaluator - Function that takes x and returns y (or null for undefined)
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @param numSamples - Number of samples for initial sweep
 * @returns Array of detected roots
 */
export function findRoots(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	numSamples: number = DEFAULT_SAMPLES
): Root[] {
	const roots: Root[] = [];
	const step = (viewport.xMax - viewport.xMin) / numSamples;

	let prevX = viewport.xMin;
	let prevY = evaluator(prevX);

	for (let i = 1; i <= numSamples; i++) {
		const x = viewport.xMin + i * step;
		const y = evaluator(x);

		// Sign change indicates potential root
		if (prevY !== null && y !== null && prevY * y < 0) {
			const root = bisectRoot(evaluator, prevX, x, functionId);
			if (root && isValidRoot(evaluator, root.x)) {
				roots.push(root);
			}
		}

		// Échantillon où la courbe touche l'axe (racine double comprise)
		if (touchesZero((t) => evaluator(t) ?? NaN, x, step, TOLERANCE)) {
			if (!roots.some((r) => Math.abs(r.x - x) < step)) {
				roots.push({
					x,
					functionId,
					confidence: 1.0
				});
			}
		}

		prevX = x;
		prevY = y;
	}

	return roots;
}

/**
 * Refine a root using bisection method.
 */
function bisectRoot(
	evaluator: (x: number) => number | null,
	xLow: number,
	xHigh: number,
	functionId: string
): Root | null {
	for (let i = 0; i < MAX_ITERATIONS; i++) {
		const xMid = (xLow + xHigh) / 2;

		// Check convergence
		if (xHigh - xLow < TOLERANCE) {
			return {
				x: xMid,
				functionId,
				confidence: 1.0
			};
		}

		const yLow = evaluator(xLow);
		const yMid = evaluator(xMid);

		// Handle undefined values
		if (yLow === null || yMid === null) {
			return null;
		}

		// Standard bisection
		if (yLow * yMid < 0) {
			xHigh = xMid;
		} else {
			xLow = xMid;
		}
	}

	// Return best approximation
	const xFinal = (xLow + xHigh) / 2;
	return {
		x: xFinal,
		functionId,
		confidence: 0.9
	};
}

/**
 * Validate that a root is real (not an asymptote false positive).
 */
function isValidRoot(evaluator: (x: number) => number | null, x: number): boolean {
	const y = evaluator(x);
	if (y === null) return false;

	// Check that the function is well-behaved near the root
	const delta = 1e-6;
	const yLeft = evaluator(x - delta);
	const yRight = evaluator(x + delta);

	if (yLeft === null || yRight === null) return false;

	// If the jump is too large, it's likely an asymptote, not a root
	if (Math.abs(yLeft - yRight) > JUMP_THRESHOLD) return false;

	// If |f(x)| is too large, not a real root
	if (Math.abs(y) > 1) return false;

	return true;
}

// =============================================================================
// Extrema Detection
// =============================================================================

/**
 * Find local extrema (minima and maxima) within the viewport.
 *
 * Algorithm:
 * 1. Approximate the derivative f'(x) numerically
 * 2. Detect sign changes in f'(x) (where f'(x) = 0)
 * 3. Refine each using bisection
 * 4. Classify as min or max using second derivative
 *
 * @param evaluator - Function that takes x and returns y
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @param numSamples - Number of samples for initial sweep
 * @returns Array of detected extrema
 */
export function findExtrema(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	numSamples: number = DEFAULT_SAMPLES
): Extremum[] {
	const extrema: Extremum[] = [];
	const step = (viewport.xMax - viewport.xMin) / numSamples;

	let prevX = viewport.xMin;
	let prevDeriv = approximateDerivative(evaluator, prevX);

	for (let i = 1; i <= numSamples; i++) {
		const x = viewport.xMin + i * step;
		const deriv = approximateDerivative(evaluator, x);

		// Sign change in derivative indicates extremum
		if (prevDeriv !== null && deriv !== null && prevDeriv * deriv < 0) {
			const extremum = bisectExtremum(evaluator, prevX, x, functionId);
			if (extremum) {
				// Only include if y is within viewport
				if (extremum.y >= viewport.yMin && extremum.y <= viewport.yMax) {
					extrema.push(extremum);
				}
			}
		}

		prevX = x;
		prevDeriv = deriv;
	}

	return extrema;
}

/**
 * Approximate the derivative using central differences.
 * f'(x) = (f(x+h) - f(x-h)) / (2h)
 */
function approximateDerivative(
	evaluator: (x: number) => number | null,
	x: number,
	h: number = DERIVATIVE_H
): number | null {
	const yPlus = evaluator(x + h);
	const yMinus = evaluator(x - h);

	if (yPlus === null || yMinus === null) return null;

	return (yPlus - yMinus) / (2 * h);
}

/**
 * Refine an extremum using bisection on the derivative.
 */
function bisectExtremum(
	evaluator: (x: number) => number | null,
	xLow: number,
	xHigh: number,
	functionId: string
): Extremum | null {
	for (let i = 0; i < MAX_ITERATIONS; i++) {
		const xMid = (xLow + xHigh) / 2;

		// Check convergence
		if (xHigh - xLow < TOLERANCE) {
			const y = evaluator(xMid);
			if (y === null) return null;

			// Classify as min or max using second derivative
			const type = classifyExtremum(evaluator, xMid);

			return {
				x: xMid,
				y,
				type,
				functionId,
				confidence: 1.0
			};
		}

		const derivLow = approximateDerivative(evaluator, xLow);
		const derivMid = approximateDerivative(evaluator, xMid);

		// Handle undefined values
		if (derivLow === null || derivMid === null) {
			return null;
		}

		// Standard bisection on derivative
		if (derivLow * derivMid < 0) {
			xHigh = xMid;
		} else {
			xLow = xMid;
		}
	}

	// Return best approximation
	const xFinal = (xLow + xHigh) / 2;
	const y = evaluator(xFinal);
	if (y === null) return null;

	return {
		x: xFinal,
		y,
		type: classifyExtremum(evaluator, xFinal),
		functionId,
		confidence: 0.9
	};
}

/**
 * Classify an extremum as min or max using second derivative.
 * f''(x) > 0 => minimum, f''(x) < 0 => maximum
 */
function classifyExtremum(evaluator: (x: number) => number | null, x: number): 'min' | 'max' {
	const h = DERIVATIVE_H * 100; // Larger step for second derivative

	const yMinus = evaluator(x - h);
	const y = evaluator(x);
	const yPlus = evaluator(x + h);

	if (yMinus === null || y === null || yPlus === null) {
		// Fall back: if we can't determine, default to max
		// This is a rare edge case where numerical derivative failed
		return 'max';
	}

	// f''(x) ≈ (f(x+h) - 2f(x) + f(x-h)) / h²
	const secondDeriv = (yPlus - 2 * y + yMinus) / (h * h);

	return secondDeriv > 0 ? 'min' : 'max';
}

// =============================================================================
// Asymptotes (le sondage est dans `mathAST/analysis/asymptotes-numeric.ts`)
// =============================================================================

/**
 * Les asymptotes verticales de la fenêtre, pour une courbe de la vue Graphe :
 * le sondage de `numericVerticalAsymptotes` (PR C10b-4), avec l'identifiant de
 * la courbe.
 *
 * @param known - Singularités lues dans l'expression (`singularities`)
 */
export function findVerticalAsymptotes(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	numSamples: number = DEFAULT_SAMPLES,
	known: Singularities = NO_SINGULARITIES
): VerticalAsymptote[] {
	return numericVerticalAsymptotes(evaluator, viewport, numSamples, known).map((asymptote) => ({
		...asymptote,
		functionId
	}));
}

/** Les asymptotes horizontales (limites en ±∞), avec l'identifiant de la courbe. */
export function findHorizontalAsymptotes(
	evaluator: (x: number) => number | null,
	functionId: string,
	expression?: MathNode
): HorizontalAsymptote[] {
	return numericHorizontalAsymptotes(evaluator, expression).map((asymptote) => ({
		...asymptote,
		functionId
	}));
}

/** Les asymptotes obliques y = mx + b, avec l'identifiant de la courbe. */
export function findObliqueAsymptotes(
	evaluator: (x: number) => number | null,
	functionId: string
): ObliqueAsymptote[] {
	return numericObliqueAsymptotes(evaluator).map((asymptote) => ({ ...asymptote, functionId }));
}

/** Les asymptotes courbes (degré ≥ 2), avec l'identifiant de la courbe. */
export function findPolynomialAsymptotes(
	evaluator: (x: number) => number | null,
	functionId: string
): PolynomialAsymptote[] {
	return numericPolynomialAsymptotes(evaluator).map((asymptote) => ({ ...asymptote, functionId }));
}

// =============================================================================
// Main Analysis Function
// =============================================================================

/**
 * Perform complete analysis of a function.
 *
 * @param evaluator - Function that takes x and returns y
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @returns Complete analysis results
 */
/**
 * Au-delà, l'arithmétique exacte de mathAST explose : `0.3333333333333333`
 * coûtait 7 s aux singularités d'une fraction rationnelle, 0,4 s à ses zéros,
 * et l'analyse tourne dans l'interface. Jusqu'à 10 chiffres : moins de 15 ms.
 */
const MAX_EXACT_SIGNIFICANT_DIGITS = 10;

/** L'expression contient-elle un nombre trop long pour le calcul exact ? */
function hasUnwieldyNumber(expression: MathNode): boolean {
	let unwieldy = false;
	visitAST(expression, {
		enterNumber: (node) => {
			const digits = node.value.replace(/^[-+]?0*\.?0*/, '').replace(/[^0-9]/g, '');
			if (digits.length > MAX_EXACT_SIGNIFICANT_DIGITS) unwieldy = true;
		}
	});
	return unwieldy;
}

/** Les questions d'un morceau, posées au balayage : nombre trop long pour l'exact. */
const SWEPT: PieceQuestions = {
	exact: false,
	zeros: (formula, viewport) =>
		findRoots(cachedEvaluator(formula), viewport, '').map(({ x }) => ({ x, y: 0 })),
	extrema: (formula, viewport) =>
		findExtrema(cachedEvaluator(formula), viewport, '').map(({ x, y, type }) => ({
			x,
			y,
			extremum: type
		}))
};

/** Optional AST info for hybrid exact+numeric analysis. */
export interface AnalysisASTInfo {
	expression: MathNode;
	derivative?: MathNode;
	compiledFn: CompiledFn;
	compiledDerivative?: CompiledFn;
}

export function analyzeFunction(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	analysisAst?: AnalysisASTInfo
): FunctionAnalysis {
	// Un nombre à rallonge rend le chemin exact hors de prix : on reste numérique.
	const ast = analysisAst && !hasUnwieldyNumber(analysisAst.expression) ? analysisAst : undefined;
	// Use hybrid exact+numeric analysis when AST is available
	let roots: Root[];
	let extrema: Extremum[];

	if (ast) {
		// Les zéros, demandés au registre (PR C10b-1) : la même réponse que
		// `.résoudre f(x) = 0 dans ]xMin ; xMax[` tapée par un élève
		roots = zerosOf(ast.expression, viewport).map((point) => ({
			x: point.x,
			functionId,
			confidence: point.exactX ? 1.0 : 0.9,
			...(point.exactX ? { exactX: point.exactX } : {}),
			...(point.onCut && { onCut: point.onCut })
		}));

		// Les extremums aussi (PR C10b-2) : `.variations f dans ]xMin ; xMax[`,
		// l'étude contrôlée par le balayage, repliée quand la dérivée manque
		extrema = extremaOf(ast.expression, viewport).flatMap((point) => {
			const type = point.extremum;
			if (type === undefined || point.y < viewport.yMin || point.y > viewport.yMax) return [];
			return [
				{
					x: point.x,
					y: point.y,
					type,
					functionId,
					confidence: point.exactX ? 1.0 : 0.9,
					...(point.exactX ? { exactX: point.exactX } : {}),
					...(point.exactY ? { exactY: point.exactY } : {}),
					...(point.onCut && { onCut: point.onCut })
				}
			];
		});
	} else if (analysisAst && containsPiecewise(analysisAst.expression)) {
		// Le balayage, morceau par morceau : sur la courbe entière, un saut
		// par-dessus l'axe passait pour un zéro (V313)
		const { expression } = analysisAst;
		roots = zerosOf(expression, viewport, SWEPT).map(({ x, onCut }) => ({
			x,
			functionId,
			confidence: 0.9,
			...(onCut && { onCut })
		}));
		extrema = extremaOf(expression, viewport, SWEPT).flatMap(({ x, y, extremum: type, onCut }) =>
			type === undefined || y < viewport.yMin || y > viewport.yMax
				? []
				: [{ x, y, type, functionId, confidence: 0.9, ...(onCut && { onCut }) }]
		);
	} else {
		roots = findRoots(evaluator, viewport, functionId);
		extrema = findExtrema(evaluator, viewport, functionId);
	}

	// Les asymptotes, demandées au registre (PR C10b-4) : la même réponse que
	// `.asymptotes f dans ]xMin ; xMax[` tapée par un élève ; ligne qu'il ne
	// relit pas (fonction par morceaux) : le sondage d'avant
	const asked = ast ? registryAsymptotes(ast.expression, viewport) : null;
	if (asked !== null) {
		return {
			functionId,
			roots,
			extrema,
			...asymptotesFromRegistry(asked, { evaluator, viewport, functionId })
		};
	}

	return {
		functionId,
		roots,
		extrema,
		verticalAsymptotes: findVerticalAsymptotes(evaluator, viewport, functionId),
		horizontalAsymptotes: findHorizontalAsymptotes(evaluator, functionId),
		obliqueAsymptotes: findObliqueAsymptotes(evaluator, functionId),
		polynomialAsymptotes: findPolynomialAsymptotes(evaluator, functionId)
	};
}

/** Les quatre familles d'asymptotes que la vue Graphe trace. */
type AsymptoteFamilies = Pick<
	FunctionAnalysis,
	'verticalAsymptotes' | 'horizontalAsymptotes' | 'obliqueAsymptotes' | 'polynomialAsymptotes'
>;

/**
 * La réponse rangée du registre, dans les types du tracé. Une asymptote exacte
 * porte son équation (`exactLatex`) ; une approchée, aucune : l'étiquette écrit
 * alors la valeur mesurée. Une famille de verticales rangée seule (trop serrées
 * dans la fenêtre) n'est pas tracée, comme avant : un mur de traits ne se lit pas.
 */
function asymptotesFromRegistry(
	found: readonly AnswerAsymptote[],
	curve: {
		readonly evaluator: (x: number) => number | null;
		readonly viewport: Viewport;
		readonly functionId: string;
	}
): AsymptoteFamilies {
	const { evaluator, viewport, functionId } = curve;
	const exactLatex = (asymptote: AnswerAsymptote): { exactLatex?: string } =>
		asymptote.approached ? {} : { exactLatex: asymptote.latex };
	const families: {
		verticalAsymptotes: VerticalAsymptote[];
		horizontalAsymptotes: HorizontalAsymptote[];
		obliqueAsymptotes: ObliqueAsymptote[];
		polynomialAsymptotes: PolynomialAsymptote[];
	} = {
		verticalAsymptotes: [],
		horizontalAsymptotes: [],
		obliqueAsymptotes: [],
		polynomialAsymptotes: []
	};
	for (const asymptote of found) {
		const [first = 0, second = 0] = asymptote.coefficients;
		const direction = asymptote.side;
		switch (asymptote.kind) {
			case 'vertical':
				if (asymptote.family !== undefined) break;
				if (first < viewport.xMin || first > viewport.xMax) break;
				families.verticalAsymptotes.push({
					x: first,
					functionId,
					behavior: determineBehavior(evaluator, first),
					...exactLatex(asymptote)
				});
				break;
			case 'horizontal':
				families.horizontalAsymptotes.push({
					y: first,
					functionId,
					direction,
					...exactLatex(asymptote)
				});
				break;
			case 'oblique':
				families.obliqueAsymptotes.push({
					m: second,
					b: first,
					functionId,
					direction,
					...exactLatex(asymptote)
				});
				break;
			case 'curve':
				families.polynomialAsymptotes.push({
					coefficients: asymptote.coefficients,
					functionId,
					direction,
					...exactLatex(asymptote)
				});
				break;
		}
	}
	return families;
}

/**
 * Analyze multiple functions.
 *
 * @param functions - Array of functions with their IDs and evaluators
 * @param viewport - The mathematical viewport bounds
 * @returns Array of analysis results for each function
 */
export function analyzeAllFunctions(
	functions: readonly AnalysisInput[],
	viewport: Viewport
): FunctionAnalysis[] {
	// La restriction filtre APRÈS le cache : celui-ci ne dépend que de l'expression.
	return functions.map((f) => restrictAnalysis(analyzeCached(f, viewport), f.restriction));
}

/**
 * Analysis results, keyed by expression then by function and viewport.
 *
 * Zeros, extrema and asymptotes depend on the expression and on the window —
 * on nothing else. Yet the four components that display them re-read the whole
 * function list, which changes at every move of the tangent slider: without
 * this cache, dragging it re-ran symbolic solving and two numeric sweeps per
 * function, four times per frame.
 *
 * Parameter values need no key of their own: `bindParameters` already returns
 * a distinct node per set of values, so the expression identity carries them.
 */
const analysisCache = new WeakMap<MathNode, Map<string, FunctionAnalysis>>();

/** Viewports kept per expression before the cache is emptied. */
const MAX_ANALYSES_PER_EXPRESSION = 200;

function analyzeCached(input: AnalysisInput, viewport: Viewport): FunctionAnalysis {
	const expression = input.ast?.expression;
	if (!expression) return analyzeFunction(input.evaluator, viewport, input.id, input.ast);

	const key = `${input.id}|${viewport.xMin},${viewport.xMax},${viewport.yMin},${viewport.yMax}`;
	const perExpression = analysisCache.get(expression) ?? new Map<string, FunctionAnalysis>();

	const cached = perExpression.get(key);
	if (cached) return cached;

	// Un panoramique crée une clé par fenêtre traversée : on repart à zéro
	// plutôt que de laisser la carte enfler sans fin.
	if (perExpression.size >= MAX_ANALYSES_PER_EXPRESSION) perExpression.clear();

	const analysis = analyzeFunction(input.evaluator, viewport, input.id, input.ast);
	perExpression.set(key, analysis);
	analysisCache.set(expression, perExpression);
	return analysis;
}

// =============================================================================
// Analysis Inputs
// =============================================================================

/** One curve to analyse: its evaluator, plus the AST that unlocks exact results. */
export interface AnalysisInput {
	readonly id: string;
	readonly evaluator: (x: number) => number | null;
	readonly ast?: AnalysisASTInfo;
	/** L'ensemble où la courbe est tracée : les points hors de lui sont écartés. */
	readonly restriction?: Restriction;
}

/**
 * Derivative and compiled closures are cached per AST node. A pan or a zoom
 * re-runs the analysis with the very same AST object, which is only replaced
 * when the user edits the expression.
 */
const analysisASTCache = new WeakMap<MathNode, AnalysisASTInfo>();

/**
 * Build the AST information `analyzeFunction()` needs to take its exact path.
 *
 * Returns `undefined` when the expression cannot be compiled at all; a missing
 * derivative alone is not fatal, extrema simply fall back to the numeric sweep.
 */
export function buildAnalysisAST(ast: MathNode): AnalysisASTInfo | undefined {
	const cached = analysisASTCache.get(ast);
	if (cached) return cached;

	let compiledFn: CompiledFn;
	try {
		compiledFn = compile(ast);
	} catch {
		return undefined;
	}

	let info: AnalysisASTInfo = { expression: ast, compiledFn };
	try {
		const derivative = differentiate(ast, { variable: 'x', simplify: true });
		info = { ...info, derivative, compiledDerivative: compile(derivative) };
	} catch {
		// Keep the zeros exact even when the derivative is out of reach.
	}

	analysisASTCache.set(ast, info);
	return info;
}

/**
 * Turn the graph's plottables into analysis inputs.
 *
 * Single entry point for the components that display roots, extrema and
 * asymptotes: they used to assemble `{ id, evaluator }` by hand and all three
 * forgot the AST, which silently disabled the exact analysis.
 *
 * @param plottables - Everything the graph holds, sequences included
 * @returns One input per visible explicit function with a parsable expression
 */
export function toAnalysisInputs(
	plottables: readonly Plottable[],
	bindings: VariableBindings = {}
): AnalysisInput[] {
	const inputs: AnalysisInput[] = [];

	for (const plottable of plottables) {
		if (!isExplicitFunction(plottable) || !plottable.visible) continue;

		const ast = plottable.ast;
		if (!ast) continue;

		// Parameters are substituted before anything symbolic runs: `solve` would
		// treat a free `a` as a second unknown, and the derivative would carry it.
		const bound = bindParameters(ast, bindings);
		if (!bound) continue;

		inputs.push({
			id: plottable.id,
			evaluator: cachedEvaluator(bound),
			ast: buildAnalysisAST(bound),
			...(plottable.restriction && { restriction: plottable.restriction })
		});
	}

	return inputs;
}

/**
 * Replace the parameters an expression uses by their current values.
 *
 * The substituted AST is cached per (expression, bindings) so a slider drag
 * does not rebuild it — and so `buildAnalysisAST`, keyed on the node identity,
 * keeps hitting its own cache between frames at a constant slider value.
 *
 * @returns The bound expression, or undefined when substitution fails
 */
export function bindParameters(ast: MathNode, bindings: VariableBindings): MathNode | undefined {
	const names = Object.keys(bindings);
	if (names.length === 0) return ast;

	const perAst = boundASTCache.get(ast) ?? new Map<string, MathNode>();
	const key = names
		.sort()
		.map((n) => `${n}=${bindings[n]}`)
		.join(',');

	const cached = perAst.get(key);
	if (cached) return cached;

	let bound: MathNode;
	try {
		bound = substitute(ast, bindings);
	} catch {
		return undefined;
	}

	perAst.set(key, bound);
	boundASTCache.set(ast, perAst);
	return bound;
}

/**
 * Build the curve of `f'`, drawn alongside `f`.
 *
 * Returned as a plottable of its own so the renderer needs no special case,
 * but derived from the function each frame rather than stored: editing `f`
 * redraws `f'`, which is the whole point of showing them together.
 *
 * Parameters are bound before differentiating, so `a·x²` with `a = 3` gives
 * `6x` and not an expression still carrying `a`.
 *
 * @returns The derivative curve, or undefined when it cannot be built
 */
export function derivativeCurve(
	func: ExplicitFunction,
	bindings: VariableBindings = {}
): ExplicitFunction | undefined {
	if (!func.ast) return undefined;

	const bound = bindParameters(func.ast, bindings);
	if (!bound) return undefined;

	const derivative = buildAnalysisAST(bound)?.derivative;
	if (!derivative) return undefined;

	// Rendre le même objet pour les mêmes entrées : le composant de tracé
	// n'échantillonne à nouveau que si sa prop a réellement changé.
	// La restriction en fait partie : la dérivée tracée hérite de l'ensemble de f.
	const key = `${func.id}|${func.color}|${func.lineWidth}|${func.visible}|${JSON.stringify(func.restriction ?? null)}`;
	const cached = derivativeCache.get(derivative);
	if (cached?.key === key) return cached.curve;

	const curve: ExplicitFunction = {
		...func,
		id: `${func.id}:derivative`,
		ast: derivative,
		parseError: undefined,
		// Pointillé fin : ni plein ni `dashed`, les deux styles des places
		// (CURVE_SLOTS). En `dashed`, la dérivée de la 1ʳᵉ courbe imitait la 5ᵉ.
		lineStyle: 'dotted',
		lineWidth: Math.max(func.lineWidth - 1, 1),
		showDerivative: false
	};

	derivativeCache.set(derivative, { key, curve });
	return curve;
}

/** Derivative curves, keyed by the derivative expression. */
const derivativeCache = new WeakMap<MathNode, { key: string; curve: ExplicitFunction }>();

/** A tangent: where it touches, how steep it is, and the line itself. */
export interface TangentResult {
	/** Abscissa of the point of tangency. */
	readonly x: number;
	/** Ordinate of the point of tangency. */
	readonly y: number;
	/** `f'(x₀)` — the slope, which is the number the tangent makes visible. */
	readonly slope: number;
	/** La pente exacte en LaTeX (`4 \cos\left( 4 \right)`), absente quand elle est mesurée. */
	readonly slopeLatex?: string;
	/** L'équation dite par le registre, en LaTeX : `y = -2 x`, `y \approx x - 2`. */
	readonly equationLatex: string;
	/** La pente est mesurée : le registre ne sait pas dériver f (Q-C10b3-1 (a)). */
	readonly approached: boolean;
	/** The tangent as a plottable line, ready for the same renderer as a curve. */
	readonly line: ExplicitFunction;
}

/**
 * Ce que le registre répond pour la tangente en x₀ (PR C10b-3) : une droite, une
 * tangente verticale (dite, pas tracée : Q-C10b3-2 (a)), ou un refus avec sa
 * phrase (`null` : rien à dire, f non lue).
 */
export type TangentAnswer =
	| { readonly kind: 'line'; readonly tangent: TangentResult }
	| { readonly kind: 'vertical'; readonly equationLatex: string }
	| { readonly kind: 'refused'; readonly message: string | null };

/** Aucune tangente, rien à dire (f non lue, abscisse non finie). */
const NO_TANGENT: TangentAnswer = { kind: 'refused', message: null };

/**
 * La tangente à `f` en `x₀`, demandée au registre (`.tangent <f> en x₀`, PR
 * C10b-3) : la même réponse que la commande tapée par un élève — pente exacte
 * quand elle se calcule, mesurée sinon, refus d'un angle ou d'un point hors de
 * l'ensemble de f, tangente verticale.
 *
 * La droite est rendue comme une courbe à part entière : le tracé n'a pas de
 * cas particulier — une tangente est une courbe comme une autre, droite.
 */
export function tangentQuestion(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): TangentAnswer {
	if (!func.ast || !Number.isFinite(x0)) return NO_TANGENT;
	const bound = bindParameters(func.ast, bindings);
	if (!bound) return NO_TANGENT;
	const line = tangentLine(bound, x0);
	if (line === null) return NO_TANGENT;

	const answer = askRegistryAnswer(line);
	if (!answer.ok) return { kind: 'refused', message: answer.message };
	const { result } = answer;
	if (result.verticalTangent === true) {
		return { kind: 'vertical', equationLatex: result.answer ?? `x = ${x0}` };
	}
	const contact = result.points?.[0];
	if (contact?.slope === undefined || result.ast === undefined) return NO_TANGENT;
	const y = contact.y.value;
	const slope = contact.slope.value;
	if (!Number.isFinite(y) || !Number.isFinite(slope)) return NO_TANGENT;

	return {
		kind: 'line',
		tangent: {
			x: x0,
			y,
			slope,
			...(contact.slope.exact && { slopeLatex: contact.slope.latex }),
			equationLatex: result.answer ?? '',
			approached: result.approached === true,
			line: {
				...func,
				id: `${func.id}:tangent`,
				// Le membre de droite de y = …, tel que l'a écrit le registre
				ast: result.ast,
				parseError: undefined,
				lineWidth: 1,
				// Tirets, de la couleur de f : à part de f et de sa dérivée (pointillé fin).
				lineStyle: 'dashed',
				showDerivative: false,
				tangentAt: null,
				// La tangente est une droite entière : elle ne garde pas l'ensemble de f.
				restriction: undefined
			}
		}
	};
}

/**
 * Build the tangent to `f` at `x₀` — the drawable case of `tangentQuestion`.
 *
 * @returns The tangent, or undefined where the registry draws none (refusal,
 *   vertical tangent)
 */
export function tangentAt(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): TangentResult | undefined {
	const answer = tangentQuestion(func, x0, bindings);
	return answer.kind === 'line' ? answer.tangent : undefined;
}

/** The area between a curve and the axis, ready to shade and to read. */
export interface IntegralResult {
	readonly from: number;
	readonly to: number;
	/** Signed value: a region below the axis counts negative. */
	readonly value: number;
	/** Exact value, when the registry found an antiderivative. */
	readonly exact: MathNode | undefined;
	/** La valeur exacte en LaTeX (`e - 2`), absente quand elle n'est qu'approchée. */
	readonly exactLatex?: string;
	/** Boundary of the region, in math coordinates, from `from` to `to`. */
	readonly points: readonly { readonly x: number; readonly y: number }[];
}

/** Samples used to draw the shaded boundary. */
const INTEGRAL_SAMPLES = 200;

/** La réponse du registre à `.integrate <f> de a à b` (PR C10b-3), ou `null` (f non lue). */
function integralAnswer(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings
): RegistryAnswer | null {
	if (!func.ast) return null;
	const bound = bindParameters(func.ast, bindings);
	if (!bound) return null;
	const line = integralLine(bound, from, to);
	return line === null ? null : askRegistryAnswer(line);
}

/**
 * Pourquoi `integralUnder` n'a pas d'aire sur `[from ; to]` : le refus du
 * registre (un pôle entre les bornes, une intégrale qui diverge), mot pour mot
 * celui de `.intégrer` (C10b-E1), ou `null` s'il n'en donne pas. E2
 * (2026-11-23) : la carte n'affichait que « aire = — ».
 */
export function integralRefusal(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings = {}
): string | null {
	const answer = integralAnswer(func, from, to, bindings);
	if (answer === null || answer.ok || answer.message === null) return null;
	return /[.!?]$/.test(answer.message) ? answer.message : `${answer.message}.`;
}

/**
 * Compute the signed area between `f` and the axis, over `[from ; to]`.
 *
 * The value is the registry's (`.integrate <f> de a à b`, PR C10b-3) — exact
 * when an antiderivative exists, approximated otherwise, the same as the
 * command a student types. What this adds is the outline to shade, which the
 * integral itself has no reason to know about.
 *
 * @returns The area and its outline, or undefined when it cannot be computed
 */
export function integralUnder(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings = {}
): IntegralResult | undefined {
	if (!func.ast || !Number.isFinite(from) || !Number.isFinite(to) || from === to) return undefined;

	const [lower, upper] = from < to ? [from, to] : [to, from];
	const bound = bindParameters(func.ast, bindings);
	if (!bound) return undefined;

	// L'aire ne dépend que de l'expression et des bornes. Elle est demandée deux
	// fois par rendu — le remplissage et la valeur affichée.
	const cacheKey = `${lower},${upper}`;
	const perExpression = integralCache.get(bound) ?? new Map<string, IntegralResult>();
	const cachedIntegral = perExpression.get(cacheKey);
	if (cachedIntegral) return cachedIntegral;

	const info = buildAnalysisAST(bound);
	if (!info) return undefined;

	const answer = integralAnswer(func, lower, upper, bindings);
	const integral = answer?.ok ? answer.result.integral : undefined;
	if (integral === undefined || !Number.isFinite(integral.value)) return undefined;

	// Outline of the region, sampled left to right. A rank where `f` is not
	// defined breaks the region rather than joining across the gap.
	const points: { x: number; y: number }[] = [];
	const step = (upper - lower) / INTEGRAL_SAMPLES;

	for (let i = 0; i <= INTEGRAL_SAMPLES; i++) {
		const x = lower + i * step;
		const y = info.compiledFn({ x });
		if (Number.isFinite(y)) points.push({ x, y });
	}

	if (points.length < 2) return undefined;

	const area: IntegralResult = {
		from: lower,
		to: upper,
		value: integral.value,
		exact: integral.exact ? integral.node : undefined,
		...(integral.exact && { exactLatex: integral.latex }),
		points
	};

	if (perExpression.size >= MAX_SAMPLES_PER_EXPRESSION) perExpression.clear();
	perExpression.set(cacheKey, area);
	integralCache.set(bound, perExpression);
	return area;
}

/** Areas, keyed by expression then by bounds. */
const integralCache = new WeakMap<MathNode, Map<string, IntegralResult>>();

/**
 * See `y = f(x)` as the parametrised curve `t ↦ (t, f(t))`.
 *
 * That is all it takes to reuse the arc length, curvature and osculating
 * circle of `geometry-core`, which are stated for a parametrised curve and do
 * not care where its closures come from. Nothing of those formulas is rewritten
 * here.
 *
 * @returns The curve seen parametrically, or undefined without a second derivative
 */
export function asParametricCurve(
	func: ExplicitFunction,
	bindings: VariableBindings = {}
): DifferentiableCurve | undefined {
	if (!func.ast) return undefined;

	const bound = bindParameters(func.ast, bindings);
	if (!bound) return undefined;

	const info = buildAnalysisAST(bound);
	if (!info?.derivative || !info.compiledDerivative) return undefined;

	let compiledSecond: CompiledFn;
	try {
		compiledSecond = compile(differentiate(info.derivative, { variable: 'x', simplify: true }));
	} catch {
		return undefined;
	}

	return {
		parameter: 'x',
		compiledX: (vars) => vars.x,
		compiledY: info.compiledFn,
		// x = t, donc x' = 1 et x'' = 0.
		compiledXPrime: () => 1,
		compiledYPrime: info.compiledDerivative,
		compiledXSecond: () => 0,
		compiledYSecond: compiledSecond
	};
}

/**
 * Length of the curve between two abscissas.
 *
 * `computeArcLength` of geometry-core does the integrating; all this adds is
 * seeing `f` as a parametrised curve.
 *
 * @returns The length, or undefined when it cannot be computed
 */
export function arcLengthBetween(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings = {}
): number | undefined {
	if (from === to) return undefined;

	const curve = asParametricCurve(func, bindings);
	if (!curve) return undefined;

	const [lower, upper] = from < to ? [from, to] : [to, from];
	const length = computeArcLength(curve, {}, lower, upper);
	return Number.isFinite(length) ? length : undefined;
}

/** Signed curvature of the curve at an abscissa. */
export function curvatureAt(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): number | undefined {
	const curve = asParametricCurve(func, bindings);
	if (!curve) return undefined;

	return computeCurvature(curve, {}, x0) ?? undefined;
}

/**
 * Osculating circle at an abscissa — the circle that best hugs the curve there.
 *
 * Undefined where the curve is straight: a zero curvature has no finite circle,
 * only the tangent.
 */
export function osculatingCircleAt(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): OsculatingCircleData | undefined {
	const curve = asParametricCurve(func, bindings);
	if (!curve) return undefined;

	return computeOsculatingCircle(curve, {}, x0) ?? undefined;
}

/**
 * Evaluators, keyed by expression.
 *
 * `createEvaluator` compiles the AST each time it is called, and the four
 * display components call it on every render. The expression rarely changes;
 * the compilation should not be redone because a slider moved.
 */
const evaluatorCache = new WeakMap<MathNode, (x: number) => number | null>();

export function cachedEvaluator(ast: MathNode): (x: number) => number | null {
	const cached = evaluatorCache.get(ast);
	if (cached) return cached;

	const evaluator = createEvaluator(ast);
	evaluatorCache.set(ast, evaluator);
	return evaluator;
}

/**
 * Sampled curves, keyed by expression then by viewport and point count.
 *
 * Moving the tangent's abscissa changes neither the curve of `f`, nor that of
 * `f'`, nor the shaded area — yet each of them was re-sampled, because every
 * render hands the components a fresh object. Returning the same result for
 * the same inputs lets that work be skipped.
 */
const sampledCurveCache = new WeakMap<MathNode, Map<string, SampledCurve>>();

/** Viewports kept per expression before the cache is emptied. */
const MAX_SAMPLES_PER_EXPRESSION = 200;

/**
 * Sample a curve over a viewport, reusing the previous result when nothing
 * that matters has changed.
 *
 * @param ast - Expression, already bound to its parameter values
 * @param viewport - Current bounds
 * @param numPoints - Sample count, which the interaction state may lower
 */
export function sampleCached(ast: MathNode, viewport: Viewport, numPoints: number): SampledCurve {
	const key = `${viewport.xMin},${viewport.xMax},${viewport.yMin},${viewport.yMax}|${numPoints}`;
	const perExpression = sampledCurveCache.get(ast) ?? new Map<string, SampledCurve>();

	const cached = perExpression.get(key);
	if (cached) return cached;

	if (perExpression.size >= MAX_SAMPLES_PER_EXPRESSION) perExpression.clear();

	const sampled = sampleFunction(cachedEvaluator(ast), viewport, numPoints);
	perExpression.set(key, sampled);
	sampledCurveCache.set(ast, perExpression);
	return sampled;
}

/** Substituted expressions, keyed by source AST then by binding values. */
const boundASTCache = new WeakMap<MathNode, Map<string, MathNode>>();
