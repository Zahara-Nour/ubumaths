/**
 * Variations Command
 *
 * Computes and displays the variation study for mathematical expressions.
 * Analyzes the monotonicity (increase/decrease) of functions by:
 * 1. Computing the derivative
 * 2. Finding critical points
 * 3. Analyzing the sign of the derivative
 * 4. Determining intervals of increase/decrease
 * 5. Finding local and global extrema
 *
 * Syntax: .variations expr[ ; variable]
 *
 * Examples:
 *   .variations x^2           -> Study of x^2 (variable x)
 *   .variations x^3 - 3x      -> Study of x^3 - 3x
 *   .variations exp(x)        -> Study of exp(x)
 *   .variations t^2 + 2t ; t  -> Study with variable t
 *   .variations t^2           -> en x, avec l'indication « … écris « ; t » »
 *
 * ⚠️ La variable est x, sauf si une autre est donnée après un POINT-VIRGULE —
 * jamais après un espace : `t^2 t` est le produit t³ (voir
 * `core/variable-argument.ts`, décision de David du 2026-10-06).
 */

import { colors } from '../core/terminal-colors';
import { BaseCommand } from './base-command';
import { withSessionValues } from '../core/session-values';
import type { CommandContext, CommandResult } from '../types';
import { parse } from '../core/pipeline';
import { explicitSequenceBody } from '../core/session-sequences';
import { sequenceNamed, sequenceVariations } from '../core/sequence-variations';
import {
	bareFunctionMessage,
	bareFunctionName,
	chosenVariable,
	readCommandArguments,
	keywordCommandLabel
} from '../core/variable-argument';
import { computeVariations } from '../../variations/compute';
import { getDerivativeSignSymbol, unresolvedDerivativeZerosMessage } from '../../variations/format';
import { toCustom } from '../../custom-generator';
import { readableText, reducedDerivative } from '../../variations/display';
import { formatEndpointValue as formatBound } from '../../domain/format';
import { DomainUnresolvedError } from '../../domain/errors';
import { DerivativeFailureError, VariationUnsupportedError } from '../../variations/types';
import {
	crowdedExtrema,
	extremaOnInterval,
	studyExtrema,
	type IntervalExtremum,
	type MissingStudy
} from '../../variations/extrema-on-interval';
import { needsApproximation } from '../../variations/latex';
import { approachedAnswer, approximateTrimmed, extremaPoints } from './variations-points';
import { studyDomain } from '../../domain/study';
import { formatInterval } from '../../domain/format';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import type { Interval } from '#lib/math/intervals/types.ts';
import type { Domain } from '../../domain/types';
import type { MathNode } from '../../types';
import type {
	CriticalPointInfo,
	MonotonicInterval,
	ExtremumInfo,
	ExtremumType,
	BoundaryLimit,
	LimitValue,
	Monotonicity
} from '../../variations/types';

// =============================================================================
// Constantes
// =============================================================================

/** Ce qui a empêché l'étude, dit à l'élève (PR C10b-2, Q-C10b2-2 et 3 (a)). */
const MISSING_STUDY: Readonly<Record<MissingStudy, string>> = {
	derivative: 'Je ne sais pas étudier le signe de la dérivée',
	unresolved: "Je ne sais pas résoudre f'(x) = 0"
};

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Sans intervalle, la méthode approchée ne cherche pas (une fenêtre choisie en
 * douce oublierait des extremums) : le refus dit d'en donner un, comme
 * `.résoudre` (PR C10b-2, Q-C10b2-2 (a)). `typed` : l'expression tapée.
 */
export function studyWithoutIntervalMessage(
	missing: MissingStudy,
	typed: string,
	variable: string | null
): string {
	return `${MISSING_STUDY[missing]} : donne un intervalle pour des extremums approchés, comme ${exampleLine(typed, variable)}.`;
}

/** La ligne donnée en exemple : `.variations abs(x-2) dans ]-10 ; 10[`. */
function exampleLine(typed: string, variable: string | null): string {
	return `${keywordCommandLabel('variations')} ${typed} dans ]-10 ; 10[${variable === null ? '' : ` ; ${variable}`}`;
}

