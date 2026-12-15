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
 * - .diff f            -> f'(x) = 2x : une fonction de la session, citée par son
 *                         nom seul, garde son nom (`core/derivative-name.ts`)
 *
 * ⚠️ La variable est x, sauf si une autre est donnée après un POINT-VIRGULE —
 * jamais après un espace : `x^2 y` est le produit x²y, et rien n'est deviné
 * (voir `core/variable-argument.ts`).
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand } from './base-command';
import { withSessionFunctions } from '../core/session-functions';
import { withSessionValues } from '../core/session-values';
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
import { hasVariable, substitute } from '../../eval/substitute';
import type { FunctionBindings } from '../../eval/function-bindings';
import { isFunction } from '../../guards';
import { mapNode } from '../../transforms';
import type { MathNode } from '../../types';
import {
	anglesAsTyped,
	radiansInTrigonometry,
	remarkableValuesInTrigonometry
} from '../core/angle-radians';
import { getFunction } from '../core/eval-state';
import { namedDerivative, namesTheFunction, typedFunctionName } from '../core/derivative-name';
import type { DerivativeName } from '../core/derivative-name';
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

/**
 * Les fonctions de la session, leurs valeurs posées : avec `a := 2` et
 * `f(x) = a·x + 1`, `.diff f` répond 2 (L2, David, 2026-11-30). La lettre d'une
 * fonction reste sa variable, même si la session lui donne une valeur.
 *
 * ⚠️ Une valeur qui contient la lettre de la fonction (`a := 2x`) n'est PAS
 * posée : la dérivée rangée par `.def` a été calculée avec a constant, et y
 * poser 2x rendait `f'(x) = 4x²` pour `f(x) = a·x²` (revue, 2026-11-30). La
 * lettre a reste, comme dans `.diff a*x^2`.
 */
function functionsWithSessionValues(ctx: CommandContext): FunctionBindings | undefined {
	const state = ctx.evalState;
	if (state === undefined || state.bindings.size === 0) return state?.functions;
	return Object.fromEntries(
		Object.entries(state.functions).map(([name, definition]) => {
			const values = Object.fromEntries(
				[...state.bindings].filter(
					([bound, value]) =>
						!definition.parameters.includes(bound) &&
						!definition.parameters.some((parameter) => hasVariable(value, parameter))
				)
			);
			return [
				name,
				{
					...definition,
					expression: substitute(definition.expression, values),
					...(definition.derivative !== undefined && {
						derivative: substitute(definition.derivative, values)
					})
				}
			];
		})
	);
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
				// Tapée seule : un refus écrit pour l'élève (V217)
				error: {
					code: 'INPUT_REFUSED',
					message: 'Rien à dériver : écris une expression après « dériver », comme dériver x^3.'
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
		// `.diff f` : la fonction de la session citée par son nom seul (`f`, `f(x)`,
		// `f'`) se dérive dans sa lettre et garde son nom, `f'(x) = 2x`
		const cited = this.citedFunction(reading.args.expression, reading.args.variable, ctx);
		if (cited?.refusal !== undefined) {
			return {
				success: false,
				output: '',
				error: { code: 'INPUT_REFUSED', message: cited.refusal }
			};
		}
		const named = cited?.named ?? null;
		const expression = cited?.expression ?? reading.args.expression;
		const explicitVariable = named?.letter ?? reading.args.variable;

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

		// Une lettre posée (`a := 2`) vaut sa valeur, comme dans `.diff f` (L2) et
		// dans l'Atelier ; la variable reste une lettre, une valeur qui la contient
		// n'est pas posée (David, 2026-11-30). La variable se choisit sur la ligne
		// tapée, où les lettres posées sont déjà écartées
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
		// Une fonction définie à partir d'une autre se déplie avant le calcul : la
		// dérivée rangée par `.def g(x) = f(2x)+f(x)` ne connaissait pas f, et
		// `.diff g` répondait `2f'(2x)+f'(x)` (écart V155). Le texte de la ligne
		// garde l'expression tapée
		const given = withSessionValues(
			withSessionFunctions(parseResult.ast, ctx.evalState),
			ctx.evalState,
			{
				variable,
				constantsOnly: true
			}
		);

		// Les degrés lus comme par `.solve` (PR 2c) : une valeur remarquable est
		// calculée (`cos(60°)x` → `½x`), un angle quelconque est dérivé en radians
		// et réécrit comme tapé (`cos(20°)`), une variable en degrés (`sin(x°)`)
		// devient `sin(πx/180)` (registre-reference, PR `.intégrer`)
		const read = remarkableValuesInTrigonometry(given);

		// Variables indicées (`x_1`) réécrites en variables simples le temps du
		// calcul : la dérivation traite un indice en constante
		const indexed = indexVariables(radiansInTrigonometry(read));

		// Plus d'indication « Calcul par rapport à x » : sans variable tapée, elle
		// est devinée ou exigée (décision de David, 2026-10-08, Q1)
		const hint: string | null = null;
		const variableLabel = toCustom(indexed.restore(variableNode(variable)));

		try {
			// Get function bindings from state if available
			const functions = functionsWithSessionValues(ctx);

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

			const result = {
				success: true,
				output,
				ast: derivative,
				answer:
					restriction === undefined
						? derivLatex
						: answerForConditions(derivLatex, restriction.conditions),
				...(restriction !== undefined && { restriction })
			};
			return named === null ? result : namedDerivative(result, named);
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

	/**
	 * Ce que désigne un nom tapé seul (`f`, `f(x)`, `f'`) quand f est une
	 * fonction de la session : la dérivée à nommer et l'appel à dériver, ou un
	 * refus pour une fonction à plusieurs variables (Q-D3, David, 2026-11-30 :
	 * la lettre f, lue comme une variable, répondait 1). `null` : une expression.
	 */
	private citedFunction(
		typedExpression: string,
		typedVariable: string | null | undefined,
		ctx: CommandContext
	): {
		readonly named?: DerivativeName;
		readonly expression?: string;
		readonly refusal?: string;
	} | null {
		const typed = typedFunctionName(typedExpression);
		if (typed === null || ctx.evalState === undefined) return null;
		const definition = getFunction(ctx.evalState, typed.name);
		if (definition === undefined) return null;
		const { parameters } = definition;
		if (parameters.length > 1) {
			const said = parameters.length === 2 ? 'deux' : String(parameters.length);
			const call = `${typed.name}(${parameters.join(',')})`;
			return {
				refusal: `${typed.name} a ${said} variables : écris par rapport à laquelle dériver, .dériver ${call} ; ${parameters[parameters.length - 1]}.`
			};
		}
		const [letter] = parameters;
		if (letter === undefined || !namesTheFunction(typed, letter, typedVariable)) return null;
		return {
			named: { name: typed.name, order: typed.order + 1, letter },
			expression: `${typed.name}${"'".repeat(typed.order)}(${letter})`
		};
	}
}
