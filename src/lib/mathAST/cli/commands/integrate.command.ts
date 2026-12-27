/**
 * Integrate Command
 *
 * Integrates mathematical expressions symbolically.
 * Supports specifying the integration variable (defaults to 'x').
 * Can compute definite integrals with bounds.
 *
 * Syntax: .integrate expr[ ; variable] [lower upper]
 * - .integrate x^2          -> x^3/3 (indefinite, var: x)
 * - .integrate x*y^2 ; y    -> x*y^3/3 (explicit var: y)
 * - .integrate x^2 0 1      -> 1/3 (definite integral)
 * - .integrate t^2 ; t 0 1  -> 1/3 (definite integral, explicit var)
 *
 * ⚠️ La variable est x, sauf si une autre est donnée après un POINT-VIRGULE
 * (voir `core/variable-argument.ts`). Plus de « dernier mot = variable » :
 * `.integrate x^2 y` intégrait en y. Les bornes sont les deux derniers
 * mots, avant ou après `; t` (`t^2 0 1 ; t` = `t^2 ; t 0 1`) : deux nombres,
 * ou un nombre et une lettre (`x^2 0 a` → a³/3, voir `splitIntegralArgument`).
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand, type OptionDefinition } from './base-command';
import type { CommandContext, CommandResult } from '../types';
import { toCustom } from '../../custom-generator';
import { toLatex } from '../../latex-generator';
import { parse, type PipelineOptions } from '../core/pipeline';
import { integrate, integrateDefinite, IntegrationError } from '../../integration';
import type {
	IntegrationVerbosity,
	IntegrateResult,
	DefiniteIntegrateResult,
	IntegrationTechnique
} from '../../integration';
import type { MathNode } from '../../types';
import { numericNode } from '../../common/numeric';
import {
	bareFunctionMessage,
	bareFunctionName,
	chosenVariable,
	keywordCommandLabel,
	NUMERIC_BOUND,
	readCommandArguments
} from '../core/variable-argument';
import { collapseLnAbs } from '../../pedagogical-integration/latex';
import { tidy } from '../../tidy';
import {
	withUniformCoefficients,
	withValueInRegister
} from '../../integration/coefficient-register';
import { findNodes } from '../../transforms';
import { isUnit } from '../../guards';
import { format as formatUnit } from '../../units';
import {
	anglesAsTyped,
	degreeBoundInRadians,
	radiansInTrigonometry,
	remarkableValuesInTrigonometry
} from '../core/angle-radians';
import {
	freeParameters,
	introducedConditions,
	parameterBoundsRefusal,
	reducedExponents
} from '../core/integral-parameters';
import { PARAMETER_DEPENDS } from './solve.command';
import { getVariables, substitute } from '../../eval/substitute';
import { computeNumericValue } from '../../eval/numeric-value';
import type { AnswerCoordinate } from '../web/types';
import { approximateTrimmed } from './variations-points';

/**
 * Le refus d'une intégrale que le moteur ne sait pas calculer, en français :
 * l'atelier montre la sortie de la commande à l'élève (V61, 2026-10-14).
 */
const INTEGRATION_UNSUPPORTED = 'Je ne sais pas calculer cette intégrale';

/** Les techniques d'intégration, nommées en français pour la ligne « Technique tentée ». */
const TECHNIQUE_LABELS: Readonly<Record<IntegrationTechnique, string>> = {
	'basic-rule': 'primitives usuelles',
	'u-substitution': 'changement de variable',
	parts: 'intégration par parties',
	'partial-fractions': 'décomposition en éléments simples',
	'trig-substitution': 'changement de variable trigonométrique',
	numeric: 'approximation numérique'
};

/** Ce que la réponse doit à la ligne lue : intégrande tapée, paramètres, écriture des angles. */
interface AnswerWriting {
	/** L'intégrande telle que lue (décimaux, degrés tapés) */
	readonly integrand: MathNode;
	readonly variable: string;
	/** Les lettres non posées (ni la variable, ni `.let a = 2`) */
	readonly parameters: readonly string[];
	readonly bounded: boolean;
	/** Valeur approchée (`≈`) d'une intégrale bornée */
	readonly approximate: boolean;
	/** Les angles tapés en degrés, réécrits comme tapés (`cos(20°)`) */
	readonly angles: (tree: MathNode) => MathNode;
}

