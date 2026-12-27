/**
 * Web REPL Engine
 *
 * Browser-compatible REPL execution engine. Reuses the CLI command registry
 * and parsing pipeline but adapts output for HTML display.
 */

import { NO_CONTEXT, type CalculationContext } from '../core/calculation-context';
import { domainRefusalIn, valueRefusalOf } from '../core/value-refusal';
import { dependsOnMessage } from '../core/parameter-refusal';
import { NO_NAMES, readDefinitionLine, type DefinitionLine } from '../core/definition-line';
import type { MathNode, RelationNode } from '../../types';
import type { RenderedStep } from '../../common/step-renderer-base';
import type { CommandContext, ErrorCode } from '../types';
import type { Command } from '../core/command-registry';
import { CommandRegistry, parse, createEvalState, bindingsToRecord } from '../core';
import { assignmentRefusal } from '../core/assignment-refusal';
import { hideIndexedNames } from '../../common/indexed-names';
import type { EvalState } from '../core';
import type { PipelineOptions } from '../core/pipeline';
import { createDefaultRegistry } from '../commands';
import { readTypedLine } from '../core/typed-line';
import { readCommandArguments } from '../core/variable-argument';
import { readTyped, readTypedPart, writeTyped } from '../core/door';
import { remarkableValuesInTrigonometry } from '../core/angle-radians';
import { inAngleUnit, type AngleUnit } from '../core/angle-unit';
import type {
	AnswerAsymptote,
	AnswerCoordinate,
	AnswerPoint,
	AnswerPrediction,
	AnswerQuantity,
	FrequencyRowQuantities,
	ReplExecutionResult,
	TabulationCell,
	TabulationRow
} from './types';
import {
	toCustom,
	getVariables,
	hasAllBindings,
	evaluate,
	substitute,
	substituteFunction,
	toLatex
} from '../../index';
import type { FunctionBindings } from '../../eval/function-bindings';
import { evaluateNodeToApproximatedNumber, isBooleanExpression } from '../../eval/evaluate';
import { normalFormsEquivalent } from '../../normal';
import { equivalenceForms } from '../../normal/normalize';
import type { EvalValue, ComplexValueResult, EvalResult } from '../../eval/types';
import {
	computeQuantity,
	fullDecimalWritingOf,
	convertQuantity,
	type QuantityAnswer,
	type QuantityOutcome
} from '../quantities';
import { displayUnitsInLatex } from '../../units/display';
import { isBoolean, isComplex, isLogical, isLogicalNot, isRelation, isUnit } from '../../guards';
import { boolean, relation } from '../../factory';
import {
	summarizeList,
	summarizeTable,
	type FrequencyRow,
	type Summary
} from '../../../statistics/describe';
import { exactSummary, type ExactSummary } from '../../../statistics/exact-summary';
import { halvesQuartiles, modeOf, variationCoefficient } from '../../../statistics/more-indicators';
import { formatApproxValue, formatStatNumber, formatSummary } from '../../../statistics/format';
import {
	bivariateFit,
	invalidValueReason,
	readExactValue,
	toSafeNumber
} from '../../../statistics/bivariate';
import { roundFraction } from '../../../statistics/rounding';
import { Fraction } from '../../../statistics/fraction';
import {
	changeDomainProblem,
	decimalFit,
	readVariableChange,
	squaredSign,
	transformValue,
	VARIABLE_CHANGE_LIST,
	type VariableChange
} from '../../../statistics/variable-change';
import {
	changedEquations,
	changedPredictionLines,
	changeText,
	decimalCorrelationText,
	exactCorrelationText,
	exactPredictionLines,
	related,
	scatterDecimal,
	scatterEquation,
	scatterNumber,
	shortestDecimal,
	type PredictionOutcome,
	type ScatterPrediction
} from '../../../ubumark/utils/scatter-lines';
import { STAT_TEXT } from '../../../ubumark/utils/stat-chart-text';
import { STAT_CHART_LIMITS } from '../../../ubumark/types/stat-chart';
import {
	MAX_EXACT_CHARACTERS,
	estimatedExactDigits,
	exactCharacters,
	isTooLongToCompute,
	productValue,
	shortFactorialValue
} from '../exact-size';
import { rationalToNode } from '../../common/numeric';
import { boundedComparison } from '../bounded-comparison';
import { withFrenchErrors } from './french-errors';
import { citesSessionDerivative, withSessionFunctions } from '../core/session-functions';
import {
	courseNotationName,
	orderOneRefusal,
	evaluatedTermLine,
	sequenceNameRefusal,
	rankedTermsAsCalls,
	withCallNotation,
	withRecurrenceTerms,
	type TermsRead
} from '../core/session-sequences';
import {
	approximateDigitsOf,
	approximationRefusalOf,
	fullPrecisionDigitsOf,
	approximateLatexOf,
	approximationLatex,
	approximationNode,
	approximationText,
	isFloatWriting,
	isScientificNotation,
	isWrittenNumber,
	type ApproximateDigits
} from '../approximation';
import { exactValueToShow } from '../../eval/exact-value';
import { findNodes, mapNode } from '../../transforms';
import { tidy } from '../../tidy';
// ⚠️ Après `tidy` et les limites : importé en tête, ce module (dérivation, forme finale)
// faisait charger `limits/known-limits` avant `nodesEqual` (« structurallyEqual is not a function »)
import { VALUE_AWAITED, withContextCalls } from '../core/context-calls';
import { withContextArgument } from '../core/context-arguments';
import { seriesWithLists } from '../core/context-lists';
import { seriesWithValues, type ItemValue } from '../core/series-values';
import {
	declaredLawLine,
	lawCommandOf,
	lawDeclarationOf,
	lawMomentOf,
	lawQueriesOf
} from '../core/law-lines';
import { lawCommand, lawQuantities, lawQueries } from '../core/law-commands';
import { outsideSetRefusal, setLookupOf } from '../core/context-sets';
import { pendingPiecewiseRefusal } from '../core/context-pieces';
import {
	citedReciprocalRefusal,
	reciprocalExpressionRead,
	reciprocalOfCallerFunction,
	reciprocalsWrittenIn
} from '../core/context-reciprocals';
import { namedDerivative } from '../core/derivative-name';
import {
	TABULATION_MAX_ROWS,
	boundRefusal,
	missingImageText,
	notAFunctionMessage,
	readTabulation,
	reciprocalTabulationMessage,
	sequenceDefaults,
	sequenceIntegerStartMessage,
	sequenceStartMessage,
	sequenceStepMessage,
	tabulatedName,
	tabulationDefaults,
	tabulationFits,
	tabulationRowCount,
	tooManyRowsMessage,
	unknownTabulationMessage
} from '../core/tabulation';
import {
	SUM_MAX_TERMS,
	findThreshold,
	notASequenceMessage,
	prepareCondition,
	readSum,
	readThreshold,
	sequenceSum,
	sumIntegerMessage,
	sumOrderMessage,
	sumStartMessage,
	thresholdAnswer,
	tooManyTermsMessage,
	unknownSequenceMessage,
	type ThresholdTerm
} from '../core/threshold-sum';
import { exactTermNode, scientificNode, sizeOf } from '../core/recurrence-exact';
import { termNode } from '../core/session-sequences';
import type { KnownKind } from '../core/definition-line';
import type { LastAnswer } from '../core/calculation-context';
import {
	MODE_COMMANDS,
	MODE_MESSAGES,
	MODE_USAGE,
	currentModeMessage,
	requestedMode
} from '../core/calculation-mode';
import {
	conditionsLeft,
	hypothesisVerdict,
	readHypotheses,
	simplifyFurtherNote,
	splitHypotheses,
	type Hypotheses,
	type HypothesesReading,
	type HypothesisSplit
} from '../../hypotheses';
import { lineUnderSigns, outputWithTypedExpression } from '../../hypotheses/signed-line';
import {
	answerForConditions,
	literalKeepingDomain,
	restrictionSuffix,
	type UnderCondition
} from '../../pedagogical-simplify/under-condition';

// =============================================================================
// Constants
// =============================================================================

/** `.ajustement` rounds to the thousandth, like a ```nuage block by default (Q173) */
const LINREG_PLACES = 3;

// =============================================================================
// Web REPL Engine
// =============================================================================

/**
 * Le pendant d'un calcul pour le bouton ≈ de l'atelier : sa valeur approchée
 * en mode exact, sa valeur exacte en mode décimal (décisions de David,
 * 2026-10-11). Rien quand les deux écritures ne diffèrent pas.
 */
function approximationFields(
	mode: string,
	exact: MathNode,
	canToggle: boolean,
	digits: ApproximateDigits | null,
	keptWriting: boolean
): { approximateLatex?: string; exactLatex?: string } {
	// L'arrondi déjà lu par la console : le relire coûtait autant que le calcul exact
	const approximate = isWrittenNumber(exact) || digits === null ? null : approximateLatexOf(digits);
	if (mode === 'exact') {
		return approximate === null ? {} : { approximateLatex: approximate };
	}
	// En mode décimal, la ligne montre déjà la valeur décimale : le bouton rend
	// l'exacte, sauf si c'est un nombre déjà écrit (« ≈ 3 » vaut 3)
	// … écrite comme la ligne en mode exact (valeur exacte à afficher) : π/3, pas ⅓ π
	// (revue du lot B) — sauf une écriture gardée, que `tidy` développerait
	// (`(1+1/1000)^{1000}`)
	return canToggle && approximate !== null
		? { exactLatex: toLatex(keptWriting ? exact : exactValueToShow(exact)) }
		: {};
}

/**
 * Un résultat exact écrit pour être lu (π/3, √2/2, `0,1+0,2 → 0,3`) : la valeur
 * exacte à afficher commune (lot 5c), la saisie pour source — sauf avec une
 * variable, que `tidy` rangerait (même règle que l'écran de l'atelier,
 * `render.ts`).
 */
function resultToShow(node: MathNode, source: MathNode): MathNode {
	if (getVariables(node).size > 0) return node;
	// La notation scientifique tapée est gardée (Q24) : ici seulement, pas dans `{{eval}}`
	return exactValueToShow(node, { source, keepScientific: true });
}

/**
 * La longueur réelle d'un résultat exact calculé, s'il dépasse 1 000 caractères ; `null` sinon
 * (un booléen, une erreur, un résultat lisible).
 */
function measuredTooLong(result: EvalResult, expanded: MathNode): number | null {
	if (result.status !== 'value' || result.node.type === 'boolean') return null;
	const length = exactCharacters(expanded, toCustom(result.node));
	return length > MAX_EXACT_CHARACTERS ? length : null;
}

/**
 * Un résultat calculé dont les factorielles se réduisent à une valeur courte (`1000!/999!` →
 * 1000) : le moteur garde toute factorielle au-delà de 2⁵³, même quand le quotient est petit.
 */
function withFactorialsReduced(result: EvalResult): EvalResult {
	if (result.status !== 'value' || result.node.type === 'boolean') return result;
	const value = shortFactorialValue(result.node);
	if (value === null) return result;
	const node = rationalToNode(value);
	return { status: 'value', value: node, node, exact: true };
}

/** Les fonctions de l'utilisateur remplacées par leur définition (l'expression telle quelle sinon). */
function withFunctionsExpanded(node: MathNode, functions: FunctionBindings | undefined): MathNode {
	if (functions === undefined) return node;
	try {
		return substituteFunction(node, functions);
	} catch {
		return node;
	}
}

/**
 * L'écriture tapée, pour le texte d'un résultat exact trop long : une division tapée
 * `1/1000` est une division EN LIGNE, que `toCustom` écrit `1:/1000` — juste et relisible,
 * mais l'élève a tapé `/`. Même valeur, écrite comme tapée.
 */
function typedWriting(node: MathNode): MathNode {
	return mapNode(node, (n) =>
		n.type === 'division' && n.displayStyle === 'inline' ? { ...n, displayStyle: 'fraction' } : n
	);
}

/**
 * La valeur que « Garder » range en mode décimal : la pleine précision du moteur,
 * sauf si son flottant est sorti de sa plage — `e^{1000}` y vaut Infinity et
 * `10^{-400}` 0, alors que l'écran montre 1,9701 × 10⁴³⁴ et 1 × 10⁻⁴⁰⁰ (revue) :
 * on range alors le résultat exact.
 */
function keptValue(
	decimalResult: EvalResult,
	digits: ApproximateDigits,
	exact: MathNode
): MathNode {
	if (decimalResult.status !== 'value' || typeof decimalResult.value !== 'number') return exact;
	const value = decimalResult.value;
	const outOfRange = !Number.isFinite(value) || (value === 0 && digits.digits !== '0');
	return outOfRange ? exact : decimalResult.node;
}

/**
 * Une expression à lettres rangée comme sur l'écran de l'Atelier (`resultToShow`
 * de `render.ts`) : une grandeur est déjà mise au propre (`quantities.ts`), `tidy`
 * recalculerait l'écriture juxtaposée `2 h 30 min` en une seule unité (lot C).
 */
function tidiedExpression(node: MathNode): MathNode {
	return findNodes(node, isUnit).length > 0 ? node : tidy(node, { order: 'kept' });
}

/**
 * La réponse brute d'un calcul tapé seul (`1/2+1/3` → `\dfrac{5}{6}`) : l'arbre
 * affiché, en LaTeX — l'écriture tapée pour un résultat exact trop long
 * (`exactTooLong`), posée par le calcul lui-même (lot 2).
 */
function withExpressionAnswer(result: ReplExecutionResult): ReplExecutionResult {
	if (!result.success || result.ast === undefined) return result;
	// Un calcul la pose lui-même, exacte même en mode décimal (décision B)
	if (result.answer !== undefined) return result;
	return { ...result, answer: toLatex(result.ast) };
}

/** Une comparaison que le calcul ne tranche pas : refus destiné à l'élève (décision C du lot 2) */
export const RELATION_UNDECIDABLE = 'RELATION_UNDECIDABLE' satisfies ErrorCode;

/**
 * Le refus d'une commande d'écriture sans expression, ou de `.équivalent` à un seul
 * membre (PR C9a : les phrases de l'Atelier) ; `null` sinon.
 */
function unreadCommandRefusal(command: string, args: string): string | null {
	if ((command === 'latex' || command === 'custom') && args === '') {
		const french = command === 'custom' ? 'texte' : 'latex';
		return `Écris l'expression après la commande : « .${french} x^2/2 ».`;
	}
	if (command === 'equiv' && args !== '' && !/===|"|\bet\b/.test(args)) {
		return 'Écris « et » entre les deux expressions : .équivalent (x+1)^2 et x^2+2x+1';
	}
	return null;
}

/** Un refus en français, dit tel quel. */
function refusedResult(message: string): ReplExecutionResult {
	return { success: false, output: message, error: { code: 'INPUT_REFUSED', message } };
}

/** Le refus d'une commande, où l'expression lue redevient celle que l'élève a tapée. */
function typedCited(result: ReplExecutionResult, read: string, typed: string): ReplExecutionResult {
	if (read === typed || result.error === undefined) return result;
	const written = (text: string) => text.replace(` ${read} en `, ` ${typed} en `);
	return {
		...result,
		output: written(result.output),
		error: { ...result.error, message: written(result.error.message) }
	};
}

/** Une partie de l'argument cite un objet de l'appelant mais ne se lit pas. */
const UNREADABLE_ARGUMENT = 'Je n’ai pas su lire cette commande.';

/** « Le résultat dépend de a… » : une égalité ou une comparaison sur un objet en attente (PR C3). */
function awaitedResult(awaited: readonly string[]): ReplExecutionResult {
	const message = dependsOnMessage(awaited);
	return { success: false, output: message, error: { code: VALUE_AWAITED, message } };
}

/** « Cette ligne définit f » : la lecture seule, que l'outil range ensuite (PR C2). */
function definitionResult(line: DefinitionLine): ReplExecutionResult {
	// Une récurrence : `u(n+1) = …`, pas `u(n) = …`
	const parameter = line.recurrence === undefined ? line.parameter : `${line.parameter}+1`;
	const head = parameter === undefined ? line.name : `${line.name}(${parameter})`;
	return { success: true, output: `${head} = ${line.body.trim()}`, definition: line };
}

/**
 * Une égalité ou une comparaison tranchée (`2=2`, `1<2<3`) : `\text{vrai}` /
 * `\text{faux}` dans `answer` (décision C du lot 2). Le texte reste `true` / `false`
 * (une chaîne s'arrête au premier maillon qui n'est pas `true`).
 */
function booleanResult(value: boolean): ReplExecutionResult {
	const latex = value ? '\\text{vrai}' : '\\text{faux}';
	return { success: true, output: String(value), ast: boolean(value), latex, answer: latex };
}

