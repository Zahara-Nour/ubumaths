/**
 * Equation Solver Types
 *
 * Type definitions for the equation solving module.
 *
 * ## Role in the sign/variation analysis chain
 *
 * The solve module is the **critical dependency** of the sign module: sign analysis
 * assumes that solve finds ALL zeros of an expression. If a zero is missed, the
 * sign table (and the variation table above it) may be silently incorrect.
 *
 * See solve.ts for the full completeness table and known gaps.
 *
 * @module mathAST/solve/types
 */

import type { MathNode } from '../types';
import type { Domain } from '../domain/types';

// =============================================================================
// Equation Classification
// =============================================================================

/**
 * Classification of equation types for strategy selection.
 */
export type EquationType =
	| 'constant' // c = 0 (no variable)
	| 'linear' // ax + b = 0
	| 'quadratic' // ax^2 + bx + c = 0
	| 'polynomial' // higher degree polynomials
	| 'rational' // P(x) / Q(x) = 0 — solved by P(x) = 0 minus extraneous roots
	| 'exponential' // involving exp/e^x
	| 'logarithmic' // involving ln/log
	| 'trigonometric' // involving sin/cos/tan
	| 'mixed' // combination of types
	| 'unknown'; // cannot classify

/**
 * Solving strategy to use.
 */
export type SolvingStrategy = 'algebraic' | 'numeric';

// =============================================================================
// Solution Status
// =============================================================================

/**
 * Solution status indicating outcome type.
 */
export type SolutionStatus =
	| 'unique' // Single unique solution
	| 'multiple' // Finite set of solutions
	| 'infinite' // Infinite solutions (identity)
	| 'no-solution' // No solution exists (contradiction)
	| 'no-real-solution' // Complex solutions only
	| 'approximate'; // Numeric approximation

// =============================================================================
// Verbosity Levels
// =============================================================================

import type { Verbosity } from '../common/verbosity.js';

/**
 * Verbosity levels for step recording.
 * Alias to the common Verbosity type for backwards compatibility.
 *
 * @see Verbosity in common/verbosity.ts
 */
export type SolvingVerbosity = Verbosity;

// =============================================================================
// Solution Types
// =============================================================================

/**
 * A single solution value with optional domain restriction.
 */
export interface Solution {
	/** The solution as a MathNode */
	readonly value: MathNode;

	/** Numeric approximation if available */
	readonly approximate?: number;

	/** Whether this is an exact or approximate solution */
	readonly exact: boolean;

	/** Domain restriction for this solution (e.g., x > 0) */
	readonly condition?: MathNode;
}

/**
 * A single step in the solving process (pedagogical).
 */
export interface SolveStep {
	/** Unique step ID */
	readonly id: number;

	/** Rule/technique applied */
	readonly rule: string;

	/** Description of this step in French */
	readonly description: string;

	/** Expression/equation before this step */
	readonly before: MathNode;

	/** Expression/equation after this step */
	readonly after: MathNode;

	/** Value used in the operation (if applicable) */
	readonly operand?: MathNode;

	/** Minimum verbosity level to show this step */
	readonly verbosityLevel: SolvingVerbosity;

	/** Domain note if this step introduces restrictions */
	readonly domainNote?: string;
}

/**
 * Periodic solution family for trigonometric equations.
 *
 * For an equation like sin(ax+b) = c, the full solution set is:
 *   x = baseSolution_i + k * period,  for k ∈ ℤ
 *
 * The baseSolutions contain the distinct solutions within one period,
 * and `period` is the repetition interval.
 *
 * Used by the sign module to enumerate all zeros within a bounded domain.
 */
export interface PeriodicSolutionFamily {
	/** Base solutions within one period (in x-space) */
	readonly baseSolutions: readonly Solution[];

	/** Period as a symbolic MathNode (e.g., 2π, π) */
	readonly period: MathNode;

	/** Numeric approximation of the period */
	readonly periodNumeric: number;

	/**
	 * Solutions isolées, hors de la famille (`(x − 1) cos x = 0` : x = 1 à
	 * côté des π/2 + kπ, ADR 0047). Absent ou vide : aucune.
	 */
	readonly isolatedSolutions?: readonly Solution[];
}

/**
 * Les entiers k d'une famille restreinte : ℕ (k ≥ 0), ℕ* (k ≥ 1), ℤ* (k ≠ 0).
 */
export type FamilyIntegers = 'ℕ' | 'ℕ*' | 'ℤ*';

