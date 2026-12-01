/**
 * Def Command
 *
 * Defines a function binding by parsing a function definition
 * and storing it in the evaluation state. Automatically computes
 * the derivative when defining the function.
 *
 * Syntax: .def f(x) = x^2 or .def g(x,y) = x + y
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult } from '../types';
import { toCustom, toLatex } from '../../index';
import {
	definesItself,
	intervalWordRefusal,
	reservedFunctionName
} from '../core/session-functions';
import { parse } from '../core/pipeline';
import {
	createFunctionBinding,
	setFunctionDerivative,
	setFunctionDomain
} from '../core/eval-state';
import { differentiate } from '../../differentiation';
import { computeDomain } from '../../domain/compute';
import { isLogical, isLogicalNot, isRelation } from '../../guards';

// =============================================================================
// Fonctions
// =============================================================================

function refusal(message: string): CommandResult {
	return { success: false, output: '', error: { code: 'INPUT_REFUSED', message } };
}

// =============================================================================
// Def Command
// =============================================================================

/**
 * Def command - defines function bindings.
 *
 * Parses a function definition like "f(x) = x^2" or "g(x,y) = x + y"
 * and stores the MathNode expression in evalState.functions.
 *
 * @example
 * ```
 * > .def f(x) = x^2
 * f(x) = x^2
 *
 * > .def g(x, y) = x + y
 * g(x, y) = x+y
 * ```
 */
export class DefCommand extends BaseCommand {
	readonly name = 'def';
	readonly aliases = ['fn'] as const;
	readonly description = 'Define a function: .def f(x) = x^2';
	readonly usage = 'def name(params) = expression';
	readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		if (!ctx.evalState) {
			return {
				success: false,
				output: '',
				error: {
					code: 'INVALID_OPTIONS',
					message: 'Function definition requires REPL mode with evalState'
				}
			};
		}

		// Parse the input: should be "name(params) = expression"
		const input = ctx.input.trim();

		// Match pattern: name(params) = expression
		// - name: alphanumeric (starting with letter or underscore)
		// - params: comma-separated list inside parentheses
		// - expression: anything after the equals sign
		const match = input.match(/^([a-zA-Z_][a-zA-Z0-9_]*)\s*\(([^)]*)\)\s*=\s*(.+)$/);

		if (!match) {
			return {
				success: false,
				output: '',
				error: {
					code: 'PARSE_ERROR',
					message: 'Invalid syntax. Use: def name(params) = expression'
				}
			};
		}

		const [, funcName, paramsStr, expressionStr] = match;

		// Parse and validate parameters
		const params = paramsStr
			.split(',')
			.map((p) => p.trim())
			.filter((p) => p.length > 0);

		// Validate parameter names
		for (const param of params) {
			if (!/^[a-zA-Z_][a-zA-Z0-9_]*$/.test(param)) {
				return {
					success: false,
					output: '',
					error: {
						code: 'PARSE_ERROR',
						message: `Invalid parameter name: '${param}'`
					}
				};
			}
		}

		// Check for duplicate parameters
		const uniqueParams = new Set(params);
		if (uniqueParams.size !== params.length) {
			return {
				success: false,
				output: '',
				error: {
					code: 'PARSE_ERROR',
					message: 'Duplicate parameter names are not allowed'
				}
			};
		}

		// A function must have at least one parameter
		if (params.length === 0) {
			return {
				success: false,
				output: '',
				error: {
					code: 'PARSE_ERROR',
					message: 'Function must have at least one parameter'
				}
			};
		}

		const reserved = reservedFunctionName(funcName);
		if (reserved !== null) return refusal(reserved);
		const interval = intervalWordRefusal(funcName, expressionStr);
		if (interval !== null) return refusal(interval);

		// Le corps lu avec les fonctions déjà liées : `.def m(x) = k(x)+1` (revue)
		const parseResult = parse(expressionStr, { evalState: ctx.evalState });

		if (parseResult.errors.length > 0 || !parseResult.ast) {
			const errorMsg = parseResult.errors[0]?.message ?? 'Failed to parse expression';
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: errorMsg }
			};
		}

		// Une fonction qui finit par se citer elle-même ne se déplierait jamais (E3)
		if (definesItself(funcName, parseResult.ast, ctx.evalState.functions)) {
			return refusal(
				`${funcName} ne peut pas se définir à partir d'elle-même : sa formule cite ${funcName}.`
			);
		}

		// Format parameters for display
		const paramsDisplay = params.join(', ');

		// Store the function binding
		createFunctionBinding(ctx.evalState, funcName, params, parseResult.ast);
		// `u(n) = 2n+1` retapée : une récurrence u redevient une suite explicite
		ctx.evalState.recurrences.delete(funcName);

		// La dérivée (par rapport au premier paramètre), rangée pour `f'(3)` — pas pour une
		// définition booléenne (`f(x) = x == 2`) : « Cannot differentiate a relation » (2026-10-12).
		// Une dérivée qui ne se calcule pas n'empêche pas la définition
		const booleanBody =
			isRelation(parseResult.ast) || isLogical(parseResult.ast) || isLogicalNot(parseResult.ast);
		if (!booleanBody) {
			try {
				const derivative = differentiate(parseResult.ast, {
					variable: params[0],
					simplify: true
				});
				setFunctionDerivative(ctx.evalState, funcName, derivative);
			} catch {
				// f reste définie, sans dérivée rangée
			}
		}

		// Le domaine (par rapport au premier paramètre), rangé de même
		try {
			const domainResult = computeDomain(parseResult.ast, params[0]);
			setFunctionDomain(ctx.evalState, funcName, domainResult.domain);
		} catch {
			// f reste définie, sans domaine rangé
		}

		// La réponse : la formule seule, comme la carte de l'Atelier (David, 2026-11-30)
		const heading = `${funcName}(${paramsDisplay})`;
		const output = colors.bold(heading) + ' = ' + colors.cyan(toCustom(parseResult.ast));

		return {
			success: true,
			output,
			ast: parseResult.ast,
			answer: `${funcName}\\left( ${paramsDisplay} \\right) = ${toLatex(parseResult.ast)}`
		};
	}
}