/**
 * La réponse d'un calcul où entre un terme de récurrence APPROCHÉ (V159) : elle
 * se dit « ≈ », et ne propose plus de « valeur approchée » à côté — elle en est
 * déjà une. Le terme seul garde ses 15 chiffres ; dès que le calcul en ferait
 * une fraction de flottants (`u(3)+1/3`) ou un nombre de plus de 15 chiffres
 * (`u(1)^2` : `3,0000000000000093…`, faux au-delà du 15ᵉ), on montre le décimal
 * du mode décimal. Un test (`vrai` / `faux`) ou un refus restent tels quels.
 */
function saidApproximate(result: ReplExecutionResult): ReplExecutionResult {
	if (!result.success || result.ast === undefined || result.decimal === undefined) return result;
	const digits = isFloatWriting(result.ast) ? null : approximateDigitsOf(result.ast);
	const shown = digits === null ? result.ast : approximationNode(digits);
	const { approximateLatex: _redundant, ...kept } = result;
	return {
		...kept,
		output: `≈ ${toCustom(shown)}`,
		answer: `\\approx ${toLatex(shown)}`,
		decimalExact: false,
		approximateTerms: true,
		...(kept.fullDecimal !== undefined && { fullDecimalExact: false })
	};
}

/**
 * `decimal` / `decimalExact` d'un calcul (décision A du lot 2) ; rien sans écriture décimale.
 * Avec eux, sur demande (`full`, le drapeau `fullPrecision` du contexte), `fullDecimal` /
 * `fullDecimalExact` : la même valeur à pleine précision (K0 du chantier calculatrice), lue
 * sur le même arbre — `typed`, la ligne substituée, écarte une fonction à sauts d'un flottant.
 */
function decimalFields(
	digits: ApproximateDigits | null,
	full: { readonly node: MathNode; readonly typed: MathNode } | null
): {
	decimal?: string;
	decimalExact?: boolean;
	fullDecimal?: string;
	fullDecimalExact?: boolean;
} {
	if (digits === null) return {};
	const fullDigits = full === null ? null : fullPrecisionDigitsOf(full.node, full.typed);
	return {
		decimal: approximationLatex(digits),
		decimalExact: digits.exact,
		...(fullDigits !== null && {
			fullDecimal: approximationLatex(fullDigits),
			fullDecimalExact: fullDigits.exact
		})
	};
}

/** Les commandes qui calculent sur `ctx.ast` : les fonctions de la session y sont dépliées. */
const EXPANDING_COMMANDS: ReadonlySet<string> = new Set(['simplify', 'factor', 'expand']);

/**
 * Les commandes qui ne lisent pas une expression : des valeurs (`.stats 1 ; 2`, `.linreg`) ou
 * une unité cible (`.convert °` — le `°` y est l'unité, pas un angle à porter), ou un nom de
 * commande (`.help`).
 */
const NOT_AN_EXPRESSION = /^\.(?:stats|linreg|convert|help)(?:\s|$)/i;

/**
 * Un paramètre de loi seulement approché (`sqrt(2)`, `ln(2)/5`) : la loi l'écrirait comme
 * exact (`E(X) = 7,07…`) ; dire d'écrire une valeur approchée (revue de C8b).
 *
 * @example
 * approximateParameterRefusal('ln(2)/5', '0.138629436112')
 * // « ln(2)/5 » n’est ni un décimal ni une fraction : écris une valeur approchée, par exemple 0,1386
 */
function approximateParameterRefusal(written: string, value: string): string {
	const rounded = String(Number(Number(value).toPrecision(4))).replace('.', ',');
	return `« ${written} » n’est ni un décimal ni une fraction : écris une valeur approchée, par exemple ${rounded}`;
}

/** « f est une fonction… », « v est une suite… » : ce qu'une série attend à la place du nom. */
const SERIES_NAME_HINTS: Readonly<Record<string, (name: string) => string>> = {
	function: (name) => `${name} est une fonction : écris une image, comme ${name}(2)`,
	sequence: (name) => `${name} est une suite : écris un terme, comme ${name}(5)`
};

/** `y <- …`, `f(x) <- …` : une affectation à la flèche, qui ne lit pas d'hypothèse. */
const ASSIGNMENT_ARROW = /^[a-zA-Z_][a-zA-Z0-9_]*\s*(?:\([^)]*\))?\s*<-/;

/** Les commandes qui lisent `avec` / `dans` comme une hypothèse (étape H). */
const HYPOTHESIS_COMMANDS: ReadonlySet<string> = new Set(['simplify', 'factor', 'expand', 'diff']);

/** Les commandes d'écriture : elles montrent l'expression telle que tapée, sans la calculer. */
const WRITING_COMMANDS: ReadonlySet<string> = new Set([
	'parse',
	'tree',
	'latex',
	'custom',
	'hash',
	'normal'
]);

/**
 * `.diff … avec x > 0` : la dérivée sous hypothèse. La restriction effacée que
 * l'hypothèse garantit n'est plus dite (`.diff ln(x) avec x > 0` → `1/x`) ;
 * ce qu'elle ne garantit pas le reste (`.diff x/x avec x > -1` → `0, pour
 * x ≠ 0`), sans phrase à côté : la mention dit déjà ce qui manque.
 */
function derivativeUnder(result: ReplExecutionResult, hypotheses: Hypotheses): ReplExecutionResult {
	const restriction = result.restriction;
	if (restriction === undefined) return result;
	const left = conditionsLeft(restriction.conditions, hypotheses);
	if (left.length === restriction.conditions.length) return result;
	const { restriction: _said, ...rest } = result;
	return {
		...rest,
		output: result.output.replace(
			restrictionSuffix(restriction.conditions),
			restrictionSuffix(left)
		),
		answer: answerForConditions(restriction.answer, left),
		...(left.length > 0 && { restriction: { ...restriction, conditions: left } })
	};
}

/**
 * Browser-safe REPL execution engine.
 *
 * Handles:
 * - Dot-commands (e.g., .help, .tree, .simplify)
 * - Expression parsing and display
 * - Equivalence checking (expr1 === expr2)
 *
 * Returns results as plain text, with the AST and LaTeX for display.
 *
 * @example
 * ```typescript
 * const engine = new WebReplEngine();
 *
 * // Execute an expression
 * const result = engine.execute('x^2 + 1');
 * console.log(result.output); // Plain text
 *
 * // Execute a command
 * const treeResult = engine.execute('.tree');
 * console.log(treeResult.ast); // Access AST
 * ```
 */
export class WebReplEngine {
	private registry: CommandRegistry;
	private lastAst: MathNode | undefined;
	private evalState: EvalState;
	/**
	 * Le contexte de calcul de la ligne en cours ; sans contexte, le contexte vide
	 * (PR C9b) : le registre ne retient rien d'un appel à l'autre.
	 */
	private context: CalculationContext = NO_CONTEXT;
	/** Un appel de la ligne en cours a été remplacé d'après le contexte (`withContextCalls`). */
	private contextCalls = false;
	/**
	 * L'appelant a déjà lu l'argument de la commande dans le contexte
	 * (`withContextArgument`) : l'Atelier, le temps que ses autres remplacements —
	 * rangs, « sur », degrés — descendent ici (PR C5, C6).
	 */
	private argumentRead = false;
	/** La dernière grandeur calculée, exacte : celle que `.convert` reprend. */
	private lastQuantity: MathNode | null = null;
	/** Ce que l'élève a vu de `lastQuantity` (une durée composée), pour `.convert` */
	private lastWritten: QuantityAnswer | undefined = undefined;
	/**
	 * L'unité des angles sans unité des LIGNES DE CALCUL, le temps d'un appel avec
	 * contexte (K0 du chantier calculatrice) ; les commandes ne la lisent pas encore.
	 */
	private angleUnit: AngleUnit = 'rad';
	/** `fullDecimal` demandé, le temps d'un appel avec contexte (K0 du chantier calculatrice). */
	private fullPrecision = false;

	constructor() {
		this.registry = createDefaultRegistry();
		this.evalState = createEvalState();
	}

	// ===========================================================================
	// Public API
	// ===========================================================================

	/**
	 * Execute a REPL input (command or expression).
	 *
	 * @param input - The input string to execute
	 * @returns Execution result with output, AST, and metadata
	 */
	execute(
		input: string,
		context: CalculationContext = NO_CONTEXT,
		options?: { readonly argumentRead?: boolean }
	): ReplExecutionResult {
		return this.withContext(context, () => {
			this.contextCalls = false;
			const outer = this.argumentRead;
			this.argumentRead = options?.argumentRead === true;
			try {
				// Les messages d'erreur en français, à la sortie : les parseurs et le moteur
				// répondent en anglais (« Unexpected token: EOF ») — 2026-10-12
				const result = withFrenchErrors(this.executeUnderHypotheses(input));
				const marked: ReplExecutionResult =
					this.contextCalls && result.success ? { ...result, contextCalls: true } : result;
				return this.withAnswerState(marked, context);
			} finally {
				this.argumentRead = outer;
			}
		});
	}

	/**
	 * Calculer avec le contexte de calcul de l'appelant (ADR 0048), et ne rien en
	 * retenir : le temps de la ligne, les noms lus sont ceux du contexte, le mode
	 * et la dernière réponse aussi (PR C9a), rendus par `withAnswerState`. Ensuite,
	 * tout revient comme avant l'appel (PR C9b) : entre deux appels, le moteur ne
	 * garde rien. Le contexte donné n'est pas modifié. Une ligne calculée en
	 * passant (`quietLine`) s'y emboîte.
	 */
	private withContext<T>(context: CalculationContext, run: () => T): T {
		const own = this.evalState;
		const ownAngleUnit = this.angleUnit;
		const ownFullPrecision = this.fullPrecision;
		const ownAnswer = {
			lastAst: this.lastAst,
			lastQuantity: this.lastQuantity,
			lastWritten: this.lastWritten
		};
		this.lastAst = context.previous?.expression;
		this.lastQuantity = context.previous?.quantity ?? null;
		this.lastWritten = context.previous?.written;
		this.angleUnit = context.angleUnit ?? 'rad';
		this.fullPrecision = context.fullPrecision === true;
		const outer = this.context;
		this.context = context;
		this.evalState = {
			bindings: new Map(context.values),
			functions: { ...context.functions },
			// Les fonctions en attente d'une valeur se LISENT comme des appels (`f(2)`), sans
			// être liées : le calcul ne les évalue pas, `withContextCalls` les remplace (PR C3)
			functionNames: new Set([
				...Object.keys(context.functions),
				...Object.keys(context.pending?.functions ?? {})
			]),
			mode: context.mode ?? 'exact',
			// Les récurrences de l'appelant, et le premier rang de ses suites (PR C5)
			recurrences: new Map(context.recurrences),
			...(context.firstRanks !== undefined && { firstRanks: context.firstRanks }),
			// Les fonctions par morceaux : `.solve` les résout morceau par morceau (PR C6a)
			...(context.piecewise !== undefined && { piecewise: context.piecewise })
		};
		try {
			return run();
		} finally {
			this.evalState = own;
			Object.assign(this, ownAnswer);
			this.angleUnit = ownAngleUnit;
			this.fullPrecision = ownFullPrecision;
			this.context = outer;
		}
	}

	/**
	 * Ce que la ligne a changé, pour l'appelant qui le range (PR C9a) : le mode
	 * réglé (`.mode décimal`), la dernière réponse quand elle n'est plus celle
	 * du contexte. Appelé dans `withContext`, avant que l'état d'avant revienne.
	 */
	private withAnswerState(
		result: ReplExecutionResult,
		context: CalculationContext
	): ReplExecutionResult {
		const previous = context.previous;
		const answerChanged =
			this.lastAst !== previous?.expression ||
			this.lastQuantity !== (previous?.quantity ?? null) ||
			this.lastWritten !== previous?.written;
		const modeChanged = this.evalState.mode !== (context.mode ?? 'exact');
		if (!answerChanged && !modeChanged) return result;
		const lastAnswer: LastAnswer = {
			...(this.lastAst !== undefined && { expression: this.lastAst }),
			...(this.lastQuantity !== null && { quantity: this.lastQuantity }),
			...(this.lastWritten !== undefined && { written: this.lastWritten })
		};
		return {
			...result,
			...(modeChanged && { mode: this.evalState.mode }),
			...(answerChanged && { lastAnswer })
		};
	}

	/**
	 * `.mode`, `.exact`, `.decimal` avec un contexte (PR C9a) : le mode demandé, posé
	 * le temps de la ligne — `withAnswerState` le rend à l'appelant, qui le range.
	 */
	private executeModeCommand(cmdName: string, args: string): ReplExecutionResult {
		const wanted = requestedMode(cmdName, args);
		if (wanted === null) return refusedResult(MODE_USAGE);
		if (wanted === '') return { success: true, output: currentModeMessage(this.evalState.mode) };
		this.evalState.mode = wanted;
		return { success: true, output: MODE_MESSAGES[wanted] };
	}

	/**
	 * `avec CONDITION` / `dans ENSEMBLE` (étape H de `registre-reference`) :
	 * l'hypothèse est coupée AVANT tout calcul, la ligne se calcule sans elle,
	 * puis la lit — la simplification sous condition a lieu si l'hypothèse la
	 * garantit, sinon la ligne garde l'écriture et la note dit pourquoi. Sans
	 * hypothèse, la note dit qu'on peut simplifier davantage, et comment.
	 */
	private executeUnderHypotheses(input: string): ReplExecutionResult {
		// Une ligne de loi s'écrit dans la langue du bloc ```loi : ni hypothèse, ni lecture
		const law = this.executeLawLine(input.trim());
		if (law !== null) return law;
		const assumed = this.hypothesisOf(input.trim());
		if (assumed === null) {
			const result = this.executeInput(input);
			const under = result.underCondition;
			if (!result.success || under === undefined) return result;
			return {
				...result,
				note: simplifyFurtherNote(under.conditions, under.narrows ? under.ast : undefined)
			};
		}
		if (!assumed.reading.ok) {
			return {
				success: false,
				output: assumed.reading.message,
				error: { code: 'INPUT_REFUSED', message: assumed.reading.message }
			};
		}
		// V151 : sous l'hypothèse, |u| vaut u ou −u quand le signe de u est connu
		const signed = lineUnderSigns(
			assumed.split.expression,
			assumed.command,
			assumed.reading.hypotheses,
			(expression) => {
				const read = readTypedLine(expression);
				return read.ok ? (parse(read.text, this.parseOptions()).ast ?? null) : null;
			}
		);
		const computed = this.executeInput(signed?.line ?? assumed.split.expression);
		const result =
			signed === null || !computed.success
				? computed
				: { ...computed, output: outputWithTypedExpression(computed.output, signed) };
		if (!result.success) return result;
		if (assumed.command === 'diff') return derivativeUnder(result, assumed.reading.hypotheses);
		const verdict = hypothesisVerdict(
			result.underCondition,
			assumed.reading.hypotheses,
			assumed.split.written
		);
		// L'hypothèse a déjà servi, au signe de |u| : « ne change rien » serait faux
		if (signed !== null && verdict.kind === 'useless') return result;
		if (verdict.kind !== 'applied') return { ...result, note: verdict.note };
		const { underCondition: _used, answerText: _kept, ...rest } = result;
		return {
			...rest,
			output: toCustom(verdict.under.ast),
			ast: verdict.under.ast,
			answer: verdict.under.answer
		};
	}

	/**
	 * L'hypothèse d'une ligne, lue ; `null` si la ligne n'en porte pas : pas de
	 * mot-clé, une commande qui ne la lit pas (`.solve` a son propre `dans`),
	 * une définition ou une équation.
	 */
	private hypothesisOf(line: string): {
		readonly split: HypothesisSplit;
		readonly reading: HypothesesReading;
		/** La commande de la ligne (`diff`), absente pour une expression seule */
		readonly command?: string;
	} | null {
		const split = splitHypotheses(line);
		if (split === null) return null;
		let expression = split.expression;
		let name: string | undefined;
		let variable: string | null = null;
		const command = /^\.(\S+)\s*(.*)$/s.exec(expression);
		if (command !== null) {
			name = this.registry.get(command[1].toLowerCase())?.name;
			if (name === undefined || !HYPOTHESIS_COMMANDS.has(name)) return null;
			expression = command[2];
			// `.diff ln(y) ; y dans ]0;+∞[` : la variable tapée n'est pas de l'expression,
			// et `dans` vaut pour elle
			const typed = name === 'diff' ? readCommandArguments('diff', expression) : null;
			if (typed?.ok === true) ({ expression, variable } = typed.args);
		} else if (expression.includes('=') || ASSIGNMENT_ARROW.test(expression)) {
			return null;
		}
		const read = readTypedLine(expression);
		const ast = read.ok ? parse(read.text, this.parseOptions()).ast : undefined;
		const letters =
			variable !== null
				? new Set([variable])
				: ast === undefined
					? new Set<string>()
					: getVariables(ast);
		return {
			split,
			reading: readHypotheses(split, letters),
			...(name !== undefined && { command: name })
		};
	}