/**
 * La réponse écrite comme la montre l'Atelier (descendu de `atelier/calcul.ts`,
 * registre-reference, PR `.intégrer`) :
 * - une valeur à paramètre réduite (`e^{a * 0}` → 1, V56) et l'exposant à
 *   paramètre réduit (`x^{a-1+1}` → `x^a`) ;
 * - un seul registre quand l'intégrande tape un décimal (R5, Q42 b, Q49) :
 *   `.integrate 0.5x` → `0.25 x^2 + C` ;
 * - les conditions que le calcul introduit (Q3, V61) : `e^{ax}/a (a ≠ 0)` ;
 * - `\ln\left| u \right|`, comme les étapes ; un angle tapé en degrés le reste.
 *
 * `ast` garde la valeur calculée : les étapes de l'Atelier la comparent.
 */
function writtenAnswer(result: CommandResult, writing: AnswerWriting): CommandResult {
	if (!result.success || result.ast === undefined) return result;
	const { integrand, variable, parameters, bounded } = writing;
	const reduced = bounded && parameters.length > 0 ? tidy(result.ast) : result.ast;
	const exponents = parameters.length > 0 ? reducedExponents(reduced, variable) : reduced;
	const shown = bounded
		? withValueInRegister(exponents, integrand)
		: withUniformCoefficients(exponents, integrand);
	const conditions = introducedConditions(shown, integrand, variable, parameters, bounded);
	const written = writing.angles(shown);
	const latex = collapseLnAbs(toLatex(written));
	const text = toCustom(written);
	// La valeur rangée (N3-2) : exacte, ou approchée à 4 décimales — celle que montre `answer`
	const integral = bounded ? integralValue(shown, latex, writing.approximate) : null;
	const value = !bounded
		? `${latex} + C`
		: writing.approximate
			? `\\approx ${integral?.latex ?? latex}`
			: latex;
	const valueText = !bounded
		? `${text} + C`
		: writing.approximate
			? `≈ ${integral?.text ?? text}`
			: text;
	const ranged = { ...result, ...(integral !== null && { integral }) };
	if (conditions.length === 0) return { ...ranged, answer: value, answerText: valueText };
	const conditionsText = conditions.map((c) => c.text).join(', ');
	return {
		...ranged,
		output: withConditionsText(result.output, conditionsText),
		answer: `${value} \\quad (${conditions.map((c) => c.latex).join(',\\ ')})`,
		answerText: `${valueText} (${conditionsText})`
	};
}

/**
 * La valeur d'une intégrale bornée, rangée (PR C10b-3, N3-2) : exacte (son
 * écriture, son arbre), ou approchée à 4 décimales (`0.7468`). `null` quand
 * elle dépend d'une lettre (`x^2 de 0 à a`).
 */
function integralValue(
	shown: MathNode,
	latex: string,
	approximate: boolean
): AnswerCoordinate | null {
	const value = computeNumericValue(shown);
	if (value === null || !Number.isFinite(value)) return null;
	if (approximate) return approximateTrimmed(value);
	return { value, exact: true, text: toCustom(shown), latex, node: shown };
}

/**
 * Les conditions écrites au bout de la dernière ligne de résultat — pas sur la
 * ligne « LaTeX: », qu'un affichage retire : `∫ e^{ax} dx = e^{ax}/a + C (a ≠ 0)`.
 */
function withConditionsText(output: string, conditions: string): string {
	const lines = output.split('\n');
	const index = lines.findLastIndex((line) => !line.includes('LaTeX:'));
	if (index === -1) return `${output} (${conditions})`;
	lines[index] = `${lines[index]} (${conditions})`;
	return lines.join('\n');
}

/** Un angle en degrés : `90 °`, `x °`. */
function isDegreeUnit(node: MathNode): boolean {
	return isUnit(node) && formatUnit(node.unit, 'original') === '°';
}

/** Une borne tapée en degrés (`90°`), en nombre de radians ; toute autre telle quelle. */
function boundInRadians(bound: MathNode): MathNode {
	const degrees = findNodes(bound, isDegreeUnit);
	return degrees.length === 0 ? bound : (degreeBoundInRadians(bound) ?? bound);
}

/** Les écritures du signe degré dans une borne lue : `90[°]`, `90\unit{°}`, `90°`. */
const DEGREE_IN_BOUND = /\s*(?:\[°\]|\\unit\s*\{°\}|°)/g;

/**
 * Le refus d'une variable comptée en degrés ET d'une borne en degrés :
 * `sin(x°) de 0 à 90°` lisait 90° comme π/2, un nombre de degrés de x (≈ 0,02,
 * faux). `null` si la variable n'est pas en degrés ou si aucune borne ne l'est —
 * `sin(x°) de 0 à 90` (180/π) et `cos(x) de 0 à 90°` (1) répondent.
 */
