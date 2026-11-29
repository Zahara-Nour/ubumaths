/**
 * Diff Command
 *
 * Differentiates mathematical expressions symbolically.
 * Supports specifying the differentiation variable (defaults to 'x').
 *
 * Syntax: .diff expr[ ; variable]
 * - .diff x^3          -> 3x^2 (default var: x)
 * - .diff x*y^2 ; y    -> 2xy  (explicit var: y)
 * - .diff t^3          -> 0, avec l'indication « … écris « ; t » »
 * - .diff f(x)         -> f'(x) or expanded if f is defined
 *
 * ⚠️ La variable est x, sauf si une autre est donnée après un POINT-VIRGULE —
 * jamais après un espace : `x^2 y` est le produit x²y, et rien n'est deviné
 * (voir `core/variable-argument.ts`).
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult } from '../types';
import { toCustom } from '../../custom-generator';
import { toLatex } from '../../latex-generator';
import { parse } from '../core/pipeline';
import { differentiate, DifferentiationError } from '../../differentiation';
import { finalDerivative } from '../../pedagogical-differentiation/final-form';
import {
	answerForConditions,
	erasedRestriction,
	restrictionSuffix
} from '../../pedagogical-simplify/under-condition';
import { variable as variableNode } from '../../factory';
import { applyFunction } from '../../eval/function-bindings';
import type { FunctionBindings } from '../../eval/function-bindings';
import { isFunction } from '../../guards';
import { mapNode } from '../../transforms';
import type { MathNode } from '../../types';
import {
	anglesAsTyped,
	radiansInTrigonometry,
	remarkableValuesInTrigonometry
} from '../core/angle-radians';
import {
	bareFunctionMessage,
	bareFunctionName,
	chosenVariable,
	indexVariables,
	readCommandArguments,
	keywordCommandLabel
} from '../core/variable-argument';

// =============================================================================
// Fonctions
// =============================================================================

/** Les appels aux fonctions définies remplacés par leur formule, définitions imbriquées comprises. */
function unfolded(node: MathNode, functions: FunctionBindings | undefined): MathNode {
	if (functions === undefined) return node;
	let current = node;
	// Borné : une définition qui se cite elle-même ne boucle pas
	for (let pass = 0; pass < 8; pass++) {
		let changed = false;
		const next = mapNode(current, (n) => {
			const applied = isFunction(n) ? applyFunction(n, functions) : null;
			if (applied === null) return n;
			changed = true;
			return applied;
		});
		if (!changed) return current;
		current = next;
	}
	return current;
}

// =============================================================================
// Diff Command
// =============================================================================

/**
 * Diff command - differentiates expressions symbolically.
 *
 * Parses the input expression and computes its symbolic derivative
 * with respect to the specified variable (or 'x' by default).
 *
 * If function bindings are defined in the evalState, they are used
 * to expand generic functions during differentiation.
 *
 * @example
 * ```
 * > .diff x^3
 * d/dx(x^3) = 3*x^2
 * LaTeX: 3 x^{2}
 *
 * > .diff x*y^2 ; y
 * d/dy(x*y^2) = 2*x*y
 * LaTeX: 2 x y
 *
 * > .def f(x) = x^2
 * > .diff f(x)
 * d/dx(f(x)) = 2*x
 * LaTeX: 2 x
 * ```
 */
export class DiffCommand extends BaseCommand {
	readonly name = 'diff';
	readonly aliases = ['d', 'derivative'] as const;
	readonly description = 'Differentiate expression: .diff expr[ ; variable]';
	readonly usage = 'diff <expression>[ ; <variable>]';
	readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const input = ctx.input.trim();