	/**
	 * La porte du registre (ADR 0046) : la ligne telle que la tape un humain
	 * (virgule décimale), la réponse telle qu'il la lit. `execute`, lui, reçoit
	 * et rend la langue interne.
	 *
	 * @example
	 * engine.executeTyped('.solve 2x = 0,6').answer  // S = {0{,}3}
	 * engine.execute('.solve 2x = 0.6').answer       // S = {0.3}
	 */
	executeTyped(input: string, context?: CalculationContext): ReplExecutionResult {
		const read = readTyped(input);
		if (!read.ok) {
			return {
				success: false,
				output: read.message,
				error: { code: 'INPUT_REFUSED', message: read.message }
			};
		}
		const result = writeTyped(this.execute(read.text, context));
		if (result.definition === undefined) return result;
		// Le membre de droite TEL QUE TAPÉ (`1,5`, pas `1.5`) : c'est ce que l'outil range
		const written = context === undefined ? input : reciprocalsWrittenIn(input, context);
		const typed = readDefinitionLine(withCallNotation(written.trim()), NO_NAMES);
		return typed?.reads === 'definition'
			? { ...result, definition: { ...result.definition, body: typed.line.body } }
			: result;
	}

	/**
	 * Un calcul DÉJÀ LU par l'outil qui le pose : la grille de l'Atelier lit sa
	 * formule (cases, plages, fonctions du tableur), remplace les cases et les objets,
	 * puis demande la valeur ici (PR C10c, Q-C10c-1 (a)) — par la même fonction que
	 * la ligne tapée dans Calcul, après sa lecture : une seule réponse.
	 *
	 * @example
	 * engine.calculateRead(sin((π/6)[rad]), context).answer // \dfrac{1}{2}
	 */
	calculateRead(ast: MathNode, context: CalculationContext): ReplExecutionResult {
		return this.withContext(context, () => withFrenchErrors(this.calculation(ast, toCustom(ast))));
	}

	private executeInput(input: string): ReplExecutionResult {
		// `f^-1`, `f^(-1)`, `f⁻¹` d'une fonction de l'appelant : écrits `f^{-1}`, la
		// réciproque que lisent les parseurs (PR C6b)
		const trimmed = reciprocalsWrittenIn(input.trim(), this.context);

		if (!trimmed) {
			return {
				success: true,
				output: ''
			};
		}

		// La ligne lue comme dans l'Atelier (degrés, `π`, refus de `pi`) : le registre est la
		// référence commune (registre-reference, lot 2, PR 3). Pas pour une commande qui ne lit
		// pas d'expression (`NOT_AN_EXPRESSION`)
		const read = NOT_AN_EXPRESSION.test(trimmed)
			? { ok: true as const, text: trimmed }
			: readTypedLine(trimmed);
		if (!read.ok) {
			return {
				success: false,
				output: read.message,
				error: { code: 'INPUT_REFUSED', message: read.message }
			};
		}
		const trimmedInput = read.text;

		// Handle dot-commands
		if (trimmedInput.startsWith('.')) {
			return this.executeCommand(trimmedInput);
		}

		// `f⁻¹(5)` : f sans réciproque, 5 hors de l'ensemble de départ de f⁻¹ ; `f⁻¹(x) = 2x`
		// ne définit rien (PR C6b)
		const inverse = citedReciprocalRefusal(trimmedInput, this.context, true);
		if (inverse !== null) {
			return { success: false, output: inverse.message, error: inverse };
		}
		// Une fonction par morceaux en attente d'une valeur : dit ce qu'elle attend (PR C6a)
		if (this.context.piecewise !== undefined) {
			const waiting = pendingPiecewiseRefusal(this.context, trimmedInput);
			if (waiting !== null) return refusedResult(waiting);
		}
		// `f(5)` avec f sur [0 ; 2] : hors de l'ensemble de la fonction, pas d'image (PR C6a)
		if (this.context.sets !== undefined) {
			const outside = outsideSetRefusal(setLookupOf(this.context), trimmedInput);
			if (outside !== null) return refusedResult(outside);
		}

		// `a := 2`, `b <- 5`, `f(x) := x^2` : une seule écriture définit, `a = 2` (V166) ;
		// le sac qui les rangeait est retiré (PR C9b, Q-C9-2)
		const assignment = assignmentRefusal(trimmedInput);
		if (assignment !== null) return refusedResult(assignment);

		// Une ligne qui définit est LUE, rien n'est rangé : « ceci définit f », et l'outil
		// range dans sa mémoire (PR C2, ADR 0048)
		const reading = readDefinitionLine(withCallNotation(trimmedInput), this.context);
		if (reading?.reads === 'refusal') return refusedResult(reading.message);
		if (reading?.reads === 'definition') return definitionResult(reading.line);
		// `u(0) = 3` d'une récurrence : son premier terme, que l'outil pose (PR C5)
		if (reading?.reads === 'first-term') {
			return {
				success: true,
				output: `${reading.name}(${reading.index}) = ${reading.term}`,
				firstTerm: { name: reading.name, index: reading.index, term: reading.term }
			};
		}

		// Les suites mal écrites : `u(n) = u(n-1)+2`, `f_n = 3` quand f est une fonction
		const sequence = this.sequenceLineRefusal(trimmedInput);
		if (sequence !== null) return refusedResult(sequence);

		// Handle equality/equivalence syntax: expr1 = expr2
		// Matches = not preceded by <, >, !, :, = and not followed by =, >
		if (/(?<![<>!=:])=(?![=>])/.test(trimmedInput)) {
			return this.executeEquality(trimmedInput);
		}

		// Handle regular expression
		return withExpressionAnswer(this.executeExpression(trimmedInput));
	}

	/**
	 * Get all registered commands for help/autocomplete.
	 *
	 * @returns Array of command metadata
	 */
	getCommands(): ReadonlyArray<{
		name: string;
		aliases: readonly string[];
		description: string;
	}> {
		return this.registry.all().map((cmd) => ({
			name: cmd.name,
			aliases: cmd.aliases,
			description: cmd.description
		}));
	}

	// ===========================================================================
	// Private Execution Handlers
	// ===========================================================================

	/**
	 * Execute a dot-command (e.g., .help, .tree).
	 */
	private executeCommand(input: string): ReplExecutionResult {
		const parts = input.slice(1).split(/\s+/);
		const cmdName = parts[0].toLowerCase();
		const args = parts.slice(1).join(' ').trim();

		// Le mode, réglage du contexte : le registre le lit et le dit (PR C9a)
		if (MODE_COMMANDS.has(cmdName)) return this.executeModeCommand(cmdName, args);

		// Handle .convert command
		if (cmdName === 'convert') {
			return this.executeConvertCommand(args);
		}

		// `.stats L`, `.linreg L : M` : les listes de l'appelant, lues dans le contexte et
		// appariées ligne par ligne (PR C7a)
		if (cmdName === 'stats' || cmdName === 'linreg') {
			const series = seriesWithLists(args, this.context, cmdName);
			if (!series.ok) return refusedResult(series.message);
			// Ce qui a une valeur compte (`.stats a ; 3`, `en x = a`) — PR C8a
			// Une fraction garde son écriture exacte : `.linreg` et `.stats` (PR C8a bis)
			// calculent en fractions
			const valued = seriesWithValues(cmdName, series.text, (item) =>
				this.seriesItemValue(item, true)
			);
			if (!valued.ok) return refusedResult(valued.message);
			const result =
				cmdName === 'stats'
					? this.executeStatsCommand(valued.text, valued.approximate)
					: this.executeLinregCommand(valued.text);
			if (series.note === null || !result.success) return result;
			// La note sous la réponse, sauf pour l'outil qui l'affiche à part (`argumentRead`)
			return {
				...result,
				output: this.argumentRead ? result.output : `${result.output}\n${series.note}`,
				note: series.note
			};
		}

		// `.tabulate f de 0 à 2 pas 0.5` : le tableau de valeurs (PR C8c)
		if (cmdName === 'tabulate') return this.executeTabulate(args);

		// `.threshold u(n) < 0.01`, `.sum u de 0 à 10` : seuil et somme d'une suite (K10b)
		if (cmdName === 'threshold') return this.executeThreshold(args);
		if (cmdName === 'sum') return this.executeSum(args);

		// Look up command in registry
		const command = this.registry.get(cmdName);
		if (!command) {
			return {
				success: false,
				output: `Unknown command: ${cmdName}\nType .help for available commands`,
				error: {
					code: 'UNKNOWN_COMMAND',
					message: `Unknown command: ${cmdName}`
				}
			};
		}

		// Ce que l'Atelier refuse, dit ici pour tous (PR C9a, C9-N5) : `.latex` et `.texte`
		// sans expression n'ont rien à écrire ; `.équivalent` compare DEUX expressions
		const refusal = unreadCommandRefusal(command.name, args);
		if (refusal !== null) return refusedResult(refusal);

		// `.eval u en n=3` d'une récurrence : son terme, `u(3)` (Q-C5-2)
		const term =
			command.name === 'eval'
				? evaluatedTermLine(args, (name) => this.evalState.recurrences.has(name))
				: null;
		if (term !== null) return this.executeUnderHypotheses(term);

		// Les noms de l'appelant, remplacés dans l'argument d'après le contexte (PR C4)
		const read = this.argumentRead ? null : withContextArgument(command.name, args, this.context);
		if (read?.reads === 'refusal') {
			return {
				success: false,
				output: read.message,
				error: { code: read.code, message: read.message }
			};
		}
		if (read?.reads === 'unreadable') return refusedResult(UNREADABLE_ARGUMENT);
		if (read?.reads === 'answer') return { success: true, output: read.text };
		// `.reciprocal f [sur I]` d'une fonction de l'appelant : sa réciproque, avec son
		// ensemble, calculée par l'appelant ; l'outil pose la carte `f⁻¹` (PR C6b)
		if (command.name === 'reciprocal') {
			const named = reciprocalOfCallerFunction(args, this.context);
			if (named?.ok === false) {
				return { success: false, output: named.refusal.message, error: named.refusal };
			}
			if (named !== null) {
				return {
					success: true,
					output: named.output,
					answer: named.answer,
					steps: named.steps,
					reciprocal: named.reciprocal,
					...(named.note !== undefined && { note: named.note })
				};
			}
			// Une expression qui cite `f⁻¹` (`.reciprocal p⁻¹(x) + 1`) : sa formule d'abord
			const expression = reciprocalExpressionRead(args, this.context);
			if (!expression.ok) {
				return {
					success: false,
					output: expression.refusal.message,
					error: expression.refusal
				};
			}
			return this.executeReadCommand(command, cmdName, expression.text);
		}
		if (read !== null) {
			// `.domain f(x+1)` : le domaine, croisé avec l'ensemble des fonctions citées (Q-C6-2)
			if (command.name === 'domain' && read.study !== null) {
				this.evalState.studiedSet = read.study.domain;
			}
			const executed = this.executeReadCommand(command, cmdName, read.text);
			// Un refus qui propose une commande la cite telle que tapée : `.évaluer f en …`,
			// pas `.évaluer ax en …`
			const result =
				executed.success || read.args === null || read.typed === null
					? executed
					: typedCited(executed, read.args.expression, read.typed.expression);
			const named = read.derivative === null ? result : namedDerivative(result, read.derivative);
			return read.note === null || !named.success
				? named
				: { ...named, output: `${named.output}\n${read.note}`, note: read.note };
		}
		return this.executeReadCommand(command, cmdName, args);
	}

	/** Une commande du catalogue, son argument lu (les noms de l'appelant déjà remplacés). */
	private executeReadCommand(command: Command, cmdName: string, args: string): ReplExecutionResult {
		// Handle command with arguments
		let ast = this.lastAst;
		let cmdInput = args;

		if (args) {
			// For equiv command, handle specially (may have two expressions or compare with lastAst)
			if (cmdName === 'equiv' || cmdName === 'eq' || cmdName === 'equivalent') {
				const ctx: CommandContext = {
					ast: this.lastAst,
					input: args,
					format: 'latex',
					options: {},
					isRepl: true,
					evalState: this.evalState
				};
				const result = command.execute(ctx);
				return this.commandResultToReplResult(result);
			}

			// `.évaluer en x=2` : rien à lire avant `en`, la commande reprend la dernière
			// expression (V249) ; `en` tapé seul n'est pas le produit e×n (V250)
			if (command.name === 'eval' && /^(?:en|pour)(?:\s|$)/i.test(args)) {
				const ctx: CommandContext = {
					ast: this.lastAst,
					input: args,
					format: 'latex',
					options: {},
					isRepl: true,
					evalState: this.evalState
				};
				return this.commandResultToReplResult(command.execute(ctx), this.lastAst);
			}

			// For other commands, parse the argument as an expression
			const parseResult = parse(args, {
				...this.parseOptions(),
				expandFunctions: EXPANDING_COMMANDS.has(command.name)
			});

			if (parseResult.ast) {
				// La valeur remarquable d'un angle mesuré (`.simplify cos(420°)` → 1/2) : le moteur
				// ne calcule pas le cosinus d'une grandeur ; `cos(20°)` garde son angle. Pas pour
				// une commande d'ÉCRITURE, qui montre l'expression telle que tapée
				ast = WRITING_COMMANDS.has(cmdName)
					? parseResult.ast
					: remarkableValuesInTrigonometry(parseResult.ast);
				cmdInput = args;
			} else if (parseResult.errors.length > 0) {
				// ⚠️ Un argument qui ne se lit pas comme une expression n'est une
				// erreur que pour les commandes qui ont BESOIN de l'arbre.
				//
				// Celles qui relisent `ctx.input` (`requiresAst === false`) attendent
				// souvent autre chose derrière l'expression : `.taylor expr ordre
				// [centre]`, `.integrate expr ; t a b`, `.solve --verbose …`. Les
				// parser en bloc les tuait sur leur premier nombre, sans qu'elles
				// soient jamais appelées.
				if (command.requiresAst !== false) {
					const error = parseResult.errors[0];
					return {
						success: false,
						output: error.message,
						error: {
							code: error.code,
							message: error.message,
							position: error.position
						}
					};
				}
				// `ast` reste indéfini : l'élève a fourni des arguments, ce n'est donc
				// pas le cas « reprends la dernière expression ».
				ast = undefined;
				cmdInput = args;
			}
		}

		// Build context for command execution
		const ctx: CommandContext = {
			ast,
			input: cmdInput,
			format: 'latex',
			options: {},
			isRepl: true,
			evalState: this.evalState
		};

		const result = command.execute(ctx);
		return this.commandResultToReplResult(result, ast);
	}

	/**
	 * Le refus d'une ligne de suite mal écrite, ou `null` : `u(n+2) = …` (ordre 1 seulement),
	 * `f_n = 3` quand le nom est déjà pris par une fonction ou une valeur. Une ligne qui définit une suite est
	 * lue plus haut (`readDefinitionLine`).
	 */
	private sequenceLineRefusal(line: string): string | null {
		const course = courseNotationName(line);
		const taken = course === null ? null : sequenceNameRefusal(this.evalState, course);
		if (taken !== null) return taken;
		const written = withCallNotation(line);
		return orderOneRefusal(written, this.evalState);
	}

	/**
	 * Les termes des suites de la session dans une expression lue : `u_5` est
	 * `u(5)` (`u_n` seul reste écrit), et le terme d'une récurrence vaut le
	 * nombre qu'on itère.
	 */
	private withSequenceTerms(ast: MathNode, typed: string): TermsRead {
		return withRecurrenceTerms(rankedTermsAsCalls(ast, this.evalState), this.evalState, typed);
	}