/**
 * Une famille coupée par le domaine, qui s'écrit encore avec UNE base :
 * `√(x − 2) cos x = 0` → π/2 + kπ, k ∈ ℕ* (V147) ; `sin x / x = 0` → kπ,
 * k ∈ ℤ* (V149). Les membres : `base + k·period` pour k dans `integers`.
 *
 * Toujours accompagnée de `droppedPeriodicSolutions` (la famille entière),
 * jamais de `periodicSolutions` : un lecteur qui ne connaît que la famille
 * entière la voit écartée et reste prudent (il filtre par le domaine ou
 * refuse). Seuls l'affichage et l'énumération bornée la lisent.
 */
export interface RestrictedSolutionFamily {
	/** La base écrite (le membre de rang k = 0) */
	readonly base: Solution;
	/** La période, symbolique */
	readonly period: MathNode;
	/** La période, approchée */
	readonly periodNumeric: number;
	/** Les rangs k des membres */
	readonly integers: FamilyIntegers;
	/** Les solutions hors de la famille (`2` dans `√(x − 2) cos x = 0`) */
	readonly isolatedSolutions?: readonly Solution[];
}

/**
 * Result of solving an equation.
 */
export interface SolveResult {
	/** The variable being solved for */
	readonly variable: string;

	/** Status of the solution */
	readonly status: SolutionStatus;

	/** List of solutions (empty if no-solution) */
	readonly solutions: readonly Solution[];

	/** Equation type that was detected */
	readonly equationType: EquationType;

	/** Strategy used to solve */
	readonly strategy: SolvingStrategy;

	/** Step-by-step solving process for pedagogy */
	readonly steps: readonly SolveStep[];

	/** Error message if unsupported */
	readonly error?: string;

	/**
	 * `true` quand `error` EXPLIQUE une absence de solution démontrée — toutes
	 * les racines du numérateur sont étrangères, ou l'expression n'est définie
	 * nulle part — au lieu de signaler un échec du solveur.
	 *
	 * ⚠️ Sans ce drapeau, `error` ne distingue pas « pas de solution » de « je
	 * ne sais pas » : `.variations √x` (f' = 1/(2√x)) passait pour non résolue.
	 */
	readonly conclusive?: boolean;

	/** Periodicity note for trigonometric solutions */
	readonly periodicityNote?: string;

	/** Periodic solution family for trig equations (used by sign module for zero enumeration) */
	readonly periodicSolutions?: PeriodicSolutionFamily;

	/**
	 * Une famille périodique trouvée puis ÉCARTÉE de `periodicSolutions` :
	 * quotient dont un membre de la famille du numérateur sort du domaine ou
	 * annule le dénominateur, quand la famille privée des pôles ne s'écrit pas
	 * en famille (`cos x/√x` : −π/2 ; `sin x/x` : 0 ; `sin 2x/sin x`, lui, rend
	 * π/2 + kπ, V144). `solutions` ne liste alors que les solutions d'une
	 * période : sur un intervalle qui en contient d'autres, la liste est
	 * INCOMPLÈTE. Le tableau de signes énumère cette famille en écartant les
	 * membres hors du domaine de l'expression (`sign/helpers/zeros.ts`) ; elle
	 * n'est jamais affichée comme ensemble de solutions.
	 */
	readonly droppedPeriodicSolutions?: PeriodicSolutionFamily;

	/**
	 * La famille écartée (`droppedPeriodicSolutions`), coupée par le domaine,
	 * quand elle s'écrit encore avec une base et des rangs ℕ, ℕ* ou ℤ*
	 * (V147, V149). Voir `RestrictedSolutionFamily`.
	 */
	readonly restrictedSolutions?: RestrictedSolutionFamily;

	/**
	 * L'écriture du manuel, quand elle diffère de `periodicSolutions` : une
	 * famille par branche de la résolution, chacune avec SA période
	 * (`sin 2x = sin x` : 2kπ ou π/3 + 2kπ/3). Même ensemble que
	 * `periodicSolutions`, qui reste la référence des calculs (2026-10-09).
	 */
	readonly displayFamilies?: readonly PeriodicSolutionFamily[];

	/** Domain of definition of the expression (where the equation is defined) */
	readonly domain?: Domain;

