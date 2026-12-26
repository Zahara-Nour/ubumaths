/**
 * Variable Resolver
 * =================
 *
 * Wrapper around shared library's variable resolution.
 * Maintains Questions-specific API for backward compatibility.
 *
 * Resolves template variables in declaration order with support for:
 * - Variable references: {@:otherVar}
 * - Random generation: {#:...}
 * - Mathematical evaluation: {eval:...}
 *
 * Resolution order within an expression:
 * 1. Replace {@:otherVar} with already resolved values
 * 2. Generate {#:random} expressions
 * 3. Evaluate {eval:expression}
 *
 * @module questions/generator/variable-resolver
 */

import type { QuestionVariable, ResolvedVariable } from '../types';
import {
	resolveVariables as sharedResolveVariables,
	resolveExpression as sharedResolveExpression
} from '#lib/ubumark/index.ts';
import type { RandomSource } from '#lib/utils/random.ts';
import type { DurationWriting } from '#lib/mathAST/tidy/index.ts';
import { resolveVariableConditionals } from './variable-conditionals';
import { parseCustom } from '#lib/mathAST/parser/custom/index.ts';
import { parseLatex } from '#lib/mathAST/parser/index.ts';
import { findNodes } from '#lib/mathAST/transforms.ts';
import { exactRationalOrNull } from '#lib/mathAST/eval/evaluate.ts';
import type { MathNode } from '#lib/mathAST/types.ts';

// Functions

/** Lecture d'une valeur de variable (syntaxe maison, sinon LaTeX), `null` si illisible */
function readValue(value: string): MathNode | null {
	try {
		return parseCustom(value);
	} catch {
		try {
			return parseLatex(value);
		} catch {
			return null;
		}
	}
}

/**
 * Un dénominateur de cette écriture vaut-il 0 (`1/0`, `1/(2-2)`) ? Un dénominateur à lettre
 * libre (`1/a`) ne se calcule pas et ne compte pas.
 */
function hasZeroDenominator(value: string): boolean {
	if (!value.includes('/') && !value.includes('frac')) return false;
	const ast = readValue(value);
	if (ast === null) return false;
	return findNodes(ast, (node) => node.type === 'division').some((node) => {
		if (node.type !== 'division') return false;
		const denominator = exactRationalOrNull(node.denominator);
		return denominator !== null && denominator.n === 0n;
	});
}

/**
 * Resolve a single variable expression
 *
 * Uses shared library for resolution but maintains Questions API.
 * NOTE: This function does NOT convert syntax - conversion should be done
 * by the caller (e.g., resolveVariables, resolveContentField).
 *
 * @param expression - Variable expression string (should already be in Markdown syntax)
 * @param alreadyResolved - Variables already resolved
 * @param random - Source de hasard de l'instance (consommée), Math.random par défaut
 * @returns Resolved value as string (LaTeX format)
 *
 * @example
 * ```typescript
 * // Simple random (Markdown syntax)
 * resolveVariableExpression('{{random:1..10}}', [], createRandomSource(42))  // → "7"
 *
 * // Reference to other variable
 * const resolved = [{ name: 'a', value: '5' }];
 * resolveVariableExpression('{{a}}^2', resolved)  // → "5^2"
 *
 * // With evaluation
 * resolveVariableExpression('{{eval:{{a}}+3}}', resolved)  // → "8"
 * ```
 */
export function resolveVariableExpression(
	expression: string,
	alreadyResolved: ResolvedVariable[],
	random: RandomSource = Math.random,
	options?: { useDisplayValue?: boolean; markdown?: boolean; durations?: DurationWriting }
): string {
	// Use shared library's resolveExpression for full 3-stage pipeline
	// NOTE: expression should already be in Markdown syntax at this point
	return sharedResolveExpression(expression, alreadyResolved, random, options);
}

/**
 * Resolve all variables in a template
 *
 * Uses shared library for resolution. Variables are resolved in declaration order,
 * allowing later variables to reference earlier ones.
 *
 * @param variables - Variable definitions
 * @param random - Source de hasard de l'instance (consommée), Math.random par défaut
 * @returns Array of resolved variables
 *
 * @example
 * ```typescript
 * const variables = [
 *   { name: 'a', expression: '{{random:1..10}}' },
 *   { name: 'b', expression: '{{a}} + 5' },
 *   { name: 'sum', expression: '{{eval:{{a}} + {{b}}}}' }
 * ];
 *
 * const resolved = resolveVariables(variables, createRandomSource(42));
 * // → [
 * //   { name: 'a', value: '7' },
 * //   { name: 'b', value: '7 + 5' },
 * //   { name: 'sum', value: '17' }
 * // ]
 * ```
 */
export function resolveVariables(
	variables: QuestionVariable[] | undefined,
	random: RandomSource = Math.random
): ResolvedVariable[] {
	if (!variables || variables.length === 0) {
		return [];
	}

	// Database now stores pure markdown syntax ({{...}}) directly
	// No conversion needed anymore - use variables as-is
	// `{{if:…}}` dans l'expression d'une variable : tranché avant la lecture des tirages
	const result = sharedResolveVariables(variables, random, undefined, {
		resolveConditionals: (expression, resolved) =>
			resolveVariableConditionals(expression, resolved, { strict: true })
	});

	if (result === null) {
		throw new Error('Failed to resolve variables');
	}

	// Valeur tirée à dénominateur nul (`b: 1/a`, a = 0) : condition implicite, comme une
	// variable `{{eval:…}}` incalculable, le tirage est refait (écart L182, David 2026-12-18).
	// Un `1/0` écrit tel quel par l'auteur reste affiché : il ne dépend pas du tirage.
	result.forEach((resolved, i) => {
		const expression = variables[i]?.expression ?? '';
		if (hasZeroDenominator(resolved.value) && !hasZeroDenominator(expression)) {
			throw new Error(`Variable "${resolved.name}" : dénominateur nul (${resolved.value})`);
		}
	});

	return result;
}