	/**
	 * Execute equality check: expr1 = expr2
	 * Tests if two expressions are algebraically equivalent.
	 */
	private executeEquality(input: string): ReplExecutionResult {
		// Split by standalone = (not <=, >=, !=, :=, =>)
		// Use the same regex pattern to find and split
		const equalityRegex = /(?<![<>!=:])=(?![=>])/;
		const parts = input.split(equalityRegex);

		// Une chaîne (`2 = 2 = 2`, `1 < 2 = 2`) : lue en entier, maillon par maillon. Coupée au
		// `=`, elle comparait un booléen à un nombre et répondait `false` (revue, 2026-10-12)
		if (parts.length > 2 && parts.every((part) => part.trim() !== '')) {
			return this.executeExpression(input);
		}

		if (parts.length !== 2) {
			return {
				success: false,
				output: 'Syntaxe invalide. Utilisez: expr1 = expr2',
				error: {
					code: 'PARSE_ERROR',
					message: 'Syntaxe invalide. Utilisez: expr1 = expr2'
				}
			};
		}

		const expr1Str = parts[0].trim();
		const expr2Str = parts[1].trim();

		if (!expr1Str || !expr2Str) {
			return {
				success: false,
				output: 'Les deux expressions sont requises',
				error: {
					code: 'PARSE_ERROR',
					message: 'Les deux expressions sont requises'
				}
			};
		}

		// Parse both expressions
		const result1 = this.parseCalculation(expr1Str);
		const result2 = this.parseCalculation(expr2Str);

		if (!result1.ast) {
			const error = result1.errors[0];
			return {
				success: false,
				output: `Erreur dans l'expression 1: ${error?.message || 'parse error'}`,
				error: {
					code: 'PARSE_ERROR',
					message: error?.message || 'parse error'
				}
			};
		}

		if (!result2.ast) {
			const error = result2.errors[0];
			return {
				success: false,
				output: `Erreur dans l'expression 2: ${error?.message || 'parse error'}`,
				error: {
					code: 'PARSE_ERROR',
					message: error?.message || 'parse error'
				}
			};
		}

		// … ou d'une expression logique (`2 > 1 && 3 = 3`) : lue en entier
		if (
			[result1.ast, result2.ast].some(
				(ast) => isRelation(ast) || isLogical(ast) || isLogicalNot(ast)
			)
		) {
			return this.executeExpression(input);
		}

		// La valeur remarquable d'un angle mesuré, comme une commande : sans elle,
		// `cos(60°) = 1/2` répondait faux (revue de la PR 3 du lot 2)
		// `u_5 = 11`, `u(3) = 24` : les termes des suites de la session
		// Un membre qui cite un objet en attente d'une valeur : l'égalité dépend de la
		// lettre attendue (`f(2) = 4` répondait `false`, vrai pour a = 2 — PR C3)
		const leftCalled = this.inContext(result1.ast);
		if (!leftCalled.ok) return leftCalled.result;
		const rightCalled = this.inContext(result2.ast);
		if (!rightCalled.ok) return rightCalled.result;
		const awaited = [...new Set([...leftCalled.awaited, ...rightCalled.awaited])];
		if (awaited.length > 0) return awaitedResult(awaited);

		const leftTerms = this.withSequenceTerms(leftCalled.ast, expr1Str);
		if (!leftTerms.ok) return refusedResult(leftTerms.message);
		const rightTerms = this.withSequenceTerms(rightCalled.ast, expr2Str);
		if (!rightTerms.ok) return refusedResult(rightTerms.message);
		const left = remarkableValuesInTrigonometry(leftTerms.value);
		const right = remarkableValuesInTrigonometry(rightTerms.value);

		// Substitute bound variables before comparison
		const bindings = bindingsToRecord(this.evalState.bindings);
		let substituted1 = Object.keys(bindings).length > 0 ? substitute(left, bindings) : left;
		let substituted2 = Object.keys(bindings).length > 0 ? substitute(right, bindings) : right;

		// V214 : un morceau hors du domaine refuse l'égalité comme le calcul
		// (`0·ln(0) = 0` répondait `true`, `ln(0) = 0` `false` ; revue)
		const expanded1 = withFunctionsExpanded(substituted1, this.evalState.functions);
		const expanded2 = withFunctionsExpanded(substituted2, this.evalState.functions);
		const outOfDomain = domainRefusalIn(expanded1) ?? domainRefusalIn(expanded2);
		if (outOfDomain !== null) return refusedResult(outOfDomain);

		// Le plafond de calcul, membre par membre (`boundedComparison`) :
		// `2^{30000000}/2^{29999999} = 2` prenait 3,5 s, et
		// `(1+1/100000)^{100000}×(1+1/100000)^{-100000} = 1` plus de 300 s
		try {
			const bounded = boundedComparison(relation('=', expanded1, expanded2));
			if (bounded !== null && isBoolean(bounded)) return this.createEqualityResult(bounded.value);
			if (bounded !== null && isRelation(bounded)) {
				substituted1 = bounded.left;
				substituted2 = bounded.right;
			}
		} catch (err) {
			const message = err instanceof Error ? err.message : 'Erreur lors de la comparaison';
			return {
				success: false,
				output: message,
				error: { code: 'PARSE_ERROR', message }
			};
		}

		// Try numeric evaluation first if both sides can be fully evaluated
		try {
			const exactResult1 = evaluate(substituted1, {
				mode: 'exact',
				functions: this.evalState.functions
			});
			const exactResult2 = evaluate(substituted2, {
				mode: 'exact',
				functions: this.evalState.functions
			});

			// If both evaluate to numbers, compare them
			if (
				exactResult1.status === 'value' &&
				exactResult2.status === 'value' &&
				exactResult1.node.type === 'number' &&
				exactResult2.node.type === 'number'
			) {
				// Compare the values (handle both Rational and number)
				const val1 = this.literalNumberValue(exactResult1.value);
				const val2 = this.literalNumberValue(exactResult2.value);
				const isEqual = val1 === val2;
				return this.createEqualityResult(isEqual);
			}
		} catch {
			// Numeric evaluation failed, fall through to algebraic comparison
		}

		// Comparaison algébrique par la forme d'équivalence (ADR 0006) : `normalize`
		// seul ignore les identités lourdes (`sin²x + cos²x = 1` répondait `false`)
		// … sur les membres où les fonctions de la session sont dépliées (V174 : `g(1/2)`
		// restait un appel opaque, et `g(1/2) = 3/2` répondait `false`)
		try {
			const [form1, form2] = equivalenceForms(
				withFunctionsExpanded(substituted1, this.evalState.functions),
				withFunctionsExpanded(substituted2, this.evalState.functions)
			);
			const isEquivalent = normalFormsEquivalent(form1, form2);

			return this.createEqualityResult(isEquivalent);
		} catch (err) {
			const message = err instanceof Error ? err.message : 'Erreur lors de la comparaison';
			return {
				success: false,
				output: message,
				error: { code: 'PARSE_ERROR', message }
			};
		}
	}

	/**
	 * Create result for equality check.
	 */
	private createEqualityResult(isEqual: boolean): ReplExecutionResult {
		return booleanResult(isEqual);
	}

	/**
	 * Les options de lecture d'une saisie : l'état — ses fonctions liées se
	 * lisent comme des fonctions, quel que soit leur nom (`k(0)` restait `k(0)`,
	 * 2026-10-13). Le format est toujours détecté : la bascule du mode de saisie
	 * (`.latex` / `.custom` / `.auto` sans argument) servait `/cas`, retirée.
	 */
	private parseOptions(): PipelineOptions {
		return { evalState: this.evalState };
	}

	/**
	 * Une ligne de calcul lue, dans l'unité d'angle du contexte : en degrés,
	 * `cos(60)` se lit `cos(60°)` et `arccos(1/2)` répond `60` (`angle-unit.ts`).
	 */
	private parseCalculation(input: string): ReturnType<typeof parse> {
		const result = parse(input, this.parseOptions());
		if (this.angleUnit === 'rad' || result.ast === undefined) return result;
		const known = new Set(this.evalState.bindings.keys());
		return { ...result, ast: inAngleUnit(result.ast, this.angleUnit, known) };
	}

	/**
	 * L'arbre d'une ligne de calcul, lu avec le contexte de l'appelant
	 * (`withContextCalls`, PR C3).
	 */
	private inContext(
		ast: MathNode
	):
		| { readonly ok: true; readonly ast: MathNode; readonly awaited: readonly string[] }
		| { readonly ok: false; readonly result: ReplExecutionResult } {
		const called = withContextCalls(ast, this.context);
		if (called.reads === 'refusal') {
			return {
				ok: false,
				result: {
					success: false,
					output: called.message,
					error: { code: called.code, message: called.message }
				}
			};
		}
		if (called.reads === 'division-by-zero') {
			const message = 'Division par zéro';
			return {
				ok: false,
				result: {
					success: false,
					output: `Erreur de calcul : ${message}`,
					error: { code: 'PARSE_ERROR', message }
				}
			};
		}
		if (called.replaced) this.contextCalls = true;
		return { ok: true, ast: called.ast, awaited: called.awaited };
	}

	/**
	 * Parse and display a mathematical expression.
	 * If the expression contains variables and all are bound, auto-evaluates it.
	 */
	private executeExpression(input: string): ReplExecutionResult {
		const result = this.parseCalculation(input);

		// Display any errors
		if (result.errors.length > 0) {
			const error = result.errors[0];

			return {
				success: false,
				output: error.message,
				error: {
					code: error.code,
					message: error.message,
					position: error.position
				}
			};
		}

		// Handle missing AST (shouldn't happen if no errors, but defensive)
		if (!result.ast) {
			const errorMsg = 'Failed to parse expression';
			return {
				success: false,
				output: errorMsg,
				error: {
					code: 'PARSE_ERROR',
					message: errorMsg
				}
			};
		}

		// Update last AST
		this.lastAst = result.ast;
		return this.calculation(result.ast, input);
	}

	/**
	 * Le calcul d'une ligne lue : appels et noms du contexte, termes des suites,
	 * puis la valeur — ou la forme rangée d'une expression à lettres libres.
	 *
	 * @param input - ce qui a été tapé, pour les refus qui le citent
	 */
	private calculation(ast: MathNode, input: string): ReplExecutionResult {
		// Avec un contexte de calcul : `f'(2)`, l'appel d'un objet en attente d'une valeur
		// (`f(2)` → `2a`), l'appel à lettre libre (`f(x+1)`), `f` seule — remplacés ici (PR C3)
		const called = this.inContext(ast);
		if (!called.ok) return called.result;

		// `u_5`, `2u_3`, `u(5)` d'une récurrence : les termes des suites de la session
		const terms = this.withSequenceTerms(called.ast, input);
		if (!terms.ok) return refusedResult(terms.message);
		const typed = terms.value;

		// `f'(x)` tapée seule se calcule (`2x`), comme dans l'Atelier, et `f''(2)` aussi
		// (le moteur ne connaît que la dérivée première) ; `f(x)` reste écrite
		const read = citesSessionDerivative(typed, this.evalState)
			? withSessionFunctions(typed, this.evalState)
			: typed;

		// Check if expression has variables and all are bound - auto-evaluate
		const bindings = bindingsToRecord(this.evalState.bindings);
		// `a_1` se nomme en entier, comme dans `getMissingBindings` (« variables: a_1 »)
		const variables = getVariables(hideIndexedNames(typed).node);

		// Auto-evaluate when:
		// 1. All variables are bound (if any), OR
		// 2. No variables and expression is evaluable (like sqrt(2))
		const canAutoEvaluate = variables.size === 0 || hasAllBindings(typed, bindings);

		// V160 : un terme trop grand pour un flottant, tapé seul (`u(12)`) : son
		// écriture scientifique à 15 chiffres, telle quelle — le calcul exact la
		// réécrirait en un entier de 1 234 chiffres, montré à 4 chiffres
		if (terms.approximate && isScientificNotation(read)) {
			this.lastAst = read;
			return {
				success: true,
				output: `≈ ${toCustom(read)}`,
				answer: `\\approx ${toLatex(read)}`,
				ast: read,
				approximateTerms: true
			};
		}

		if (canAutoEvaluate) {
			// Auto-evaluate since all variables are bound (or no variables)
			const evaluated = this.createAutoEvaluationResult(read);
			return terms.approximate ? saidApproximate(evaluated) : evaluated;
		}

		// Expression has unbound variables - show simple output
		return this.createExpressionDisplayResult(read, variables);
	}

	/**
	 * Une expression à lettres non liées : sa forme rangée, celle de l'écran de
	 * l'Atelier (`render.ts`, décision D du lot 2 de `registre-reference`) —
	 * dans l'ordre de l'élève (`2x+3x → 5x`, `x*x → x^2`, `3-2x+x^2` gardé) et
	 * sans changer le domaine (`x/x` reste `x/x`, S3). `ast` reste l'entrée lue :
	 * l'Atelier la range lui-même, et ses autres lecteurs y lisent la saisie.
	 */
	private createExpressionDisplayResult(
		ast: MathNode,
		unboundVars: Set<string>
	): ReplExecutionResult {
		// Une grandeur est déjà mise au propre ; sinon l'écriture qui garde le
		// domaine, et à côté la simplification qui le changerait (`x/x` : `1`, pour
		// x ≠ 0), que `avec` / `dans` permettent — le calcul de l'Atelier (étape H)
		const kept =
			findNodes(ast, isUnit).length > 0
				? { shown: tidiedExpression(ast) }
				: literalKeepingDomain(ast, tidiedExpression(ast));
		const shown = kept.shown;
		const varList = [...unboundVars].sort().join(', ');

		const output = `${toCustom(shown)}  (variables: ${varList})`;

		return {
			success: true,
			output,
			ast,
			answer: toLatex(shown),
			...(kept.under !== undefined && { underCondition: kept.under })
		};
	}

	/**
	 * Create auto-evaluation result for an expression with all variables bound.
	 * Computes both exact and decimal representations for toggle support.
	 */
	/** Une chaîne `a < b < c` : le premier maillon faux ou en erreur, sinon le dernier (vrai). */
	private chainResult(chain: RelationNode): ReplExecutionResult {
		const links: MathNode[] = [];
		let node: MathNode = chain;
		while (isRelation(node) && isRelation(node.left)) {
			links.unshift(relation(node.relation, node.left.right, node.right));
			node = node.left;
		}
		links.unshift(node);
		const results = links.map((link) => this.createAutoEvaluationResult(link));
		return results.find((result) => !result.success || result.output !== 'true') ?? results[0];
	}

