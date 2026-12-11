/**
 * Eval Command
 *
 * Evaluates a mathematical expression with variable substitution
 * and displays the numeric result.
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult, ErrorCode } from '../types';
import { toCustom } from '../../index';
import { toLatex } from '../../latex-generator';
import { isDivision, isOpposite } from '../../guards';
import { mapNode } from '../../transforms';
import { fraction, opposite } from '../../factory';
import { evaluate, substitute } from '../../eval';
import { forbiddenValue, FORBIDDEN_REASON_TEXT } from '../../eval/forbidden-value';
import { hasDecimalLiteral } from '../../tidy/decimal';
import { exactValueToShow } from '../../eval/exact-value';
import {
	approximateDigitsOf,
	approximateLatexOf,
	approximationLatex,
	approximationNode,
	isWrittenNumber
} from '../approximation';
import { bindingsToRecord } from '../core/eval-state';
import { parse } from '../core/pipeline';
import { readCommandArguments, type Assignment } from '../core/variable-argument';
import type { MathNode } from '../../types';
import { getVariables } from '../../eval/substitute';
import { readableText } from '../../variations/display';

// =============================================================================
// Constantes
// =============================================================================

/** Une valeur interdite (dénominateur nul, racine d'un négatif…) : refus en français. */
export const VALUE_FORBIDDEN = 'VALUE_FORBIDDEN' satisfies ErrorCode;

// =============================================================================
// Eval Command
// =============================================================================

/**
 * Eval command - evaluates expressions numerically.
 *
 * Substitutes variables from evalState.bindings and evaluates
 * using evalState.mode (exact or decimal).
 *
 * @example
 * ```
 * > .let x=5
 * > .eval x^2
 * Result: 25
 * Mode: exact
 * ```
 */
/**
 * Un argument qui commence par le mot-clé de la valeur : `en x=2`, `pour x=2`,
 * ou le mot-clé tapé seul (`en`, V250 : jamais lu comme le produit e×n).
 */
const STARTS_WITH_KEYWORD = /^(?:en|pour)(?:\s|$)/i;

/** Le mot-clé de la valeur tapé seul : `.évaluer en`. */
const KEYWORD_ALONE = /^(?:en|pour)$/i;

export class EvalCommand extends BaseCommand {
	readonly name = 'eval';
	readonly aliases = ['e'] as const;
	readonly description = 'Evaluate expression with variable substitution';
	readonly usage = 'eval <expression> [en <variable>=<valeur>]';
	// `.eval x^2 en x=3` : l'argument n'est pas une expression d'un bloc
	readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		// L'argument tapé, relu ici : `EXPR en x=3` (ou `pour x=3`, décision de
		// David, 2026-10-08). Sans argument : la dernière expression (`ctx.ast`).
		let ast: MathNode | undefined = ctx.ast;
		let assigned: Record<string, MathNode> = {};
		// Les lettres et les valeurs tapées après `en`, pour nommer une valeur interdite
		let typedAssignments: readonly { readonly name: string; readonly value: MathNode }[] = [];
		let input = ctx.input.trim();
		// `.évaluer en x=2` sans expression : la dernière expression (V249, décision de
		// David du 2026-12-08), sinon rien à évaluer
		if (STARTS_WITH_KEYWORD.test(input)) {
			if (!ast) {
				return {
					success: false,
					output: '',
					error: {
						code: 'INPUT_REFUSED',
						message: 'Rien à évaluer : écris une expression avant « en », comme évaluer x^2 en x=3.'
					}
				};
			}
			// `.évaluer en` seul après une expression : comme `.évaluer` seul (V250)
			input = KEYWORD_ALONE.test(input) ? '' : `${readableText(ast)} ${input}`;
		}
		// Les lettres libres d'une expression (une valeur posée par `.let` n'en est pas une)
		const bound = ctx.evalState?.bindings;
		const free = (node: MathNode): string[] =>
			[...getVariables(node)].filter((name) => !(bound?.has(name) ?? false)).sort();
		const fail = (message: string): CommandResult => ({
			success: false,
			output: '',
			error: { code: 'COMMAND_SYNTAX', message }
		});
		// Tapé seul après une expression à lettre : la valeur qui manque, comme
		// `.évaluer x^2` (V248)
		if (input === '' && ast !== undefined && ctx.evalState) {
			const letters = free(ast);
			if (letters.length > 0) {
				return fail(
					`Il manque la valeur : .évaluer ${readableText(ast)} en ${letters[0]}=3, par exemple.`
				);
			}
		}
		if (input !== '') {
			const reading = readCommandArguments('eval', input);
			if (!reading.ok) {
				return {
					success: false,
					output: '',
					error: { code: 'COMMAND_SYNTAX', message: reading.message }
				};
			}
			// Une fonction de la session se déplie : `.eval f(x) en x=2` répond f(2)
			const parserOptions = ctx.evalState
				? { evalState: ctx.evalState, expandFunctions: true }
				: undefined;
			const parsed = parse(reading.args.expression, parserOptions);
			const { assignments } = reading.args;
			const values = assignments.map((assignment) => parse(assignment.value, parserOptions));
			const failed = [parsed, ...values].find((result) => result.errors.length > 0 || !result.ast);
			if (failed !== undefined) {
				const message = failed.errors[0]?.message ?? 'Failed to parse expression';
				return { success: false, output: '', error: { code: 'PARSE_ERROR', message } };
			}
			ast = parsed.ast;
			// Ce qui ne se calculerait pas : refus clairs, en français (revue #962)
			// Sans état (hors REPL) : l'erreur INVALID_OPTIONS plus bas
			const letters = ast === undefined || !ctx.evalState ? [] : free(ast);
			const written = reading.args.expression;
			if (assignments.length === 0) {
				if (letters.length > 0) {
					return fail(`Il manque la valeur : .évaluer ${written} en ${letters[0]}=3, par exemple.`);
				}
			} else if (ctx.evalState && ast !== undefined) {
				const typed: { readonly name: string; readonly value: MathNode }[] = [];
				for (const [index, assignment] of assignments.entries()) {
					const value = values[index].ast;
					if (value === undefined) continue;
					if (!letters.includes(assignment.name)) {
						return fail(`« ${assignment.name} » n'apparaît pas dans ${written}.`);
					}
					if (free(value).length > 0) {
						return fail(
							`La valeur de ${assignment.name} doit être un nombre, pas « ${assignment.value} ».`
						);
					}
					typed.push({ name: assignment.name, value });
				}
				// Une lettre de l'expression sans valeur (E6, décision de David)
				const rest = letters.filter((name) => !assignments.some((a) => a.name === name));
				if (rest.length > 0) {
					return fail(missingValuesMessage(written, assignments, rest));
				}
				assigned = Object.fromEntries(typed.map(({ name, value }) => [name, value]));
				typedAssignments = typed;
			}
		}