		if (!input) {
			return {
				success: false,
				output: '',
				error: {
					code: 'PARSE_ERROR',
					message: 'No expression to differentiate. Usage: .diff <expression>[ ; <variable>]'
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
		const reading = readCommandArguments('diff', input);
		if (!reading.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'COMMAND_SYNTAX', message: reading.message }
			};
		}
		const { expression, variable: explicitVariable } = reading.args;

		// Parse the expression with state-aware parser options
		const parserOptions = ctx.evalState ? { evalState: ctx.evalState } : undefined;
		const parseResult = parse(expression, parserOptions);

		if (parseResult.errors.length > 0 || !parseResult.ast) {
			const errorMsg = parseResult.errors[0]?.message ?? 'Failed to parse expression';
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: errorMsg }
			};
		}

		// Les degrés lus comme par `.solve` (PR 2c) : une valeur remarquable est
		// calculée (`cos(60°)x` → `½x`), un angle quelconque est dérivé en radians
		// et réécrit comme tapé (`cos(20°)`), une variable en degrés (`sin(x°)`)
		// devient `sin(πx/180)` (registre-reference, PR `.intégrer`)
		const read = remarkableValuesInTrigonometry(parseResult.ast);

		// Variables indicées (`x_1`) réécrites en variables simples le temps du
		// calcul : la dérivation traite un indice en constante
		const indexed = indexVariables(radiansInTrigonometry(read));

		const chosen = chosenVariable(explicitVariable, parserOptions, {
			node: parseResult.ast,
			bound: ctx.evalState?.bindings.keys(),
			label: keywordCommandLabel('diff')
		});
		if (!chosen.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'AMBIGUOUS_VARIABLE', message: chosen.message }
			};
		}
		const variable = chosen.variable;
		// Plus d'indication « Calcul par rapport à x » : sans variable tapée, elle
		// est devinée ou exigée (décision de David, 2026-10-08, Q1)
		const hint: string | null = null;
		const variableLabel = toCustom(indexed.restore(variableNode(variable)));

		try {
			// Get function bindings from state if available
			const functions = ctx.evalState?.functions;

			// La forme finale de f′ (ADR 0032, D1 ; `final-form.ts`) : numérateur
			// réduit, facteur commun simplifié, exponentielle commune en facteur —
			// `(x+1)eˣ`, `−7/(x−3)²`, `18x − 6`. La même que la dernière étape de
			// l'Atelier : le registre fait foi (chantier registre-reference, D1).
			// Le domaine de f est acquis pour f′ (S3) : `x·(1/x)` s'y simplifie.
			const f = indexed.restore(indexed.node);
			const writtenAngles = anglesAsTyped(read, variable);
			const derivative = writtenAngles(
				finalDerivative(
					indexed.restore(
						differentiate(indexed.node, {
							variable,
							simplify: true,
							functions
						})
					),
					f
				)
			);

			// Format output
			const exprCustom = toCustom(parseResult.ast);
			const derivCustom = toCustom(derivative);
			const derivLatex = toLatex(derivative);
			// La restriction de f que cette écriture a effacée se dit avec la réponse
			// (`x/x` → `0, pour x ≠ 0` ; `ln(x)` → `1/x, pour x > 0` — choix A et Q-H5,
			// David, 2026-11-29) ; `avec` / `dans` l'ôtent (`WebReplEngine`)
			// Une fonction définie (`.def f(x) = ln(x)`, `.diff f(x)`) : c'est le domaine de
			// sa formule qui compte, pas celui de l'appel `f(x)` (revue de la PR H-b)
			const restriction = erasedRestriction(unfolded(f, functions), derivative);
			const restrictionText =
				restriction === undefined ? '' : restrictionSuffix(restriction.conditions);

			const output = [
				colors.bold(`d/d${variableLabel}(${exprCustom})`) +
					' = ' +
					colors.cyan(derivCustom) +
					restrictionText,
				colors.dim('LaTeX:') + ' ' + derivLatex,
				...(hint === null ? [] : [hint])
			].join('\n');

			return {
				success: true,
				output,
				ast: derivative,
				answer:
					restriction === undefined
						? derivLatex
						: answerForConditions(derivLatex, restriction.conditions),
				...(restriction !== undefined && { restriction })
			};
		} catch (err) {
			if (err instanceof DifferentiationError && err.studentMessage !== undefined) {
				return {
					success: false,
					output: '',
					error: { code: 'NOT_DIFFERENTIABLE', message: err.studentMessage }
				};
			}
			if (err instanceof DifferentiationError) {
				const message = err.details ? `${err.message}: ${err.details}` : err.message;
				return {
					success: false,
					output: '',
					error: { code: 'PARSE_ERROR', message }
				};
			}

			const message = err instanceof Error ? err.message : 'Unknown error during differentiation';
			return {
				success: false,
				output: '',
				error: { code: 'UNKNOWN_ERROR', message }
			};
		}
	}
}