	private createAutoEvaluationResult(ast: MathNode): ReplExecutionResult {
		try {
			const bindings = bindingsToRecord(this.evalState.bindings);

			// Substitute variables
			const substituted = substitute(ast, bindings);

			// Check if expression contains units
			const hasUnits = this.expressionHasUnits(substituted);

			// Une chaîne de grandeurs (`5[m] < 6[m] < 7[m]`) : maillon par maillon, chacun par le
			// chemin des grandeurs — en entier, le premier maillon (un booléen) était comparé à une
			// longueur (revue, 2026-10-12)
			if (hasUnits && isRelation(substituted) && isRelation(substituted.left)) {
				return this.chainResult(substituted);
			}

			if (hasUnits) {
				// Une grandeur : calculée par `tidy`, unité écrite d'abord (lot A)
				return this.quantityResult(
					computeQuantity(substituted, this.evalState.mode === 'decimal' ? 'decimal' : 'exact'),
					true
				);
			}

			// Un résultat exact trop long garde son écriture (option A de David,
			// 2026-10-12). Au-delà de 20 000 caractères PRÉVUS, rien n'est calculé : le
			// calcul figeait la page — 13 s pour les 80 003 caractères de
			// `(1+1/10000)^10000`, plus de 200 s pour n = 100 000
			// … prévu sur les fonctions de l'utilisateur DÉVELOPPÉES : `u(100000)` avec
			// `u(n) = (1+1/n)^n` (la suite de limite e) échappait au garde-fou (revue)
			const expanded = withFunctionsExpanded(substituted, this.evalState.functions);
			// V214 : un morceau hors du domaine refuse tout le calcul, avant que le calcul
			// exact ne le fasse disparaître (`0·ln(0)` → 0) ; V213 : `ln(i)` aussi
			const outOfDomain = domainRefusalIn(expanded);
			if (outOfDomain !== null) return refusedResult(outOfDomain);
			const tooLongToCompute = isTooLongToCompute(expanded);
			// … sauf un produit de puissances, calculé sur ses facteurs compensés
			// (`10^{60000}/10^{59990}` = 10¹⁰ ; le moteur, puissance par puissance, mettait
			// 305 s pour `(1+1/100000)^{100000}×(1+1/100000)^{-100000}` = 1)
			const byFactors = tooLongToCompute ? productValue(expanded) : null;
			const factorsNode = byFactors === null ? null : rationalToNode(byFactors);
			const notComputed =
				tooLongToCompute && factorsNode === null ? estimatedExactDigits(expanded) : null;
			// Le calcul exact, UNE fois : le test du booléen le refaisait en entier. Une
			// comparaison passe par le même plafond, membre par membre (`boundedComparison` :
			// `1.0001^{30000} > 20` prenait 16,7 s)
			const computed: EvalResult =
				factorsNode !== null
					? { status: 'value', value: factorsNode, node: factorsNode, exact: true }
					: notComputed === null
						? withFactorialsReduced(
								evaluate(boundedComparison(expanded) ?? substituted, {
									mode: 'exact',
									functions: this.evalState.functions
								})
							)
						: { status: 'value', value: expanded, node: expanded, exact: true };
			// En deçà, la règle des 1 000 caractères se lit sur le résultat calculé : la
			// prévision ignorait une base irrationnelle (`\sqrt{2}^{100000}`, 15 052
			// caractères affichés) et les simplifications (`10^{600}×10^{-598}` = 100)
			const tooLong = notComputed ?? measuredTooLong(computed, expanded);
			const exactResult: EvalResult =
				tooLong === null || notComputed !== null
					? computed
					: { status: 'value', value: expanded, node: expanded, exact: true };

			// Boolean result: no exact/decimal toggle
			if (exactResult.status === 'value' && exactResult.node.type === 'boolean') {
				return booleanResult(exactResult.value as boolean);
			}

			// Evaluate in BOTH modes to enable toggle
			// Pass user-defined functions from evalState
			const decimalResult = evaluate(substituted, {
				mode: 'decimal',
				functions: this.evalState.functions
			});
			this.lastQuantity = null; // Un nombre : plus de grandeur à convertir
			this.lastWritten = undefined;

			// Une comparaison que le calcul ne tranche pas (`2 \approx 2`) : un refus en
			// français, que l'Atelier montre comme tel (décision C du lot 2)
			if (exactResult.status === 'unevaluable' && isBooleanExpression(expanded)) {
				return {
					success: false,
					output: `Erreur de calcul : ${exactResult.reason}`,
					error: { code: RELATION_UNDECIDABLE, message: exactResult.reason }
				};
			}

			// Non-value result (indeterminate / unevaluable): surface via the catch
			if (exactResult.status !== 'value') {
				throw new Error(
					exactResult.status === 'indeterminate'
						? `Indeterminate form: ${exactResult.form}`
						: exactResult.reason
				);
			}
			// L'écriture exacte, la même à l'écran et dans le texte : `\pi/3`, pas la
			// forme de calcul `{1/3}\pi` d'`evaluate`
			const exactShown =
				tooLong === null ? resultToShow(exactResult.node, expanded) : exactResult.node;
			const exactStr = toCustom(tooLong === null ? exactShown : typedWriting(expanded));
			const exactOutput = exactStr;

			// Format decimal result — la règle du bouton ≈ (décision Q3 de David) :
			// 4 décimales, `≈` seulement si c'est arrondi (avant : 15 chiffres, `≈ 3`) ;
			// hors de [10⁻⁶ ; 10⁹[, la notation scientifique, lue sur la fraction exacte
			// (décisions a, b, c, 2026-10-12 — avant : le flottant du moteur, `e+30`, et
			// 2⁶⁴ écrit `18446744073709552000`, chiffres faux, sans ≈).
			// Le calcul décimal du moteur ne sert plus qu'à une valeur sans écriture
			// décimale (non réelle) et à « Garder » : au-delà du plafond des puissances
			// exactes, il refuse honnêtement, et la valeur se lit sur le résultat exact
			// … lue sur le résultat CALCULÉ, même gardé : `\sqrt{2}^{100000}` n'a pas de valeur
			// approchée tapé tel quel (√2 y entre par son flottant, dont la puissance déborde)
			const approximated = computed.status === 'value' ? computed.node : exactResult.node;
			const digits = approximateDigitsOf(approximated);
			// Une valeur qui ne se tranche pas sûrement (une partie entière pile sur un entier,
			// un encadrement qui ne se resserre pas) : refusée, jamais devinée (phase 0 bis de
			// la PR 2 de `ecarts-mathast-refus-valeurs`, points 4 et 5)
			const unsure = digits === null ? approximationRefusalOf(approximated) : null;
			if (unsure !== null) return refusedResult(unsure);
			const currentMode = this.evalState.mode;
			// V192 : un calcul hors du domaine (`ln(0)`, `sqrt(-1)`, `arcsin(2)`) n'a pas de
			// valeur — refusé d'une phrase, celle de la grille (Q-C10c-2 (a)), au lieu de
			// recopier l'écriture. Un résultat qui garde un `i` est un calcul de nombres
			// complexes (`sqrt(-1)+i`, `sqrt(-1)*i`), pas un refus (revue de C10c)
			if (
				digits === null &&
				decimalResult.status === 'unevaluable' &&
				findNodes(exactResult.node, isComplex).length === 0
			) {
				const refusal = valueRefusalOf(decimalResult.reason);
				if (refusal !== null) return refusedResult(refusal);
			}
			let decimal: { readonly str: string; readonly exact: boolean } | null = null;
			if (digits !== null) {
				decimal = { str: approximationText(digits), exact: digits.exact };
			} else if (decimalResult.status === 'value') {
				decimal = {
					str: toCustom(decimalResult.node),
					exact: decimalResult.exact || isWrittenNumber(exactResult.node)
				};
			} else if (currentMode === 'decimal' || tooLong !== null) {
				// Une écriture gardée sans aucune valeur est une erreur (`(1/0)^{2000}`), pas un
				// résultat (revue)
				throw new Error(
					decimalResult.status === 'indeterminate'
						? `Indeterminate form: ${decimalResult.form}`
						: decimalResult.reason
				);
			}
			// Sans écriture décimale, le mode exact montre quand même son résultat (revue :
			// `e^{-5000}+1` échouait en mode exact parce que le calcul décimal refusait)
			const decimalOutput =
				decimal === null ? undefined : `${decimal.exact ? '' : '≈ '}${decimal.str}`;

			// Determine if toggle makes sense (results are different)
			const canToggle = decimal !== null && exactStr !== decimal.str;

			// Use current mode to determine primary output (le mode décimal a une
			// écriture décimale : sinon il a levé plus haut)
			const output =
				currentMode === 'exact' || decimalOutput === undefined ? exactOutput : decimalOutput;

			return {
				success: true,
				output,
				// En mode décimal, l'arbre affiché porte la valeur arrondie ; « Garder »
				// range la valeur pleine précision (`quantityAst`)
				ast:
					currentMode === 'exact'
						? exactShown
						: digits === null
							? decimalResult.status === 'value'
								? decimalResult.node
								: exactResult.node
							: approximationNode(digits),
				...(currentMode === 'decimal' &&
					digits !== null && { quantityAst: keptValue(decimalResult, digits, exactResult.node) }),
				...approximationFields(currentMode, exactResult.node, canToggle, digits, tooLong !== null),
				...(tooLong !== null && { exactTooLong: Math.round(tooLong) }),
				// La réponse brute, exacte dans les deux modes, et son écriture décimale
				// (décisions A et B du lot 2) ; une écriture gardée répond par elle-même,
				// comme l'écran de l'Atelier (`(1+1/1000)^{1000}`, lot 2)
				answer: toLatex(exactShown),
				...decimalFields(
					digits,
					this.fullPrecision ? { node: approximated, typed: expanded } : null
				)
			};
		} catch (err) {
			const message = err instanceof Error ? err.message : 'Unknown error during evaluation';
			return {
				success: false,
				output: `Erreur de calcul : ${message}`,
				error: {
					code: 'PARSE_ERROR',
					message
				}
			};
		}
	}

	/** `.convert` : la dernière grandeur exprimée dans une autre unité, exactement. */
	private executeConvertCommand(targetUnitStr: string): ReplExecutionResult {
		const mode = this.evalState.mode === 'decimal' ? 'decimal' : 'exact';
		return this.quantityResult(
			convertQuantity(this.lastQuantity, targetUnitStr, mode, this.lastWritten)
		);
	}

	/**
	 * `fullDecimal` d'une grandeur seule, sur demande (`fullPrecision`) : présente avec
	 * `decimal` seulement (pas pour une conversion ni une durée en h-min-s).
	 */
	private fullPrecisionFields(outcome: QuantityOutcome): {
		fullDecimal?: string;
		fullDecimalExact?: boolean;
	} {
		if (!this.fullPrecision || outcome.ok !== true) return {};
		if (outcome.decimalWriting === undefined || outcome.quantity === null) return {};
		const full = fullDecimalWritingOf(outcome.quantity);
		return full === null ? {} : { fullDecimal: toLatex(full.node), fullDecimalExact: full.exact };
	}

	/** La réponse de la console pour un calcul ou une conversion de grandeurs. */
	private quantityResult(outcome: QuantityOutcome, typed = false): ReplExecutionResult {
		if (outcome.ok === false) {
			return {
				success: false,
				output: outcome.message,
				error: { code: 'QUANTITY_ERROR', message: outcome.message }
			};
		}
		// Les unités se sont simplifiées : un calcul de nombres comme un autre
		if (outcome.ok === 'plain') {
			this.lastQuantity = null;
			this.lastWritten = undefined;
			return this.createAutoEvaluationResult(outcome.node);
		}
		this.lastQuantity = outcome.quantity;
		this.lastWritten = outcome.written;
		const approximate =
			outcome.approximate === null
				? undefined
				: displayUnitsInLatex(
						outcome.approximate.type === 'relation'
							? toLatex(outcome.approximate)
							: `\\approx ${toLatex(outcome.approximate)}`
					);
		return {
			success: true,
			output: outcome.answer.text,
			ast: outcome.answer.node,
			...(outcome.quantity !== null &&
				outcome.quantity !== outcome.answer.node && { quantityAst: outcome.quantity }),
			// Le bouton ≈ de l'atelier (#1086), écrit pour l'affichage
			...(approximate !== undefined && { approximateLatex: approximate }),
			// Un calcul tapé : la réponse brute, exacte dans les deux modes, et son
			// écriture décimale (décisions A et B du lot 2) ; `.convert` n'en a pas encore
			...(typed && { answer: toLatex(outcome.exact.node) }),
			...(typed &&
				outcome.decimalWriting !== undefined && {
					decimal: toLatex(outcome.decimalWriting.node),
					decimalExact: outcome.decimalWriting.exact
				}),
			...(typed && this.fullPrecisionFields(outcome))
		};
	}

	// ===========================================================================
	// Unit-Aware Evaluation Helpers
	// ===========================================================================

	/**
	 * Check if an expression contains any unit nodes.
	 */
	private expressionHasUnits(node: MathNode): boolean {
		if (isUnit(node)) {
			return true;
		}

		// Check children based on node type
		switch (node.type) {
			case 'addition':
			case 'subtraction':
			case 'multiplication':
				return this.expressionHasUnits(node.left) || this.expressionHasUnits(node.right);
			case 'division':
				return this.expressionHasUnits(node.numerator) || this.expressionHasUnits(node.denominator);
			case 'superscript':
				return this.expressionHasUnits(node.base) || this.expressionHasUnits(node.superscript);
			case 'subscript':
				return this.expressionHasUnits(node.base) || this.expressionHasUnits(node.subscript);
			case 'opposite':
			case 'positive':
				return this.expressionHasUnits(node.operand);
			case 'delimiter':
				return this.expressionHasUnits(node.content);
			case 'function':
				return node.args.some((arg) => this.expressionHasUnits(arg));
			case 'relation':
				return this.expressionHasUnits(node.left) || this.expressionHasUnits(node.right);
			case 'composition':
				return this.expressionHasUnits(node.outer) || this.expressionHasUnits(node.inner);
			default:
				return false;
		}
	}

	// ===========================================================================
	// Helper Methods
	// ===========================================================================

	/**
	 * Type guard for complex value.
	 */
	private isComplexValue(value: EvalValue): value is ComplexValueResult {
		return typeof value === 'object' && 'real' in value && 'imag' in value;
	}

	/**
	 * Type guard for MathNode value.
	 */
	private isMathNodeValue(value: EvalValue): value is MathNode {
		return typeof value === 'object' && 'type' in value;
	}

	/**
	 * Extract numeric value from MathNode, number, or ComplexValueResult.
	 * Throws if value is complex with non-zero imaginary part.
	 */
	private literalNumberValue(value: EvalValue): number {
		if (typeof value === 'number') return value;
		if (typeof value === 'boolean') {
			throw new Error('Cannot convert boolean to number');
		}
		if (this.isComplexValue(value)) {
			if (value.imag !== 0) {
				throw new Error('Cannot convert complex number to real number');
			}
			return value.real;
		}
		// MathNode - evaluate to number
		return evaluateNodeToApproximatedNumber(value);
	}

	/**
	 * Type guard to check if an object is error-like (has code and/or message).
	 */
	private isErrorLike(e: unknown): e is { code?: string; message?: string } {
		return typeof e === 'object' && e !== null;
	}

	/**
	 * Convert CommandResult to ReplExecutionResult.
	 *
	 * Adapts the CLI command result format to the web REPL format,
	 * preserving AST.
	 */
	private commandResultToReplResult(
		cmdResult: {
			output: string;
			success: boolean;
			error?: unknown;
			ast?: MathNode;
			latex?: string;
			answer?: string;
			answerText?: string;
			approximateLatex?: string;
			underCondition?: UnderCondition;
			restriction?: UnderCondition;
			note?: string;
			onRanks?: true;
			steps?: readonly RenderedStep[];
			quantities?: readonly AnswerQuantity[];
			points?: readonly AnswerPoint[];
			approached?: true;
			verticalTangent?: true;
			integral?: AnswerCoordinate;
			asymptotes?: readonly AnswerAsymptote[];
		},
		ast?: MathNode
	): ReplExecutionResult {
		if (!cmdResult.success && cmdResult.error) {
			// Use type guard instead of assertion
			const errorObj = this.isErrorLike(cmdResult.error) ? cmdResult.error : null;
			const errorCode = (errorObj?.code as string) || 'UNKNOWN_ERROR';
			const errorMessage = errorObj?.message || cmdResult.output;

			return {
				success: false,
				output: cmdResult.output,
				error: {
					code: errorCode,
					message: errorMessage
				},
				...(cmdResult.onRanks === true && { onRanks: true as const })
			};
		}

		return {
			success: true,
			output: cmdResult.output,
			ast: cmdResult.ast || ast,
			...(cmdResult.onRanks === true && { onRanks: true as const }),
			...(cmdResult.latex !== undefined && { latex: cmdResult.latex }),
			...(cmdResult.answer !== undefined && { answer: cmdResult.answer }),
			...(cmdResult.answerText !== undefined && { answerText: cmdResult.answerText }),
			...(cmdResult.approximateLatex !== undefined && {
				approximateLatex: cmdResult.approximateLatex
			}),
			...(cmdResult.underCondition !== undefined && { underCondition: cmdResult.underCondition }),
			...(cmdResult.restriction !== undefined && { restriction: cmdResult.restriction }),
			...(cmdResult.note !== undefined && { note: cmdResult.note }),
			...(cmdResult.steps !== undefined && { steps: cmdResult.steps }),
			...(cmdResult.quantities !== undefined && { quantities: cmdResult.quantities }),
			...(cmdResult.points !== undefined && { points: cmdResult.points }),
			...(cmdResult.approached === true && { approached: true as const }),
			...(cmdResult.verticalTangent === true && { verticalTangent: true as const }),
			...(cmdResult.integral !== undefined && { integral: cmdResult.integral }),
			...(cmdResult.asymptotes !== undefined && { asymptotes: cmdResult.asymptotes })
		};
	}

	// ===========================================================================
	// Statistical Commands
	// ===========================================================================

	/**
	 * Execute the .stats command.
	 *
	 * Usage: .stats 1, 2, 3, 4, 5
	 * Returns: mean, median, stdev, variance, min, max
	 */
	private executeStatsCommand(
		args: string,
		approximate: { readonly values: readonly number[]; readonly counts: readonly number[] } = {
			values: [],
			counts: []
		}
	): ReplExecutionResult {
		if (!args.trim()) {
			return {
				success: false,
				output: 'Usage : .stats 12 ; 15 ; 9 (valeurs : effectifs → .stats 1 ; 2 : 5 ; 8)',
				error: {
					code: 'INVALID_OPTIONS',
					message: 'No data provided'
				}
			};
		}

		// Values, then optionally counts after « : » (`.stats 1 ; 2 ; 3 : 5 ; 8 ; 4`)
		const parts = args.split(':');
		if (parts.length > 2)
			return this.statsFailure('Un seul « : », entre les valeurs et les effectifs');
		// One convention for the whole argument: a « ; » anywhere makes every comma decimal
		const decimalComma = args.includes(';');
		const maybe = parts.map((part) => parseStatsNumbers(part, decimalComma));
		if (maybe.some((numbers) => numbers === null)) {
			return {
				success: false,
				output:
					'Erreur: certaines valeurs ne sont pas des nombres valides (séparer par « ; » : .stats 12 ; 15 ; 9)',
				error: { code: 'PARSE_ERROR', message: 'Invalid numbers in input' }
			};
		}
		const parsed = (maybe as StatsNumbers[]).map((side) => side.numbers);

		// SECURITY: Limit number of values to prevent DoS
		const MAX_STATS_VALUES = 1000;
		if (parsed.some((numbers) => numbers.length > MAX_STATS_VALUES)) {
			return {
				success: false,
				output: `Erreur: trop de valeurs (max: ${MAX_STATS_VALUES})`,
				error: {
					code: 'INVALID_OPTIONS',
					message: `Too many values (max: ${MAX_STATS_VALUES})`
				}
			};
		}

		// `!Number.isFinite`, not `isNaN`: `parseFloat('Infinity')` is not NaN.
		if (!parsed.every((numbers) => numbers.every(Number.isFinite))) {
			return {
				success: false,
				output: 'Erreur: certaines valeurs ne sont pas des nombres valides',
				error: {
					code: 'PARSE_ERROR',
					message: 'Invalid numbers in input'
				}
			};
		}

		const [values, counts] = parsed;
		// Un effectif compte des individus : `1,5` n'en est pas un (V186, David, 2026-12-04)
		const fractional = counts?.findIndex((count) => !Number.isInteger(count)) ?? -1;
		if (counts !== undefined && fractional !== -1) {
			// Au point, comme tout le registre : la porte l'écrit à la virgule (ADR 0046).
			// Une valeur calculée (`1/3`, `e - 1`) n'est pas montrée à 16 chiffres : son rang
			const count = counts[fractional];
			const shown = String(count).length <= 8 ? String(count) : `l'effectif n° ${fractional + 1}`;
			return refusedResult(`Un effectif est un nombre entier : ${shown} n'en est pas un.`);
		}
		if (values.length === 0) {
			return {
				success: false,
				output: 'Erreur: aucune valeur fournie',
				error: {
					code: 'INVALID_OPTIONS',
					message: 'No values provided'
				}
			};
		}

		// ⚠️ Computed AND worded by `src/lib/statistics/` — the single source shared
		// with the atelier and the ubumark blocks (French labels, Q38), numbers at
		// the point (`'internal'`, ADR 0046: the door writes the comma). Population
		// variance (divided by `n`), decided by David on 2026-09-16.
		const summarized =
			counts === undefined
				? summarizeList(values)
				: (() => {
						const table = summarizeTable(values, counts);
						return table === null || !table.ok
							? table
							: { ok: true as const, value: table.value.summary };
					})();
		if (summarized === null || !summarized.ok) {
			return this.statsFailure(
				summarized?.ok === false ? summarized.message : 'Aucune valeur fournie'
			);
		}

		const table = summarizeTable(values, counts ?? values.map(() => 1));
		const rows = table !== null && table.ok ? table.value.rows : null;
		const lines = withMoreIndicators(
			withSampleDeviation(formatSummary(summarized.value, 'internal'), summarized.value),
			summarized.value,
			rows,
			counts !== undefined
		);
		// Les valeurs pleines (PR C8a bis) : pas de fraction pour une valeur calculée
		// seulement approchée (`sqrt(2)`) ; un effectif approché, ou un nombre trop
		// long pour une fraction, et ce côté n'en a aucune
		const [valueSide, countSide] = maybe as StatsNumbers[];
		const exactValues = valueSide.exact?.map((fraction, index) =>
			approximate.values.includes(index) ? null : fraction
		);
		const exactCounts =
			countSide === undefined
				? values.map(() => Fraction.ONE)
				: approximate.counts.length > 0
					? null
					: countSide.exact;
		const exact =
			exactCounts === null
				? null
				: exactSummary(
						values.map((value, index) => ({
							value,
							exact: exactValues?.[index] ?? null,
							count: exactCounts[index]
						}))
					);
		return {
			success: true,
			output: lines.join('\n'),
			quantities: summaryQuantities(summarized.value, exact),
			...(table !== null &&
				table.ok && { frequencyRows: frequencyRowQuantities(table.value.rows, exact) })
		};
	}