function degreesCountedTwice(
	integrand: MathNode,
	variable: string,
	typedBounds: { readonly lower: string; readonly upper: string },
	bounds: readonly MathNode[]
): string | null {
	const variableInDegrees = findNodes(
		integrand,
		(node) => isUnit(node) && isDegreeUnit(node) && getVariables(node.expression).has(variable)
	);
	if (variableInDegrees.length === 0) return null;
	const inDegrees = bounds.filter((bound) => findNodes(bound, isDegreeUnit).length > 0);
	if (inDegrees.length === 0) return null;
	const lower = typedBounds.lower.replace(DEGREE_IN_BOUND, '').trim();
	const upper = typedBounds.upper.replace(DEGREE_IN_BOUND, '').trim();
	const which = inDegrees.length === 1 ? 'la borne' : 'les bornes';
	return `${variable} est déjà compté en degrés : écris ${which} sans °, de ${lower} à ${upper}.`;
}

/** Ajouter l'indication de variable (`otherVariableHint`) à la fin de la sortie. */
function withHint(result: CommandResult, hint: string | null): CommandResult {
	if (hint === null) return result;
	return { ...result, output: result.output === '' ? hint : `${result.output}\n${hint}` };
}

// =============================================================================
// Integrate Command
// =============================================================================

/**
 * Integrate command - integrates expressions symbolically.
 *
 * Parses the input expression and computes its symbolic integral
 * with respect to the specified variable (or 'x' by default).
 *
 * @example
 * ```
 * > .integrate x^2
 * ∫ x^2 dx = x^3/3 + C
 * LaTeX: \frac{x^{3}}{3}
 *
 * > .integrate sin(x)
 * ∫ sin(x) dx = -cos(x) + C
 *
 * > .integrate x^2 0 1
 * ∫₀¹ x^2 dx = 1/3
 *
 * > .integrate -v x^2
 * [Shows step-by-step solution]
 * ```
 */
export class IntegrateCommand extends BaseCommand {
	readonly name = 'integrate';
	readonly aliases = ['int', 'integral'] as const;
	readonly description = 'Integrate expression: .integrate expr[ ; variable] [a b]';
	readonly usage = 'integrate <expression>[ ; <variable>] [lower upper]';
	readonly requiresAst = false;

	readonly options: readonly OptionDefinition[] = [
		{
			flag: '--verbose',
			description: 'Show detailed integration steps'
		},
		{
			flag: '--numeric',
			description: 'Numeric fallback for definite integrals (always on since C10b-3)'
		}
	];

	execute(ctx: CommandContext): CommandResult {
		const input = ctx.input.trim();

		if (!input) {
			return {
				success: false,
				output: '',
				// Tapée seule : un refus écrit pour l'élève (V247)
				error: {
					code: 'INPUT_REFUSED',
					message:
						'Rien à intégrer : écris une expression après « intégrer », comme intégrer x^2 de 0 à 1.'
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

		// Parse input to extract expression, variable, and optional bounds
		const reading = readCommandArguments('integrate', input);
		if (!reading.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'COMMAND_SYNTAX', message: reading.message }
			};
		}
		const { expression, variable: explicitVariable, bounds } = reading.args;

		// Parse the expression
		const parserOptions = ctx.evalState
			? { evalState: ctx.evalState, expandFunctions: true }
			: undefined;
		const parseResult = parse(expression, parserOptions);

		if (parseResult.errors.length > 0 || !parseResult.ast) {
			const errorMsg = parseResult.errors[0]?.message ?? 'Failed to parse expression';
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: errorMsg }
			};
		}