		if (!ast && input === '') {
			return {
				success: false,
				output: '',
				// Tapée seule : un refus écrit pour l'élève (V247)
				error: {
					code: 'INPUT_REFUSED',
					message:
						'Rien à évaluer : écris une expression après « évaluer », comme évaluer x^2 en x=3.'
				}
			};
		}

		if (!ast) {
			return {
				success: false,
				output: '',
				error: { code: 'NO_AST', message: 'No expression to evaluate' }
			};
		}

		if (!ctx.evalState) {
			return {
				success: false,
				output: '',
				error: {
					code: 'INVALID_OPTIONS',
					message: 'Evaluation requires REPL mode with evalState'
				}
			};
		}

		try {
			// Convert bindings Map to Record for substitute()
			// La valeur donnée après `en` l'emporte sur une valeur posée (`.let`)
			const bindings = { ...bindingsToRecord(ctx.evalState.bindings), ...assigned };

			// Substitute variables
			const substituted = substitute(ast, bindings);

			// Une valeur interdite : refus en français, AVANT le calcul — sinon
			// `\sqrt{-1}` et `\ln 0` passaient pour des résultats, et un
			// dénominateur nul pour une erreur de lecture (2026-10-14)
			const forbidden = forbiddenValue(substituted);
			if (forbidden !== null) {
				const reason = FORBIDDEN_REASON_TEXT[forbidden];
				const message = forbiddenMessage(typedAssignments, reason);
				return {
					success: false,
					output: '',
					error: { code: VALUE_FORBIDDEN, message }
				};
			}

			// Evaluate using current mode
			const result = evaluate(substituted, { mode: ctx.evalState.mode });

			// Boolean result: colored output, no mode/exact info
			if (result.status === 'value' && result.node.type === 'boolean') {
				const boolValue = result.value as boolean;
				const colorFn = boolValue ? colors.boldGreen : colors.boldRed;
				return {
					success: true,
					output: colors.bold('Result:') + ' ' + colorFn(String(boolValue)),
					ast: result.node,
					latex: boolValue ? '\\text{vrai}' : '\\text{faux}',
					answer: boolValue ? '\\text{vrai}' : '\\text{faux}'
				};
			}

			// Non-value result (indeterminate / unevaluable): surface via the catch
			if (result.status !== 'value') {
				throw new Error(
					result.status === 'indeterminate' ? `Indeterminate form: ${result.form}` : result.reason
				);
			}

			// Numeric result: standard formatting
			const resultStr = toCustom(result.node);
			const modeStr = ctx.evalState.mode;
			const exactStr = result.exact ? colors.green('(exact)') : colors.yellow('(approximate)');

			const lines = [
				colors.bold('Result:') + ' ' + colors.cyan(resultStr) + ' ' + exactStr,
				colors.dim('Mode:') + '   ' + modeStr
			];

			const shown = displayedValue(substituted, result.node, ctx.evalState.mode === 'decimal');
			return {
				success: true,
				output: lines.join('\n'),
				...shown,
				answer: shown.latex ?? toLatex(shown.ast)
			};
		} catch (err) {
			const message = err instanceof Error ? err.message : 'Unknown error during evaluation';
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message }
			};
		}
	}
}