	/**
	 * La valeur d'un élément de série qui n'est pas un nombre écrit (PR C8a) : la
	 * ligne de calcul qu'il ferait, tapé seul, à pleine précision — `a`, `2a`,
	 * `f(2)`, `sqrt(2)`. Rien n'en reste : ni dernière expression, ni grandeur.
	 */
	private seriesItemValue(item: string, exactFraction: boolean): ItemValue {
		const NAME = /^[A-Za-z](?:_\d+)?$/;
		// Une définition, une affectation, une commande (`.stats .decimal ; 1`) ne sont pas
		// des valeurs (revue de C8a)
		if (item.includes('<-') || item.includes('=') || item.startsWith('.')) {
			return { valued: false, unvalued: false };
		}
		// `.stats f ; 3`, `.stats v` : une fonction, une suite — dire quoi écrire
		if (NAME.test(item)) {
			const kind = this.kindOfName(item);
			const hint = kind === undefined ? undefined : SERIES_NAME_HINTS[kind];
			if (hint !== undefined) return { valued: false, unvalued: true, refusal: hint(item) };
		}
		const result = this.quietLine(item);
		const decimal = result.success ? (result.fullDecimal ?? result.decimal) : undefined;
		// Aucune écriture décimale : des lettres. Un nom seul, libre : la phrase qui le dit
		if (decimal === undefined) {
			const list = this.context.lists?.().has(item) === true;
			return { valued: false, unvalued: NAME.test(item) && !list && result.success };
		}
		// Une fraction garde son écriture exacte : `.linreg` calcule en fractions
		const exact = result.output.trim();
		if (exactFraction && /^-?\d+\/\d+$/.test(exact) && readExactValue(exact) !== null) {
			return { valued: true, text: exact, exact: true };
		}
		// Un nombre seul, écrit avec ou sans puissance de dix ; une grandeur (`3~\unit{cm}`)
		// n'en est pas un. 12 chiffres : `.linreg` n'en lit pas plus de 15
		const read = /^(-?\d+(?:\.\d+)?)(?: \\times 10\^\{(-?\d+)\})?$/.exec(decimal);
		const number = read === null ? null : Number(`${read[1]}e${read[2] ?? '0'}`);
		const written = number === null ? null : plainDecimal(number, 12);
		if (written === null) return { valued: false, unvalued: false };
		// Exacte : un décimal exact que les 12 chiffres n'ont pas arrondi (revue de C8b)
		const exactDecimal =
			(result.fullDecimal === undefined ? result.decimalExact : result.fullDecimalExact) === true;
		return { valued: true, text: written, exact: exactDecimal && Number(written) === number };
	}

	/**
	 * Une ligne de loi (PR C8b), ou `null` : une commande de loi (`.binomial X 10 0,3`),
	 * `X suit B(10 ; 0,5)` recopié, `P(X ⩽ 3)` tapé seul. Le registre ne retient pas la
	 * loi : il rend sa ligne de tête (`law`), et relit celle de l'appelant (`lawOf`).
	 */
	private executeLawLine(line: string): ReplExecutionResult | null {
		const name = lawCommandOf(line);
		if (name !== null) {
			const outcome = lawCommand(
				name,
				line.replace(/^\s*\.[a-z]+/i, ''),
				(written) => {
					// La ligne de loi garde la virgule décimale (`1-0,7`, `2,5a`) : la lire
					// avant de calculer, comme une série (revue de C8b)
					const typed = readTypedPart(written, written);
					if (!typed.ok) return { refusal: typed.message };
					// `n`, `2a`, `1/a` : ce qui a une valeur compte (Q-C8-1), écrit comme une saisie
					const value = this.seriesItemValue(typed.text, true);
					if (!value.valued) return null;
					// `sqrt(2)`, `ln(2)/5`, π : le bloc l'écrirait comme exacte (`E(X) = 7,07…`)
					if (value.exact === false)
						return { refusal: approximateParameterRefusal(written, value.text) };
					return value.text.replace('.', ',');
				},
				// `.approcher X par N` (L1d) relit les lois retenues de l'appelant
				(variable) => this.context.lawOf?.(variable)
			);
			if (!outcome.ok) {
				return {
					success: false,
					output: outcome.message,
					error: { code: 'INVALID_OPTIONS', message: outcome.message }
				};
			}
			return {
				success: true,
				output: [outcome.text, ...outcome.chart.indicators].join('\n'),
				chart: outcome.chart,
				law: { variable: outcome.variable, head: outcome.head, sentence: outcome.text },
				quantities: lawQuantities(
					outcome.chart.indicators,
					outcome.chart.kind === 'loi' ? outcome.chart.indicatorValues : undefined
				)
			};
		}
		if (line.startsWith('.')) return null;
		// `X ~ B(10 ; 0,5)` : l'écriture du cours, lue comme `.binomial X 10 0,5` (outil 117)
		const declared = lawDeclarationOf(line, (name) => this.context.names.has(name) === true);
		if (declared !== null) {
			if ('refusal' in declared) return refusedResult(declared.refusal);
			return this.executeLawLine(declaredLawLine(declared));
		}
		const pieces = lawQueriesOf(line);
		if (pieces === null) return null;
		// `E(X)` avec une fonction `E` de l'appelant : c'est la sienne (V187). Mêlée à
		// d'autres questions, la ligne a sauté la lecture de la porte (virgule
		// décimale) : la refuser plutôt que la calculer de travers (revue)
		const owned = pieces
			.map((piece) => lawMomentOf(piece)?.letter)
			.find((letter) => letter !== undefined && this.context.names.has(letter) === true);
		if (owned !== undefined) {
			if (pieces.length === 1) return null;
			return refusedResult(
				`${owned} est une de tes fonctions : écris ${owned}(…) sur sa propre ligne`
			);
		}
		const outcome = lawQueries((variable) => this.context.lawOf?.(variable), line);
		return outcome.ok
			? {
					success: true,
					output: outcome.text,
					quantities: lawQuantities(outcome.text.split('\n'), outcome.values)
				}
			: refusedResult(outcome.message);
	}

	/** Le genre d'un nom, d'après le contexte. */
	private kindOfName(name: string): KnownKind | undefined {
		return this.context.names.get(name);
	}

	/** Le premier rang d'une suite : sa récurrence, le réglage de sa carte, sinon 0. */
	private firstRankOf(name: string): number {
		return (
			this.context.recurrences?.get(name)?.firstIndex ?? this.context.firstRanks?.get(name) ?? 0
		);
	}

	/** Pourquoi un objet prêt à lire ne se calcule pas encore (en attente, en erreur). */
	private notReadyMessage(name: string): string | null {
		const context = this.context;
		const refused = context.refused?.get(name);
		if (refused !== undefined) return refused;
		const awaited = context.pending?.awaited.get(name);
		if (awaited !== undefined && awaited.length > 0) return dependsOnMessage(awaited);
		return context.recurrences?.get(name)?.waiting ?? context.piecewise?.get(name)?.waiting ?? null;
	}

	/**
	 * Une ligne calculée comme tapée seule (`f(0.5)`, `0+3*(1/3)`) : sa réponse, sans
	 * rien laisser derrière (dernière expression, mode).
	 */
	private quietLine(line: string): ReplExecutionResult {
		const contextCalls = this.contextCalls;
		try {
			// Le même contexte, la valeur sans arrondi (`fullDecimal`) pour les lignes rangées ;
			// `withContext` remet ensuite la ligne en cours telle quelle (PR C9b)
			return this.withContext({ ...this.context, fullPrecision: true }, () =>
				withFrenchErrors(this.executeUnderHypotheses(line))
			);
		} finally {
			this.contextCalls = contextCalls;
		}
	}

	/** La case d'un tableau : l'écriture de la ligne tapée seule, sa valeur, l'arrondi. */
	private tabulationCell(result: ReplExecutionResult): TabulationCell | null {
		const decimal = result.fullDecimal ?? result.decimal;
		if (!result.success || decimal === undefined) return null;
		const read = /^(-?\d+(?:\.\d+)?)(?: \\times 10\^\{(-?\d+)\})?$/.exec(decimal);
		if (read === null) return null;
		const value = Number(`${read[1]}e${read[2] ?? '0'}`);
		// `\pi/4` : l'écriture de la sortie ; le tableau se lit, π
		const text = result.output.trim().replaceAll('\\pi', 'π');
		// Un décimal ou une fraction se lit tel quel (`f(1/3) = 1/9`, Q-C8c-1) ; `sin(1)`,
		// `sqrt(2)` reçoivent leur arrondi
		const exactDecimal = /^-?\d+(?:\.\d+)?$/.test(text) || /^-?\d+\/\d+$/.test(text);
		const approximate = result.decimal ?? decimal;
		// La valeur exacte en LaTeX (`\\dfrac{1}{9}`, `\\sin(1)`), comme `answer` d'une ligne
		// tapée seule : la calculatrice la rend avec MathLive (demande de « calc »)
		const latex = /^-?\d+(?:\.\d+)?$/.test(text) ? undefined : (result.answer ?? result.latex);
		const withLatex = latex === undefined ? {} : { latex };
		const rounded = approximate.replace(/ \\times 10\^\{(-?\d+)\}$/, ' × 10^$1');
		// Sans écriture exacte (`≈ 1.4142135623731`, un terme de récurrence) : l'arrondi seul
		if (text.startsWith('≈'))
			return { text: rounded, value, approximate: rounded, approximateOnly: true };
		return exactDecimal
			? { text, value, ...withLatex }
			: {
					text,
					value,
					...withLatex,
					approximate: rounded
				};
	}

