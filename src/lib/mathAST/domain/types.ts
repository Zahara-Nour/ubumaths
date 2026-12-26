/**
 * MathAST Domain Type System
 *
 * Types for representing mathematical domains: sets of valid input values
 * for functions. Supports interval notation, condition-based constraints,
 * and domain algebra operations.
 *
 * Core interval types are imported from #lib/math/intervals.
 * This module adds domain-specific types like ConditionDomain.
 */

// =============================================================================
// Re-export core types from intervals module
// =============================================================================

// Endpoint types
export type {
	EndpointType,
	Endpoint,
	// Interval types
	Interval,
	// Domain types (interval-based)
	EmptySet,
	UniversalSet
} from '#lib/math/intervals/types.ts';

// Import for use in this file
import type { Interval, EmptySet, UniversalSet } from '#lib/math/intervals/types.ts';
import type { MathNode } from '../types';

// =============================================================================
// Domain-level types (not in intervals module)
// =============================================================================

/**
 * Represents a single excluded point (e.g., x != 0).
 * This is a domain-level semantic concept (pedagogical: "x ≠ 0"),
 * not a pure interval concept.
 */
export interface ExcludedPoint {
	readonly kind: 'excluded_point';
	readonly value: MathNode;
}

/**
 * An interval-based domain (union of intervals with optional excluded points)
 *
 * This is the domain-level version that adds excludedPoints to the intervals module's
 * pure interval representation. TypeScript structural typing ensures this superset
 * can be passed to interval-level functions that only read the intervals field.
 *
 * Represents domains like:
 * - ]0 ; +∞[
 * - ]-∞ ; 0[ ∪ ]0 ; +∞[ (ℝ \ {0})
 * - [-1 ; 1]
 * - [0 ; π]
 */
export interface IntervalSet {
	readonly kind: 'interval_set';
	readonly intervals: readonly Interval[];
	readonly excludedPoints: readonly ExcludedPoint[];
}

// =============================================================================
// Backward compatibility aliases
// =============================================================================

/**
 * Alias for EmptySet for backward compatibility.
 * @deprecated Use EmptySet instead
 */
export type EmptyDomain = EmptySet;

/**
 * Alias for UniversalSet for backward compatibility.
 * @deprecated Use UniversalSet instead
 */
export type UniversalDomain = UniversalSet;

/**
 * Alias for IntervalSet for backward compatibility.
 * @deprecated Use IntervalSet instead
 */
export type IntervalDomain = IntervalSet;

// =============================================================================
// Condition Types (Domain-specific, not in intervals)
// =============================================================================

/**
 * Comparison operators for domain conditions
 */
export type ComparisonOp = '<' | '<=' | '>' | '>=' | '=' | '!=';

/**
 * A simple comparison condition: variable op expression
 *
 * @example
 * // x > 0
 * { kind: 'comparison', variable: 'x', op: '>', bound: 0 }
 */
export interface ComparisonCondition {
	readonly kind: 'comparison';
	readonly variable: string;
	readonly op: ComparisonOp;
	readonly bound: MathNode;
}

/**
 * Union of all condition types
 */
export type Condition = ComparisonCondition;

/**
 * A condition-based domain (conjunction or disjunction of conditions)
 *
 * Represents domains like:
 * - x > 0
 * - x >= -1 AND x <= 1
 * - x != 0
 */
export interface ConditionDomain {
	readonly kind: 'condition_domain';
	readonly conditions: readonly Condition[];
	readonly combinator: 'and' | 'or';
}

// =============================================================================
// Periodic Exclusion Types (for tan, cot, sec, csc)
// =============================================================================

/**
 * ℝ privé d'un ensemble de points périodiques (ADR 0047) : des points de base
 * répétés avec une période commune, et à côté des points isolés.
 *
 * Les points exclus : `b + k·period` pour chaque b de `basePoints` et tout
 * k ∈ ℤ, plus chaque point de `isolatedPoints`.
 *
 * @example
 * // tan : ℝ \ {π/2 + kπ : k ∈ ℤ}
 * { kind: 'periodic_exclusion', basePoints: [π/2], period: π, isolatedPoints: [] }
 *
 * // 1/((x − 1) cos x) : ℝ \ ({1} ∪ {π/2 + kπ})
 * { kind: 'periodic_exclusion', basePoints: [π/2], period: π, isolatedPoints: [1] }
 *
 * Un lecteur qui ne sait lire qu'une famille sans point isolé passe par
 * `singlePeriodicFamily` (`periodic-families.ts`) et REFUSE le reste.
 */
export interface PeriodicExclusion {
	readonly kind: 'periodic_exclusion';
	/** Les points de base (au moins un), distincts modulo la période */
	readonly basePoints: readonly [MathNode, ...MathNode[]];
	/** La période commune des points de base */
	readonly period: MathNode;
	/** Les points exclus hors de la famille (souvent aucun) */
	readonly isolatedPoints: readonly MathNode[];
}

// =============================================================================
// Domain Union Type
// =============================================================================

/**
 * Union of all domain types.
 *
 * Includes:
 * - EmptySet: no valid values (kind: 'empty')
 * - UniversalSet: all real numbers (kind: 'universal')
 * - IntervalSet: union of intervals with excluded points (kind: 'interval_set')
 * - ConditionDomain: condition-based representation (kind: 'condition_domain')
 * - PeriodicExclusion: real line with periodic point exclusions (kind: 'periodic_exclusion')
 */
export type Domain = EmptySet | UniversalSet | IntervalSet | ConditionDomain | PeriodicExclusion;

// =============================================================================
// Domain Result Types (for domain operations)
// =============================================================================

/**
 * A step in the domain computation (for pedagogical display)
 */
export interface DomainStep {
	readonly expression: string;
	readonly constraint: string;
	readonly explanation: string;
}

/**
 * Result of a domain computation - may include reasons/explanations
 */
export interface DomainResult {
	readonly domain: Domain;
	readonly variable: string;
	readonly steps?: readonly DomainStep[];
	/**
	 * Contraintes (LaTeX) que le moteur n'a pas su résoudre : quand elle est
	 * présente, `domain` est INCOMPLET (il ignore ces contraintes) et ne doit
	 * pas être annoncé comme le domaine.
	 */
	readonly unresolved?: readonly string[];
}

/**
 * Represents a domain violation found during validation
 */
export interface DomainViolation {
	/** The function or operation that caused the violation */
	readonly source: string;
	/** The parameter name that violated the constraint */
	readonly parameter: string;
	/** Human-readable constraint description */
	readonly constraint: string;
	/** The violating value */
	readonly value: number;
	/** French pedagogical message */
	readonly messageFr: string;
	/** English technical message */
	readonly messageEn: string;
}

// =============================================================================
// Range Result Types (for range/image operations)
// =============================================================================

/**
 * A step in the range computation (for pedagogical display)
 */
export interface RangeStep {
	readonly expression: string;
	readonly rangeDescription: string;
	readonly explanation: string;
}

/**
 * Result of a range computation
 */
export interface RangeResult {
	readonly range: Domain | null;
	readonly variable: string;
	readonly inputDomain?: Domain;
	readonly steps?: readonly RangeStep[];
}

// =============================================================================
// Re-export Enhanced Step Types
// =============================================================================

export type { DomainRule, EnhancedDomainStep, EnhancedDomainResult } from './enhanced-step-types';

export {
	isConstraintRule,
	isPreimageRule,
	isOperationRule,
	getConstraintRuleForFunction
} from './enhanced-step-types';