// =============================================================================
// Les refus
// =============================================================================

/**
 * Une ou plusieurs lettres sans valeur : « Il manque la valeur de b : … »,
 * avec la commande complétée (3 pour chaque lettre manquante).
 */
function missingValuesMessage(
	written: string,
	assignments: readonly Assignment[],
	missing: readonly string[]
): string {
	const which =
		missing.length === 1 ? `la valeur de ${missing[0]}` : `les valeurs de ${listInFrench(missing)}`;
	const example = [
		...assignments.map(({ name, value }) => `${name}=${value}`),
		...missing.map((name) => `${name}=3`)
	].join(' ; ');
	return `Il manque ${which} : .évaluer ${written} en ${example}, par exemple.`;
}

/** Le refus d'une valeur interdite, les valeurs tapées citées en formules. */
function forbiddenMessage(
	assignments: readonly { readonly name: string; readonly value: MathNode }[],
	reason: string
): string {
	const cited = assignments.map(({ name, value }) => `$${name} = ${typedValueLatex(value)}$`);
	if (cited.length === 0) return `Ce calcul n'a pas de valeur : ${reason}.`;
	if (cited.length === 1) return `${cited[0]} est une valeur interdite : ${reason}.`;
	return `Pour ${listInFrench(cited)}, ce calcul n'a pas de valeur : ${reason}.`;
}

/** `a`, `a et b`, `a, b et c`. */
export function listInFrench(items: readonly string[]): string {
	if (items.length <= 1) return items.join('');
	return `${items.slice(0, -1).join(', ')} et ${items[items.length - 1]}`;
}

// =============================================================================
// La valeur écrite
// =============================================================================

/**
 * La valeur tapée après `en`, écrite pour l'élève : telle quelle, une division
 * en fraction (`\pi/2` → `\dfrac{\pi}{2}`, `-1/2` → `-\dfrac{1}{2}`). La même
 * dans un refus et dans la ligne `f(…) = …` de l'atelier (revue du 2026-10-14).
 */
export function typedValueLatex(value: MathNode): string {
	return toLatex(typedValueNode(value));
}

/**
 * La valeur tapée, ses divisions récrites en fractions : l'arbre que
 * `typedValueLatex` écrit, et que les étapes de l'atelier substituent.
 */
export function typedValueNode(value: MathNode): MathNode {
	return mapNode(value, (n) => {
		if (!isDivision(n)) return n;
		// `-1/2` est lu (−1)/2 : le signe sort de la fraction
		return isOpposite(n.numerator)
			? opposite(fraction(n.numerator.operand, n.denominator))
			: fraction(n.numerator, n.denominator);
	});
}

/**
 * La valeur que montre une interface (l'atelier) : son LaTeX, son
 * arbre, et la valeur approchée du bouton ≈.
 *
 * E5 (décision de David, 2026-10-14) : une saisie décimale — la valeur tapée,
 * l'expression ou une variable posée — donne une réponse décimale (`en x=1.5`
 * → 2.25), comme le mode décimal ; une saisie exacte, une réponse exacte. La
 * règle d'écriture est celle du bouton ≈ (`approximation.ts`) : 4 décimales,
 * `\approx` seulement si c'est arrondi.
 */
function displayedValue(
	substituted: MathNode,
	computed: MathNode,
	decimalMode: boolean
): { ast: MathNode; latex?: string; approximateLatex?: string } {
	const exact = decimalMode ? evaluate(substituted, { mode: 'exact' }) : null;
	const exactNode = exact === null ? computed : exact.status === 'value' ? exact.node : null;
	if (exactNode === null) return { ast: computed };
	const digits = approximateDigitsOf(exactNode);
	if ((decimalMode || hasDecimalLiteral(substituted)) && digits !== null) {
		const written = approximationLatex(digits);
		return {
			ast: approximationNode(digits),
			latex: digits.exact ? written : `\\approx ${written}`
		};
	}
	const readable = exactValueToShow(exactNode, { source: substituted });
	return {
		ast: readable,
		latex: toLatex(readable),
		...(digits !== null &&
			!isWrittenNumber(exactNode) && {
				approximateLatex: approximateLatexOf(digits)
			})
	};
}