/** La phrase ajoutée à une étude sans intervalle où f'(x) = 0 n'est pas résolue. */
export function intervalHintMessage(typed: string, variable: string | null): string {
	return `Pour des extremums approchés, donne un intervalle, comme ${exampleLine(typed, variable)}.`;
}

/**
 * Le balayage dépend de son pas (sin(100x) sur ]0 ; 1000[) : une liste serait
 * partielle, présentée comme complète.
 */
export const DENSE_MESSAGE =
	'Trop d’extremums pour les lister dans cet intervalle : choisis un intervalle plus petit.';

/** Le balayage n'a trouvé aucun extremum, et l'étude n'a pas conclu. */
export function nothingFoundMessage(missing: MissingStudy): string {
	return `${MISSING_STUDY[missing]}, et je n’ai trouvé aucun extremum dans cet intervalle.`;
}

// =============================================================================
// Variations Command
// =============================================================================

/**
 * Variations command - computes the variation study for expressions.
 *
 * Parses the input expression and computes its variation study with respect
 * to the specified variable (or 'x' by default). Provides detailed output
 * showing:
 * - The expression and its derivative
 * - Domain of definition
 * - Critical points
 * - Sign of derivative and monotonicity
 * - Local and global extrema
 * - Boundary limits (optional)
 *
 * @example
 * ```
 * > .variations x^2
 * Expression : x^2
 * Dérivée : f'(x) = 2x
 *
 * Domaine : ℝ
 *
 * Points critiques :
 *   x = 0 (f'=0)
 *
 * Signe de f'(x) :
 *   ]-∞ ; 0[ : -  (f décroissante)
 *   {0}       : 0  (f constante)
 *   ]0 ; +∞[ : +  (f croissante)
 *
 * Extrema :
 *   Minimum global : f(0) = 0
 *
 * > .variations x^3 - 3x
 * Expression : x^3 - 3x
 * Dérivée : f'(x) = 3x^2 - 3
 *
 * Domaine : ℝ
 *
 * Points critiques :
 *   x = -1 (f'=0)
 *   x = 1 (f'=0)
 *
 * Signe de f'(x) :
 *   ]-∞ ; -1[ : +  (f croissante)
 *   {-1}       : 0  (f constante)
 *   ]-1 ; 1[    : -  (f décroissante)
 *   {1}        : 0  (f constante)
 *   ]1 ; +∞[  : +  (f croissante)
 *
 * Extrema :
 *   Maximum local : f(-1) = 2
 *   Minimum local : f(1) = -2
 * ```
 */
export class VariationsCommand extends BaseCommand {
	readonly name = 'variations';
	readonly aliases = ['var', 'monotone', 'etude'] as const;
	readonly description = "Etude des variations d'une expression : .variations expr[ ; variable]";
	readonly usage = 'variations <expression>[ ; <variable>]';
	readonly requiresAst = false;