	/**
	 * `.tabulate NOM [de A à B [pas S]]` (PR C8c) : le tableau de valeurs d'une
	 * fonction ou d'une suite de l'appelant, une ligne par abscisse, chaque image
	 * écrite comme la ligne `f(0.5)` tapée seule. Bornes et pas comptent ce qui a
	 * une valeur (Q-C8c-4) ; sans pas, 1 (Q-C8c-2).
	 */
	private executeTabulate(args: string): ReplExecutionResult {
		const taken = [...this.context.names.keys()];
		// La lecture de la ligne écrit `π` en `\pi ` (avec une espace) : le remettre
		// (`\pi /4`), sans confondre cette espace avec celle d'avant `pas`
		const typed = args.replace(/\\pi\s+(?=[/*^)+-])/g, 'π').replaceAll('\\pi', 'π');
		const reading = readTabulation(typed, taken);
		if (!reading.ok) return refusedResult(reading.message);
		const { argument } = reading;
		// `f⁻¹` : la grille ne sait pas l'appeler, et une réciproque se lit à l'envers
		const reciprocal = /^(.+)\^-1$/.exec(argument.name);
		const base = reciprocal?.[1] ?? argument.name.replace(/'+$/, '');
		const kind = this.kindOfName(base);
		if (kind === undefined) return refusedResult(unknownTabulationMessage(base));
		if (kind !== 'function' && kind !== 'sequence') {
			return refusedResult(notAFunctionMessage(argument.name));
		}
		if (reciprocal !== null) {
			return refusedResult(
				kind === 'function' ? reciprocalTabulationMessage(base) : notAFunctionMessage(argument.name)
			);
		}
		// `u'` : une suite n'a pas de dérivée
		if (kind === 'sequence' && base !== argument.name) {
			return refusedResult(notAFunctionMessage(argument.name));
		}
		const waiting = this.notReadyMessage(base);
		if (waiting !== null) return refusedResult(waiting);

		const sequence = kind === 'sequence';
		const firstRank = sequence ? this.firstRankOf(base) : 0;
		const bounds =
			argument.from === null || argument.to === null
				? sequence
					? sequenceDefaults(firstRank)
					: tabulationDefaults(this.context.sets?.get(base)?.domain)
				: { from: argument.from, to: argument.to, step: argument.step ?? '1' };

		const values: number[] = [];
		for (const text of [bounds.from, bounds.to, bounds.step]) {
			// Une définition, une affectation, une commande ne sont pas des bornes (revue de C8c)
			if (/=|<-/.test(text) || text.startsWith('.')) return refusedResult(boundRefusal(text));
			const cell = this.tabulationCell(this.quietLine(text));
			if (cell === null) return refusedResult(boundRefusal(text));
			values.push(cell.value);
		}
		const [from, to, step] = values;
		if (step <= 0) return refusedResult('Le pas doit être positif.');
		if (to < from) return refusedResult('La fin doit être après le début.');
		if (sequence) {
			if (!Number.isInteger(step)) return refusedResult(sequenceStepMessage());
			if (!Number.isInteger(from)) return refusedResult(sequenceIntegerStartMessage());
			if (from < firstRank) return refusedResult(sequenceStartMessage(base, firstRank));
		}
		const count = tabulationRowCount(from, to, step);
		if (!Number.isFinite(count) || count > TABULATION_MAX_ROWS) {
			const message = tooManyRowsMessage(count);
			return { success: false, output: message, error: { code: 'TOO_MANY_ROWS', message } };
		}

		const letter = sequence ? 'n' : (this.context.letters?.get(base) ?? 'x');
		const shown = tabulatedName(argument.name);
		const rows: TabulationRow[] = [];
		const lines: string[] = [];
		for (let k = 0; k < count; k++) {
			const abscissa = k === 0 ? bounds.from : `(${bounds.from})+${k}*(${bounds.step})`;
			const x = this.tabulationCell(this.quietLine(abscissa));
			if (x === null) return refusedResult(boundRefusal(bounds.from));
			const image = this.quietLine(`${argument.name}(${x.text})`);
			const cell = this.tabulationCell(image);
			const call = `${shown}(${x.text})`;
			if (cell === null) {
				const reason = image.success ? 'pas un nombre' : (image.error?.message ?? image.output);
				const missing = missingImageText(reason);
				rows.push({ x, image: null, missing });
				lines.push(`${call} : ${missing}`);
				continue;
			}
			rows.push({ x, image: cell });
			lines.push(
				cell.approximateOnly === true
					? `${call} ≈ ${cell.approximate}`
					: cell.approximate === undefined
						? `${call} = ${cell.text}`
						: `${call} = ${cell.text} ≈ ${cell.approximate}`
			);
		}
		const fits = tabulationFits(from, to, step, count);
		const said = (text: string) => text.replaceAll('\\pi', 'π');
		const head = `Tableau de ${shown}, de ${said(bounds.from)} à ${said(bounds.to)} pas ${said(bounds.step)} (${count} ligne${count > 1 ? 's' : ''})`;
		const last = rows[rows.length - 1].x.text;
		// La note de l'Atelier : la dernière abscisse telle qu'écrite
		const note = fits
			? []
			: [`Le pas ne tombe pas juste sur ${said(bounds.to)} : le tableau s’arrête à ${last}.`];
		return {
			success: true,
			output: [head, ...lines, ...note].join('\n'),
			tabulation: {
				name: argument.name,
				kind: sequence ? 'sequence' : 'function',
				letter,
				from: said(bounds.from),
				to: said(bounds.to),
				step: said(bounds.step),
				shortOf: fits ? null : said(bounds.to),
				rows
			}
		};
	}

	/**
	 * `.threshold CONDITION` (K10b, Q-K10-5 (a)) : le premier rang n où la
	 * condition sur les termes de rang n est vraie, et dessous les termes qui
	 * l'encadrent (« u(6) = 0.015625 et u(7) = 0.0078125. »).
	 */
	private executeThreshold(args: string): ReplExecutionResult {
		const reading = readThreshold(args);
		if (!reading.ok) return refusedResult(reading.message);
		const { left, comparator, right } = reading.value;
		const sides: MathNode[] = [];
		for (const text of [left, right]) {
			const parsed = this.parseCalculation(text);
			if (parsed.ast === undefined) return refusedResult(`« ${text} » ne se lit pas.`);
			sides.push(parsed.ast);
		}
		const prepared = prepareCondition(
			{ left: sides[0], right: sides[1] },
			comparator,
			this.evalState
		);
		if (!prepared.ok) return refusedResult(prepared.message);
		for (const name of prepared.value.names) {
			const waiting = this.notReadyMessage(name);
			if (waiting !== null) return refusedResult(waiting);
		}
		const found = findThreshold(this.evalState, prepared.value);
		if (!found.ok) return refusedResult(found.message);
		const { rank, previous, found: terms } = found.value;
		const note = `${[previous, terms]
			.filter((group) => group.length > 0)
			.map((group) => group.map((term) => this.thresholdTermText(term)).join(', '))
			.join(' et ')}.`;
		const answer = thresholdAnswer(rank);
		return {
			success: true,
			output: this.argumentRead ? answer : `${answer}\n${note}`,
			latex: answer,
			answer,
			note
		};
	}

	/** `u(7) = 0.0078125`, `u(3) = 1/9 ≈ 0.1111`, `w(4) ≈ 1.9616` : un terme sous le seuil. */
	private thresholdTermText({ name, term, decimalWritten }: ThresholdTerm): string {
		const call = `${name}(${term.rank})`;
		if (term.exact === null && Number.isNaN(term.value)) return `${call} n'a pas de valeur`;
		if (term.exact !== null && sizeOf(term.exact) <= MAX_EXACT_CHARACTERS) {
			const result = this.quietLine(toCustom(exactTermNode(term.exact, decimalWritten)));
			const cell = this.tabulationCell(result);
			if (cell !== null) {
				// Une fraction se lit mal à côté d'un seuil décimal : son arrondi aussi
				const approximate =
					cell.approximate ?? (cell.text.includes('/') ? result.decimal : undefined);
				return approximate === undefined
					? `${call} = ${cell.text}`
					: `${call} = ${cell.text} ≈ ${approximate}`;
			}
		}
		if (term.exact !== null && !Number.isFinite(term.value)) {
			return `${call} ≈ ${toCustom(scientificNode(term.exact))}`;
		}
		const cell = this.tabulationCell(this.quietLine(String(Number(term.value.toPrecision(15)))));
		return `${call} ≈ ${cell?.approximate ?? Number(term.value.toPrecision(7))}`;
	}

	/**
	 * `.sum NOM de A à B` (K10b, Q-K10-6 (a)) : la somme des termes de rang A à B,
	 * répondue comme un calcul — exacte si tous les termes le sont, approchée
	 * sinon. Bornes valuées comme `.tabulate` (`a`).
	 */
	private executeSum(args: string): ReplExecutionResult {
		const reading = readSum(args);
		if (!reading.ok) return refusedResult(reading.message);
		const { name } = reading.value;
		const kind = this.kindOfName(name);
		if (kind === undefined) return refusedResult(unknownSequenceMessage(name));
		if (kind !== 'sequence') return refusedResult(notASequenceMessage(name));
		const waiting = this.notReadyMessage(name);
		if (waiting !== null) return refusedResult(waiting);

		const bounds: number[] = [];
		for (const text of [reading.value.from, reading.value.to]) {
			if (/=|<-/.test(text) || text.startsWith('.')) return refusedResult(boundRefusal(text));
			const cell = this.tabulationCell(this.quietLine(text));
			if (cell === null) return refusedResult(boundRefusal(text));
			bounds.push(cell.value);
		}
		const [from, to] = bounds;
		if (!Number.isInteger(from) || !Number.isInteger(to)) {
			return refusedResult(sumIntegerMessage());
		}
		const firstRank = this.firstRankOf(name);
		if (from < firstRank) return refusedResult(sumStartMessage(name, firstRank));
		if (to < from) return refusedResult(sumOrderMessage());
		const count = to - from + 1;
		if (count > SUM_MAX_TERMS) return refusedResult(tooManyTermsMessage(count));

		const sum = sequenceSum(this.evalState, name, from, to);
		if (!sum.ok) return refusedResult(sum.message);
		const { exact, value, decimalWritten } = sum.value;
		if (exact !== null)
			return this.createAutoEvaluationResult(exactTermNode(exact, decimalWritten));
		if (!Number.isFinite(value)) {
			return refusedResult('Cette somme est trop grande pour être calculée.');
		}
		return saidApproximate(
			this.createAutoEvaluationResult(termNode(Number(value.toPrecision(15))))
		);
	}

	/** A `.stats` refusal worded by the statistics module. */
	private statsFailure(message: string): ReplExecutionResult {
		return {
			success: false,
			output: `Erreur: ${message}`,
			error: { code: 'INVALID_OPTIONS', message }
		};
	}

	/**
	 * Execute the .linreg / .ajustement command (least squares line).
	 *
	 * Usage: .ajustement x1 ; x2 ; x3 : y1 ; y2 ; y3 [; z = ln(y)] [en x = 10] [en y = 7]
	 * Returns: the line, a and b, the mean point G and r — then the predictions,
	 * and with a change of variable the line in z (or t) and the relation
	 * between x and y. ⚠️ Computed AND worded like the ```nuage block (manche 15,
	 * PR c): exact fractions (`statistics/bivariate`), decimals for a change of
	 * variable (`statistics/variable-change`), texts from `ubumark/utils/scatter-lines`.
	 */
	private executeLinregCommand(args: string): ReplExecutionResult {
		const usage = 'Usage: .ajustement x1 ; x2 ; x3 : y1 ; y2 ; y3 [en x = 10]';
		if (!args.includes(':')) {
			return {
				success: false,
				output: usage,
				error: {
					code: 'INVALID_OPTIONS',
					message: 'Invalid syntax'
				}
			};
		}
		const read = readLinregArguments(args);
		if (!read.ok) return this.statsFailure(read.message);
		const { xRaw, yRaw, options } = read;

		// SECURITY: Limit number of values to prevent DoS — the block's limit (Q167):
		// exact fractions, 1000 points took ≈ 3 s, synchronously (review)
		const MAX_LINREG_VALUES = STAT_CHART_LIMITS.scatterPoints.max;
		if (xRaw.length > MAX_LINREG_VALUES || yRaw.length > MAX_LINREG_VALUES) {
			return {
				success: false,
				output: `Erreur: trop de valeurs (max: ${MAX_LINREG_VALUES})`,
				error: {
					code: 'INVALID_OPTIONS',
					message: `Too many values (max: ${MAX_LINREG_VALUES})`
				}
			};
		}

		// Exact values, read like the block (`readExactValue`): `Infinity`, `3abc`,
		// 16 digits or more are refused instead of being half read by `parseFloat`
		// Langue interne (ADR 0046) : `readExactValue`, partagé avec le bloc, lit aussi
		// la virgule décimale ; le registre ne la lit pas
		const unreadable = [...xRaw, ...yRaw].find(
			(text) => text.includes(',') || readExactValue(text) === null
		);
		if (unreadable !== undefined) {
			const reason = invalidValueReason(unreadable);
			return {
				success: false,
				output: `Erreur: certaines valeurs ne sont pas des nombres valides (${reason})`,
				error: {
					code: 'PARSE_ERROR',
					message: 'Invalid numbers'
				}
			};
		}

		if (xRaw.length !== yRaw.length) {
			return {
				success: false,
				output: `Erreur: nombre de valeurs X (${xRaw.length}) different de Y (${yRaw.length})`,
				error: {
					code: 'INVALID_OPTIONS',
					message: 'X and Y must have same length'
				}
			};
		}

		if (xRaw.length < 2) {
			return {
				success: false,
				output: 'Erreur: au moins 2 points sont necessaires',
				error: {
					code: 'INVALID_OPTIONS',
					message: 'Need at least 2 points'
				}
			};
		}

		// Options after « ; »: predictions (`x = 10`, `y = 7`), one change of variable
		const predictions: ScatterPrediction[] = [];
		let change: VariableChange | null = null;
		const MAX_PREDICTIONS = STAT_CHART_LIMITS.scatterPredictions;
		for (const option of options) {
			const prediction = /^([xy])\s*=\s*(.+)$/i.exec(option);
			if (prediction !== null) {
				const value = prediction[2].trim();
				if (readExactValue(value) === null) return this.statsFailure(invalidValueReason(value));
				predictions.push({ axis: prediction[1].toLowerCase() as 'x' | 'y', value });
				if (predictions.length > MAX_PREDICTIONS) {
					return this.statsFailure(`Au plus ${MAX_PREDICTIONS} prévisions`);
				}
				continue;
			}
			const found = readVariableChange(option);
			if (found === null || change !== null) {
				return this.statsFailure(
					found === null
						? `« ${option} » : écrire x = 10, y = 7 ou une des formes ${VARIABLE_CHANGE_LIST}`
						: 'Un seul changement de variable à la fois'
				);
			}
			change = found;
		}
		if (change !== null) {
			const problem = changeDomainProblem(change, change.on === 'x' ? xRaw : yRaw);
			if (problem !== null) return this.statsFailure(problem);
		}

		const xs = xRaw.map((text) => readExactValue(text)!);
		const ys = yRaw.map((text) => readExactValue(text)!);
		const fitted =
			change === null
				? this.exactLinregLines(xs, ys, predictions)
				: this.changedLinregLines(xs, ys, change, predictions);
		if (fitted === null) {
			// Fewer than 2 points was rejected above: only constant X remains — t is
			// constant only if X is, the eight functions are one-to-one on their domain.
			return {
				success: false,
				output: 'Erreur: les valeurs X sont toutes identiques (regression impossible)',
				error: {
					code: 'MATH_ERROR',
					message: 'les valeurs X sont toutes identiques (regression impossible)'
				}
			};
		}

		// French wording (Q38): « ajustement affine ». Langue interne (ADR 0046) :
		// decimal POINT in the text as in the LaTeX, the door writes the comma.
		const header =
			change === null
				? `Ajustement affine (n = ${xs.length}) :`
				: `Ajustement affine (n = ${xs.length}), changement de variable ${changeText(change)} :`;
		const lines = [header, ...fitted.lines.map((line) => `  ${line}`)];

		return {
			success: true,
			output: lines.join('\n'),
			latex: fitted.latex,
			quantities: fitted.quantities,
			...(fitted.predictions.length > 0 && { predictions: fitted.predictions }),
			// Le nuage qu'on déplace (lois-post-bac, L3e) : sans changement de variable,
			// les valeurs lues ; l'Atelier seul le dessine
			...(change === null && { cloud: { xs: xRaw, ys: yRaw, predictions } })
		};
	}

	/** `.ajustement` without change of variable: exact line, G, r, predictions. */
	private exactLinregLines(
		xs: Fraction[],
		ys: Fraction[],
		predictions: readonly ScatterPrediction[]
	): LinregLines | null {
		const fit = bivariateFit(xs, ys);
		if (fit === null) return null;
		const text = STAT_TEXT.fr.scatter;
		const round = (value: Fraction) => scatterNumber(value, LINREG_PLACES, 'internal');
		const lines = [
			scatterEquation(fit, LINREG_PLACES, 'internal'),
			`Coefficient directeur a ${related(round(fit.slope))}`,
			`Ordonnée à l’origine b ${related(round(fit.intercept))}`,
			text.meanLine(text.meanPoint(round(fit.meanX).text, round(fit.meanY).text))
		];
		// r n'existe pas si les ordonnées sont toutes égales
		if (fit.correlation !== null) {
			lines.push(
				text.correlation(exactCorrelationText(fit.correlation, LINREG_PLACES, 'internal'))
			);
		}
		// Après r, `.ajustement` seulement (lois-post-bac, L3a ; D8, Q-L3-3)
		lines.push(`Covariance cov(x ; y) ${related(round(fit.covariance))} (division par n)`);
		const forecast = exactPredictionLines(fit, predictions, LINREG_PLACES, 'internal');
		lines.push(...forecast.lines);
		const exact = (id: string, label: string, value: Fraction): AnswerQuantity => ({
			id,
			label,
			value: value.toNumber(),
			...round(value),
			fraction: value.toString()
		});
		const quantities = [
			exact('slope', 'Coefficient directeur a', fit.slope),
			exact('intercept', 'Ordonnée à l’origine b', fit.intercept),
			exact('meanX', 'Abscisse du point moyen G', fit.meanX),
			exact('meanY', 'Ordonnée du point moyen G', fit.meanY)
		];
		if (fit.correlation !== null) {
			const r = fit.correlation;
			quantities.push(
				r.exact !== null
					? exact('correlation', 'Coefficient de corrélation r', r.exact)
					: {
							id: 'correlation',
							label: 'Coefficient de corrélation r',
							value: r.value,
							...scatterDecimal(r.value, LINREG_PLACES, 'internal')
						}
			);
		}
		return {
			lines,
			latex: linregLatex('y', 'x', fit.slope, fit.intercept),
			quantities,
			predictions: forecast.outcomes.map((outcome) =>
				answerPrediction(outcome, (id, label, value) =>
					value instanceof Fraction ? exact(id, label, value) : null
				)
			)
		};
	}

	/** `.ajustement` with a change of variable: line in z (or t), relation, predictions. */
	private changedLinregLines(
		xValues: Fraction[],
		yValues: Fraction[],
		change: VariableChange,
		predictions: readonly ScatterPrediction[]
	): LinregLines | null {
		const xs = xValues.map(toSafeNumber);
		const ys = yValues.map(toSafeNumber);
		// The domain was checked above
		const transform = (v: number) => transformValue(change.fn, v)!;
		const us = change.on === 'x' ? xs.map(transform) : xs;
		const vs = change.on === 'y' ? ys.map(transform) : ys;
		const decimal = decimalFit(us, vs);
		if (decimal === null) return null;
		// Interpolation: range of the ORIGINAL x
		const fit = { ...decimal, minX: Math.min(...xs), maxX: Math.max(...xs) };
		const squared = squaredSign(change.on === 'x' ? xs : ys);
		const sign = 'sign' in squared ? squared.sign : 1;

		const text = STAT_TEXT.fr.scatter;
		const round = (value: number) => scatterDecimal(value, LINREG_PLACES, 'internal');
		const { lineEquation, relationText } = changedEquations(
			change,
			fit,
			sign,
			LINREG_PLACES,
			'internal'
		);
		const pair = change.on === 'y' ? 'x ; z' : 't ; y';
		const lines = [
			lineEquation,
			`Coefficient directeur a ${related(round(fit.slope))}`,
			`Ordonnée à l’origine b ${related(round(fit.intercept))}`,
			text.relationLine(relationText),
			text.meanLineOf(pair, text.meanPoint(round(fit.meanX).text, round(fit.meanY).text))
		];
		if (fit.correlation !== null) {
			lines.push(
				text.correlation(decimalCorrelationText(fit.correlation, LINREG_PLACES, 'internal'))
			);
		}
		const forecast = changedPredictionLines(
			change,
			fit,
			sign,
			predictions,
			LINREG_PLACES,
			'internal'
		);
		lines.push(...forecast.lines);
		const left = change.on === 'y' ? change.variable : 'y';
		const term = change.on === 'x' ? change.variable : 'x';
		// V188 : les noms disent la droite (en z ou en t) et le nuage transformé
		const line = `${left} = a${term} + b`;
		const cloud = `du nuage (${pair})`;
		const decimalQuantity = (id: string, label: string, value: number): AnswerQuantity => ({
			id,
			label,
			value,
			...round(value)
		});
		const quantities = [
			decimalQuantity('slope', `Coefficient directeur a de ${line}`, fit.slope),
			decimalQuantity('intercept', `Ordonnée à l’origine b de ${line}`, fit.intercept),
			decimalQuantity('meanX', `Abscisse du point moyen G ${cloud}`, fit.meanX),
			decimalQuantity('meanY', `Ordonnée du point moyen G ${cloud}`, fit.meanY)
		];
		if (fit.correlation !== null) {
			quantities.push(
				decimalQuantity('correlation', `Coefficient de corrélation r ${cloud}`, fit.correlation)
			);
		}
		return {
			lines,
			latex: linregLatex(left, term, shortestDecimal(fit.slope), shortestDecimal(fit.intercept)),
			quantities,
			predictions: forecast.outcomes.map((outcome) =>
				answerPrediction(outcome, (id, label, value) =>
					typeof value === 'number' ? decimalQuantity(id, label, value) : null
				)
			)
		};
	}
}

/**
 * Un nombre écrit sans puissance de dix, arrondi à `digits` chiffres significatifs
 * (`1e-9` → `0.000000001`) ; null au-delà de 10²¹, que rien n'écrit ainsi.
 */
function plainDecimal(value: number, digits: number): string | null {
	const rounded = Number(value.toPrecision(digits));
	if (!Number.isFinite(rounded) || Math.abs(rounded) >= 1e21) return null;
	const text = String(rounded);
	if (!text.includes('e')) return text;
	return rounded.toFixed(30).replace(/\.?0+$/, '');
}

/**
 * Une grandeur de `.stats` : son écriture dans la réponse (`= 1.7`, `≈ 11.86`), et
 * sa fraction quand la valeur exacte existe (PR C8a bis) — `value` en est alors le
 * flottant le plus proche (2/3, pas 0.6666666666665 d'un `1/3` lu à 12 chiffres).
 */
function statQuantity(
	id: string,
	label: string,
	value: number,
	exact: Fraction | null | undefined
): AnswerQuantity {
	const written = formatApproxValue(value, 'internal');
	const kept = keptFraction(exact, value);
	return {
		id,
		label,
		value: kept === null ? value : kept.toNumber(),
		text: written.slice(2),
		exact: written.startsWith('='),
		...(kept !== null && { fraction: kept.toString() })
	};
}

/** Au-delà, une fraction n'est plus une écriture lisible (revue de C8a bis). */
const MAX_FRACTION_LENGTH = 40;

/**
 * La fraction qu'on range, ou null (revue de C8a bis) : trop longue, sans flottant
 * fini (`Number(bigint)` déborde au-delà de 308 chiffres), ou loin du flottant de
 * `describe` — qui choisit médiane et quantiles avec une tolérance (effectifs
 * décimaux `1 ; 0,99999999999999 ; 2`) : le texte et la fraction diraient deux
 * valeurs différentes.
 */
function keptFraction(exact: Fraction | null | undefined, value: number): Fraction | null {
	if (exact == null) return null;
	if (exact.toString().length > MAX_FRACTION_LENGTH) return null;
	const float = exact.toNumber();
	if (!Number.isFinite(float)) return null;
	return Math.abs(float - value) <= 1e-9 * Math.max(1, Math.abs(value)) ? exact : null;
}

/** Un effectif : écrit tel quel (`10`, `2.5` pour un effectif décimal). */
function countQuantity(
	id: string,
	label: string,
	value: number,
	exact: Fraction | undefined
): AnswerQuantity {
	const kept = keptFraction(exact, value);
	return {
		id,
		label,
		value: kept === null ? value : kept.toNumber(),
		text: formatStatNumber(value, 'internal'),
		exact: true,
		...(kept !== null && { fraction: kept.toString() })
	};
}

/**
 * σ puis s dans `.stats` (lois-post-bac, L2b ; phase 0 du lot 2 § 7, Q-L2-8 (a)) :
 * la ligne de l'écart type devient « Écart type σ ≈ … (division par n) », suivie
 * de l'écart type d'échantillon s (division par n − 1), celui de Student. Rien
 * ailleurs : la vue Données et les blocs gardent σ seul (`formatSummary`).
 * Un effectif total de 1 : pas de s. Tiré de la variance (σ² · n/(n − 1)), pas de
 * `sampleSummary` (`statistics/sample.ts`) : la série peut porter des effectifs.
 */
function withSampleDeviation(lines: string[], summary: Summary): string[] {
	const head = lines.slice(0, -1);
	const sigma = `Écart type σ ${formatApproxValue(summary.deviation, 'internal')} (division par n)`;
	if (summary.count < 2) return [...head, sigma];
	const s = Math.sqrt((summary.variance * summary.count) / (summary.count - 1));
	return [
		...head,
		sigma,
		`Écart type d’échantillon s ${formatApproxValue(s, 'internal')} (division par n − 1)`
	];
}

/** Au plus, les valeurs ex aequo nommées une à une dans la ligne du mode */
const MAX_NAMED_MODES = 5;

/** « 9 », « 9 et 15 », « 9 ; 12 et 15 » : le point-virgule, la virgule étant décimale */
function frenchList(items: readonly string[]): string {
	if (items.length === 1) return items[0];
	return `${items.slice(0, -1).join(' ; ')} et ${items[items.length - 1]}`;
}

/**
 * La ligne du mode (lois-post-bac, L3a ; phase 0 du lot 3 § 1) : « Mode : 15 (3 fois) »,
 * « Modes : 9 et 15 (2 fois chacune) », au-delà de 5 ex aequo leur nombre seul ;
 * toutes différentes, « aucune valeur ne revient ». Écrite avec des effectifs, la
 * série dit « effectif 8 » plutôt que « 8 fois ».
 */
function modeLine(rows: readonly FrequencyRow[], withCounts: boolean): string {
	const { values, count } = modeOf(rows);
	if (count === 1 && !withCounts) return 'Mode : aucune valeur ne revient';
	const times = withCounts
		? `effectif ${formatStatNumber(count, 'internal')}`
		: `${formatStatNumber(count, 'internal')} fois`;
	if (values.length === 1) return `Mode : ${formatStatNumber(values[0], 'internal')} (${times})`;
	if (values.length > MAX_NAMED_MODES) {
		return withCounts
			? `Modes : ${values.length} valeurs ont l’effectif ${formatStatNumber(count, 'internal')}`
			: `Modes : ${values.length} valeurs reviennent ${times}`;
	}
	const named = frenchList(values.map((value) => formatStatNumber(value, 'internal')));
	return `Modes : ${named} (${times} chacune)`;
}

/** Deux quartiles égaux, à l'arrondi des flottants près */
function sameQuartile(a: number, b: number): boolean {
	return Math.abs(a - b) <= 1e-9 * Math.max(1, Math.abs(a), Math.abs(b));
}

/**
 * Le mode après la médiane, les quartiles des deux moitiés après Q3 quand ils
 * diffèrent de ceux du programme, le coefficient de variation après les écarts
 * types (lois-post-bac, L3a ; D8 ; phase 0 du lot 3 § 1, Q-L3-2). Dans `.stats`
 * seulement, comme s : la vue Données et les blocs gardent `formatSummary`.
 */
function withMoreIndicators(
	lines: string[],
	summary: Summary,
	rows: readonly FrequencyRow[] | null,
	withCounts: boolean
): string[] {
	const result: string[] = [];
	const halves = rows === null ? null : halvesQuartiles(rows);
	for (const line of lines) {
		result.push(line);
		if (line.startsWith('Médiane ') && rows !== null) result.push(modeLine(rows, withCounts));
		if (
			line.startsWith('Q3 ') &&
			halves !== null &&
			!(sameQuartile(halves.q1, summary.q1) && sameQuartile(halves.q3, summary.q3))
		) {
			const v = (value: number) => formatApproxValue(value, 'internal');
			result.push(
				`(méthode des deux moitiés, celle de certaines calculatrices : Q1 ${v(halves.q1)} ; Q3 ${v(halves.q3)})`
			);
		}
	}
	const coefficient = variationCoefficient(
		summary.deviation,
		summary.mean,
		Math.max(Math.abs(summary.min), Math.abs(summary.max))
	);
	if (coefficient !== null) {
		result.push(
			// L'espace insécable garde « % » avec son nombre (vu sur la capture du téléphone)
			`Coefficient de variation ${formatApproxValue(coefficient, 'internal')}\u00a0% (σ / moyenne)`
		);
	}
	return result;
}

/** Les indicateurs de `.stats`, rangés : la valeur, son écriture, sa fraction. */
function summaryQuantities(summary: Summary, exact: ExactSummary | null): AnswerQuantity[] {
	const ids = [
		['mean', 'Moyenne'],
		['median', 'Médiane'],
		['q1', 'Q1'],
		['q3', 'Q3'],
		['iqr', 'Écart interquartile'],
		['d1', 'D1'],
		['d9', 'D9'],
		['min', 'Minimum'],
		['max', 'Maximum'],
		['range', 'Étendue'],
		['variance', 'Variance'],
		['deviation', 'Écart type']
	] as const;
	return [
		countQuantity('count', 'Effectif', summary.count, exact?.count),
		...ids.map(([id, label]) => statQuantity(id, label, summary[id], exact?.[id]))
	];
}

/**
 * Le tableau de `.stats` (PR C8a bis) : les lignes de `describe` (triées, valeurs
 * égales réunies), et leurs fractions — même tri, même regroupement. La fréquence
 * s'écrit en pourcentage à deux décimales (`33.33 %`), sa fraction est la proportion.
 */
function frequencyRowQuantities(
	rows: readonly FrequencyRow[],
	exact: ExactSummary | null
): FrequencyRowQuantities[] {
	return rows.map((row, index) => {
		const fractions = exact?.rows[index];
		const percent = formatApproxValue(row.frequency * 100, 'internal');
		const frequency = keptFraction(fractions?.frequency, row.frequency);
		return {
			value: statQuantity('value', 'Valeur', row.value, fractions?.value),
			count: countQuantity('count', 'Effectif', row.count, fractions?.count),
			frequency: {
				id: 'frequency',
				label: 'Fréquence',
				value: frequency === null ? row.frequency : frequency.toNumber(),
				text: `${percent.slice(2)} %`,
				exact: percent.startsWith('='),
				...(frequency !== null && { fraction: frequency.toString() })
			},
			cumulativeCount: countQuantity(
				'cumulativeCount',
				'Effectif cumulé',
				row.cumulativeCount,
				fractions?.cumulativeCount
			)
		};
	});
}

/** Ce que rend un ajustement : ses lignes, son LaTeX, ses grandeurs et ses prévisions rangées. */
interface LinregLines {
	lines: string[];
	latex: string;
	quantities: AnswerQuantity[];
	predictions: AnswerPrediction[];
}

/**
 * Une prévision de `.ajustement`, rangée (V188) : la valeur prévue en grandeur
 * (`predictedY` « y pour x = 8 », `predictedX` « x pour y = 40 ») par `quantity`,
 * qui l'écrit comme les autres grandeurs de l'ajustement ; sans valeur, la phrase seule.
 */
function answerPrediction(
	outcome: PredictionOutcome,
	quantity: (id: string, label: string, value: Fraction | number) => AnswerQuantity | null
): AnswerPrediction {
	const { axis, value: given } = outcome.prediction;
	const other = axis === 'x' ? 'y' : 'x';
	const id = axis === 'x' ? 'predictedY' : 'predictedX';
	return {
		axis,
		given,
		interpolation: outcome.interpolation,
		sentence: outcome.line,
		result:
			outcome.value === null
				? null
				: quantity(id, `${other} pour ${axis} = ${given}`, outcome.value)
	};
}

/** Un côté de `.stats` : ses nombres, et leurs fractions si toutes en ont une (PR C8a bis). */
interface StatsNumbers {
	readonly numbers: number[];
	readonly exact: Fraction[] | null;
}

/**
 * Numbers of one side of a `.stats` argument, or null if a token is not a plain
 * number. With `decimalComma` (a `;` somewhere in the argument) the comma is
 * DECIMAL — the atelier's convention, `12,5 ; 3`; otherwise the legacy
 * comma-separated form (`12,15,9`).
 *
 * ⚠️ Strict on purpose: `parseFloat` read `1.2,3` as 1.2, `3abc` as 3, and
 * `12 15 9` as 12 — wrong statistics, displayed as a success.
 */
function parseStatsNumbers(part: string, decimalComma: boolean): StatsNumbers | null {
	const tokens = (decimalComma ? part.split(';') : part.split(','))
		.map((s) => s.trim())
		.filter((s) => s.length > 0);
	// Une fraction, écrite par la valeur d'un nom (`a` vaut 1/3) ou tapée (PR C8a bis) :
	// seulement à la forme « ; », lue par `seriesItemValue` qui borne son dénominateur ;
	// l'ancienne forme à virgules ne lit que des décimaux (revue de C8a bis)
	const plain = decimalComma ? /^-?\d+(?:\.\d+)?$|^-?\d+\/\d+$/ : /^-?\d+(?:\.\d+)?$/;
	if (!tokens.every((token) => plain.test(token))) return null;
	const exact = tokens.map((token) => Fraction.parse(token));
	// `1/0`, ou une fraction trop longue : pas un nombre lu, le refus d'avant
	if (tokens.some((token, index) => token.includes('/') && exact[index] === null)) return null;
	return {
		numbers: tokens.map((token, index) => exact[index]?.toNumber() ?? Number(token)),
		exact: exact.every((fraction) => fraction !== null) ? (exact as Fraction[]) : null
	};
}

/** A coefficient of `.ajustement` for its LaTeX: rounded once, dot, ASCII minus. */
function linregLatexNumber(value: Fraction): string {
	const { digits, exact } = roundFraction(value, LINREG_PLACES);
	return exact && digits.includes('.') ? digits.replace(/\.?0+$/, '') : digits;
}

/**
 * LaTeX of the fitted line, `y = 0.9x + 0.3`, `z = 0.401x + 0.723` — the form
 * `.linreg` always gave (`y = 2x + 0` included), coefficients now rounded to
 * the thousandth like the text.
 */
function linregLatex(left: string, term: string, slope: Fraction, intercept: Fraction): string {
	const b = linregLatexNumber(intercept);
	const sign = b.startsWith('-') ? '-' : '+';
	return `${left} = ${linregLatexNumber(slope)}${term} ${sign} ${b.replace(/^-/, '')}`;
}

/**
 * Lire l'argument de `.ajustement` (décision de David, 2026-10-08) :
 * `X1 ; X2 … : Y1 ; Y2 … en x = 8` — la virgule est DÉCIMALE, les valeurs se
 * séparent par « ; », les prévisions suivent `en` (ou `pour`), un changement
 * de variable (`z = ln(y)`) se range parmi les « ; » de Y.
 *
 * L'ancienne écriture (`1,2,3 : 4,5,6 ; x = 8`) reste acceptée tant qu'aucune
 * valeur n'est décimale : sinon on ne devine pas, on propose la nouvelle.
 */
function readLinregArguments(
	args: string
):
	{ ok: true; xRaw: string[]; yRaw: string[]; options: string[] } | { ok: false; message: string } {
	const colon = args.indexOf(':');
	const xPart = args.slice(0, colon).trim();
	const rest = args.slice(colon + 1);
	const items = (text: string) =>
		text
			.split(';')
			.map((item) => item.trim())
			.filter((item) => item.length > 0);

	// Ancienne écriture : des virgules entre les X, aucun point-virgule
	if (!xPart.includes(';') && xPart.includes(',')) {
		const [yPart, ...optionTexts] = rest.split(';').map((item) => item.trim());
		const split = (text: string) =>
			text
				.split(',')
				.map((item) => item.trim())
				.filter((item) => item.length > 0);
		const xRaw = split(xPart);
		const yRaw = split(yPart);
		if ([...xRaw, ...yRaw].some((value) => /[.]/.test(value))) {
			const options = optionTexts.filter((option) => option.length > 0);
			const prediction = options.find((option) => /^[xy]\s*=/i.test(option));
			const others = options.filter((option) => option !== prediction);
			const written = (values: string[]) => values.map((v) => v.replace('.', ',')).join(' ; ');
			const proposal =
				`.ajustement ${written(xRaw)} : ${written(yRaw)}` +
				others.map((option) => ` ; ${option}`).join('') +
				(prediction === undefined ? '' : ` en ${prediction}`);
			return {
				ok: false,
				message: `La virgule est décimale : sépare les valeurs par « ; ». ${proposal}`
			};
		}
		return { ok: true, xRaw, yRaw, options: optionTexts.filter((option) => option.length > 0) };
	}

	// Nouvelle écriture : les prévisions après le premier `en` / `pour`
	const keyword = /\s(?:en|pour)\s/i.exec(` ${rest} `);
	const data = keyword === null ? rest : ` ${rest} `.slice(0, keyword.index);
	const predictions =
		keyword === null
			? []
			: ` ${rest} `
					.slice(keyword.index)
					.split(/;|\s(?:en|pour)\s/i)
					.map((item) => item.trim())
					.filter((item) => item.length > 0);
	const yItems = items(data);
	// `z = ln(y)` parmi les Y : un changement de variable, pas une valeur
	const yRaw = yItems.filter((item) => !item.includes('='));
	const options = [...yItems.filter((item) => item.includes('=')), ...predictions];
	return { ok: true, xRaw: items(xPart), yRaw, options };
}