		const chosen = chosenVariable(explicitVariable, parserOptions, {
			node: parseResult.ast,
			bound: ctx.evalState?.bindings.keys(),
			label: keywordCommandLabel('integrate')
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

		// Les degrés lus comme par `.solve` (PR 2c) : une valeur remarquable est
		// calculée (`cos(60°)x` → `½x`), un angle quelconque est calculé en radians
		// et réécrit comme tapé dans la réponse (`cos(20°)`), une variable en degrés
		// (`cos(x°)`) devient `cos(πx/180)`
		// Une lettre posée (`.let a = 2`) vaut sa valeur, dans l'intégrande et les
		// bornes, comme pour `.solve` (PR 2c) : `1/x de 1 à a` avec a = −1 répondait
		// ln|a| là où l'intégrale diverge (revue de la PR `.intégrer`)
		const values = Object.fromEntries(
			[...(ctx.evalState?.bindings ?? [])].filter(([name]) => name !== variable)
		);
		const given = (node: MathNode): MathNode => substitute(node, values);
		const typed = given(parseResult.ast);
		const read = remarkableValuesInTrigonometry(typed);
		const integrand = radiansInTrigonometry(read);
		const posed = Object.keys(values);
		const writing = {
			integrand: typed,
			variable,
			parameters: freeParameters(typed, variable, posed),
			bounded: bounds !== null,
			angles: anglesAsTyped(read, variable)
		};

		try {
			// Determine verbosity from options
			let verbosity: IntegrationVerbosity = 'result';
			if (ctx.options.verbose) {
				verbosity = 'detailed';
			}

			// Bornes numériques sans primitive connue : la valeur approchée, comme le
			// dessin (`integralUnder`) — une seule réponse (PR C10b-3, Q-C10b3-3 (a)).
			// Bornes littérales : `integrateDefinite` ne cherche pas ; une lettre libre
			// dans l'intégrande (`1/(x^2+a^2+1)`) : pas de nombre, le refus du calcul
			// exact reste (V61). `--numeric` reste accepté, sans effet.
			const allowNumeric = writing.parameters.length === 0;

			if (bounds) {
				// Definite integral - create MathNode bounds
				const readLower = this.boundNode(bounds.lower, parserOptions);
				const readUpper = this.boundNode(bounds.upper, parserOptions);
				if (readLower === null || readUpper === null) {
					return {
						success: false,
						output: '',
						error: { code: 'PARSE_ERROR', message: "Bornes d'intégration illisibles" }
					};
				}
				const typedLower = given(readLower);
				const typedUpper = given(readUpper);
				// `sin(x°) de 0 à 90°` : x compte déjà des degrés, la borne en degrés
				// le compterait deux fois (π/2 « degrés ») — refus (revue de la PR)
				const twice = degreesCountedTwice(typed, variable, bounds, [typedLower, typedUpper]);
				if (twice !== null) {
					return {
						success: false,
						output: '',
						error: { code: 'COMMAND_SYNTAX', message: twice }
					};
				}
				// `de 0 à 90°` : 90° est π/2 (une borne sans degrés reste telle quelle)
				const lowerNode = boundInRadians(typedLower);
				const upperNode = boundInRadians(typedUpper);

				// Une intégrale bornée qui dépend du paramètre sans le dire
				// (`1/x de 1 à a`, `1/(x-a) de 0 à 1`, `x^a de 0 à 1`) : refus, comme
				// `.solve` (V57) — que le calcul aboutisse ou non
				const refused = parameterBoundsRefusal(
					integrand,
					variable,
					{ lower: lowerNode, upper: upperNode },
					posed
				);
				if (refused !== null) {
					return {
						success: false,
						output: '',
						error: { code: PARAMETER_DEPENDS, message: refused }
					};
				}

				const result = integrateDefinite(integrand, lowerNode, upperNode, {
					variable,
					verbosity,
					allowNumeric
				});

				return withHint(
					writtenAnswer(
						this.formatDefiniteResult(parseResult.ast, variable, bounds, result, verbosity),
						{ ...writing, approximate: result.status === 'approximate' }
					),
					hint
				);
			} else {
				// Indefinite integral
				const result = integrate(integrand, {
					variable,
					verbosity
				});

				return withHint(
					writtenAnswer(this.formatIndefiniteResult(parseResult.ast, variable, result, verbosity), {
						...writing,
						approximate: false
					}),
					hint
				);
			}
		} catch (err) {
			if (err instanceof IntegrationError) {
				const message = err.details ? `${err.message}: ${err.details}` : err.message;
				return {
					success: false,
					output: '',
					error: { code: 'PARSE_ERROR', message }
				};
			}

			const message = err instanceof Error ? err.message : 'Unknown error during integration';
			return {
				success: false,
				output: '',
				error: { code: 'UNKNOWN_ERROR', message }
			};
		}
	}

	/**
	 * Une borne : un nombre (`numericNode`, comme avant) ou une lettre, lue par
	 * le même parseur que l'expression (`a` lié par `.let` y est remplacé).
	 */
	private boundNode(text: string, parserOptions: PipelineOptions | undefined): MathNode | null {
		if (NUMERIC_BOUND.test(text)) return numericNode(parseFloat(text));
		const parsed = parse(text, parserOptions);
		return parsed.errors.length > 0 || !parsed.ast ? null : parsed.ast;
	}

	private formatIndefiniteResult(
		expr: MathNode,
		variable: string,
		result: IntegrateResult,
		verbosity: IntegrationVerbosity
	): CommandResult {
		const exprCustom = toCustom(expr);
		const lines: string[] = [];

		if (result.status === 'exact' && result.antiderivative) {
			const resultCustom = toCustom(result.antiderivative);
			const resultLatex = toLatex(result.antiderivative);

			lines.push(
				colors.bold(`∫ ${exprCustom} d${variable}`) + ' = ' + colors.cyan(resultCustom) + ' + C'
			);
			lines.push(colors.dim('LaTeX:') + ' ' + resultLatex);

			if (verbosity !== 'result' && result.steps.length > 0) {
				lines.push('');
				lines.push(colors.bold('Étapes:'));
				for (const step of result.steps) {
					const before = toCustom(step.before);
					const after = toCustom(step.after);
					lines.push(`  ${step.description}: ${before} → ${after}`);
				}
			}

			// La constante est dans la réponse brute (Q3 du chantier
			// `registre-reference`) ; le moteur, lui, rend F seule
			return {
				success: true,
				output: lines.join('\n'),
				ast: result.antiderivative,
				answer: `${resultLatex} + C`
			};
		} else {
			lines.push(colors.yellow(`∫ ${exprCustom} d${variable}`) + ' : ' + colors.red('Non résolu'));
			lines.push(colors.dim(`Technique tentée : ${TECHNIQUE_LABELS[result.technique]}`));

			return {
				success: false,
				output: lines.join('\n'),
				error: { code: 'PARSE_ERROR', message: INTEGRATION_UNSUPPORTED }
			};
		}
	}

	private formatDefiniteResult(
		expr: MathNode,
		variable: string,
		bounds: { lower: string; upper: string },
		result: DefiniteIntegrateResult,
		verbosity: IntegrationVerbosity
	): CommandResult {
		const exprCustom = toCustom(expr);
		const lines: string[] = [];

		const boundStr = `${bounds.lower}→${bounds.upper}`;

		if (result.status === 'exact' || result.status === 'approximate') {
			const numericValue = result.approximate?.toFixed(6) ?? 'N/A';

			if (result.status === 'approximate') {
				lines.push(
					colors.bold(`∫[${boundStr}] ${exprCustom} d${variable}`) +
						' ≈ ' +
						colors.cyan(numericValue) +
						colors.dim(' (numérique)')
				);
			} else {
				const valueCustom = result.value ? toCustom(result.value) : numericValue;
				lines.push(
					colors.bold(`∫[${boundStr}] ${exprCustom} d${variable}`) +
						' = ' +
						colors.cyan(valueCustom)
				);
				if (result.approximate !== undefined) {
					lines.push(colors.dim(`≈ ${result.approximate.toFixed(6)}`));
				}
			}

			if (result.antiderivative) {
				lines.push(colors.dim('Primitive:') + ' ' + toCustom(result.antiderivative));
			}

			if (verbosity !== 'result' && result.steps.length > 0) {
				lines.push('');
				lines.push(colors.bold('Étapes:'));
				for (const step of result.steps) {
					const before = toCustom(step.before);
					const after = toCustom(step.after);
					lines.push(`  ${step.description}: ${before} → ${after}`);
				}
			}

			// `ast` porte la VALEUR de l'intégrale (le résultat de la commande,
			// comme pour une primitive) : l'atelier la rend en LaTeX (2026-10-08)
			const valueAst =
				result.value ??
				(result.approximate !== undefined ? numericNode(result.approximate) : undefined);
			return {
				success: true,
				output: lines.join('\n'),
				ast: valueAst,
				...(valueAst !== undefined && { answer: toLatex(valueAst) })
			};
		} else {
			lines.push(
				colors.yellow(`∫[${boundStr}] ${exprCustom} d${variable}`) +
					' : ' +
					colors.red('Non résolu')
			);

			// Le moteur dit POURQUOI (pôle dans [a ; b], #947) : message en
			// français, montré tel quel à l'élève par l'atelier
			if (result.error !== undefined) {
				return {
					success: false,
					output: lines.join('\n'),
					error: { code: 'INTEGRAL_UNDEFINED', message: result.error }
				};
			}

			return {
				success: false,
				output: lines.join('\n'),
				error: { code: 'PARSE_ERROR', message: INTEGRATION_UNSUPPORTED }
			};
		}
	}
}