	/** `.variations u` d'une suite explicite de la session, ou `null` pour toute autre ligne. */
	private sequenceVariations(input: string, ctx: CommandContext): CommandResult | null {
		const name = sequenceNamed(input);
		const state = ctx.evalState;
		if (name === null || state === undefined) return null;
		// Les valeurs de la session remplacées : `a := 2`, `u(n) = a n`
		const body = explicitSequenceBody(state, name);
		if (body === null) return null;
		const answer = sequenceVariations(name, body, state.firstRanks?.get(name) ?? 0);
		if (!answer.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'VARIATIONS_UNSUPPORTED', message: answer.message },
				onRanks: true
			};
		}
		return {
			success: true,
			onRanks: true,
			output: answer.text,
			latex: answer.latex,
			answer: answer.latex,
			...(answer.note !== undefined && { note: answer.note })
		};
	}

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
						'Il manque la fonction : écris-la après « variations », comme variations x^2-3x+1.'
				}
			};
		}

		// Une suite explicite citée par son nom (`u`, `u(n)`, `u_n`) : u(n+1) − u(n)
		// sur les rangs entiers, jamais l'étude sur ℝ (PR « n entier »)
		const sequence = this.sequenceVariations(input, ctx);
		if (sequence !== null) return sequence;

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
		const reading = readCommandArguments('variations', input);
		if (!reading.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'COMMAND_SYNTAX', message: reading.message }
			};
		}
		const { expression, variable: explicitVariable, interval: within } = reading.args;

		// Parse the expression with state-aware parser options
		const parserOptions = ctx.evalState
			? { evalState: ctx.evalState, expandFunctions: true }
			: undefined;
		const parseResult = parse(expression, parserOptions);

		if (parseResult.errors.length > 0 || !parseResult.ast) {
			const errorMsg = parseResult.errors[0]?.message ?? "Erreur d'analyse de l'expression";
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: errorMsg }
			};
		}

		const chosen = chosenVariable(explicitVariable, parserOptions, {
			node: parseResult.ast,
			bound: ctx.evalState?.bindings.keys(),
			label: keywordCommandLabel('variations')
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

		// `dans [0 ; +∞[` : l'étude sur un ensemble (l'ensemble d'une fonction de
		// l'atelier y passe aussi)
		const studied = within === null ? null : studyDomain(within, parseResult.ast, variable);
		if (studied !== null && !studied.ok) {
			return {
				success: false,
				output: '',
				error: { code: 'COMMAND_SYNTAX', message: studied.message }
			};
		}

		const analyzed = withSessionValues(parseResult.ast, ctx.evalState, { variable });
		const typed = { expression, variable: explicitVariable };
		// Trop d'extremums sur l'intervalle : l'étude exacte n'est pas lancée (PR
		// C10b-2, garde de coût de la vue Graphe, qui pose cette ligne)
		const crowded = studied === null ? null : crowdedExtrema(analyzed, variable, studied.domain);
		if (crowded !== null && crowded.status === 'approached') {
			return this.approached(crowded.reason, crowded.extrema, 'derivative');
		}
		if (crowded !== null && crowded.status === 'dense') return this.dense();
		try {
			// Compute variations
			const result = computeVariations(analyzed, {
				variable,
				verbosity: 'summarized',
				includeBoundaryLimits: true,
				...(studied !== null && { domain: studied.domain })
			});

			// Sur un intervalle borné, l'étude est contrôlée par le balayage (PR
			// C10b-2) : un extremum qu'elle n'a pas, ou f'(x) = 0 non résolue → les
			// extremums approchés, jamais un tableau faux
			if (studied !== null) {
				const checked = extremaOnInterval(analyzed, variable, studied.domain, result);
				if (checked.status === 'approached') {
					return this.approached(checked.reason, checked.extrema, 'unresolved');
				}
				if (checked.status === 'dense') return this.dense();
			}
			// Les extremums de l'étude, rangés en points (PR C10b-2)
			const points =
				result.derivativeZerosUnresolved === true ? null : extremaPoints(studyExtrema(result));

			// Format output with colors
			const lines: string[] = [];

			// Expression header
			lines.push(colors.bold('Expression :') + ' ' + colors.cyan(toCustom(parseResult.ast)));
			lines.push(
				colors.bold('Dérivée :') +
					` f'(${variable}) = ` +
					// Réduite et lisible : `-2/(2x-1)^2`, jamais `{-2}/{(2x-1)^2}`
					colors.cyan(readableText(reducedDerivative(result.derivative, result.expression)))
			);
			lines.push('');

			// Domain
			const domainStr = this.formatDomain(result.domain);
			lines.push(colors.bold('Domaine :') + ' ' + colors.green(domainStr));
			lines.push('');

			if (result.derivativeZerosUnresolved) {
				// ⚠️ f'(x) = 0 non résolue : ni « aucun », ni sens de variation.
				lines.push(colors.yellow(unresolvedDerivativeZerosMessage(variable)));
			} else {
				// Critical points
				lines.push(this.formatCriticalPointsColored(result.criticalPoints, variable));
				lines.push('');

				// Un sens INDÉTERMINÉ (le signe de f' dépend d'une lettre : x² − a x) : on ne
				// conclut rien — ni un sens sur des intervalles qui ignorent x = a/2, ni
				// « Extrema : aucun » (2026-10-19, revue des noms indicés)
				const unknown = result.monotonicIntervals.filter((i) => i.monotonicity === 'unknown');
				if (unknown.length > 0 && unknown.length === result.monotonicIntervals.length) {
					lines.push(
						colors.yellow(`Signe de f'(${variable}) et sens de variation : non déterminés`)
					);
					lines.push(colors.yellow('Extrema : non déterminés'));
				} else {
					// Sign of derivative and monotonicity
					lines.push(this.formatMonotonicIntervalsColored(result.monotonicIntervals, variable));
					lines.push('');

					// Extrema : un sens indéterminé quelque part interdit de conclure « aucun »
					lines.push(
						unknown.length > 0 && result.extrema.length === 0
							? colors.yellow('Extrema : non déterminés')
							: this.formatExtremaColored(result.extrema)
					);
				}
			}

			// Boundary limits (if available)
			if (result.boundaryLimits && result.boundaryLimits.length > 0) {
				lines.push('');
				lines.push(this.formatBoundaryLimitsColored(result.boundaryLimits, variable));
			}

			// Warnings
			if (result.warnings && result.warnings.length > 0) {
				lines.push('');
				lines.push(colors.yellow('Avertissements :'));
				for (const warning of result.warnings) {
					lines.push(colors.yellow('  ! ' + warning));
				}
			}

			if (hint !== null) {
				lines.push('');
				lines.push(hint);
			}

			// ⚠️ f'(x) = 0 non résolue, sans intervalle : la réponse garde la dérivée et
			// les limites (`x^x` : lim en 0⁺ = 1), et dit comment avoir les extremums
			// approchés (PR C10b-2 — un refus les aurait effacées)
			if (studied === null && result.derivativeZerosUnresolved === true) {
				lines.push('');
				lines.push(intervalHintMessage(typed.expression, typed.variable));
			}

			return {
				success: true,
				output: lines.join('\n'),
				ast: parseResult.ast,
				...(points !== null && { points })
			};
		} catch (err) {
			// La dérivée ne se calcule pas (`|x − 2|`) : repli approché sur un
			// intervalle borné, sinon le refus qui en demande un (PR C10b-2)
			if (err instanceof DerivativeFailureError) {
				return this.derivativeFallback(analyzed, variable, studied?.domain ?? null, typed);
			}
			// Domaine non résolu : refus en français, jamais un domaine faux
			if (err instanceof DomainUnresolvedError) {
				return {
					success: false,
					output: '',
					error: { code: 'DOMAIN_UNRESOLVED', message: err.message }
				};
			}
			// Ce que l'étude ne sait pas encore faire : refus en français (ADR 0047)
			if (err instanceof VariationUnsupportedError) {
				return {
					success: false,
					output: '',
					error: { code: 'VARIATIONS_UNSUPPORTED', message: err.message }
				};
			}
			const message = err instanceof Error ? err.message : "Erreur lors de l'etude des variations";
			return {
				success: false,
				output: '',
				error: { code: 'UNKNOWN_ERROR', message }
			};
		}
	}

	/**
	 * La réponse en extremums approchés (Q-C10b2-1 à 3 (a)) ; aucun extremum
	 * trouvé : le refus qui le dit.
	 */
	private approached(
		reason: 'missed' | 'crowded' | MissingStudy,
		extrema: readonly IntervalExtremum[],
		missing: MissingStudy
	): CommandResult {
		const answer = approachedAnswer(reason, extrema);
		if (answer === null) {
			return {
				success: false,
				output: '',
				error: {
					code: 'VARIATIONS_UNSUPPORTED',
					message: nothingFoundMessage(
						reason === 'missed' || reason === 'crowded' ? missing : reason
					)
				}
			};
		}
		return {
			success: true,
			output: answer.text,
			latex: answer.latex,
			answer: answer.latex,
			points: answer.points,
			approached: true
		};
	}

	/** Trop d'extremums pour les lister : le refus qui demande un intervalle plus petit. */
	private dense(): CommandResult {
		return {
			success: false,
			output: '',
			error: { code: 'VARIATIONS_UNSUPPORTED', message: DENSE_MESSAGE }
		};
	}

	/** Le refus qui demande un intervalle (Q-C10b2-2 (a)). */
	private withoutInterval(
		missing: MissingStudy,
		typed: { readonly expression: string; readonly variable: string | null }
	): CommandResult {
		return {
			success: false,
			output: '',
			error: {
				code: 'VARIATIONS_UNSUPPORTED',
				message: studyWithoutIntervalMessage(missing, typed.expression, typed.variable)
			}
		};
	}

	/** Dérivée non calculable : les extremums du balayage, ou le refus. */
	private derivativeFallback(
		analyzed: MathNode,
		variable: string,
		domain: Domain | null,
		typed: { readonly expression: string; readonly variable: string | null }
	): CommandResult {
		if (domain === null) return this.withoutInterval('derivative', typed);
		const checked = extremaOnInterval(analyzed, variable, domain, 'derivative');
		if (checked.status === 'dense') return this.dense();
		// Pas UN intervalle borné (`dans [0 ; +∞[`, une réunion) : rien à balayer
		if (checked.status !== 'approached') return this.withoutInterval('derivative', typed);
		return this.approached(checked.reason, checked.extrema, 'derivative');
	}

	/**
	 * Format domain for display.
	 */
	private formatDomain(domain: Domain): string {
		switch (domain.kind) {
			case 'empty':
				return 'ensemble vide';
			case 'universal':
				return 'ℝ';
			default:
				return formatInterval(domain);
		}
	}

	/**
	 * Format critical points with colors.
	 */
	private formatCriticalPointsColored(
		points: readonly CriticalPointInfo[],
		variable: string
	): string {
		if (points.length === 0) {
			return colors.bold('Points critiques :') + ' ' + colors.dim('aucun');
		}

		const lines: string[] = [];
		lines.push(colors.bold('Points critiques :'));

		for (const point of points) {
			const xStr = formatBound(point.x);
			const nature =
				point.nature === 'derivative_zero' ? colors.dim("(f'=0)") : colors.dim("(f' non définie)");
			lines.push(`  ${variable} = ${colors.yellow(xStr)} ${nature}`);
		}

		return lines.join('\n');
	}

	/**
	 * Format monotonic intervals with colors.
	 */
	private formatMonotonicIntervalsColored(
		intervals: readonly MonotonicInterval[],
		variable: string
	): string {
		if (intervals.length === 0) {
			return colors.bold(`Signe de f'(${variable}) :`) + ' ' + colors.dim('indéterminé');
		}

		const lines: string[] = [];
		lines.push(colors.bold(`Signe de f'(${variable}) :`));

		// Calculate max interval width for alignment
		const intervalStrs = intervals.map((mi) => this.formatSingleInterval(mi.interval));
		const maxWidth = Math.max(...intervalStrs.map((s) => s.length));

		for (let i = 0; i < intervals.length; i++) {
			const mi = intervals[i];
			const intervalStr = intervalStrs[i].padEnd(maxWidth);
			const signStr = getDerivativeSignSymbol(mi.derivativeSign);
			const signColored = this.colorSign(signStr);
			const monotonicityDesc = this.getMonotonicityShortDescription(mi.monotonicity);
			const monoColored = this.colorMonotonicity(mi.monotonicity, monotonicityDesc);
			lines.push(`  ${colors.cyan(intervalStr)} : ${signColored}  ${monoColored}`);
		}

		return lines.join('\n');
	}

	/**
	 * Format extrema with colors.
	 */
	private formatExtremaColored(extrema: readonly ExtremumInfo[]): string {
		if (extrema.length === 0) {
			return colors.bold('Extrema :') + ' ' + colors.dim('aucun');
		}

		const lines: string[] = [];
		lines.push(colors.bold('Extrema :'));

		for (const ext of extrema) {
			const typeStr = this.getExtremumTypeFr(ext.type);
			const xStr = formatBound(ext.x);
			const yStr = formatBound(ext.y);
			const isGlobal = ext.type.includes('global');
			const isMin = ext.type.includes('minimum');

			const typeColored = isGlobal ? colors.bold(typeStr) : typeStr;
			const valueColored = isMin ? colors.blue(yStr) : colors.magenta(yStr);

			const approximate =
				needsApproximation(ext.y) && ext.yApproximate !== undefined
					? approximateTrimmed(ext.yApproximate)
					: null;
			const about = approximate === null ? '' : ` ≈ ${approximate.text}`;

			lines.push(`  ${typeColored} : f(${colors.yellow(xStr)}) = ${valueColored}${about}`);
		}

		return lines.join('\n');
	}

	/**
	 * Format boundary limits with colors.
	 */
	private formatBoundaryLimitsColored(limits: readonly BoundaryLimit[], variable: string): string {
		if (limits.length === 0) {
			return '';
		}

		const lines: string[] = [];
		lines.push(colors.bold('Limites aux bornes :'));

		for (const bl of limits) {
			const pointStr = formatBound(bl.point);
			const limitStr = this.formatLimitValue(bl.limit);
			// `lim (x → 1/2⁻) f(x) = -∞`, plus la notation `lim_{x -> 1/2^-}`
			// Un côté n'a de sens qu'en un point fini : `x → -∞`, pas `-∞⁺`
			const side = bl.point.type === 'infinity' ? undefined : bl.direction;
			const dirStr = side === 'left' ? '⁻' : side === 'right' ? '⁺' : '';
			lines.push(
				`  lim (${variable} → ${colors.yellow(pointStr)}${dirStr}) f(${variable}) = ${colors.cyan(limitStr)}`
			);
		}

		return lines.join('\n');
	}

	/**
	 * Format a single interval.
	 */
	private formatSingleInterval(interval: Interval): string {
		const lowerNum = endpointToNumber(interval.lower.value);
		const upperNum = endpointToNumber(interval.upper.value);

		// Check for point interval
		if (
			Number.isFinite(lowerNum) &&
			Number.isFinite(upperNum) &&
			Math.abs(lowerNum - upperNum) < 1e-10 &&
			interval.lower.type === 'closed' &&
			interval.upper.type === 'closed'
		) {
			return `{${this.formatEndpointValue(interval.lower.value)}}`;
		}

		const lowerBracket = interval.lower.type === 'closed' ? '[' : ']';
		const upperBracket = interval.upper.type === 'closed' ? ']' : '[';
		const lowerStr = this.formatEndpointValue(interval.lower.value);
		const upperStr = this.formatEndpointValue(interval.upper.value);

		return `${lowerBracket}${lowerStr} ; ${upperStr}${upperBracket}`;
	}

	/**
	 * Format an endpoint value.
	 */
	private formatEndpointValue(value: MathNode): string {
		if (value.type === 'infinity') {
			return value.sign === 'positive' ? '+∞' : '-∞';
		}
		// Bornes exactes comme le domaine (1/2, -√2), jamais le `:/` interne
		return formatBound(value);
	}

	/**
	 * Color a sign symbol.
	 */
	private colorSign(sign: string): string {
		switch (sign) {
			case '+':
				return colors.green('+');
			case '-':
				return colors.red('-');
			case '0':
				return colors.dim('0');
			default:
				return colors.yellow('?');
		}
	}

	/**
	 * Color monotonicity description.
	 */
	private colorMonotonicity(monotonicity: Monotonicity, description: string): string {
		switch (monotonicity) {
			case 'increasing':
				return colors.green(`(${description})`);
			case 'decreasing':
				return colors.red(`(${description})`);
			case 'constant':
				return colors.dim(`(${description})`);
			default:
				return colors.yellow(`(${description})`);
		}
	}

	/**
	 * Get short French description of monotonicity.
	 */
	private getMonotonicityShortDescription(monotonicity: Monotonicity): string {
		switch (monotonicity) {
			case 'increasing':
				return 'f croissante';
			case 'decreasing':
				return 'f décroissante';
			case 'constant':
				return 'f constante';
			case 'unknown':
				return 'sens indéterminé';
		}
	}

	/**
	 * Get French extremum type description.
	 */
	private getExtremumTypeFr(type: ExtremumType): string {
		switch (type) {
			case 'local_minimum':
				return 'Minimum local';
			case 'local_maximum':
				return 'Maximum local';
			case 'global_minimum':
				return 'Minimum global';
			case 'global_maximum':
				return 'Maximum global';
		}
	}

	/**
	 * Format a limit value.
	 */
	private formatLimitValue(value: LimitValue): string {
		if (value === 'infinity') return '+∞';
		if (value === 'negative_infinity') return '-∞';
		if (value === 'indeterminate') return 'indéterminée';
		return formatBound(value);
	}
}