	/**
	 * Contraintes du domaine que `computeDomain` n'a pas su résoudre
	 * (`x^5 − x + 1 ≠ 0`) : `domain` est alors TROP GRAND. Absent quand le
	 * domaine est exact. Un appelant qui affiche `domain` (une identité :
	 * « tout le domaine ») doit refuser plutôt que de le présenter comme exact.
	 */
	readonly domainUnresolved?: readonly string[];
}

/**
 * Le solveur a ÉCHOUÉ : `error` présent, aucune solution, et l'absence n'est
 * pas démontrée (`conclusive`).
 *
 * ⚠️ Le statut d'un échec vaut `no-solution` (pas de statut « non supporté »).
 * Tout chemin qui lit un sous-résultat (facteur d'un produit, sous-équation
 * d'une décomposition) doit tester ceci AVANT le statut : sinon un facteur
 * non résolu passe pour un facteur sans solution, et la réponse paraît
 * complète — `x(sin²x − 1/4) = 0` rendait `x = 0` seul.
 */
export function isSolverFailure(result: SolveResult): boolean {
	return result.error !== undefined && result.conclusive !== true && result.solutions.length === 0;
}

/**
 * Le solveur a trouvé une famille périodique, gardée (`periodicSolutions`) ou
 * écartée (`droppedPeriodicSolutions`). Dans les deux cas `solutions` ne liste
 * qu'une période : un lecteur qui ne sait lire qu'un ensemble FINI doit
 * refuser. Ne tester que `periodicSolutions` prenait la liste d'une période de
 * `sin x / x = 0` pour toutes les solutions.
 */
export function hasPeriodicFamily(result: SolveResult): boolean {
	return result.periodicSolutions !== undefined || result.droppedPeriodicSolutions !== undefined;
}

// =============================================================================
// Options
// =============================================================================

/**
 * Options for the solve function.
 */
export interface SolveOptions {
	/** Variable to solve for (default: auto-detect single variable) */
	readonly variable?: string;

	/** Restrict solution search to this domain (intersected with computed domain) */
	readonly domain?: Domain;

	/** Verbosity level for step recording (default: 'summarized') */
	readonly verbosity?: SolvingVerbosity;

	/** Maximum iterations for numeric solver (default: 100) */
	readonly maxIterations?: number;

	/** Tolerance for numeric solver (default: 1e-10) */
	readonly tolerance?: number;

	/** Significant digits for numeric display (default: 10) */
	readonly precision?: number;

	/** Initial guesses for numeric solver */
	readonly initialGuesses?: readonly number[];
}

/**
 * Default solve options.
 */
export const DEFAULT_SOLVE_OPTIONS: Required<
	Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>
> = {
	verbosity: 'summarized',
	maxIterations: 100,
	tolerance: 1e-10,
	precision: 10
};

// =============================================================================
// Classification Result
// =============================================================================

/**
 * Classification result with metadata.
 */
export interface ClassificationResult {
	/** Primary equation type */
	readonly type: EquationType;

	/** Detected variables in the equation */
	readonly variables: readonly string[];

	/** For polynomials: the degree */
	readonly degree?: number;

	/** Confidence level */
	readonly confidence: 'certain' | 'likely' | 'uncertain';
}

// =============================================================================
// Solver Interface
// =============================================================================

/**
 * Step recorder interface for solving process.
 */
export interface SolveStepRecorder {
	recordStep(
		rule: string,
		description: string,
		before: MathNode,
		after: MathNode,
		verbosityLevel: SolvingVerbosity,
		operand?: MathNode,
		domainNote?: string
	): void;

	getSteps(): readonly SolveStep[];
	getStepsFiltered(verbosity: SolvingVerbosity): readonly SolveStep[];
	clear(): void;
	readonly length: number;
}

/**
 * Base interface for all equation solvers.
 */
export interface EquationSolver {
	/** Name of this solver for debugging/logging */
	readonly name: string;

	/** Check if this solver can handle the given expression */
	canSolve(expr: MathNode, variable: string): boolean;

	/** Solve the equation expr = 0 for variable */
	solve(
		expr: MathNode,
		variable: string,
		options: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
			initialGuesses?: readonly number[];
			domain?: Domain;
		},
		recorder: SolveStepRecorder
	): SolveResult;
}

// =============================================================================
// Errors
// =============================================================================

/**
 * Error thrown when solving fails.
 */
export class SolveError extends Error {
	constructor(
		message: string,
		public readonly equationType: EquationType,
		public readonly details?: string
	) {
		super(message);
		this.name = 'SolveError';
	}
}
