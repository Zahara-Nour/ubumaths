/**
 * Atelier — la saisie de la vue Calcul
 *
 * Un seul champ, comme dans `/cas` : ce que l'élève tape est une **définition**
 * (elle crée ou met à jour un objet), un **calcul** (il produit une ligne
 * d'historique), ou une **commande** (elle commence par un point).
 *
 * Spécification : `docs/archive/wip/atelier-vue-calcul-phase0.md` §2 et §4.
 *
 * @module atelier/calcul
 */

import type { Atelier, Created, Refused } from './atelier.svelte';
import type { AtelierObject, ObjectKind } from './types';
import { dependsOnMessage, isList, isQualitative, parametersOf } from './types';
import type { MathNode } from '#lib/mathAST/types.ts';
import type { Provenance } from './parse';
import { RELATION_UNDECIDABLE, WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import { displayUnitsInLatex } from '#lib/mathAST/units/display.ts';
import { getVariables, substitute } from '#lib/mathAST/eval/substitute.ts';
import { opposite, variable } from '#lib/mathAST/factory.ts';
import { numericNode } from '#lib/mathAST/common/numeric.ts';
import {
	citedReciprocalInterval,
	citesReciprocal,
	reciprocalDefinitionRefusal,
	reciprocalRefusalIn,
	withReciprocalNotation
} from './reciprocal';
import { reciprocalCommand, reciprocalResult } from './reciprocal-command';
import {
	validateName,
	nameRejectionMessage,
	nextName,
	derivativeOf,
	displayName,
	reciprocalOf
} from './names';
import {
	astOf,
	parseDefinition,
	pointCoordinatesOf,
	readingMode,
	readNumber,
	readListValue,
	referencesOf,
	variablesOf,
	individualEntries,
	latexUnitsWithPi,
	mixedNotationMessage,
	withLatexFunctionNames
} from './parse';
import {
	INTERNAL_LETTER,
	internalDefinition,
	letterRejection,
	renameVariable,
	typedLetterOf
} from './letter';
import {
	calculationContextOf,
	expressionOf,
	expandInput,
	expandCommandArgument,
	firstTermValue,
	substitutedAstOf,
	termsOf,
	exactTermOf,
	termBeyondFloatOf
} from './engine';
import {
	piecewiseCitedIn,
	piecewiseCommandMessage,
	piecewiseCommandRefusal,
	pendingPiecewiseRefusal
} from './piecewise-refusals';
import { piecewiseEquationOf, solvePiecewiseEquation } from './piecewise-solve';
import {
	chosenDomainAnswer,
	citedIntervalDomain,
	composedMessage,
	intervalDomainOf,
	intervalText,
	ONLY_FUNCTIONS,
	outsideIntervalMessage,
	outsideIntervalRefusal,
	segmentOutsideRefusal,
	splitInterval,
	valueOutsideRefusal
} from './interval';
import { containsValue, intersect, isEmpty } from '#lib/mathAST/domain/algebra.ts';
import { formatInterval } from '#lib/mathAST/domain/format.ts';
import type { Domain } from '#lib/mathAST/domain/types.ts';
import { parseStudentDomain } from '#lib/mathAST/domain/validation/parse-student-domain.ts';
import { UNREADABLE_STUDY_DOMAIN } from '#lib/mathAST/domain/study.ts';
import { MAX_SEQUENCE_TERMS } from '#lib/grapheur/sequence.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import {
	approximateDigitsOf,
	approximationNode,
	isFloatWriting
} from '#lib/mathAST/cli/approximation.ts';
import { simplify } from '#lib/mathAST/simplify/simplify.ts';
import { getPolynomialDegree } from '#lib/mathAST/analysis/expression-classify.ts';
import { findNodes, mapNode } from '#lib/mathAST/transforms.ts';
import { parse as parseUnit } from '#lib/mathAST/units/parser.ts';
import {
	resolveCommand,
	suggestFor,
	commandCatalog,
	ATELIER_ONLY_COMMANDS,
	plain
} from './commands';
import { renderResult } from './render';
import {
	POINT_TWO,
	POINT_UNIT,
	citesXOrY,
	figureCitedMessage,
	hasRelation,
	looksLikePoint,
	splitCoordinates
} from './geometry';
import { DEV_HELP_ARGUMENT, studentHelpText } from './help';
import { frequencyCommand, samplesCommand, simulateCommand } from './simulate';
import { tabulateCommand } from './tabulate';
import { surveyCommand } from './survey';
import { gridFunctionCalledIn, gridFunctionInCalcul } from './grid-functions';
import {
	citesMeasure,
	measureCallNames,
	measuredText,
	pairNames,
	withoutMeasureCalls
} from './measures';
import { evaluate } from '#lib/mathAST/eval/index.ts';
import { format as formatUnit } from '#lib/mathAST/units/index.ts';
import {
	bareLineShortcut,
	constructionWordIn,
	laterWordIn,
	laterWordMessage,
	readConstruction,
	type ReadOutcome
} from './construction-read';
import { objectKindOf, partsOf, specOfCall } from './construction-spec';
import {
	circleEquation,
	approximatePoint,
	constructionFromText,
	constructionLatex,
	constructionOf,
	isConstruction,
	kindsOf,
	lineEquation,
	nodeOf,
	plainLatex,
	segmentLength,
	type BuiltOutcome
} from './construction';
import {
	ANGLE_POWER_MESSAGE,
	DEGREE_POWER,
	PI_IN_LETTERS,
	PI_IN_LETTERS_MESSAGE,
	withPiCommand
} from '#lib/mathAST/cli/core/typed-line.ts';
import { crossCommand } from './cross';
import { compareCommand } from './compare';
import { binomialCommand } from './binomial';
import {
	exponentialCommand,
	geometricCommand,
	lawEvent,
	normalCommand,
	typedLawRefusal,
	uniformCommand
} from './law-commands';
import { filterCommand } from './filter';
import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { solveSteps, type SolvedSteps } from './solve-steps';
import { readNaturalQuantities, singleLetterHint, type NaturalReading } from './natural-quantities';
import {
	degreeSignWritten,
	strayDegreeRefusal,
	withDegreeUnits
} from '#lib/mathAST/cli/core/degrees.ts';
import {
	isFirstIndex,
	readFirstTermClause,
	readTermLine,
	recurrenceInCommandMessage,
	splitFirstTerm,
	withCallNotation
} from '#lib/mathAST/cli/core/session-sequences.ts';
import {
	RANK,
	rankSetting,
	rankSubscriptsAsCalls,
	sequencesCalledAtRank,
	solveOnRanks
} from '#lib/mathAST/cli/core/integer-ranks.ts';
import { sequenceNamed, sequenceVariations } from '#lib/mathAST/cli/core/sequence-variations.ts';
import { redefinitionNote, type WrittenFunction } from '#lib/mathAST/cli/core/redefinition-note.ts';
import { radiansInLatex, radiansInText } from './angle-radians';
import { quantityProblem } from '#lib/mathAST/cli/quantities.ts';
import {
	EQUATION_UNSOLVED,
	INEQUALITY_UNSOLVED,
	PARAMETER_DEPENDS
} from '#lib/mathAST/cli/commands/solve.command.ts';
import { VALUE_FORBIDDEN, typedValueLatex } from '#lib/mathAST/cli/commands/eval.command.ts';
import { isBoolean, isNumber, isOpposite, isRelation, isUnit } from '#lib/mathAST/guards.ts';
import { deriveSteps } from './derive-steps';
import { variationsRendering } from './variations-steps';
import { simplifySteps } from './simplify-steps';
import { factorSteps } from './factor-steps';
import { writtenKeepingDomain } from '#lib/mathAST/pedagogical-simplify/keep-domain.ts';
import { guardedAnswer, literalGuarded, type DomainFacts } from './domain-guard';
import {
	conditionsLeft,
	hypothesisVerdict,
	readHypotheses,
	simplifyFurtherNote,
	splitHypotheses,
	type Hypotheses,
	type HypothesesReading,
	type HypothesisSplit
} from '#lib/mathAST/hypotheses/index.ts';
import {
	answerForConditions,
	restrictionSuffix,
	type UnderCondition
} from '#lib/mathAST/pedagogical-simplify/under-condition.ts';
import type { DomainMode } from './domain-mode';
import { expandExpression, type ExpandMode } from './expand';
import { integrateRefusalSteps, integrateSteps } from './integrate-steps';
import { typedAngleWriting } from './steps-angles';
import { calculationSteps, evaluateSteps } from './evaluate-steps';
import { domainLine } from './domain-steps';
import { limitCommand } from './limit';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import {
	DEFAULT_VARIABLE,
	bareFunctionRefusal,
	guessedVariable,
	isKeywordCommand,
	readCommandArguments,
	writeCommandArguments,
	type CommandArguments
} from '#lib/mathAST/cli/core/variable-argument.ts';
import { parse as parseCommandExpression } from '#lib/mathAST/cli/core/pipeline.ts';
import {
	findUnknownFunctionCall,
	unknownFunctionMessage
} from '#lib/mathAST/parser/custom/tokenizer.ts';
import type { VariationTableNode } from '#lib/ubumark/types/variation-table.ts';
import {
	decimalCommaDeep,
	decimalCommaInput,
	decimalCommaLatex,
	decimalCommaProse,
	decimalCommaStep,
	decimalCommaText,
	commaRefusal,
	coupleOrSetRefusal
} from '#lib/mathAST/cli/core/decimal-comma.ts';
import { readTypedPart } from '#lib/mathAST/cli/core/door.ts';
import {
	namedDerivative,
	namesTheFunction,
	typedFunctionName
} from '#lib/mathAST/cli/core/derivative-name.ts';
import type { DerivativeName } from '#lib/mathAST/cli/core/derivative-name.ts';
import { listCitedMessage } from './list-cited';
import { cellCitedIn, cellInCalculMessage } from './grid';
import { functionsListing, valuesListing } from './listing';
import { commonRows, droppedNote, noCommonRowsMessage, valuesOn } from './pairs';
import { groupNumberText } from '#lib/mathAST/digit-grouping.ts';

// =============================================================================
// Types
// =============================================================================

/** Ce sur quoi la vue Calcul travaille : l'atelier, et le moteur qui le reflète. */
export interface CalcSession {
	readonly atelier: Atelier;
	readonly engine: WebReplEngine;
	/**
	 * La graine d'une simulation (Q76) : une nouvelle à chaque fois, affichée.
	 * Injectée par les tests pour vérifier une simulation au chiffre près.
	 */
	readonly seed?: () => number;
}

/**
 * L'autre écriture d'une réponse, montrée par le bouton de la ligne : la
 * valeur approchée d'un résultat exact, ou l'exacte d'un calcul fait en mode
 * décimal (phase 0 `atelier-cas-phase0.md`, PR 2). Affichage seul : ni l'export,
 * ni le rejeu, ni « Garder » ne la lisent.
 */
export interface Alternative {
	/** Ce que dit le bouton : ce qu'il va montrer (« Valeur approchée », « Simplifier pour x ≠ 0 »). */
	readonly label: string;
	/** Ce qu'il dit une fois basculé ; absent : l'autre valeur (« Valeur exacte »). */
	readonly back?: string;
	readonly latex: string;
	/** Les étapes de l'autre écriture, montrées à la place de celles de la ligne. */
	readonly steps?: readonly RenderedStep[];
	readonly summary?: readonly RenderedStep[];
	/** Une simplification qui change le domaine (tidy-conditions) : sa réponse et ses conditions. */
	readonly domain?: DomainFacts;
	/**
	 * La phrase de la note que l'autre écriture rend caduque, retirée quand elle
	 * est montrée : « On peut simplifier davantage pour x ≠ −1… » ne se lit plus
	 * sous `x − 1, pour x ≠ −1` (E9 du chantier ecarts-verifs).
	 */
	readonly outdatedNote?: string;
}

/** Ce qu'une saisie a produit. */
export type CalcResult =
	| { readonly kind: 'vide' }
	| {
			readonly kind: 'definition';
			readonly name: string;
			readonly object: AtelierObject;
			/** Une aide sur l'écriture (`5 m` avec une valeur `m`, lot C des grandeurs) */
			readonly note?: string;
	  }
	| {
			readonly kind: 'calcul';
			readonly input: string;
			readonly output: string;
			readonly latex?: string;
			/**
			 * L'arbre du RÉSULTAT — le seul support sûr pour « Garder ».
			 *
			 * Sans lui il faudrait relire la sortie texte, ce que `render.ts`
			 * interdit, mesures à l'appui.
			 */
			readonly ast?: MathNode;
			readonly alternative?: Alternative;
			/** Une aide sur l'écriture (`5km` collé, lot C des grandeurs) */
			readonly note?: string;
			/**
			 * Une construction tapée seule (`(AB)`, géométrie lot 2, L2) : ce que
			 * « Garder » crée — la définition TELLE QU'ÉCRITE, pas le résultat.
			 */
			readonly construction?: {
				readonly kind: 'point' | 'curve';
				readonly definition: string;
				readonly provenance: Provenance;
			};
			/**
			 * Une ligne qui mesure (`AE`, `aire(A, B, C)`, lot 2, L4) : « Garder » crée une
			 * VALEUR de cette définition, qui suit ses points (décision de David, 2026-10-18).
			 */
			readonly measure?: { readonly definition: string; readonly provenance: Provenance };
			/**
			 * Les opérations d'un calcul sans lettre (`2+3*4`), sous « Comment ? » ;
			 * absentes quand il n'y a rien à montrer (`calculationSteps`).
			 */
			readonly steps?: readonly RenderedStep[];
	  }
	| {
			readonly kind: 'commande';
			readonly input: string;
			readonly output: string;
			readonly latex?: string;
			/**
			 * Les étapes pédagogiques, quand `pedagogical-solve` sait les
			 * produire. Absentes = repli : la ligne garde la sortie du moteur.
			 */
			readonly steps?: readonly RenderedStep[];
			/**
			 * Les mêmes étapes en version résumée (interrupteur « Résumé /
			 * Détaillé »). Absente quand elle ne dit rien de moins, et pour
			 * `.variations`, qui a sa propre rédaction.
			 */
			readonly summary?: readonly RenderedStep[];
			/** Le graphique d'une simulation, dessiné sous la ligne (Q80) */
			readonly chart?: StatChartScene;
			/** Le tableau de variations de `.variations`, quand il se dessine */
			readonly table?: VariationTableNode;
			/**
			 * Une indication affichée AVEC la réponse, qu'elle soit en
			 * mathématiques ou en texte : `.dériver t^2` calcule en x et le dit
			 * (« Calcul par rapport à x… », décision de David, 2026-10-06).
			 */
			readonly note?: string;
			/** Les solutions de `.résoudre` en valeurs approchées */
			readonly alternative?: Alternative;
			/**
			 * `.dériver` : la restriction de f que l'écriture de f′ a effacée, dite
			 * dans `latex` (« , pour x > 0 ») — ce que `avec` / `dans` peuvent ôter
			 */
			readonly restriction?: UnderCondition;
	  }
	| {
			readonly kind: 'refus';
			readonly message: string;
			/** Le message cite des formules en `$…$`, composées par la vue (`.réciproque`) */
			readonly formulas?: true;
			/** Une indication montrée avec le refus (`.résoudre 2t+1<5` : « écris « ; t » ») */
			readonly note?: string;
			/**
			 * Les étapes qui expliquent le refus, sous « Comment ? ». Seulement
			 * `.intégrer` avec un pôle dans [a ; b], quand les étapes concordent
			 * (`integrateRefusalSteps`) ; absentes pour tout autre refus.
			 */
			readonly steps?: readonly RenderedStep[];
			/** Les mêmes étapes en version résumée, comme pour une commande */
			readonly summary?: readonly RenderedStep[];
	  };

/** Ce qu'une action attachée à un objet a produit. */
export type ActionOutcome =
	| {
			readonly ok: true;
			readonly output: string;
			readonly latex?: string;
			/**
			 * Les étapes pédagogiques, quand l'action sait les produire.
			 *
			 * Absentes = repli : la ligne garde la sortie du moteur.
			 */
			readonly steps?: readonly RenderedStep[];
			/** Les mêmes étapes en version résumée, comme `CalcResult` (commande) */
			readonly summary?: readonly RenderedStep[];
			/**
			 * Le tableau de variations, quand l'action en produit un.
			 *
			 * Absent = repli : la ligne garde le bloc texte du moteur.
			 */
			readonly table?: VariationTableNode;
			/** Les solutions de « Résoudre » en valeurs approchées, comme `.résoudre` */
			readonly alternative?: Alternative;
	  }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

/**
 * `f(x) = …`, `u(n) = …` ou `a = …`, mais jamais `3 = 3`.
 *
 * Le membre gauche doit avoir la forme d'un nom d'objet : sinon c'est un test
 * d'égalité, que le moteur sait déjà traiter (§2 L1).
 */
/**
 * Les commandes qui lisent des SÉRIES (`.stats 12 ; 15 ; 9`) : les seules où
 * proposer `12 ; 15 ; 9` à la place de `12,15,9` donne une saisie qui passe.
 */
const SERIES_COMMANDS: ReadonlySet<string> = new Set(['stats', 'linreg']);

/** Ce qu'on répond quand le moteur n'a pas su lire une commande, et ne l'a pas dit. */
const UNREADABLE_COMMAND =
	'Je n’ai pas su lire cette expression : vérifie les parenthèses et les signes.';

/** Codes d'erreur du moteur dont le message s'adresse à l'élève, en français. */
const STUDENT_FACING_ERRORS: ReadonlySet<string> = new Set([
	'AMBIGUOUS_VARIABLE',
	'BARE_FUNCTION',
	'TAYLOR_ORDER',
	'NOT_DIFFERENTIABLE',
	// `.intégrer 1/x -1 1` : « L'intégrale diverge ou n'est pas définie… »
	'INTEGRAL_UNDEFINED',
	// Les mots-clés (`de … à`, `en`, `ordre`…) mal écrits : la forme attendue
	'COMMAND_SYNTAX',
	// `.domaine sqrt(sin(x))` : le domaine n'a pas pu être établi (#963)
	'DOMAIN_UNRESOLVED',
	// `.variations 1/((x−1)cos x)` : valeurs interdites en plusieurs familles (ADR 0047)
	'VARIATIONS_UNSUPPORTED',
	// `5[m]+3[s]`, `.convertir kg` après une longueur (phase 0 grandeurs, lot A)
	'QUANTITY_ERROR',
	// `.évaluer \frac{x+1}{x-1} en x=1` : « $x = 1$ est une valeur interdite… »
	VALUE_FORBIDDEN,
	// `2 \approx 2` : « Relation « ≈ » non évaluable… » (décision C du lot 2)
	RELATION_UNDECIDABLE
]);

// `PI_IN_LETTERS` : la règle, partagée avec la grille et le registre, vit dans
// `mathAST/cli/core/typed-line.ts`

/** Un comparateur d'événement : `⩽ ⩾ ≤ ≥ < > =`, `<=`, `>=`, `\leqslant`, `\leq`… */
const EVENT_COMPARATOR = String.raw`(?:<=|>=|[⩽⩾≤≥<>=]|\\(?:leqslant|geqslant|leq|geq|le|ge|lt|gt))`;

/**
 * La probabilité d'un événement tapée seule : `P(X ⩽ 3)`, `P(2 ⩽ X ⩽ 5)`,
 * `P(X\leqslant 3)`, `P(|Y| ⩽ 1,96)` — et aussi `P(x ⩽ 3)` ou `P(2X ⩽ 3)`,
 * que `lawEvent` refuse en français (avant : « … écrit après un facteur »).
 * Une comparaison DANS les parenthèses de `P(…)` : `P(x)<3` n'en est pas une.
 */
const EVENT_PROBABILITY = new RegExp(
	String.raw`^P\s*(?:\\left)?\((?=[^()]*${EVENT_COMPARATOR})[^()]*\)\s*$`
);

/**
 * L'atelier RETIENT la loi d'une variable aléatoire (décision de David,
 * 2026-10-09) : `P(X ⩽ 3)` tapé seul se calcule sur la loi posée par
 * `.binomiale X 10 0,3` (`lawEvent`). Avant, un refus renvoyait à la ligne de
 * la loi ; sans lui, `P(X ⩽ 3)` répondait « Nombre « 3 » écrit après un
 * facteur… » et `P(X\leqslant 3)` se recopiait tel quel.
 */
function eventProbability(atelier: Atelier, input: string): CalcResult {
	const outcome = lawEvent(atelier, input);
	return outcome.ok
		? { kind: 'commande', input, output: outcome.text }
		: { kind: 'refus', message: outcome.message };
}

const DEFINITION = /^\s*([A-Za-z](?:_\d+)?)\s*(?:\(\s*([A-Za-z])\s*\))?\s*=\s*(.+)$/s;

/**
 * Ce que la ligne de Calcul ajoute après « Dériver » : rien (`null`) si la
 * carte `f′` vient d'être créée, « existe déjà » (§2 L1), ou pourquoi elle ne
 * l'a pas été (E3). Partagé par le bouton et `.dériver`, qui doivent dire la
 * même chose.
 *
 * ⚠️ Elle va dans la `note` de la ligne, jamais au bout de son texte : la vue
 * n'affiche pas le texte d'une ligne dont la réponse se compose en
 * mathématiques — collée au texte, elle était invisible.
 */
export function derivativeNote(result: Created | Refused | null): string | null {
	if (result === null) return null;
	if (!result.ok) return result.message;
	return result.existed ? `${displayName(result.object.name)} existe déjà` : null;
}

/** Les notes d'une ligne réunies en une, ou `{}` s'il n'y en a aucune. */
function notesOf(...notes: readonly (string | null)[]): { note?: string } {
	const present = notes.filter((note): note is string => note !== null);
	return present.length === 0 ? {} : { note: present.join(' ') };
}

/** `u(n+1) = …` : la définition d'une suite récurrente (décision S3). */
const RECURRENCE_DEFINITION = /^\s*([A-Za-z](?:_\d+)?)\s*\(\s*n\s*\+\s*1\s*\)\s*=(?!=)\s*(.+)$/s;

/**
 * `u(5)`, `2u(3)` : un nom suivi d'une parenthèse. ⚠️ Pas de `\b` devant : il ne
 * coupe pas entre `2` et `u`, et `2u(3)` repartait en erreur anglaise (revue
 * du lot 5a, C2). L'argument est lu à part : un rang non entier se refuse.
 */
const TERM = /(?<![A-Za-z_])([A-Za-z](?:_\d+)?)\(([^()]*)\)/g;

/**
 * Remplacer, dans ce que l'élève tape, chaque terme d'une RÉCURRENCE (`u(5)`)
 * par sa valeur. Les suites explicites et les fonctions sont laissées au moteur.
 *
 * Un rang avant le premier est refusé en français, pas d'erreur du moteur.
 */
function recurrenceTermsIn(
	atelier: Atelier,
	input: string
):
	| { ok: true; text: string; approximate: boolean; scientific: MathNode | null }
	| { ok: false; message: string } {
	let failure: string | null = null;
	let approximate = false;
	let scientific: MathNode | null = null;
	const text = input.replace(TERM, (whole, name: string, rank: string) => {
		const object = atelier.get(name);
		if (failure !== null || object?.kind !== 'sequence' || object.mode !== 'recurrence')
			return whole;
		if (!/^\s*\d+\s*$/.test(rank)) {
			failure = `Le rang de ${name} doit être un entier positif : ${name}(5), pas ${name}(${rank.trim()}).`;
			return whole;
		}
		const n = Number(rank);
		if (n < object.firstIndex) {
			failure = `${name}(${n}) n'existe pas : la suite commence au rang ${object.firstIndex}.`;
			return whole;
		}
		// C3 : « trop loin » et « diverge » ne se confondent pas
		if (n - object.firstIndex >= MAX_SEQUENCE_TERMS) {
			failure = `${name}(${n}) : le calcul est limité aux ${MAX_SEQUENCE_TERMS} premiers termes.`;
			return whole;
		}
		const terms = termsOf(atelier.memory, name, n);
		if (!terms.ok) {
			failure = terms.message;
			return whole;
		}
		// V159 : la valeur exacte tant qu'elle s'écrit (`1/9`, pas 0,111111111111111)
		const exact = exactTermOf(atelier.memory, name, n);
		if (exact !== null) return `(${toCustom(exact)})`;
		approximate = true;
		const term = terms.terms.find((t) => t.n === n);
		if (term === undefined) {
			// V160 : trop grand pour un flottant — la valeur approchée du terme exact,
			// ou un refus qui le dit ; plus jamais « la suite diverge »
			const large = termBeyondFloatOf(atelier.memory, name, n, terms.terms.at(-1));
			if (!large.ok) {
				failure = large.message;
				return whole;
			}
			scientific = large.node;
			return `(${toCustom(large.node)})`;
		}
		// 15 chiffres : au-delà, la dérive du flottant passait pour un entier exact
		return `(${Number(term.value.toPrecision(15))})`;
	});
	if (failure !== null) return { ok: false, message: failure };
	// Le terme tapé seul (`u(12)`), ou son opposé (`-u(12)`), se montre tel quel :
	// `≈ 1,04438888141315 × 10^1233`, comme au registre
	const alone = /^\s*(-?)\s*[A-Za-z](?:_\d+)?\s*\([^()]*\)\s*$/.exec(input);
	const shown =
		scientific === null || alone === null
			? null
			: alone[1] === '-'
				? opposite(scientific)
				: scientific;
	return { ok: true, text, approximate, scientific: shown };
}

/**
 * `u(0) = 3`, `u_1 = 5` tapé seul quand u est une RÉCURRENCE : son premier terme,
 * au rang 0 ou 1 — la calculatrice n'a pas de carte, l'Atelier lit la même ligne
 * (phase 0 des suites au registre, question 1). `null` pour toute autre ligne :
 * un autre rang, une suite explicite, restent des tests d'égalité.
 */
function recurrenceFirstTerm(session: CalcSession, input: string): CalcResult | null {
	const term = readTermLine(input.trim());
	if (term === null || !isFirstIndex(term.index)) return null;
	const object = session.atelier.get(term.name);
	if (object?.kind !== 'sequence' || object.mode !== 'recurrence') return null;
	const value = firstTermValue(session.atelier.memory, term.termText.trim());
	if (typeof value === 'string') return { kind: 'refus', message: value };
	const set = session.atelier.setSequence(term.name, {
		firstIndex: term.index,
		firstTerm: term.termText.trim()
	});
	if (!set.ok) return { kind: 'refus', message: set.message };
	const updated = session.atelier.get(term.name) ?? object;
	return { kind: 'definition', name: term.name, object: updated };
}

/**
 * `u_3`, `u_{12}` : le nom d'une suite ou d'une fonction de l'atelier, suivi d'un
 * indice entier. Pas après une lettre ni une barre oblique (`\mu_3`, `ab_3`), ni
 * devant une parenthèse (`u_3(2)` appelle la fonction `u_3`).
 */
const INDEXED_TERM =
	/(?<![A-Za-z_\\])([A-Za-z])_(?:(\d+)|\{\s*(\d+)\s*\})(?![\d'’]|\s*(?:\(|\\left))/g;

/**
 * Chaque terme `u_3` d'une suite (ou d'une fonction) de l'atelier récrit en
 * appel `u(3)` : le sens qu'il a dans une définition (`subscriptsAsCalls`,
 * `engine.ts`). Laissés tels quels : `u_n` (la notation), et `u_3` quand un
 * objet `u_3` existe ou que `u` n'est ni une suite ni une fonction.
 */
function indexedTermsAsCalls(atelier: Atelier, input: string): string {
	return input.replace(
		INDEXED_TERM,
		(whole, base: string, plain: string | undefined, braced: string | undefined) => {
			const term = indexedTermOf(atelier, `${base}_${plain ?? braced}`);
			return term === null ? whole : `${term.base}(${term.index})`;
		}
	);
}

/**
 * `u_3` est-il le terme d'une suite (ou une valeur d'une fonction) de l'atelier ?
 * Oui quand u est une suite ou une fonction et qu'aucun objet ne s'appelle `u_3`.
 */
function indexedTermOf(
	atelier: Atelier,
	name: string
): {
	readonly base: string;
	readonly index: string;
	readonly kind: 'sequence' | 'function';
} | null {
	const match = /^([A-Za-z])_(\d+)$/.exec(name);
	if (match === null || atelier.get(name) !== undefined) return null;
	const kind = atelier.get(match[1])?.kind;
	if (kind !== 'sequence' && kind !== 'function') return null;
	return { base: match[1], index: match[2], kind };
}

/**
 * Le texte d'un refus calculé sur la ligne récrite (`u(3)`), rendu à ce que
 * l'élève a tapé (`u_3`) : il ne doit pas lire une écriture qu'il n'a pas faite.
 */
function typedTermsIn(atelier: Atelier, typed: string, message: string): string {
	let out = message;
	for (const match of typed.matchAll(INDEXED_TERM)) {
		const [whole, base, plain, braced] = match;
		const term = indexedTermOf(atelier, `${base}_${plain ?? braced}`);
		if (term !== null) out = out.split(`${term.base}(${term.index})`).join(whole);
	}
	return out;
}

/**
 * Les termes `u_3` de l'argument d'une commande de CALCUL, récrits `u(3)` comme
 * sur une ligne de calcul. Pas ce qui NOMME une variable : après « ; »
 * (`.dériver x^2 ; t`) ni la valeur posée par `.évaluer … en u_3=3`.
 */
function indexedTermsInArgument(atelier: Atelier, command: string, argument: string): string {
	const semicolon = argument.indexOf(';');
	const evaluated = command === 'eval' ? argument.search(/\sen\s/) : -1;
	const cut = [semicolon, evaluated].filter((i) => i !== -1);
	const end = cut.length === 0 ? argument.length : Math.min(...cut);
	// `en x=u_3` : la VALEUR posée est un calcul, le nom posé (`u_3=`) non
	const tail = argument
		.slice(end)
		.replace(/=([^;=]*)/g, (_whole, value: string) => `=${indexedTermsAsCalls(atelier, value)}`);
	return indexedTermsAsCalls(atelier, argument.slice(0, end)) + tail;
}

/** Une « définition » de dérivée (`f'(x) = …`), refusée (§2 E1). */
const DERIVATIVE_DEFINITION = /^\s*([A-Za-z](?:_\d+)?'+)\s*(?:\(\s*[A-Za-z]\s*\))?\s*=(?!=)/;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Le type d'objet qu'annonce une définition.
 *
 * La FORME tranche quand elle le peut : `u(n) = …` est une suite, `f(x) = …`
 * une fonction. Sans paramètre, c'est le CONTENU qui décide — sans quoi
 * `g = f'` produisait une VALEUR nommée « f' », que l'atelier croyait saine et
 * à laquelle il proposait un curseur, comme à un nombre.
 */
function kindOf(parameter: string | undefined, body: string): ObjectKind {
	if (parameter === 'n') return 'sequence';
	if (parameter !== undefined) return 'function';
	if (isNumberList(body)) return 'list';

	const ast = astOf(body);
	if (ast === null) return 'value';
	// `x_1` est un nom, pas la variable x (`variablesOf`)
	const variables = variablesOf(ast, undefined);
	if (variables.has('x')) return 'function';
	// `f'` n'a pas de variable libre, mais désigne bien une fonction : c'est le
	// nœud lui-même qui le dit (`derivativeOrder`).
	if (/[A-Za-z](?:_\d+)?['’]/.test(body)) return 'function';
	return 'value';
}

/**
 * `L = sin; cos; ln` : un nom sans paramètre, puis des entrées séparées par
 * « ; » — la forme d'une liste, de nombres ou de mots. La carte n'y cherche
 * pas de fonction sans parenthèses (`parseDefinition` : une liste sort avant).
 */
function isSemicolonList(input: string): boolean {
	const definition = DEFINITION.exec(input);
	return definition !== null && definition[2] === undefined && definition[3].includes(';');
}

/**
 * `L = 1,5 ; 2 ; 3,5` : au moins deux nombres (ou fractions d'entiers), et
 * RIEN d'autre, séparés par « ; » (règle de #983 : la virgule entre deux
 * chiffres est décimale). Une seule valeur reste un nombre (`a = 1,5`), et un
 * membre de droite qui contient autre chose qu'un nombre n'est jamais une liste.
 */
function isNumberList(body: string): boolean {
	// Le découpage de la carte (`individualEntries`) : un « ; » final ne compte
	// pas, un trou (`1 ; ; 2`) ou un mot fait que ce n'est pas une liste
	const read = individualEntries(body, false);
	return 'entries' in read && read.entries.length >= 2;
}

/** Ce qu'on dit d'un objet existant, pour refuser d'en faire une liste. */
const KIND_WORDS: Readonly<Record<Exclude<ObjectKind, 'list'>, string>> = {
	value: 'un nombre : supprime-le',
	function: 'une fonction : supprime-la',
	sequence: 'une suite : supprime-la',
	point: 'un point : supprime-le',
	curve: 'une courbe : supprime-la'
};

/** Le type d'un objet, pour refuser de le changer (V62) : « « d » est déjà une valeur. » */
const KIND_NAMES: Readonly<Record<ObjectKind, string>> = {
	value: 'une valeur',
	function: 'une fonction',
	sequence: 'une suite',
	list: 'une liste',
	point: 'un point',
	curve: 'une courbe'
};

function kindKeptRefusal(name: string, kind: ObjectKind): CalcResult {
	return { kind: 'refus', message: `« ${name} » est déjà ${KIND_NAMES[kind]}.` };
}

// =============================================================================
// Géométrie (v2, lot 1) : points et courbes
// =============================================================================

/**
 * `d : y = 3x − 2` : un nom, « : » (`\colon` en LaTeX), puis le reste — qui
 * n'est une courbe que s'il porte une relation (`a : b` reste la division, C15).
 */
const CURVE_DEFINITION = /^\s*([A-Za-z](?:_\d+)?)\s*(?::|\\colon)\s*(.+)$/s;

/**
 * Créer — ou redéfinir — une courbe tapée dans Calcul (C1-C15), ou `null` si la
 * saisie n'en a pas la forme (elle suit alors le chemin d'un calcul).
 *
 * ⚠️ Un refus de forme (C8-C11) ne crée rien : l'élève corrige sa ligne.
 */
function defineCurve(
	session: CalcSession,
	input: string,
	provenance: Provenance
): CalcResult | null {
	const match = CURVE_DEFINITION.exec(input);
	if (match === null) return null;
	const [, name, typedBody] = match;
	const body = typedBody.trim();
	if (!hasRelation(body)) return null;
	const { atelier } = session;
	const existing = atelier.get(name);
	const cites = equationCitesXOrY(atelier, body);
	if (existing !== undefined && existing.kind !== 'curve') {
		// `a : b = 2` avec deux valeurs reste une comparaison (C15) ; `d : y = 3x`
		// sur une valeur d ne la change pas en courbe (C12, V62)
		return cites ? kindKeptRefusal(name, existing.kind) : null;
	}
	// `x : 2 = 4` : un nom réservé, sans x ni y — un calcul, comme avant la géométrie
	if (!cites && validateName(name, []) === 'reserved') return null;
	const rejection = validateName(
		name,
		atelier.names.filter((n) => n !== name)
	);
	if (rejection !== null) {
		return { kind: 'refus', message: nameRejectionMessage(rejection, name) };
	}
	// Une courbe ne se restreint pas (seule une fonction se définit sur un intervalle)
	if (splitInterval(body, readingMode(provenance)).written !== null) {
		return { kind: 'refus', message: ONLY_FUNCTIONS };
	}
	const read = parseDefinition('curve', body, provenance, atelier.functionNames);
	if (read.error !== undefined) return { kind: 'refus', message: read.error };
	const done =
		existing === undefined
			? atelier.create({ kind: 'curve', name, definition: body }, provenance)
			: atelier.update(name, body, provenance);
	if (!done.ok) return { kind: 'refus', message: done.message };
	return { kind: 'definition', name, object: atelier.get(name) ?? done.object };
}

/**
 * Le corps cite-t-il x ou y ? Lu sur l'ARBRE quand il se lit (`2xy`, `axy`),
 * sinon dans le texte (`y = 2x = 3`, que le parseur maison lit d'ailleurs).
 */
function equationCitesXOrY(atelier: Atelier, body: string): boolean {
	const ast = astOf(body, 'text', atelier.functionNames);
	if (ast === null) return citesXOrY(body);
	const variables = variablesOf(ast, atelier.functionNames);
	return variables.has('x') || variables.has('y');
}

/**
 * Créer — ou redéfinir — un point tapé dans Calcul : `A = (1 ; 2)` (G3, P1-P8).
 *
 * Les refus de forme (P6, P7) et l'unité (P8) ne créent rien ; une coordonnée
 * illisible crée le point en erreur, comme toute définition (§2 E1).
 */
function definePoint(
	session: CalcSession,
	name: string,
	typedBody: string,
	provenance: Provenance
): CalcResult {
	const { atelier } = session;
	const body = typedBody.trim();
	const existing = atelier.get(name);
	if (existing !== undefined && existing.kind !== 'point') {
		return kindKeptRefusal(name, existing.kind);
	}
	const split = splitCoordinates(body);
	if (!split.ok) {
		// P7 : trois nombres entre parenthèses, c'est peut-être une liste mal écrite
		const list = bracketedListRefusal(name, body);
		const message =
			split.message === POINT_TWO && list !== null ? `${POINT_TWO} ${list}` : split.message;
		return { kind: 'refus', message };
	}
	// Une coordonnée qui mesure le point lui-même (`A = (AM ; 0)`) : circulaire (revue de la PR 2)
	const selfMeasured = split.coordinates.some(
		(c) =>
			measureCallNames(c, provenance).includes(name) ||
			pairNames(c, provenance, (n) => n === name || atelier.get(n)?.kind === 'point').includes(name)
	);
	if (selfMeasured) {
		return {
			kind: 'refus',
			message: `« ${name} » ne peut pas se mesurer à partir de lui-même : une coordonnée de ${name} cite ${name}.`
		};
	}
	if (parseDefinition('point', body, provenance, atelier.functionNames).error === POINT_UNIT) {
		return { kind: 'refus', message: POINT_UNIT };
	}
	if (existing === undefined) {
		const rejection = validateName(name, atelier.names);
		if (rejection !== null) {
			return { kind: 'refus', message: nameRejectionMessage(rejection, name) };
		}
	}
	const done =
		existing === undefined
			? atelier.create({ kind: 'point', name, definition: body }, provenance)
			: atelier.update(name, body, provenance);
	if (!done.ok) return { kind: 'refus', message: done.message };
	return { kind: 'definition', name, object: atelier.get(name) ?? done.object };
}

/** `I = milieu(A, B)` : un nom, « = », puis la construction. */
// Tout mot avant « = » : un nom hors forme (`m2`) est refusé COMME nom, pas lu en calcul (revue)
const NAMED_CONSTRUCTION = /^\s*([A-Za-z][A-Za-z0-9_]*)\s*=(?!=)\s*([\s\S]+)$/;

/**
 * Une ligne de construction (géométrie, lot 2 : L2, L3) — nommée, elle crée ou
 * redéfinit l'objet ; tapée seule, c'est un calcul. `null` : ce n'en est pas
 * une, la ligne suit le chemin d'un calcul.
 */
function constructionLine(
	session: CalcSession,
	input: string,
	provenance: Provenance
): CalcResult | null {
	const { atelier } = session;
	const named = NAMED_CONSTRUCTION.exec(input);
	if (named !== null) {
		const [, name, body] = named;
		const read = readConstruction(body, provenance);
		if (read === null || !countsAsConstruction(atelier, read, body, name)) return null;
		return defineConstruction(session, name, body.trim(), provenance, read);
	}
	const read = readConstruction(input, provenance);
	if (read === null || !countsAsConstruction(atelier, read, input)) return null;
	return builtLine(session, null, constructionFromText(atelier.memory, input, provenance), {
		definition: input.trim(),
		provenance
	});
}

/**
 * Est-ce bien une construction ? Deux écritures ont un autre sens :
 * - `(ab)` est un PRODUIT, sauf entre deux points de l'atelier (L4 : la
 *   lecture ne change pas ailleurs) — ou pour redéfinir une construction ;
 * - une fonction de la grille (`médiane(L)`) a son propre refus.
 */
function countsAsConstruction(
	atelier: Atelier,
	read: ReadOutcome,
	text: string,
	target?: string
): boolean {
	if (gridFunctionCalledIn(text) !== null) return false;
	if (!read.ok) return true;
	const pair = bareLineShortcut(read.call);
	if (pair === null) return true;
	const existing = target === undefined ? undefined : atelier.get(target);
	if (existing !== undefined && existing.kind === 'curve' && isConstruction(existing)) return true;
	// Décision de David (2026-10-18, option a) : le TYPE de A et B tranche. Deux
	// valeurs : le produit, comme avant ; un nom encore absent : la construction
	// attend (D9) et le type tranchera à l'arrivée (`#shortcutKinds`) ; un point
	// et une valeur : la construction refuse, avec la raison
	const kinds = pair.map((name) => atelier.get(name)?.kind);
	if (kinds.every((kind) => kind === 'value')) return false;
	return kinds.every((kind) => kind === undefined || kind === 'point' || kind === 'value');
}

/** Créer — ou redéfinir — une construction nommée (L2, L8). Un refus ne crée rien. */
function defineConstruction(
	session: CalcSession,
	name: string,
	body: string,
	provenance: Provenance,
	read: ReadOutcome
): CalcResult {
	const { atelier } = session;
	// Le nom d'abord : `m2 = milieu(A, B)` doit dire ce qui ne va pas dans `m2`
	const existing = atelier.get(name);
	if (existing === undefined) {
		const rejection = validateName(name, atelier.names);
		if (rejection !== null) {
			return { kind: 'refus', message: nameRejectionMessage(rejection, name) };
		}
	}
	if (!read.ok) return { kind: 'refus', message: read.message };
	const typed = specOfCall(read.call, kindsOf(atelier.memory));
	if (!typed.ok) return { kind: 'refus', message: typed.message };
	const kind = objectKindOf(typed.spec);
	if (existing !== undefined && existing.kind !== kind) return kindKeptRefusal(name, existing.kind);
	// L8 : une construction circulaire est refusée
	const { names, scalars } = partsOf(typed.spec);
	const cited = new Set([
		...names,
		...scalars.flatMap((scalar) =>
			referencesOf(scalar, 'text', atelier.functionNames).map((r) => r.name)
		)
	]);
	if (cited.has(name)) {
		return {
			kind: 'refus',
			message: `« ${name} » ne peut pas se construire à partir de lui-même.`
		};
	}
	if (existing !== undefined) {
		const dependents = atelier.removalOf(name);
		const loop = [...cited].find((c) => dependents.includes(c));
		if (loop !== undefined) {
			return {
				kind: 'refus',
				message: `Construction circulaire : « ${loop} » dépend déjà de « ${name} ».`
			};
		}
	}
	const shape = parseDefinition(kind, body, provenance, atelier.functionNames).error;
	if (shape !== undefined) return { kind: 'refus', message: shape };
	// PR 3 (L5) : plusieurs points sans k, une infinité de points communs, un couple
	// pas encore coupé — rien n'est créé, la réponse dit quoi écrire (une ATTENTE,
	// elle, crée l'objet)
	const trial = constructionFromText(atelier.memory, body, provenance);
	if (
		!trial.ok &&
		(trial.reason === 'ambiguous' || trial.reason === 'infinite' || trial.reason === 'unsupported')
	) {
		return { kind: 'refus', message: trial.message };
	}
	const done =
		existing === undefined
			? atelier.create({ kind, name, definition: body }, provenance)
			: atelier.update(name, body, provenance);
	if (!done.ok) return { kind: 'refus', message: done.message };
	return { kind: 'definition', name, object: atelier.get(name) ?? done.object };
}

/** Un nombre de la figure, écrit comme une ligne de Calcul l'écrirait (exact d'abord). */
function shownNumber(
	session: CalcSession,
	node: MathNode
): { readonly text: string; readonly latex: string } {
	const line = computeInput(session, toCustom(node), 'text');
	if (line.kind === 'calcul') return { text: line.output, latex: line.latex ?? line.output };
	return { text: toCustom(node), latex: plainLatex(node) };
}

/** Une équation en texte : `y=2x+1`, les fractions entre parenthèses (`(1/2)x`). */
function equationText(node: MathNode): string {
	return toCustom(node).replace(/\{([^{}]*)\}/g, '($1)');
}

/**
 * Ce que répond une construction (L2) : ses coordonnées, son équation réduite,
 * sa longueur. `name` : l'objet nommé (`d : y=2x+1`), sinon la construction
 * tapée seule (`(AB) : y=2x+1`), que « Garder » peut nommer.
 */
function builtLine(
	session: CalcSession,
	name: string | null,
	outcome: BuiltOutcome,
	typed: { readonly definition: string; readonly provenance: Provenance } | null
): CalcResult {
	if (!outcome.ok) return { kind: 'refus', message: outcome.message };
	const { built, call } = outcome;
	const label = name ?? call.text;
	const labelLatex = name === null ? constructionLatex(call) : latexName(name);
	const keep =
		typed === null
			? {}
			: {
					construction: {
						kind: built.shape === 'point' ? ('point' as const) : ('curve' as const),
						...typed
					}
				};
	if (built.shape === 'point') {
		// PR 3 : une coordonnée seulement approchée (conique, fonction sans racine
		// exacte, angle non remarquable) se dit « ≈ », 4 décimales — jamais en fraction
		const approximate = approximatePoint(built.at);
		if (approximate !== null) {
			const prefix = name === null ? '' : `${name} `;
			return {
				kind: 'calcul',
				input: label,
				output: `${prefix}≈ (${approximate.text})`,
				latex: `${name === null ? '' : latexName(name)}\\approx\\left(${approximate.latex}\\right)`,
				...keep
			};
		}
		const [x, y] = [built.at.x, built.at.y].map((v) => shownNumber(session, nodeOf(v)));
		return {
			kind: 'calcul',
			input: label,
			output: `${name ?? ''}(${x.text} ; ${y.text})`,
			latex: `${name === null ? '' : latexName(name)}\\left(${x.latex};${y.latex}\\right)`,
			...keep
		};
	}
	if (built.shape === 'segment') {
		const length = shownNumber(session, nodeOf(segmentLength(built.from, built.to)));
		return {
			kind: 'calcul',
			input: label,
			output: `${label} : segment de longueur ${length.text}`,
			latex: `${labelLatex} : \\text{segment de longueur } ${length.latex}`,
			...keep
		};
	}
	const equation =
		built.shape === 'circle'
			? circleEquation(built.center, built.radius)
			: lineEquation(built.from, built.to);
	const ray = built.shape === 'ray';
	return {
		kind: 'calcul',
		input: label,
		output: `${label} : ${ray ? 'demi-droite portée par ' : ''}${equationText(equation)}`,
		latex: `${labelLatex} : ${ray ? '\\text{demi-droite portée par } ' : ''}${plainLatex(equation)}`,
		...keep
	};
}

/** x écrit comme une lettre seule (pas celui de `max`). */
const CITES_X = /(?<![A-Za-z\\])x(?![A-Za-z])/;

/**
 * Q1 (a) : `y = …` sans nom de courbe. `y` est réservé (G5) : le refus propose
 * les deux écritures, avec des noms LIBRES et la saisie de l'élève.
 */
function reservedYDefinition(atelier: Atelier, typedBody: string): string {
	const body = typedBody.trim();
	const curveName = nextName('curve', atelier.names);
	const ast = astOf(body, 'text', atelier.functionNames);
	const degree = ast === null ? null : getPolynomialDegree(ast, 'x');
	const shape = degree !== null && degree <= 1 ? 'une droite' : 'une courbe';
	const asCurve = `pour ${shape}, nomme-la : ${curveName} : y = ${body}.`;
	if (CITES_X.test(body)) {
		return `Pour une fonction, écris ${nextName('function', atelier.names)}(x) = ${body} ; ${asCurve}`;
	}
	return `« y » est réservé aux équations. Pour une valeur, choisis une autre lettre : ${nextName('value', atelier.names)} = ${body} ; ${asCurve}`;
}

/** `A(1 ; 2)` : la notation des manuels, qui n'est pas acceptée au lot 1 (G3, P5). */
const POINT_CALL = /^\s*([A-Za-z](?:_\d+)?)\s*\(([^()]*;[^()]*)\)\s*$/;

function pointCallRefusal(atelier: Atelier, input: string): string | null {
	const match = POINT_CALL.exec(input);
	if (match === null) return null;
	const called = atelier.get(match[1]);
	if (called?.kind === 'function' || called?.kind === 'sequence') return null;
	return `Pour définir un point, écris ${match[1]} = (${match[2].trim()}).`;
}

/**
 * Une ligne qui nomme un point ou une courbe : `A` répond `A(1 ; 2)` (P4), `d`
 * répond son équation ; un calcul qui en cite un est refusé (P9). `null` sinon.
 */
function figureLine(session: CalcSession, input: string): CalcResult | null {
	const { atelier } = session;
	const object = atelier.get(input.trim());
	if (object !== undefined && (object.kind === 'point' || object.kind === 'curve')) {
		if (object.status !== 'ok') {
			return {
				kind: 'refus',
				message: object.message ?? `« ${object.name} » n’a pas encore de définition.`
			};
		}
		if (isConstruction(object)) {
			return builtLine(session, object.name, constructionOf(atelier.memory, object.name), null);
		}
		return object.kind === 'point' ? pointLine(session, object) : curveLine(atelier, object);
	}
	const ast = astOf(input, 'text', atelier.functionNames);
	if (ast === null) return null;
	const cited = figureCitedMessage(atelier.objects, variablesOf(ast, atelier.functionNames));
	return cited === null ? null : { kind: 'refus', message: cited };
}

/** `A(1 ; 2)` : chaque coordonnée calculée comme une ligne de Calcul, exacte d'abord (P3). */
function pointLine(session: CalcSession, point: AtelierObject): CalcResult {
	const shown = (pointCoordinatesOf(point.definition) ?? []).map((coordinate) =>
		computeInput(session, coordinate, 'text')
	);
	const [x, y] = shown;
	if (x?.kind !== 'calcul' || y?.kind !== 'calcul') {
		const failed = shown.find((line) => line.kind === 'refus');
		return {
			kind: 'refus',
			message:
				failed?.kind === 'refus'
					? failed.message
					: `Les coordonnées de « ${point.name} » ne se calculent pas.`
		};
	}
	return {
		kind: 'calcul',
		input: point.name,
		output: `${point.name}(${x.output} ; ${y.output})`,
		...(x.latex !== undefined &&
			y.latex !== undefined && {
				latex: `${latexName(point.name)}\\left(${x.latex};${y.latex}\\right)`
			})
	};
}

/** `d : y = 3x − 2` : l'équation telle qu'écrite (C7), jamais réécrite. */
function curveLine(atelier: Atelier, curve: AtelierObject): CalcResult {
	const ast = astOf(curve.definition, curve.provenance, atelier.functionNames);
	return {
		kind: 'calcul',
		input: curve.name,
		output: `${curve.name} : ${curve.definition}`,
		...(ast !== null && { latex: `${latexName(curve.name)} : ${toLatex(ast)}` })
	};
}

/**
 * `M = L`, `2L + 1` : une liste lue comme un nombre — la règle des cartes
 * (`listCitedMessage`, la même détection).
 */
function listCitedAsNumber(atelier: Atelier, text: string): string | null {
	const ast = astOf(text, 'text', atelier.functionNames);
	if (ast === null) return null;
	return listCitedMessage(atelier.objects, variablesOf(ast, atelier.functionNames));
}

/**
 * `L = 1,2,3` ou `L = 12, 15, 9` : l'ancienne écriture d'une liste, refusée en
 * montrant la forme à retaper (règle de #983) — jamais 1,2 et 3 devinés.
 *
 * Même test que la carte (`commaUsedAsSeparator`) : un segment n'est fautif que
 * s'il ne se lit pas comme un nombre et que ses morceaux sont tous des nombres,
 * ou tous des fractions (`1,5/2` ne se corrige pas en « 1 ; 5/2 »).
 */
function commaListRefusal(name: string, body: string): string | null {
	if (/\p{L}/u.test(body) || !body.includes(',')) return null;
	const entries: string[] = [];
	let corrected = false;
	for (const segment of body.split(';').map((part) => part.trim())) {
		if (readListValue(segment) !== null) {
			entries.push(segment);
			continue;
		}
		const pieces = segment.split(',').map((piece) => piece.trim());
		const readable = (piece: string) => piece !== '' && readListValue(piece) !== null;
		const allNumbers = pieces.every((piece) => !piece.includes('/') && readable(piece));
		const allFractions = pieces.every((piece) => piece.includes('/') && readable(piece));
		if (pieces.length < 2 || !(allNumbers || allFractions)) return null;
		entries.push(...pieces);
		corrected = true;
	}
	return corrected
		? `Pour séparer des valeurs, utilise « ; » : ${name} = ${entries.join(' ; ')}`
		: null;
}

/**
 * `L = (1 ; 2 ; 3)` : trois valeurs ou plus entre parenthèses, c'est une liste
 * mal écrite, pas un couple — on montre la forme qui la crée.
 */
function bracketedListRefusal(name: string, body: string): string | null {
	const inner = /^\s*\((.*)\)\s*$/s.exec(body);
	if (inner === null) return null;
	const read = individualEntries(inner[1], false);
	if (!('entries' in read) || read.entries.length < 3) return null;
	return `Pour créer une liste, écris les valeurs sans parenthèses : ${name} = ${read.entries.join(' ; ')}`;
}

/**
 * Créer ou mettre à jour l'objet qu'une définition décrit.
 *
 * ⚠️ Une définition qu'on ne sait pas lire crée quand même l'objet (§2 E1) :
 * il porte son erreur, et l'élève voit son travail plutôt qu'un refus sec.
 */
/**
 * Une valeur ARRONDIE (mode décimal) s'écrit avec `≈` à l'écran comme dans le
 * texte : `≈ 0,7071` (décision Q3 de David, la règle du bouton ≈).
 */
function approximatedLatex(result: ReplExecutionResult, latex: string): string {
	return result.success && result.output.startsWith('≈ ') ? `\\approx ${latex}` : latex;
}

/** Le refus qui parle d'un nombre sans unité : c'est là qu'une lettre lue comme unité est en cause. */
const UNITLESS = 'un nombre sans unité';

/**
 * Une lettre lue comme unité (`3 t`, lot C des grandeurs) qui rend la saisie
 * impossible : mêlée à une variable libre (`3 a + 2 b`), ou dans une somme
 * avec un nombre (`3 t + 2`). Le refus, avec l'aide « pour 3 × t, écris 3t »
 * seulement quand la lettre en est la cause (revue : `5 kg + 3 m` l'affichait).
 */
function naturalReadingRefusal(atelier: Atelier, reading: NaturalReading): CalcResult | null {
	if (reading.singleLetters.length === 0) return null;
	const ast = astOf(reading.text, 'url', atelier.functionNames);
	if (ast === null) return null;
	const hint = singleLetterHint(reading.singleLetters);
	const variables = [...variablesOf(ast, atelier.functionNames)];
	const free = variables.filter((v) => !atelier.names.includes(v));
	if (free.length > 0) {
		return {
			kind: 'refus',
			message: 'Une grandeur ne se combine pas avec une lettre.',
			...notesOf(hint)
		};
	}
	// `2πr m` : r est une valeur du panneau, inconnue de cet arbre — le moteur,
	// qui la connaît, juge les dimensions (grandeur après une expression)
	if (variables.length > 0) return null;
	const problem = quantityProblem(ast);
	if (problem === null) return null;
	return { kind: 'refus', message: problem, ...notesOf(problem.includes(UNITLESS) ? hint : null) };
}

/**
 * @param interval - L'ensemble écrit après « sur » (`f(x) = x^2 sur [0;+∞[`),
 *   ou `null` : une définition retapée sans « sur » retire l'intervalle (I6).
 */
function defineObject(
	session: CalcSession,
	name: string,
	parameter: string | undefined,
	typedBody: string,
	provenance: Provenance,
	interval: string | null = null
): CalcResult {
	const { atelier } = session;
	const existing = atelier.get(name);
	let body = typedBody;

	// Une VALEUR tapée dans Calcul s'écrit naturellement : `d = 5 km` (lot C des
	// grandeurs) — jamais une fonction ni une suite, où une lettre est une variable
	let notes: readonly string[] = [];
	if (
		parameter === undefined &&
		provenance === 'text' &&
		kindOf(undefined, typedBody) === 'value'
	) {
		const reading = readNaturalQuantities(
			body,
			atelier.names.filter((n) => n !== name)
		);
		const refused = naturalReadingRefusal(atelier, reading);
		if (refused !== null) return refused;
		body = reading.text;
		notes = reading.notes;
	}

	// Le type rangé ne change pas (règle de l'atelier) : une liste tapée sur le
	// nom d'un autre objet le laissait en erreur, sans un mot (revue)
	if (existing !== undefined && existing.kind !== 'list' && kindOf(parameter, body) === 'list') {
		return {
			kind: 'refus',
			message: `« ${name} » est déjà ${KIND_WORDS[existing.kind]} ou choisis un autre nom pour créer une liste.`
		};
	}
	// V62 : même règle entre nombre, fonction et suite — `a = 3` puis
	// `a(x) = x^2` laissait une VALEUR de définition x², et `f(x) = a x`
	// échappait au refus de V58 (dérivée fausse). Sans parenthèses, `f = t + 1`
	// redéfinit la fonction dans SA lettre (#905) : seul l'écrit explicite compte.
	const wanted = kindOf(parameter, body);
	if (
		existing !== undefined &&
		existing.kind !== 'list' &&
		wanted !== existing.kind &&
		wanted !== 'list' &&
		!(parameter === undefined && (existing.kind === 'function' || existing.kind === 'sequence'))
	) {
		return {
			kind: 'refus',
			message: `« ${name} » est déjà ${KIND_WORDS[existing.kind]} ou choisis un autre nom pour créer ${KIND_NAMES[wanted]}.`
		};
	}
	const citedList = listCitedAsNumber(atelier, body);
	if (citedList !== null) return { kind: 'refus', message: citedList };

	// `f(t) = t^2` : la carte garde t, l'atelier range en x (`letter.ts`). La
	// lettre est jugée AVANT le renommage : `f(a)` avec un objet `a`, ou x dans
	// une définition en t, changeraient le sens en silence.
	// Sans `(lettre)`, `f = …` redéfinit la fonction dans SA lettre : `f = t + 1`
	// après `f(t)` se range x + 1, et `f = x + 1` est refusé comme `f(t) = t + x`
	// (revue de #905 : x tapé était montré t, et t restait « en attente »).
	const inherited =
		parameter === undefined && existing?.kind === 'function' ? existing.letter : undefined;
	const explicit = parameter !== undefined && parameter !== 'n' ? parameter : undefined;
	const letter = explicit ?? inherited;
	let stored = body.trim();
	if (letter !== undefined && letter !== INTERNAL_LETTER) {
		const refused = letterRejection(
			letter,
			name,
			atelier.names.filter((n) => n !== name)
		);
		if (refused !== null) return { kind: 'refus', message: refused };
		const internal = internalDefinition(stored, letter, name, provenance, atelier.functionNames);
		if (!internal.ok) return { kind: 'refus', message: internal.message };
		stored = internal.definition;
	}

	if (existing === undefined) {
		const rejection = validateName(name, atelier.names);
		if (rejection !== null) {
			return { kind: 'refus', message: nameRejectionMessage(rejection, name) };
		}
		const created = atelier.create(
			{
				kind: kindOf(parameter, body),
				name,
				definition: stored,
				...(letter && { letter }),
				...(interval !== null && { interval })
			},
			provenance
		);
		if (!created.ok) return { kind: 'refus', message: created.message };
		// Ce qui se trace (fonction, suite) et qu'on CRÉE dans Calcul est tracé
		// d'office (décisions de David) : on le définit pour le voir. Redéfini, il
		// garde son état — retiré du graphique, il ne revient pas en douce.
		if (tracedOnCreation(created.object.kind)) atelier.setPlotted(name, true);
		// Relu APRÈS le tracé : l'objet rendu doit dire qu'il est tracé (revue)
		return {
			kind: 'definition',
			name,
			object: atelier.get(name) ?? created.object,
			...notesOf(...notes)
		};
	}

	// A-N1 : la formule d'avant, lue AVANT la mise à jour — la note du registre
	const before = writtenBefore(atelier, existing, wanted);
	// Seule une fonction a une lettre : `u(n) = …` ne la touche pas
	const updated = atelier.update(
		name,
		stored,
		provenance,
		existing.kind === 'function' ? letter : undefined,
		existing.kind === 'function' ? interval : undefined
	);
	if (!updated.ok) return { kind: 'refus', message: updated.message };
	const typedAst = astOf(body.trim(), provenance, atelier.functionNames);
	const replaced =
		before === null || typedAst === null
			? null
			: redefinitionNote(name, before, {
					parameters: [
						parameter ?? letter ?? (existing.kind === 'sequence' ? 'n' : INTERNAL_LETTER)
					],
					expression: typedAst
				});
	return { kind: 'definition', name, object: updated.object, ...notesOf(...notes, replaced) };
}

/**
 * La fonction (ou la suite explicite) d'avant, écrite dans SA lettre (`t^2`
 * pour f(t), rangée en x) : ce que dit la note de redéfinition (A-N1). `null`
 * quand le type change, ou pour une récurrence — pas de note.
 */
function writtenBefore(
	atelier: Atelier,
	existing: AtelierObject,
	wanted: ObjectKind
): WrittenFunction | null {
	if (existing.kind !== wanted || existing.status !== 'ok') return null;
	if (existing.kind === 'sequence') {
		if (existing.mode !== 'explicit') return null;
		const expression = astOf(existing.definition, existing.provenance, atelier.functionNames);
		return expression === null ? null : { parameters: ['n'], expression };
	}
	if (existing.kind !== 'function') return null;
	const stored = astOf(existing.definition, existing.provenance, atelier.functionNames);
	if (stored === null) return null;
	const letter = existing.letter ?? INTERNAL_LETTER;
	const expression =
		letter === INTERNAL_LETTER
			? stored
			: substitute(stored, { [INTERNAL_LETTER]: variable(letter) }, { maxIterations: 1 });
	return { parameters: [letter], expression };
}

/**
 * Remplacer, dans l'argument d'une commande, les noms d'objets par leur
 * expression.
 *
 * ⚠️ **Le défaut que ça répare a été vu à l'écran.** `.dériver f` rendait **0**
 * avec un message de succès : le moteur lit `f` comme une variable libre et la
 * dérive par rapport à `x`. L'action « Dériver » du panneau, elle, donnait
 * `2x-3` — parce qu'elle substitue. Deux chemins, deux réponses, dont une
 * fausse et silencieuse.
 *
 * On ne remplace qu'un nom **isolé** ou **appelé** (`f` ou `f(x)`) : sans ça,
 * le `f` de `\frac` ou d'un mot quelconque serait réécrit.
 */
/** Le nom d'une SUITE citée avec un prime (`u'(n)`), s'il y en a une. */
function derivedSequence(session: CalcSession, argument: string): string | null {
	for (const match of argument.matchAll(/(?<![A-Za-z_])([A-Za-z](?:_\d+)?)'+/g)) {
		if (session.atelier.get(match[1])?.kind === 'sequence') return match[1];
	}
	return null;
}

/**
 * Remplacer chaque appel `name(…)` (ou `name'(…)`) par son expression COMPOSÉE.
 *
 * ⚠️ Dans l'ARBRE, appel par appel : `f(2x)` doit devenir sin(2x), et non
 * l'expression de f collée devant son argument. Seul l'appel est relu — le
 * reste de l'argument d'une commande (`; x`, l'ordre de
 * `.taylor`) n'est pas une expression et ne passerait pas le parseur.
 *
 * `null` si un appel est repéré mais ne se compose pas : retomber sur le nom
 * seul recollerait l'expression devant l'argument, et `f_1(2x)` se lirait de
 * nouveau comme un PRODUIT, sans rien dire (revue de #901).
 */
function replaceCalls(
	session: CalcSession,
	text: string,
	name: string,
	compose: (call: string) => string | null = (call) =>
		expandCommandArgument(session.atelier.memory, call)
): string | null {
	const start = new RegExp(`(?<![A-Za-z_])${name}'*\\s*\\(`, 'g');
	let result = '';
	let cursor = 0;
	for (let match = start.exec(text); match !== null; match = start.exec(text)) {
		// La parenthèse fermante qui répond à celle de l'appel
		let depth = 0;
		let end = -1;
		for (let i = match.index + match[0].length - 1; i < text.length; i++) {
			if (text[i] === '(') depth++;
			else if (text[i] === ')' && --depth === 0) {
				end = i;
				break;
			}
		}
		if (end === -1) break;
		const call = text.slice(match.index, end + 1);
		// Le parseur doit y lire un APPEL : `f_1(2x)` se lit f₁·(2x), et sa
		// « composition » rendait encore le produit (x^2)(2x)
		if (astOf(call, 'url', session.atelier.functionNames)?.type !== 'function') return null;
		const composed = compose(call);
		if (composed === null) return null;
		result += `${text.slice(cursor, match.index)}(${composed})`;
		cursor = end + 1;
		start.lastIndex = cursor;
	}
	return result + text.slice(cursor);
}

/**
 * Les appels des fonctions `names` dans un arbre, remplacés par leur
 * expression, x remplacé par l'argument — les paramètres restent des lettres.
 *
 * ⚠️ De l'INTÉRIEUR vers l'extérieur (`mapNode` est ascendant) : l'argument
 * est déjà développé quand l'appel qui le contient l'est — `f(f(x))` donne
 * `a(ax)`, et non `a f(x)`. Puis UNE seule passe de `substitute` : itéré, x
 * remplacé par `2x` l'était dix fois (`f(2x)` → 1024a).
 *
 * `reduce` : chaque appel remplacé est réduit (`simplify`) — la ligne de
 * calcul, que le moteur rend telle quelle dès qu'une lettre y reste.
 * `divisionByZero` : un dénominateur nul APRÈS la substitution (`a/x` en 0),
 * que `simplify` aurait écrit `a/0` sans rien dire.
 */
function expandedCalls(
	session: CalcSession,
	ast: MathNode,
	names: ReadonlySet<string>,
	reduce: boolean
): { readonly ast: MathNode; readonly cited: readonly string[]; readonly divisionByZero: boolean } {
	const cited: string[] = [];
	let divisionByZero = false;
	const expanded = mapNode(ast, (node) => {
		if (
			node.type !== 'function' ||
			!names.has(node.name) ||
			node.args.length !== 1 ||
			node.isInverse === true ||
			node.power !== undefined
		) {
			return node;
		}
		let value: MathNode;
		if (node.derivativeOrder !== undefined) {
			// `f'(2)` : la dérivée développée par `expandInput`, puis réduite
			// (sans quoi `2 a * 2` restait affiché)
			if (!reduce) return node;
			const derived = astOf(expandInput(session.atelier.memory, toCustom(node)), 'url');
			if (derived === null) return node;
			value = derived;
		} else {
			const body = substitutedAstOf(session.atelier.memory, node.name, { forDerivation: true });
			if (!body.ok) return node;
			value = substitute(body.ast, { [INTERNAL_LETTER]: node.args[0] }, { maxIterations: 1 });
		}
		if (hasZeroDenominator(value)) divisionByZero = true;
		if (!cited.includes(node.name)) cited.push(node.name);
		return reduce ? simplify(value).result : value;
	});
	return { ast: expanded, cited, divisionByZero };
}

/** Un dénominateur qui vaut 0, une fois réduit (`a/(1-1)`). */
function hasZeroDenominator(ast: MathNode): boolean {
	let found = false;
	mapNode(ast, (node) => {
		if (!found && node.type === 'division') {
			const denominator = simplify(node.denominator).result;
			found = isNumber(denominator) && Number(denominator.value) === 0;
		}
		return node;
	});
	return found;
}

/**
 * L'appel `f(2)` d'une fonction en attente d'un paramètre (`f(x) = a x`) :
 * son expression, x remplacé par l'argument — `a` reste une lettre, que
 * `.évaluer` reçoit après `en`. Les appels imbriqués des fonctions `names`
 * aussi (`f(f(x))`). `null` si l'appel ne se lit pas.
 */
function pendingCall(
	session: CalcSession,
	names: ReadonlySet<string>,
	call: string
): string | null {
	const node = astOf(call, 'url', session.atelier.functionNames);
	if (node?.type !== 'function' || node.args.length !== 1) return null;
	const expanded = expandedCalls(session, node, names, false);
	return expanded.cited.length === 0 ? null : toCustom(expanded.ast);
}

/** Une fonction de l'atelier, citée (`f`, `f(2)`, `f'`) dans une saisie. */
function citesName(typed: string, name: string): boolean {
	return new RegExp(`(?<![A-Za-z_\\\\])${name}(?![A-Za-z_0-9])`).test(typed);
}

/**
 * Le refus d'une saisie qui cite un objet EN ERREUR (V58), ou `null`.
 *
 * Un objet en erreur n'entre pas dans le contexte de calcul : le moteur prenait son nom
 * pour une lettre, et `.dériver f` répondait `d/dx(f) = 0` sur
 * `f(x) = f(x)+1`. Un seul garde, pour toute commande et toute ligne de
 * calcul ; un objet qui dépend d'un objet en erreur l'est lui-même (le
 * recalcul de l'atelier le propage), il est donc refusé aussi.
 *
 * Deux refus : « mal définie… corrige sa définition » quand c'est SA ligne
 * qui est fautive (`isMiswritten`) ; sinon « g : » + le message de la carte
 * (`Dépend de « f »…`, f⁻¹ impossible…), qui dit quoi corriger.
 *
 * Exceptions :
 * - les cartes `f′` et `f⁻¹` suivent f : leurs refus disent pourquoi la
 *   dérivée ou la réciproque manque (`derivativeOfUnusable`,
 *   `reciprocalRefusalIn`), pas que l'élève a mal écrit une ligne ;
 * - les listes : ce sont des données, que les simulations lisent par nom.
 */
function brokenObjectRefusal(atelier: Atelier, typed: string): string | null {
	for (const object of atelier.objects) {
		if (object.status !== 'error' || object.kind === 'list') continue;
		if (derivativeOf(object.name) !== null || reciprocalOf(object.name) !== null) continue;
		if (!citesName(typed, object.name)) continue;
		// Une erreur qui ne vient pas de sa ligne (`Dépend de « f »…`, f⁻¹
		// impossible, ce que l'atelier ne sait pas encore faire) : la carte dit
		// quoi corriger, et ce n'est pas sa définition
		if (object.message !== undefined && !atelier.isMiswritten(object.name)) {
			return `${object.name} : ${object.message}`;
		}
		const feminine = object.kind === 'function' || object.kind === 'sequence';
		return `« ${object.name} » est mal défini${feminine ? 'e' : ''} (sa ligne est en erreur) : corrige sa définition d'abord.`;
	}
	return null;
}

/**
 * Les commandes dont la réponse dépend du SIGNE ou de la valeur d'un
 * paramètre : `.résoudre a x = 0` (a = 0 ?), `.limite e^{a x}`, `.variations`
 * (signe de f' = a)… Avec une fonction à paramètre, elles refusent plutôt que
 * de répondre faux (V56).
 */
const PARAMETER_BLOCKED = new Set(['solve', 'variations', 'limit', 'domain', 'reciprocal']);

/**
 * Le refus d'une commande qui cite une fonction en attente (V56), ou `null` :
 * - en attente d'une FONCTION (`p(x) = q(x)+1`) : le message de la carte —
 *   le moteur recevait le symbole p, et `.dériver p` répondait 0 ;
 * - à paramètre, pour une commande de `PARAMETER_BLOCKED` : le résultat
 *   dépend du paramètre, on le nomme.
 */
function pendingFunctionRefusal(
	session: CalcSession,
	typed: string,
	command: string
): string | null {
	const parameters: string[] = [];
	for (const object of session.atelier.objects) {
		if (object.kind !== 'function' || object.status !== 'pending') continue;
		if (!citesName(typed, object.name)) continue;
		const own = parametersOf(object);
		if (own === null) {
			if (object.message !== undefined) return object.message;
			continue;
		}
		if (!PARAMETER_BLOCKED.has(command)) continue;
		for (const parameter of own) if (!parameters.includes(parameter)) parameters.push(parameter);
	}
	return parameters.length === 0 ? null : dependsOnMessage(parameters);
}

/** Ce que devient une ligne de calcul qui cite une fonction à paramètre. */
type ParameterizedLine =
	| { readonly kind: 'text'; readonly text: string }
	| { readonly kind: 'refus'; readonly message: string }
	| { readonly kind: 'division-by-zero' };

/**
 * Les APPELS d'une fonction à paramètre dans une ligne de calcul : `f(2)` →
 * `2a`. Le moteur ne lie que les objets prêts, et répondait « Fonction
 * inconnue : f — définis-la d'abord », alors que f est dans l'atelier (V56).
 *
 * ⚠️ Dans l'ARBRE, et réduit ICI (`simplify`) : une ligne de calcul qui garde
 * des lettres est rendue telle quelle par le moteur — en texte, `f(2)+1`
 * affichait `(a*2)+1`. Seuls les appels sont réduits : `x+x` tapé reste tel
 * quel, comme avant. La ligne n'est récrite que si elle cite un tel appel ;
 * les fonctions prêtes y sont alors remplacées aussi (`g(f(2))` → 4a²), et
 * `f'(2)` développée et réduite (4a).
 *
 * Refus : une égalité ou une comparaison (`f(2)=4` répondait `false`, vrai
 * pour a = 2). Un dénominateur nul (`a/x` en 0) : « Division par zéro »,
 * comme sans paramètre — `simplify` aurait écrit `a/0`.
 */
function parameterizedLine(session: CalcSession, text: string): ParameterizedLine {
	const parameterized = session.atelier.objects.filter((o) => parametersOf(o) !== null);
	if (parameterized.length === 0) return { kind: 'text', text };
	// `f` seul : son expression, comme pour une fonction prête (`2x`)
	const alone = parameterized.find((o) => o.name === text.trim());
	if (alone !== undefined) {
		const body = substitutedAstOf(session.atelier.memory, alone.name, { forDerivation: true });
		return { kind: 'text', text: body.ok ? toCustom(body.ast) : text };
	}
	const ast = astOf(text, 'url', session.atelier.functionNames);
	if (ast === null) return { kind: 'text', text };
	const names = new Set(
		session.atelier.objects
			.filter((o) => o.kind === 'function' && (o.status === 'ok' || parametersOf(o) !== null))
			.map((o) => o.name)
	);
	const expanded = expandedCalls(session, ast, names, true);
	const parameters = [
		...new Set(
			parameterized
				.filter((o) => expanded.cited.includes(o.name))
				.flatMap((o) => parametersOf(o) ?? [])
		)
	];
	if (parameters.length === 0) return { kind: 'text', text };
	if (expanded.divisionByZero) return { kind: 'division-by-zero' };
	if (isRelation(ast)) return { kind: 'refus', message: dependsOnMessage(parameters) };
	return { kind: 'text', text: toCustom(expanded.ast) };
}

/**
 * Une fonction à paramètre (`f(x) = a x`, `a` non posé) est remplacée comme
 * une fonction prête : le paramètre reste une lettre, `.dériver f` répond a
 * (V56 — le moteur recevait le symbole f et répondait 0).
 *
 * `pendingFunctions` (`.évaluer`, E6) : toute fonction en attente est
 * remplacée — la valeur de `a` arrive après `en` (`en x=1 ; a=2`), et sans
 * elle le moteur le dit (« Il manque la valeur de a »).
 */
function substituteNames(
	session: CalcSession,
	argument: string,
	pendingFunctions = false
): string | null {
	if (argument.trim() === '') return argument;

	// Les fonctions que remplace l'appel d'une fonction en attente : en attente
	// (`f(f(x))`) et PRÊTES (`f(g(x))`) — sinon le sort de `g(x)` dépendait de
	// l'ordre de définition (g après f : « Je n'ai pas su lire »)
	const callNames = new Set(
		session.atelier.objects
			.filter(
				(o) =>
					o.kind === 'function' &&
					(o.status === 'ok' ||
						(o.status === 'pending' && (pendingFunctions || parametersOf(o) !== null)))
			)
			.map((o) => o.name)
	);
	let result = argument;
	for (const object of session.atelier.objects) {
		const usable =
			object.status === 'ok' ||
			(object.status === 'pending' &&
				object.kind === 'function' &&
				(pendingFunctions || parametersOf(object) !== null));
		if (!usable) continue;
		// Une liste n'a pas d'expression : ce sont ses VALEURS que lit une
		// commande de séries (`.stats L` répondait « certaines valeurs ne sont
		// pas des nombres valides »)
		if (object.kind === 'list') {
			if (object.values.length === 0) continue;
			const alone = new RegExp(`(?<![A-Za-z_])${object.name}(?![A-Za-z_0-9(])`, 'g');
			result = result.replace(alone, object.values.join(' ; '));
			continue;
		}
		const pending = object.status === 'pending';
		const expression = expressionOf(session.atelier.memory, object.name, {
			forDerivation: pending
		});
		if (!expression.ok) continue;

		// Les APPELS d'abord : sinon le `f` seul de `f(2x)` serait remplacé, et
		// `(sin(x))(2x)` se lirait comme un PRODUIT — `.taylor f(2x) 4` rendait
		// 2x² (2026-10-06).
		if (object.kind === 'function' || object.kind === 'sequence') {
			const replaced = pending
				? replaceCalls(session, result, object.name, (call) =>
						pendingCall(session, callNames, call)
					)
				: replaceCalls(session, result, object.name);
			if (replaced === null) return null;
			result = replaced;
		}
		const alone = new RegExp(`(?<![A-Za-z_])${object.name}(?![A-Za-z_0-9])`, 'g');
		result = result.replace(alone, `(${expression.expression})`);
	}
	return result;
}

/**
 * Exécuter une commande que l'atelier sert lui-même.
 *
 * ⚠️ Les trois issues de `factorSteps` donnent trois lignes DIFFÉRENTES, et
 * c'est le cœur du geste : sans moteur derrière, une ligne muette ou une
 * expression renvoyée telle quelle passerait pour une réponse. « Je ne sais
 * pas factoriser 3x + 6 » n'est PAS un refus de l'atelier — la commande a bien
 * tourné — donc la ligne n'est pas rouge.
 */
function runAtelierCommand(
	name: string,
	input: string,
	argument: string,
	mode: ExpandMode
): CalcResult {
	if (name === 'expand') return runExpandCommand(input, argument, mode);
	if (argument.trim() === '') {
		return {
			kind: 'refus',
			message: 'Il manque l’expression à factoriser. Par exemple : .factoriser x^2-4'
		};
	}

	const outcome = factorSteps(argument);
	switch (outcome.kind) {
		case 'factorisee':
			return {
				kind: 'commande',
				input,
				output: outcome.text,
				latex: outcome.answer,
				steps: outcome.steps,
				...summaryField(outcome),
				...(outcome.alternative !== undefined && { alternative: outcome.alternative })
			};
		case 'inchangee':
			return {
				kind: 'commande',
				input,
				output: outcome.message,
				...(outcome.alternative !== undefined && { alternative: outcome.alternative })
			};
		case 'illisible':
			return { kind: 'refus', message: outcome.message };
	}
}

/**
 * `.développer` : la réponse (avec son « Comment ? » quand il se rédige), « rien
 * à développer » (une réponse, pas une ligne rouge) ou un refus (phase 0
 * `atelier-developper-phase0.md`).
 *
 * Les refus citent l'expression TAPÉE (`.résoudre (x+1)^2=4`), pas celle où les
 * noms d'objets sont déjà remplacés.
 */
function runExpandCommand(input: string, argument: string, mode: ExpandMode): CalcResult {
	const space = input.indexOf(' ');
	const typed = space === -1 ? '' : input.slice(space + 1).trim();
	const outcome = expandExpression(argument, mode, typed);
	switch (outcome.kind) {
		case 'developpee':
			return {
				kind: 'commande',
				input,
				output: outcome.text,
				latex: outcome.answer,
				...(outcome.steps !== undefined && { steps: outcome.steps }),
				...summaryField(outcome),
				...(outcome.alternative !== undefined && { alternative: outcome.alternative })
			};
		case 'inchangee':
			return { kind: 'commande', input, output: outcome.message };
		case 'illisible':
			return { kind: 'refus', message: outcome.message };
	}
}

/** Les simulations, servies par l'atelier (Q72-Q83) */
const SIMULATIONS: Readonly<Record<string, typeof simulateCommand>> = {
	simulate: simulateCommand,
	frequency: frequencyCommand,
	samples: samplesCommand,
	// Tableau croisé (Q89) : lit des NOMS de listes, pas de hasard
	cross: (atelier, argument) => crossCommand(atelier, argument),
	// Filtre (Q90) : lit des NOMS de listes, pas de hasard
	filter: (atelier, argument) => filterCommand(atelier, argument),
	// Comparer deux séries (Q112) : lit des NOMS de listes, pas de hasard
	compare: (atelier, argument) => compareCommand(atelier, argument),
	// Loi binomiale (Q142) : la scène du bloc ```loi, sans liste créée
	binomial: (atelier, argument) => binomialCommand(atelier, argument),
	// Lois de maths complémentaires (manche 13, PR c) : même chemin que `.binomiale`
	geometric: (atelier, argument) => geometricCommand(atelier, argument),
	uniform: (atelier, argument) => uniformCommand(atelier, argument),
	exponential: (atelier, argument) => exponentialCommand(atelier, argument),
	// Loi normale (2026-10-09) : `gaussian`, `normal` est la forme normale du moteur
	gaussian: (atelier, argument) => normalCommand(atelier, argument),
	// `.tabuler f` (tableur, lot 3) : lit un NOM de fonction, écrit dans la grille
	tabulate: (atelier, argument) => tabulateCommand(atelier, argument),
	// `.relever` (géométrie lot 2, PR 4) : lit le NOM de ce qui varie et des
	// mesures (`AM`) que la substitution des noms défigurerait ; crée deux listes
	survey: (atelier, argument) => surveyCommand(atelier, argument)
};

/**
 * Remplacer les noms de l'atelier dans chaque PARTIE d'un argument à
 * mots-clés : l'expression, les bornes, la valeur, l'intervalle, la seconde
 * expression — jamais la variable ni le nom remplacé (`en x=3`).
 * `null` si une partie ne se compose pas.
 */
function substituteArguments(
	args: CommandArguments,
	substitute: (text: string) => string | null
): CommandArguments | null {
	const expression = substitute(args.expression);
	const lower = args.bounds === null ? null : substitute(args.bounds.lower);
	const upper = args.bounds === null ? null : substitute(args.bounds.upper);
	const values = args.assignments.map((assignment) => substitute(assignment.value));
	const interval = args.interval === null ? null : substitute(args.interval);
	const other = args.other === null ? null : substitute(args.other);
	if (expression === null) return null;
	if (args.bounds !== null && (lower === null || upper === null)) return null;
	if (values.some((value) => value === null)) return null;
	if (
		[args.interval, args.other].some((part, i) => part !== null && [interval, other][i] === null)
	) {
		return null;
	}
	return {
		...args,
		expression,
		bounds: lower === null || upper === null ? null : { lower, upper },
		assignments: args.assignments.map((assignment, i) => ({
			...assignment,
			value: values[i] ?? assignment.value
		})),
		interval,
		other
	};
}

/**
 * La lettre des fonctions de l'atelier citées SEULES (`f`, `f'`, pas `f(2t)`,
 * dont l'appel porte déjà son argument) dans une saisie : `single` si toutes
 * ont la même lettre autre que x et que x n'est pas tapé à côté ; `mixed` si
 * les lettres se mêlent ; `null` sinon (rien à récrire).
 */
function functionLetterOf(
	session: CalcSession,
	typed: string
): { kind: 'single'; letter: string } | { kind: 'mixed' } | null {
	const letters = new Set<string>();
	let rest = typed;
	for (const object of session.atelier.objects) {
		if (object.kind !== 'function') continue;
		const escaped = object.name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
		const bare = new RegExp(`(?<![A-Za-z_])${escaped}'*(?![A-Za-z_0-9'(])`, 'g');
		if (!bare.test(typed)) continue;
		letters.add(typedLetterOf(session.atelier, object));
		rest = rest.replace(bare, ' ');
	}
	if (letters.size === 0) return null;
	// x tapé à côté (hors appels `f(x)`) : il se mêle à la lettre de la fonction
	const typedX = /(?<![A-Za-z\\_])x(?![A-Za-z_])/.test(
		rest.replace(/[A-Za-z_]\w*'*\([^()]*\)/g, ' ')
	);
	if (typedX) letters.add(INTERNAL_LETTER);
	if (letters.size > 1) return { kind: 'mixed' };
	const [letter] = letters;
	return letter === INTERNAL_LETTER ? null : { kind: 'single', letter };
}

/**
 * La dérivée à nommer quand la cible de `.dériver` est une fonction de
 * l'atelier citée par son nom seul (`f`, `f(x)`, `f'`), dans sa lettre ;
 * `null` pour une expression (`f(x)+1`, `f(t)` pour f en x — Q-D1).
 */
function derivativeNameOf(
	session: CalcSession,
	typedTarget: string,
	typedVariable: string | null
): DerivativeName | null {
	const typed = typedFunctionName(typedTarget);
	if (typed === null) return null;
	const object = session.atelier.get(typed.name);
	if (object?.kind !== 'function') return null;
	const letter = typedLetterOf(session.atelier, object);
	if (!namesTheFunction(typed, letter, typedVariable)) return null;
	return { name: typed.name, order: typed.order + 1, letter };
}

/** Ce que répond `.mode`, en français. */
const MODE_MESSAGES: Readonly<Record<'exact' | 'decimal', string>> = {
	exact: 'Mode exact : les résultats restent exacts (fractions, racines).',
	decimal: 'Mode décimal : les résultats sont donnés en valeur approchée.'
};

/** Une graine neuve, à 4 chiffres : facile à lire et à recopier (Q76) */
function randomSeed(): number {
	return 1000 + Math.floor(Math.random() * 9000);
}

/** Les valeurs approchées des solutions que montrent les étapes, s'il y en a. */
function stepsAlternative(solved: SolvedSteps): { alternative?: Alternative } {
	return solved.approximate === undefined
		? {}
		: { alternative: { label: 'Valeur approchée', latex: solved.approximate } };
}

/** Les valeurs approchées des solutions que le moteur a trouvées, s'il y en a. */
function solutionsAlternative(result: ReplExecutionResult): { alternative?: Alternative } {
	return result.success && result.approximateLatex !== undefined
		? { alternative: { label: 'Valeur approchée', latex: result.approximateLatex } }
		: {};
}

/**
 * L'autre écriture d'un calcul : la valeur approchée en mode exact, l'exacte en
 * mode décimal. Une grandeur n'en a pas : le moteur la calcule par une autre
 * branche, qui ne la donne pas (mesuré : `10[km]/3`, `5[m]/7[s]`).
 */
function calculationAlternative(result: ReplExecutionResult): { alternative?: Alternative } {
	if (!result.success) return {};
	if (result.approximateLatex !== undefined) {
		return { alternative: { label: 'Valeur approchée', latex: result.approximateLatex } };
	}
	if (result.exactLatex !== undefined) {
		return { alternative: { label: 'Valeur exacte', latex: result.exactLatex } };
	}
	return {};
}

/**
 * Une expression littérale tapée (`x/x`, `1/(1/x)`) : son écriture qui garde
 * le domaine, et le bouton de la simplification qui le change (chantier
 * tidy-conditions, David 2026-10-26). `null` : pas une expression littérale
 * (nombre, grandeur), la ligne reste celle du moteur.
 */
function literalKeepingDomain(
	typed: string,
	result: ReplExecutionResult,
	shown: MathNode | undefined
): ReturnType<typeof guardedAnswer> | null {
	if (!result.success || shown === undefined || result.quantityAst !== undefined) return null;
	if (getVariables(shown).size === 0 || findNodes(shown, isUnit).length > 0) return null;
	const written = astOf(typed, 'text');
	if (written === null) return null;
	return literalGuarded(written, shown);
}

/** Ce que répond `.exporter` suivi d'autre chose. */
const EXPORT_ALONE =
	'« .exporter » s’écrit seul : il télécharge l’historique en JSON, pour le rejouer.';

/** La commande du catalogue qu'un nom tapé désigne (français, nom moteur ou raccourci). */
function catalogCommandOf(engine: WebReplEngine, typed: string) {
	const wanted = typed.toLowerCase();
	return commandCatalog(engine).find(
		(c) => c.name.toLowerCase() === wanted || c.aliases.some((a) => a.toLowerCase() === wanted)
	);
}

/**
 * La saisie est-elle `.exporter` seul (nom interne `export`) ? Le moteur ne
 * l'exécute plus (allègement, 2026-10-13) : le pupitre le lance lui-même,
 * c'est lui qui tient l'historique, et le téléchargement est celui du bouton
 * « JSON (pour rejouer) ».
 */
export function isExportCommand(engine: WebReplEngine, text: string): boolean {
	const trimmed = text.trim();
	if (!trimmed.startsWith('.') || /\s/.test(trimmed)) return false;
	return catalogCommandOf(engine, resolveCommand(trimmed).slice(1))?.name === 'export';
}

/**
 * `.ajustement L : M`, `.stats L : M` (valeurs : effectifs) — UNE liste de chaque
 * côté du « : » : chacune est remplacée par ses nombres des lignes où les deux
 * en ont un (P1), et la ligne dit combien elle en écarte. Par rang, une case
 * vide au milieu d'une liste décalait toutes les paires suivantes, en silence.
 * `.stats L ; M` RÉUNIT deux séries : rien à apparier, la commande passe telle
 * quelle (revue de la PR 3b : elle perdait des valeurs).
 */
function withListsByRow(session: CalcSession, input: string): CalcResult {
	const resolved = resolveCommand(input);
	const space = resolved.indexOf(' ');
	if (space === -1) return runCommand(session, input);
	const known = catalogCommandOf(session.engine, resolved.slice(1, space).trim().toLowerCase());
	if (known === undefined || !SERIES_COMMANDS.has(known.name)) return runCommand(session, input);

	const argument = resolved.slice(space + 1);
	const pair = /^\s*([A-Za-z](?:_\d+)?)\s*:\s*([A-Za-z](?:_\d+)?)(?![A-Za-z_0-9(])/.exec(argument);
	const listNamed = (name: string | undefined) => {
		const object = name === undefined ? undefined : session.atelier.get(name);
		return object !== undefined &&
			isList(object) &&
			object.status === 'ok' &&
			!isQualitative(object)
			? object
			: null;
	};
	const xs = listNamed(pair?.[1]);
	const ys = listNamed(pair?.[2]);
	if (pair === null || xs === null || ys === null) return runCommand(session, input);

	const { rows, dropped } = commonRows([xs, ys]);
	if (rows.length === 0) return { kind: 'refus', message: noCommonRowsMessage(xs, ys) };
	const series = `${valuesOn(xs, rows).join(' ; ')} : ${valuesOn(ys, rows).join(' ; ')}`;
	const rest = argument.slice(pair[0].length);
	const result = runCommand(session, `${resolved.slice(0, space)} ${series}${rest}`);
	if (result.kind !== 'commande') return result;
	// L'écho reste ce que l'élève a tapé ; la note dit les lignes écartées
	return {
		...result,
		input,
		...(dropped > 0 && notesOf(result.note ?? null, droppedNote(dropped)))
	};
}

/**
 * Un calcul du registre, avec le contexte de calcul de la mémoire des objets
 * (ADR 0048 ; étape C, PR C1) : le registre lit les objets PRÊTS dans ce
 * contexte, et ne retient rien de la ligne. Plus de recopie dans son sac.
 */
function calculate(session: CalcSession, line: string): ReplExecutionResult {
	return session.engine.execute(line, calculationContextOf(session.atelier.memory));
}

/**
 * `b <- 5`, `a := 2`, `f(x) := x^2` : les affectations du registre, que l'Atelier
 * ne lit pas. Entre parenthèses, seulement des PARAMÈTRES (des noms), comme au
 * registre : `f(2)<-1` est une comparaison (revue de C1).
 */
const ENGINE_ASSIGNMENT =
	/^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(\(\s*[A-Za-z_]\w*(?:\s*,\s*[A-Za-z_]\w*)*\s*\))?\s*(:=|<-)\s*(.+)$/s;

/**
 * Le refus d'une affectation écrite `:=` ou `<-` (V166, tranché par David le
 * 2026-12-02) : une seule écriture définit, `b = 5`. Le registre la rangeait dans
 * son sac sans créer de carte, et `b + 1` répondait 6 un moment (valeur fantôme).
 * `b<-5` peut aussi être une comparaison collée : la phrase dit les deux.
 */
function engineAssignmentRefusal(input: string): string | null {
	const match = ENGINE_ASSIGNMENT.exec(input);
	if (match === null) return null;
	const [, name, parameters = '', sign, typedValue] = match;
	const value = typedValue.trim();
	const head = `${name}${parameters.replace(/\s+/g, '')}`;
	const define = `Pour définir « ${name} », écris ${head} = ${value}.`;
	return sign === '<-'
		? `${define} Pour comparer, laisse une espace : ${head} < -${value}.`
		: define;
}

/** Exécuter une commande, après l'avoir traduite vers ce que comprend le moteur. */
/**
 * Les commandes qui ÉCRIVENT l'expression (LaTeX, texte, arbre, empreinte,
 * forme normale) : son angle reste une grandeur (`cos(60~\unit{°})`).
 */
const WRITING_COMMANDS: ReadonlySet<string> = new Set([
	'latex',
	'custom',
	'parse',
	'tree',
	'hash',
	'normal'
]);

/**
 * Les commandes dont les étapes lisent un angle en degrés et disent sa valeur
 * remarquable (`cos(60°) = 1/2`, chantier valeurs-remarquables) : l'argument
 * leur arrive en degrés, pas converti en radians.
 */
const DEGREES_READ: ReadonlySet<string> = new Set([
	'simplify',
	'expand',
	'solve',
	'integrate',
	'diff',
	'taylor'
]);

/** Le résultat de `.évaluer`, un angle pris par un sin, cos, tan calculé en radians. */
function evaluatedInRadians(result: ReplExecutionResult): ReplExecutionResult {
	if (!result.success || result.latex === undefined) return result;
	const converted = radiansInLatex(result.latex);
	if (converted === null) return result;
	// `ast` porte la VALEUR pour `.évaluer` (`evaluatedLine`)
	return { ...result, latex: converted.latex, output: converted.text, ast: converted.ast };
}

/** La réponse du registre telle que l'Atelier l'écrit : unités lisibles, degré en exposant. */
function answerShown(answer: string): string {
	return degreeSignWritten(displayUnitsInLatex(answer));
}

/**
 * Une commande tapée. `.variations u` d'une suite et `.résoudre` d'une ligne qui
 * appelle une suite passent d'abord par les rangs entiers (PR « n entier »,
 * calcul partagé avec le registre) ; le reste, et ce que les rangs laissent au
 * moteur (seuil en ln, refus), suit le chemin de toujours.
 */
function runCommand(session: CalcSession, input: string): CalcResult {
	return sequenceCommand(session, input) ?? runEngineCommand(session, input);
}

/** Le refus d'une ligne sur les rangs qui garde une autre lettre que n. */
const OTHER_LETTERS_ON_RANKS =
	'Je ne sais pas résoudre sur les rangs une ligne qui a une autre lettre que n.';

/** Une suite explicite de l'atelier, prête à calculer ? */
function isExplicitSequenceIn(atelier: Atelier, name: string): boolean {
	const object = atelier.get(name);
	return object?.kind === 'sequence' && object.mode === 'explicit' && object.status === 'ok';
}

/**
 * `.variations u` (`u(n)`, `u_n`) d'une suite de l'atelier, ou `.résoudre` d'une
 * ligne qui appelle une suite explicite au rang n : la réponse sur les rangs
 * entiers ; `null` pour toute autre ligne.
 */
function sequenceCommand(session: CalcSession, input: string): CalcResult | null {
	const typedLine = resolveCommand(input);
	const space = typedLine.indexOf(' ');
	if (space === -1) return null;
	const known = catalogCommandOf(session.engine, typedLine.slice(1, space).trim());
	const name = known?.name.toLowerCase();
	if (name !== 'variations' && name !== 'solve') return null;
	const typed = readTypedPart(typedLine.slice(space + 1), input);
	if (!typed.ok) return null;
	const { atelier } = session;

	if (name === 'variations') {
		const sequence = sequenceNamed(typed.text);
		const object = sequence === null ? undefined : atelier.get(sequence);
		if (sequence === null || object?.kind !== 'sequence') return null;
		if (object.mode === 'recurrence') {
			return { kind: 'refus', message: recurrenceInCommandMessage(sequence) };
		}
		const body = substitutedAstOf(atelier.memory, sequence);
		if (!body.ok || object.status !== 'ok') return null;
		const answer = sequenceVariations(sequence, body.ast, object.firstIndex);
		if (!answer.ok) return { kind: 'refus', message: answer.message };
		return {
			kind: 'commande',
			input,
			output: answer.text,
			latex: answer.latex,
			...(answer.note !== undefined && { note: answer.note })
		};
	}

	const names = sequencesCalledAtRank(typed.text, (n) => isExplicitSequenceIn(atelier, n));
	if (names.length === 0) return null;
	const argument = rankSubscriptsAsCalls(typed.text, names);
	const reading = readCommandArguments('solve', argument);
	if (!reading.ok || (reading.args.variable !== null && reading.args.variable !== RANK))
		return null;
	const substituted = substituteNames(session, reading.args.expression);
	const relation =
		substituted === null
			? undefined
			: parseCommandExpression(substituted.replace(/<-/g, '< -')).ast;
	if (relation === undefined || !isRelation(relation)) return null;
	const bodies = names.flatMap((n) => {
		const body = substitutedAstOf(atelier.memory, n);
		const card = atelier.get(n);
		const startsAt = card?.kind === 'sequence' ? card.firstIndex : 0;
		return body.ok ? [{ name: n, body: body.ast, startsAt }] : [];
	});
	const setting = rankSetting(bodies, reading.args.interval);
	if (!setting.ok) return { kind: 'refus', message: setting.message };
	const answer = solveOnRanks(relation, setting.value);
	// Seul le seuil en ln garde la réponse du moteur (R-L4) ; jamais de repli sur ℝ
	if (answer === 'threshold') return null;
	if (answer === 'letters') return { kind: 'refus', message: OTHER_LETTERS_ON_RANKS };
	if (!answer.ok) return { kind: 'refus', message: answer.message };
	// Les étapes de la résolution sur ℝ, puis la réponse sur les rangs
	const solved = runEngineCommand(session, `${typedLine.slice(0, space)} ${argument}`);
	const ranked = {
		output: answer.text,
		latex: answer.latex,
		...(answer.note !== undefined && { note: answer.note })
	};
	if (solved.kind !== 'commande') return { kind: 'commande', input, ...ranked };
	const { alternative: _real, note: _realNote, ...steps } = solved;
	return { ...steps, input, ...ranked };
}

function runEngineCommand(session: CalcSession, input: string): CalcResult {
	const { engine } = session;
	const typedLine = resolveCommand(input);

	const space = typedLine.indexOf(' ');
	const typed = (space === -1 ? typedLine.slice(1) : typedLine.slice(1, space))
		.trim()
		.toLowerCase();

	// ⚠️ On vérifie AVANT d'exécuter : le moteur répondrait « Unknown command »
	// en anglais, sans dire ce qui s'en approche (§2 E2).
	const known = catalogCommandOf(engine, typed);
	if (known === undefined) {
		const written = (
			input.indexOf(' ') === -1 ? input.slice(1) : input.slice(1, input.indexOf(' '))
		).trim();
		const close = suggestFor(engine, written);
		const suffix =
			close.length === 0 ? '' : ` Peut-être : ${close.map((c) => `« .${c} »`).join(' ou ')} ?`;
		return { kind: 'refus', message: `« .${written} » n'est pas une commande.${suffix}` };
	}

	/**
	 * ⚠️ **Le catalogue tranche, y compris pour l'exécution.**
	 *
	 * `resolveCommand` ne traduit que le nom FRANÇAIS : un raccourci partait au
	 * moteur tel quel, et le moteur l'arbitre autrement. Mesuré le 2026-09-19 —
	 * deux raccourcis sont revendiqués par deux commandes chacun (`s` par
	 * `simplify` et `solve`, `h` par `help` et `hash`), et le moteur donne le
	 * second à chaque fois, à l'inverse du catalogue que l'élève lit :
	 *
	 *   .s x+x   → ligne VIDE (solve, « l'entrée doit être une équation »)
	 *   .h       → ligne VIDE (hash, sans argument)
	 *
	 * Le catalogue annonçait pourtant « .s → Simplifier » et « .h → Aide », et
	 * son arbitrage est délibéré (« `aide` est utile à un élève, `empreinte` ne
	 * l'est pas »). On exécute donc le nom CANONIQUE, pas ce qui a été tapé.
	 *
	 * C'est aussi ce qui permet aux étapes pédagogiques de reconnaître la
	 * commande : sans ça, `.simp` ne dépliait rien là où `.simplifier` dépliait.
	 */
	const name = known.name.toLowerCase();
	// `.évaluer cos(60°)*x en x=2` : l'unité degré dans l'argument d'une commande
	// de CALCUL (`degrees.ts`) ; les commandes de données (`SIMULATIONS`) lisent
	// des modalités. Rien ne change avant la première espace : `space` tient
	// `.convertir °` : un `°` CIBLE de conversion, pas un angle (revue)
	const calculation = SIMULATIONS[known.name] === undefined && name !== 'convert';
	const resolved = calculation ? withDegreeUnits(typedLine, 'detect') : typedLine;
	const stray = calculation && space !== -1 ? strayDegreeRefusal(resolved.slice(space + 1)) : null;
	if (stray !== null) return { kind: 'refus', message: stray };
	// Q3 (fonctions-par-morceaux) : une fonction par morceaux ne s'étudie pas encore,
	// seuls son ensemble (`.domaine f`) et son tableau de valeurs (`.tabuler f`,
	// chantier morceaux-etude, PR 1 : la grille calcule chaque image dans son morceau)
	// `.résoudre f(x) = 4` se résout morceau par morceau (PR 2, `piecewise-solve.ts`)
	const piecewiseEquation =
		name === 'solve' && space !== -1
			? piecewiseEquationOf(session.atelier, resolved.slice(space + 1))
			: null;
	if (piecewiseEquation?.kind === 'refusal') {
		return { kind: 'refus', message: piecewiseEquation.message };
	}
	if (
		name !== 'domain' &&
		name !== 'tabulate' &&
		piecewiseEquation?.kind !== 'solvable' &&
		space !== -1
	) {
		const piecewise = piecewiseCommandRefusal(
			session.atelier,
			known.french,
			resolved.slice(space + 1)
		);
		if (piecewise !== null) return { kind: 'refus', message: piecewise };
	}

	// `.latex` et `.texte` SANS expression n'ont rien à écrire : refus qui montre
	// l'écriture attendue. (Ils basculaient autrefois le mode de saisie du moteur,
	// héritage de `/cas`, `sqrt(2)*sqrt(8)` devenant « s q r t » : bascule
	// retirée du moteur le 2026-10-13.)
	const typedNothing = space === -1 || resolved.slice(space + 1).trim() === '';
	if ((name === 'latex' || name === 'custom') && typedNothing) {
		return {
			kind: 'refus',
			message: `Écris l'expression après la commande : « .${known.french} x^2/2 ».`
		};
	}

	// `.aide` : l'aide de l'ÉLÈVE, en français (décision de David, 2026-10-09).
	// L'aide du moteur — anglaise, pour le développeur — reste derrière
	// `.aide dev`. Aucune aide par commande n'existe : `.aide intégrer` montre
	// l'aide générale plutôt qu'un refus.
	if (name === 'help') {
		const helpArgument =
			space === -1
				? ''
				: resolved
						.slice(space + 1)
						.trim()
						.toLowerCase();
		if (helpArgument !== DEV_HELP_ARGUMENT) {
			return { kind: 'commande', input, output: studentHelpText(engine) };
		}
		const developer = engine.execute('.help');
		return { kind: 'commande', input, output: renderResult(developer, { fromCommand: true }).text };
	}

	// `.valeurs` et `.fonctions` : la liste du MOTEUR était en anglais, et
	// fausse (une suite y passait pour une fonction, `g(t)` s'écrivait en x).
	// Le panneau fait foi (retrait de `/cas`, 2026-10-13).
	if (name === 'vars') return { kind: 'commande', input, output: valuesListing(session.atelier) };
	if (name === 'fns') return { kind: 'commande', input, output: functionsListing(session.atelier) };

	// `.exporter` seul ne passe pas ici : le pupitre le lance avant (il tient
	// l'historique, le moteur ne l'a jamais eu — il répondait « Aucun historique
	// a exporter » après dix calculs). Ce qui arrive ici porte un argument.
	if (name === 'export') return { kind: 'refus', message: EXPORT_ALONE };

	// `.mode`, `.exact`, `.décimal` : le moteur répond en anglais (« Mode set
	// to: exact ») et ne lit pas `décimal` avec son accent. L'atelier change le
	// mode lui-même et répond en français (décision de David, 2026-10-09).
	if (name === 'mode' || name === 'exact' || name === 'decimal') {
		const modeArgument =
			name !== 'mode'
				? name
				: space === -1
					? ''
					: plain(resolved.slice(space + 1).trim()).toLowerCase();
		if (modeArgument === 'exact' || modeArgument === 'decimal') {
			engine.execute(`.${modeArgument}`);
			return { kind: 'commande', input, output: MODE_MESSAGES[modeArgument] };
		}
		if (modeArgument === '') {
			const current = engine.getEvalState().mode === 'decimal' ? 'decimal' : 'exact';
			const other = current === 'exact' ? '.mode décimal' : '.mode exact';
			return {
				kind: 'commande',
				input,
				output: `Mode actuel : ${current === 'exact' ? 'exact' : 'décimal'}. ${MODE_MESSAGES[current]} Pour changer : ${other}.`
			};
		}
		return { kind: 'refus', message: 'Écris « .mode exact » ou « .mode décimal ».' };
	}

	// Les simulations lisent des NOMS de listes : elles passent avant la substitution
	// des noms par leurs expressions, qui en ferait des listes de nombres
	// C6 : une commande traite une expression ; une récurrence n'en est pas une
	// (`.dériver u(2)` rendait « d/dx((u(n)-5)(2)) = 0 »)
	const typedArgument = space === -1 ? '' : resolved.slice(space + 1);
	// V59 : `.évaluer ln x en x=1` réclamait « les valeurs de l et n ». Le même
	// refus que sur une ligne de calcul, pour TOUTE commande de calcul (y
	// compris `.taylor sin ordre 5`, que l'atelier ne lisait déjà pas). Les
	// simulations lisent des noms de listes, pas des expressions
	if (SIMULATIONS[known.name] === undefined) {
		const bare = bareFunctionRefusal(typedArgument);
		if (bare !== null) return { kind: 'refus', message: bare };
	}
	// V58 : `.dériver f` avec f en erreur répondait `d/dx(f) = 0`. Les
	// simulations lisent des noms de listes, pas des objets à calculer
	if (SIMULATIONS[known.name] === undefined) {
		const broken = brokenObjectRefusal(session.atelier, typedArgument);
		if (broken !== null) return { kind: 'refus', message: broken };
		// P9 : `.dériver A` répondait `d/dA(A) = 1` — le refus d'un calcul. Lu dans
		// le TEXTE : l'argument porte des mots-clés (`en x=1`, `; t`) qu'aucun
		// parseur ne lit en entier
		const figure = figureCitedMessage(
			session.atelier.objects,
			session.atelier.names.filter((n) => citesName(typedArgument, n))
		);
		if (figure !== null) return { kind: 'refus', message: figure };
	}
	const recurrence = session.atelier.objects.find(
		(o) =>
			o.kind === 'sequence' &&
			o.mode === 'recurrence' &&
			new RegExp(`(?<![A-Za-z_])${o.name}\\s*(?:\\(|_)`).test(typedArgument)
	);
	if (recurrence !== undefined) {
		return {
			kind: 'refus',
			message: `« ${recurrence.name} » est une suite récurrente : les commandes ne s'en servent pas. Ses termes se calculent un par un, comme ${recurrence.name}(5).`
		};
	}

	// Une fonction en attente citée (V56) : refus, avant toute substitution.
	// `.évaluer` reçoit la valeur du paramètre après `en` (E6) ; les
	// simulations lisent des noms de listes
	if (name !== 'eval' && SIMULATIONS[known.name] === undefined) {
		const pendingRefused = pendingFunctionRefusal(session, typedArgument, known.name);
		if (pendingRefused !== null) return { kind: 'refus', message: pendingRefused };
	}

	// `.variations f⁻¹` : f sans réciproque, le refus de `.réciproque f`
	if (known.name !== 'reciprocal') {
		const inverse = reciprocalRefusalIn(session.atelier.memory, typedArgument);
		if (inverse !== null) return { kind: 'refus', ...inverse };
	}
	// `.réciproque f [sur I]` lit un NOM de fonction : avant la substitution des
	// noms, qui en ferait une expression (lot 3 de la réciproque)
	if (known.name === 'reciprocal') {
		return reciprocalCommand(session.atelier, input, typedArgument, (text) =>
			withPiCommand(decimalCommaInput(text))
		);
	}

	const simulation = SIMULATIONS[known.name];
	if (simulation !== undefined) {
		const seed = (session.seed ?? randomSeed)();
		const outcome = simulation(session.atelier, typedArgument, seed);
		return outcome.ok
			? {
					kind: 'commande',
					input,
					output: outcome.text,
					...(outcome.chart && { chart: outcome.chart })
				}
			: { kind: 'refus', message: outcome.message };
	}

	// L'argument reçoit les EXPRESSIONS, pas les noms — règle du §6 bis, ici
	// appliquée à la commande tapée à la main.
	// ⚠️ Les dérivées d'abord (`f'(x)` → son expression), puis les noms : sans
	// ça, `f'(x)` perdait son `f` et devenait `(x^2-3x)'(x)`, illisible —
	// `.resoudre f'(x)=0` répondait « Je n'ai pas su lire » (2026-10-05)
	// `π` → `\pi` (la constante) pour une commande de CALCUL seulement : les
	// commandes de données sont sorties plus haut (`SIMULATIONS`), où `π` est
	// une modalité comme une autre — `.filtrer L = π` (revue #911)
	// La virgule décimale (`0,5x`) lue avant tout : l'atelier l'affiche, l'élève
	// la recopie. `12,15,9` ou `max(1,2)` : refusés, avec la forme corrigée
	const typedRead = readTypedPart(typedArgument, input, {
		series: SERIES_COMMANDS.has(known.name)
	});
	if (!typedRead.ok) return { kind: 'refus', message: typedRead.message };
	const typedRaw = space === -1 ? '' : withPiCommand(typedRead.text.replace(/’/g, "'"));
	// `.dériver u_3 x^2` : le terme u_3, comme sur une ligne de calcul (2026-10-19) ;
	// pas pour une commande d'écriture (`.latex u_3` écrit ce qui est tapé)
	const rawArgument =
		calculation && !WRITING_COMMANDS.has(name)
			? indexedTermsInArgument(session.atelier, name, typedRaw)
			: typedRaw;
	const mixed = mixedNotationMessage(rawArgument);
	if (mixed !== null) return { kind: 'refus', message: mixed };
	const derived = derivedSequence(session, rawArgument);
	if (derived !== null) {
		return {
			kind: 'refus',
			message: `« ${derived} » est une suite : elle ne se dérive pas.`
		};
	}
	// `f'(x)` → son expression d'abord, puis les noms (voir plus haut)
	// `f⁻¹` aussi, calculée à la volée comme `f'` (décision (1) de David)
	// Puis un angle pris par un sin, cos, tan devient un nombre de radians : le
	// moteur ne calcule pas `cos((π/3)[rad])` (`.résoudre h(x)=1`, h(x) = cos(60°)·x)
	// Pas pour une commande d'ÉCRITURE (`.latex`, `.texte`…) : elle montre
	// l'expression telle quelle, pas sa valeur (revue : `.latex cos(60[°])` → `1 / 2`)
	// Pas pour `.simplifier`, `.développer`, `.résoudre` non plus : leurs étapes
	// lisent les degrés et disent la valeur remarquable (`cos(60°) = 1/2`, chantier
	// valeurs-remarquables) ; convertir ici la calculait en silence. Le moteur de
	// `.résoudre` reçoit, lui, l'argument converti (plus bas, `engineArgument`)
	const inRadians = (text: string | null): string | null =>
		text === null || WRITING_COMMANDS.has(name) || DEGREES_READ.has(name)
			? text
			: radiansInText(text, session.atelier.functionNames);
	// Les étapes de `.intégrer` et `.dériver` lisent un angle en nombre de radians,
	// comme le moteur les lisait avant que le registre ne lise les degrés lui-même
	const stepsInRadians = (text: string): string =>
		radiansInText(text, session.atelier.functionNames);
	const substitute = (text: string): string | null =>
		inRadians(
			!text.includes("'") && !citesReciprocal(session.atelier.memory, text)
				? substituteNames(session, text)
				: (expandCommandArgument(session.atelier.memory, text) ??
						substituteNames(session, expandInput(session.atelier.memory, text)))
		);
	// `.limite EXPR en POINT` : lue AVANT la substitution des noms — `en 0 à
	// droite` n'est pas une expression, et `a` (une valeur) y est le mot `à`
	if (known.name === 'limit') {
		return limitCommand(
			{ atelier: session.atelier, substitute, unreadable: UNREADABLE_COMMAND },
			input,
			rawArgument
		);
	}
	if (piecewiseEquation?.kind === 'solvable') {
		const outcome = solvePiecewiseEquation(
			session.atelier,
			piecewiseEquation,
			rawArgument,
			substitute
		);
		if (!outcome.ok) return { kind: 'refus', message: outcome.message };
		return {
			kind: 'commande',
			input,
			output: outcome.solved.answer,
			latex: outcome.solved.answer,
			steps: outcome.solved.steps
		};
	}
	const argument = substitute(rawArgument);
	if (argument === null) return { kind: 'refus', message: UNREADABLE_COMMAND };
	// Décision a : `.domaine f` d'une fonction définie sur un intervalle
	const chosenDomain =
		name === 'domain'
			? chosenDomainAnswer((n) => session.atelier.get(n), typedArgument, argument)
			: null;
	if (chosenDomain !== null) return { kind: 'commande', input, output: chosenDomain };
	// ⚠️ **Certaines commandes ne vont PAS au moteur.** Il ne les connaît pas
	// et répondrait « Unknown command », en anglais (ou, pour `factor` et
	// `expand`, l'Atelier appelle le même calcul que le registre et y ajoute ses
	// étapes). On sort donc ici, avant `engine.execute` — sans repli : ce que
	// rend `runAtelierCommand` est tout ce que l'élève verra.
	if (ATELIER_ONLY_COMMANDS.has(known.name)) {
		const mode = engine.getEvalState().mode === 'decimal' ? 'decimal' : 'exact';
		return runAtelierCommand(known.name, input, argument, mode);
	}

	const gridCall = gridFunctionCalledIn(rawArgument);
	if (gridCall !== null) return { kind: 'refus', message: gridCall };
	const unknown = findUnknownFunctionCall(rawArgument);
	if (unknown !== null) {
		const grid = gridFunctionInCalcul(unknown);
		return { kind: 'refus', message: grid ?? unknownFunctionMessage(unknown) };
	}

	// Les commandes à mots-clés (`de … à`, `pour`, `en`, `ordre`, `dans`, `et` —
	// décisions de David, 2026-10-08) : lues sur la saisie TAPÉE, avant que les
	// noms soient remplacés (`a` est aussi le mot-clé `à`), puis remplacées
	// partie par partie et récrites pour le moteur
	const keyworded = isKeywordCommand(name) && space !== -1 ? name : null;
	const reading = keyworded === null ? null : readCommandArguments(keyworded, rawArgument);
	if (reading !== null && !reading.ok) return { kind: 'refus', message: reading.message };
	const typedArgs = reading?.args ?? null;
	if (
		name === 'equiv' &&
		typedArgs !== null &&
		typedArgs.other === null &&
		!rawArgument.includes('===')
	) {
		return {
			kind: 'refus',
			message: 'Écris « et » entre les deux expressions : .équivalent (x+1)^2 et x^2+2x+1'
		};
	}
	// `.évaluer 2a en a=1` alors que `a` est posé dans l'atelier : l'atelier
	// le remplace avant le moteur, qui répondait « « a » n'apparaît pas dans
	// 2(5) », illisible (décision de David, 2026-10-14)
	const posed =
		name === 'eval'
			? typedArgs?.assignments.find((a) => session.atelier.get(a.name)?.kind === 'value')
			: undefined;
	if (posed !== undefined) {
		const definition = session.atelier.get(posed.name)?.definition ?? '';
		return {
			kind: 'refus',
			message: `${posed.name} vaut déjà ${definition} dans l'atelier : retire « ${posed.name}=${posed.value} », ou efface ${posed.name} avant.`
		};
	}
	// `.évaluer` remplace aussi une fonction en attente d'un paramètre (E6)
	const substituteArgument =
		name === 'eval'
			? (text: string): string | null =>
					!text.includes("'") && !citesReciprocal(session.atelier.memory, text)
						? inRadians(substituteNames(session, text, true))
						: substitute(text)
			: substitute;
	const args = typedArgs === null ? null : substituteArguments(typedArgs, substituteArgument);
	if (typedArgs !== null && args === null) return { kind: 'refus', message: UNREADABLE_COMMAND };

	// `.dériver f` : la cible tapée, sans sa variable ni son `(x)`. Une
	// fonction de l'atelier est rangée en x (#905), même quand son expression
	// n'en contient pas : `f(x) = k` se dériverait sinon en k, et répondrait 1.
	const typedTarget = typedArgs?.expression ?? typedArgument;
	const diffTarget = /^(.+?)\s*(?:\(\s*x\s*\))?$/.exec(typedTarget)?.[1] ?? typedTarget;
	const derivesFunction = name === 'diff' && session.atelier.get(diffTarget)?.kind === 'function';

	// La variable : tapée, sinon x pour une fonction de l'atelier, sinon devinée
	// (x présent → x ; une seule lettre → elle ; plusieurs sans x → refus)
	// Une fonction de l'atelier se traite dans SA lettre (#905, décision de
	// David 2026-10-08) : rangée en x, son expression est récrite en t, et le
	// calcul se fait en t. Plusieurs lettres mêlées : en x, et on le dit.
	// ⚠️ Seulement si la variable n'est pas tapée, ou si c'est SA lettre : avec
	// f(t) = t³, `.dériver f pour x` lit f en x (comme sur main, f est rangée
	// en x) au lieu de dériver t³ par rapport à x (revue #962).
	const letter =
		typedArgs === null || name === 'equiv' ? null : functionLetterOf(session, typedArgs.expression);
	// `.évaluer` : la lettre des fonctions citées est celle de la valeur tapée
	// (`en t=2`) ; à plusieurs lettres (E6), celle qui porte leur nom
	const evalAssignment =
		typedArgs === null
			? null
			: typedArgs.assignments.length === 1
				? typedArgs.assignments[0]
				: (typedArgs.assignments.find(
						(a) => a.name === (letter?.kind === 'single' ? letter.letter : INTERNAL_LETTER)
					) ?? null);
	const typedVariable = typedArgs?.variable ?? evalAssignment?.name ?? null;
	const rewrites =
		letter?.kind === 'single' && (typedVariable === null || typedVariable === letter.letter);
	let finalArgs =
		args === null || !rewrites || letter?.kind !== 'single'
			? args
			: {
					...args,
					expression: renameVariable(
						args.expression,
						INTERNAL_LETTER,
						letter.letter,
						'url',
						session.atelier.functionNames
					),
					variable: name === 'eval' ? args.variable : (args.variable ?? letter.letter)
				};
	const letterNote =
		letter?.kind === 'mixed' && typedVariable === null
			? 'Fonctions écrites avec des lettres différentes : calcul en x.'
			: null;
	if (finalArgs !== null && finalArgs.variable === null && name !== 'eval' && name !== 'equiv') {
		const parsed = parseCommandExpression(finalArgs.expression).ast;
		if (derivesFunction) finalArgs = { ...finalArgs, variable: INTERNAL_LETTER };
		else if (parsed !== undefined) {
			const guessed = guessedVariable(
				parsed,
				calculationContextOf(session.atelier.memory).values.keys(),
				`.${known.french}`
			);
			if (!guessed.ok) return { kind: 'refus', message: guessed.message };
			if (guessed.variable !== 'x') finalArgs = { ...finalArgs, variable: guessed.variable };
		}
	}
	// Lot 2 de l'intervalle : `.résoudre` et `.variations` travaillent sur
	// l'ensemble des fonctions citées (`f(x) = x^2 sur [0;+∞[`), croisé avec
	// un `dans` tapé ; le moteur le reçoit par ce mot
	// L'ensemble des fonctions citées : `.résoudre` et `.variations` y travaillent
	// (lot 2), `.intégrer` et `.évaluer` refusent ce qui en sort (décision b)
	const cited =
		(name === 'solve' || name === 'variations' || name === 'integrate' || name === 'eval') &&
		typedArgs !== null &&
		finalArgs !== null
			? citedReciprocalInterval(
					session.atelier.memory,
					typedArgs.expression,
					(name === 'eval' ? evalAssignment?.name : finalArgs.variable) ?? INTERNAL_LETTER,
					(typed) =>
						citedIntervalDomain(
							(n) => session.atelier.get(n),
							typed,
							(name === 'eval' ? evalAssignment?.name : finalArgs?.variable) ?? INTERNAL_LETTER
						)
				)
			: null;
	if (cited?.kind === 'composed') {
		return { kind: 'refus', message: composedMessage(cited), ...notesOf(letterNote) };
	}
	const get = (n: string) => session.atelier.get(n);
	const outsideRefusal =
		cited === null || typedArgs === null
			? null
			: name === 'eval' && evalAssignment !== null
				? valueOutsideRefusal(get, cited, evalAssignment.value)
				: name === 'integrate' && typedArgs.bounds !== null
					? segmentOutsideRefusal(get, cited, typedArgs.bounds.lower, typedArgs.bounds.upper)
					: null;
	if (outsideRefusal !== null) {
		return { kind: 'refus', message: outsideRefusal, ...notesOf(letterNote) };
	}
	let studied: Domain | null = null;
	if (cited !== null && finalArgs !== null && (name === 'solve' || name === 'variations')) {
		const typedWithin =
			finalArgs.interval === null
				? null
				: parseStudentDomain(finalArgs.interval, finalArgs.variable ?? INTERNAL_LETTER);
		if (typedWithin !== null && !typedWithin.success) {
			return { kind: 'refus', message: UNREADABLE_STUDY_DOMAIN, ...notesOf(letterNote) };
		}
		studied = typedWithin === null ? cited.domain : intersect(typedWithin.domain, cited.domain);
		if (isEmpty(studied)) {
			return {
				kind: 'refus',
				message: `Aucun nombre de ${finalArgs.interval ?? ''} n'est dans l'ensemble de définition de ${cited.name}, ${intervalText(cited.domain)}.`,
				...notesOf(letterNote)
			};
		}
		finalArgs = { ...finalArgs, interval: formatInterval(studied) };
	}
	const commandArgument = finalArgs === null ? argument : writeCommandArguments(finalArgs);
	// `.résoudre` reçoit les degrés tels quels : le registre les lit (valeur
	// remarquable calculée, angle quelconque gardé — registre-reference, PR 2c)
	const engineArgument = commandArgument;
	const executed = space === -1 ? `.${known.name}` : `.${known.name} ${engineArgument}`;

	// `.évaluer sin(x) en x=30°` : le moteur remplace x et rend `sin((π/6)[rad])`,
	// non calculé ; l'angle y devient un nombre de radians (revue de la PR « 60° »)
	const executedResult = calculate(session, executed);
	// `.dériver f` : la fonction citée par son nom seul garde son nom, `f'(x) = 2x`
	// (David, 2026-11-30) ; l'Atelier a remplacé f par sa formule, il la nomme lui-même
	const derivativeName =
		name === 'diff' ? derivativeNameOf(session, typedTarget, typedArgs?.variable ?? null) : null;
	const result =
		name === 'eval'
			? evaluatedInRadians(executedResult)
			: derivativeName === null
				? executedResult
				: namedDerivative(executedResult, derivativeName);
	// V57 : une résolution qui DIVISE par un paramètre (`a x = 0` → x = 0, faux
	// pour a = 0) refuse plutôt que de répondre (Q5, David, 2026-10-14). Le refus
	// vit dans le registre depuis la PR 2c (registre-reference) : l'Atelier dit le
	// sien, avant les étapes — les valeurs posées sont celles du même moteur
	// De même pour une intégrale bornée qui dépend du paramètre sans le dire
	// (`1/x de 1 à a` → ln|a|, faux si a ⩽ 0 ; `1/(x-a) de 0 à 1` ; `x^a de 0 à 1`),
	// refusée par le registre depuis la PR `.intégrer` (`integral-parameters.ts`)
	if (
		(name === 'solve' || name === 'integrate') &&
		!result.success &&
		result.error?.code === PARAMETER_DEPENDS
	) {
		return { kind: 'refus', message: result.error.message, ...notesOf(letterNote) };
	}
	// `fromCommand` : pour une commande, `result.ast` porte l'ENTRÉE. Le rendre
	// afficherait « x^2 » là où `.dériver x^2` répond « 2x » (voir `render.ts`).
	const rendered = renderResult(result, { fromCommand: true });
	const noted = notesOf(letterNote);

	// Un refus que le moteur adresse à l'élève, en français (`.dériver x^2 ; ab`
	// : « « ab » n'est pas une variable. », `.dériver sin x` : « Écris sin(x)… ») :
	// montré tel quel, AVANT les étapes — qui, elles, liraient `sin x` autrement —
	// et pas noyé dans « Je n’ai pas su lire » (revue #880)
	if (!result.success && STUDENT_FACING_ERRORS.has(result.error?.code ?? '')) {
		// `.intégrer \frac1x de -1 à 1` : le refus garde le message du moteur, et
		// porte les étapes du refus rédigé quand elles concordent (décision de
		// David, 2026-10-13) — « non définie en x = 0, qui appartient à [−1 ; 1] »
		const explained =
			name === 'integrate' &&
			result.error?.code === 'INTEGRAL_UNDEFINED' &&
			finalArgs !== null &&
			finalArgs.bounds !== null
				? integrateRefusalSteps({
						expression: finalArgs.expression,
						variable: finalArgs.variable,
						bounds: finalArgs.bounds
					})
				: null;
		// Le refus de `.évaluer` qui propose une commande la cite telle que
		// l'élève l'a tapée : `.évaluer f en …`, pas `.évaluer (ax) en …`
		const engineMessage = result.error?.message ?? UNREADABLE_COMMAND;
		const message =
			name === 'eval' && finalArgs !== null && typedArgs !== null
				? engineMessage.replace(
						`.évaluer ${finalArgs.expression} en `,
						`.évaluer ${typedArgs.expression} en `
					)
				: engineMessage;
		return {
			kind: 'refus',
			message,
			// Le refus de `.évaluer` cite la valeur en formule : `$x = 1$`
			...(result.error?.code === VALUE_FORBIDDEN && { formulas: true as const }),
			...(explained !== null && { steps: explained.steps, ...summaryField(explained) }),
			...noted
		};
	}

	// ⚠️ **Les étapes remplacent le formateur de terminal, jamais la réponse.**
	// `solveSteps` rend `null` dès qu'il ne sait pas faire (degré ≥ 3, non
	// polynomial, paramètre, liste qui ne conclut pas) : la ligne garde alors
	// exactement ce qu'elle affichait avant ce lot.
	//
	// ⚠️ **On ne conditionne PAS au succès du moteur.** Sur une inéquation il
	// échoue et ne rend rien — mesuré, `.résoudre 2x+1<7` affichait une ligne
	// entièrement vide, sans même un message. Les étapes sont alors la seule
	// chose que l'élève recevra.
	// ⚠️ **Le bouton et la commande doivent dire la MÊME chose** — leçon du lot
	// `.résoudre`, où seul l'un des deux chemins avait d'abord été branché.
	// Ici il n'y a pas d'objet à nommer, donc la dérivée est rendue seule.
	if (name === 'diff') {
		// `.dériver f` sur une fonction de l'atelier crée la carte `f′`, comme le
		// bouton, et le DIT comme lui (phase 0 `/grapheur` §2 D3 ; revue 3a, C2).
		// Sur une expression, rien à créer (L4).
		const note = derivesFunction
			? derivativeNote(session.atelier.createDerivative(diffTarget))
			: null;
		const notes = notesOf(letterNote, note);
		// Les étapes dérivent la même chose que le moteur, variable comprise ; elles
		// lisent un angle en nombre de radians (le registre lit les degrés lui-même),
		// et l'écrivent comme tapé, `cos(20°)`, comme la réponse
		const derivedExpression = finalArgs?.expression ?? argument;
		const derived = deriveSteps(
			stepsInRadians(derivedExpression),
			undefined,
			finalArgs?.variable ?? undefined,
			typedAngleWriting(derivedExpression, finalArgs?.variable ?? DEFAULT_VARIABLE)
		);
		if (derived !== null) {
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				// La réponse du registre, qui fait foi (registre-reference, D1) ; les
				// étapes y aboutissent (R5, `deriver-registre.test.ts`)
				latex:
					result.success && result.answer !== undefined
						? answerShown(result.answer)
						: derived.answer,
				steps: derived.steps,
				...summaryField(derived),
				...(result.success &&
					result.restriction !== undefined && { restriction: result.restriction }),
				...notes
			};
		}
		// Pas d'étapes (`sec(3x)`) : la réponse du registre
		if (result.success && result.answer !== undefined) {
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				latex: answerShown(result.answer),
				...(result.restriction !== undefined && { restriction: result.restriction }),
				...notes
			};
		}
		if (note !== null) return { kind: 'commande', input, output: rendered.text, ...notes };
	}

	// La réponse est celle du registre (`.simplify`, keep-domain.ts : le domaine
	// gardé, ADR 0032 S3) ; les étapes et le bouton « Simplifier pour x ≠ 0 »
	// sont de l'Atelier, et sortent du même calcul (garde : simplifier-registre).
	// Avec des étapes, la ligne affichée est leur fin : le même calcul, sur la
	// ligne lue par l'Atelier — le registre lit en LaTeX ce que la détection ne
	// tranche pas (`x*0/x` : `(x·0)/x`), et la dernière étape le contredirait.
	if (name === 'simplify') {
		const answer =
			result.success && result.answer !== undefined
				? degreeSignWritten(displayUnitsInLatex(result.answer))
				: undefined;
		const simplified = simplifySteps(argument);
		if (simplified !== null) {
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				latex: simplified.answer,
				...(simplified.steps.length > 0 && { steps: simplified.steps }),
				...summaryField(simplified),
				...(simplified.alternative !== undefined && { alternative: simplified.alternative })
			};
		}
		// Rien à simplifier pour le moteur pédagogique (`2(x+3)`, `ln(x) − ln(x)`) :
		// le registre a gardé le domaine ; le bouton montre le calcul du moteur
		if (answer !== undefined) {
			const typed = astOf(argument, 'text');
			const guarded =
				typed === null
					? undefined
					: guardedAnswer(writtenKeepingDomain(typed), simplify(typed).result);
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				// `cos(20°)`, gardé en degrés depuis que `.simplifier` les lit lui-même
				latex: answer,
				...(guarded?.alternative !== undefined && { alternative: guarded.alternative })
			};
		}
	}

	// ⚠️ `.variations` rendait le bloc d'un terminal (`{-2}/{(2x-1)^2}`, `-inf`,
	// « decroissante ») : la dérivée en LaTeX, le tableau quand il se dessine,
	// le détail à déplier — comme le bouton « Variations » (2026-10-09)
	if (name === 'variations' && result.success) {
		const rendering = variationsRendering(
			finalArgs?.expression ?? argument,
			'f',
			finalArgs?.variable ?? undefined,
			finalArgs?.interval ?? null
		);
		if (rendering !== null) {
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				latex: rendering.answer,
				steps: rendering.steps,
				...(rendering.table !== undefined && { table: rendering.table }),
				...noted
			};
		}
	}

	// `dans [a ; b]` tapé seul : pas d'étapes, le moteur restreint. L'ensemble
	// d'une fonction citée (lot 2) : les étapes sur ℝ, puis le tri des solutions
	const solved =
		name === 'solve' && finalArgs !== null && (finalArgs.interval === null || studied !== null)
			? solveSteps(
					finalArgs.variable === null
						? finalArgs.expression
						: `${finalArgs.expression} ; ${finalArgs.variable}`,
					studied ?? undefined,
					cited?.kind === 'restricted' ? cited.conditions : []
				)
			: null;
	if (solved !== null) {
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			latex: solved.answer,
			steps: solved.steps,
			...summaryField(solved),
			...stepsAlternative(solved),
			...noted
		};
	}

	// Une inéquation que le moteur a LUE sans savoir la résoudre : on le dit, et
	// pas « Je n'ai pas su lire » — APRÈS les étapes, qui savent parfois faire
	// Même chose pour une équation qu'aucun solveur ne traite (`x^5+x+1=0`,
	// un paramètre : `u_0*q^n=10 pour n`) : refus en français (revue, 2026-10-09)
	if (
		name === 'solve' &&
		!result.success &&
		(result.error?.code === INEQUALITY_UNSOLVED || result.error?.code === EQUATION_UNSOLVED)
	) {
		// Un paramètre : le message de l'atelier, le même que pour `a x = 0`
		// (« Le résultat dépend de q et u_0 : … »), pas celui du moteur
		// (les lettres viennent du moteur : il sait lire `u_0`, `getVariables` y voit u)
		const letters = /^La solution dépend de (.+) : je ne sais pas encore/.exec(
			result.error.message
		)?.[1];
		const message =
			letters === undefined ? result.error.message : dependsOnMessage(letters.split(', '));
		return { kind: 'refus', message, ...noted };
	}

	// Pas d'étapes (degré ≥ 3, transcendante, trigonométrique) : les solutions
	// du moteur, en LaTeX — bâties sur son résultat STRUCTURÉ (`solve-latex.ts`).
	// Sans lui, la ligne montrait le texte du terminal,
	// « x = 0 ou x = {1/2}sqrt(2) ou x = -{1/2}sqrt(2) » (2026-10-08).
	if (name === 'solve' && result.success && result.latex !== undefined) {
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			// `cos(20°)`, gardé en degrés depuis que `.résoudre` les lit lui-même (PR 2c)
			latex: degreeSignWritten(displayUnitsInLatex(result.latex)),
			...solutionsAlternative(result),
			...noted
		};
	}

	// Une primitive non trouvée (`.intégrer 1/(x^2-2)`) : le moteur écrit sa
	// ligne de terminal, « ∫ … : Non résolu / Technique tentée … », que la ligne
	// montrait telle quelle (mesuré le 2026-10-14) — l'élève lit son refus
	// (Seule la branche « Non résolu » a une sortie : une erreur de lecture, sans
	// sortie, garde le repli « Je n'ai pas su lire » plus bas — revue)
	if (
		name === 'integrate' &&
		!result.success &&
		result.error?.message !== undefined &&
		rendered.text.trim() !== ''
	) {
		return { kind: 'refus', message: result.error.message, ...noted };
	}

	// Le moteur a échoué SANS RIEN DIRE (erreur de lecture) : une ligne vide ne
	// dit rien à l'élève — mesuré, `.deriver )(` et `.resoudre )` (2026-10-05)
	if (!result.success && rendered.text.trim() === '') {
		return { kind: 'refus', message: UNREADABLE_COMMAND, ...noted };
	}

	// `.taylor` : l'exception à `fromCommand` — son `result.ast` est le
	// POLYNÔME rendu, pas l'entrée (voir `taylor.command.ts`). Sans lui, la
	// ligne montrait le texte du terminal, « 1+x+{1/2}x^2 » (2026-10-06).
	if (name === 'taylor' && result.success && result.answer !== undefined) {
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			// La réponse du registre, qui fait foi (registre-reference, D1)
			latex: answerShown(result.answer),
			...noted
		};
	}

	// `.convertir` : même exception — son `result.ast` est la grandeur égale à sa
	// conversion (`12,3 km = 12300 m`, phase 0 grandeurs, lot A)
	if (name === 'convert' && result.success && result.ast !== undefined) {
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			latex: displayUnitsInLatex(toLatex(result.ast)),
			...solutionsAlternative(result),
			...noted
		};
	}

	// `.intégrer` : même exception — son `result.ast` est la PRIMITIVE, ou la
	// VALEUR d'une intégrale définie (voir `integrate.command.ts`). Sans lui, la
	// ligne montrait le texte du terminal, « ∫ x^2 dx = {1/3}x^3 + C » (2026-10-08).
	//
	// « Comment ? » : les étapes de `pedagogical-integration`, seulement quand
	// elles confirment ce que dit le moteur et n'ont aucun coefficient caché
	// (`integrate-steps.ts`) — sinon la ligne reste celle du moteur, seule.
	// Un pôle dans [a ; b] sort plus haut, en refus, avec les étapes du refus
	// rédigé quand elles concordent (`integrateRefusalSteps`).
	if (name === 'integrate' && result.success && result.answer !== undefined) {
		const integrated =
			finalArgs === null || result.ast === undefined
				? null
				: integrateSteps(
						{
							expression: stepsInRadians(finalArgs.expression),
							variable: finalArgs.variable,
							bounds: finalArgs.bounds
						},
						result.ast,
						// L'angle tapé en degrés, écrit comme dans la réponse (`cos(20°)`)
						typedAngleWriting(finalArgs.expression, finalArgs.variable ?? DEFAULT_VARIABLE)
					);
		// La réponse du registre, qui fait foi (registre-reference, PR `.intégrer`) :
		// forme réduite d'une valeur à paramètre (V56), un seul registre pour les
		// décimaux (R5, Q42 b, Q49), conditions « (a ≠ 0) » (Q3, V61), `ln|x|`,
		// angle gardé en degrés — écrits par `integrate.command.ts`
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			latex: answerShown(result.answer),
			...(integrated !== null && { steps: integrated.steps, ...summaryField(integrated) }),
			...noted
		};
	}

	// `.domaine` : la réponse est une FORMULE, `D = …`, écrite comme la
	// conclusion des étapes ; le texte du terminal (« Expression »,
	// « Condition ») n'est plus montré (décision Q5 de David, 2026-10-13).
	// « Comment ? » : les étapes de `pedagogical-domain`, seulement quand
	// elles concluent, par valeur, le domaine du moteur (`domain-steps.ts`).
	// Les refus (`DOMAIN_UNRESOLVED`) sont sortis plus haut, inchangés.
	if (name === 'domain' && result.success && result.ast !== undefined) {
		const line = domainLine(result.ast, finalArgs?.variable ?? DEFAULT_VARIABLE);
		if (line !== null) {
			return {
				kind: 'commande',
				input,
				output: line.text,
				latex: line.latex,
				...(line.steps !== undefined && { steps: line.steps, ...summaryField(line) }),
				...noted
			};
		}
	}

	// `.évaluer` : la réponse est une FORMULE, `f(3) = 9` pour une fonction de
	// l'atelier, la valeur seule pour une expression (décision de David,
	// 2026-10-14) ; le texte du terminal (« Result: 9 (exact) Mode: exact »,
	// en anglais) n'est plus montré
	//
	// « Comment ? » (PR 3) : le remplacement, rédigé ici, puis les étapes
	// collège de `pedagogical-arithmetic`, seulement quand elles concluent la
	// réponse du moteur et ont quelque chose à montrer (`evaluate-steps.ts`).
	// Les refus (`VALUE_FORBIDDEN`) sont sortis plus haut, sans étapes.
	if (name === 'eval' && result.success && result.latex !== undefined) {
		const assignments = finalArgs?.assignments ?? typedArgs?.assignments ?? [];
		// `f(3) = …` : une fonction de l'atelier en UNE valeur ; à plusieurs
		// lettres (E6), la valeur seule, comme pour une expression
		const functionName =
			assignments.length === 1
				? evaluatedFunctionName(session, typedArgs?.expression ?? null)
				: null;
		const single = assignments.length === 1 ? assignments[0].value : null;
		const line = evaluatedLine(result, result.latex, functionName, single);
		const names = new Set(assignments.map((a) => a.name));
		const evaluated =
			finalArgs === null ||
			finalArgs.assignments.length === 0 ||
			result.ast === undefined ||
			citesOtherLetters(session, typedArgs?.expression ?? null, names) ||
			(typedArgs?.assignments ?? []).some((a) => citesOtherLetters(session, a.value, new Set()))
				? null
				: evaluateSteps(
						{
							expression: finalArgs.expression,
							assignments: finalArgs.assignments,
							callLatex: evaluatedCallLatex(functionName, single)
						},
						result.ast,
						result.latex
					);
		return {
			kind: 'commande',
			input,
			output: line.text,
			latex: line.latex,
			...solutionsAlternative(result),
			...(evaluated !== null && { steps: evaluated.steps, ...summaryField(evaluated) }),
			...noted
		};
	}

	return {
		kind: 'commande',
		input,
		output: rendered.text,
		...(rendered.latex && { latex: rendered.latex }),
		...noted
	};
}

/**
 * La fonction de l'atelier qu'évalue `.évaluer f en x=3` (ou `f(x)`), sinon
 * `null` : une expression qui la contient (`f(x)+1`) n'est pas `f`.
 */
function evaluatedFunctionName(session: CalcSession, typed: string | null): string | null {
	if (typed === null) return null;
	const name = /^\s*([^\s(]+?)\s*(?:\(\s*[A-Za-z]\s*\))?\s*$/.exec(typed)?.[1];
	return name !== undefined && session.atelier.get(name)?.kind === 'function' ? name : null;
}

/**
 * La ligne de `.évaluer` : `f(3) = 9` (`\approx` quand c'est arrondi), ou la
 * valeur seule. `latex` est la valeur écrite par le moteur (`eval.command`).
 */
function evaluatedLine(
	result: ReplExecutionResult,
	latex: string,
	functionName: string | null,
	typedValue: string | null
): { readonly text: string; readonly latex: string } {
	const rounded = latex.startsWith('\\approx');
	const ast = result.ast;
	const valueText =
		ast === undefined
			? ''
			: isBoolean(ast)
				? ast.value
					? 'vrai'
					: 'faux'
				: `${rounded ? '≈ ' : ''}${toCustom(ast)}`;
	const value = typedValueOf(typedValue);
	const call = evaluatedCallLatex(functionName, typedValue);
	if (functionName === null || value === undefined || call === null) {
		return { text: valueText, latex };
	}
	// Le texte, homogène : `f(sqrt(2)) = 1+sqrt(2)`, pas `f(\sqrt{2}) = 1+sqrt(2)`
	const text = `${functionName}(${toCustom(value)}) ${rounded ? valueText : `= ${valueText}`}`;
	return { text, latex: rounded ? `${call} ${latex}` : `${call} = ${latex}` };
}

/**
 * La saisie TAPÉE cite-t-elle une autre lettre que celles qu'on remplace
 * (une valeur posée dans l'atelier, `a` dans `.évaluer a x en x=3`, ou dans
 * une valeur, `en x=a` : `letters` est alors vide) ? Ses étapes la feraient
 * disparaître sans le dire : pas d'étapes. Le nom d'une fonction de
 * l'atelier ne compte pas.
 */
function citesOtherLetters(
	session: CalcSession,
	typed: string | null,
	letters: ReadonlySet<string>
): boolean {
	const ast = typed === null ? undefined : parseCommandExpression(typed).ast;
	if (ast === undefined) return true;
	return [...variablesOf(ast, session.atelier.functionNames)].some(
		(name) => !letters.has(name) && session.atelier.get(name)?.kind !== 'function'
	);
}

/**
 * La valeur tapée après `en`, lue. Une valeur posée dans l'atelier (`en x=a`)
 * arrive remplacée entre parenthèses, `(3)` : sans elles, `f(3)` et non
 * `f((3))`.
 */
function typedValueOf(typedValue: string | null): MathNode | undefined {
	let value = typedValue === null ? undefined : parseCommandExpression(typedValue).ast;
	while (value?.type === 'delimiter') value = value.content;
	return value;
}

/**
 * L'appel `f(3)` en LaTeX, ou `null` sans fonction de l'atelier : la tête de
 * la ligne de `.évaluer` et de ses étapes. La valeur tapée telle quelle, une
 * division écrite en fraction : f(1/3) → f(⅓), comme dans un refus
 * (`typedValueLatex`).
 */
function evaluatedCallLatex(functionName: string | null, typedValue: string | null): string | null {
	const value = typedValueOf(typedValue);
	if (functionName === null || value === undefined) return null;
	const argument = typedValueLatex(value);
	const plain = isNumber(value) || (isOpposite(value) && isNumber(value.operand));
	return plain ? `${functionName}(${argument})` : `${functionName}\\left(${argument}\\right)`;
}

/**
 * L'entrée cite-t-elle la dérivée d'un objet qui ne peut rien produire ?
 *
 * ⚠️ Vu à l'écran : `k'` sur un objet en attente rendait « Unexpected token: ' »
 * — un message de parseur, en anglais, là où l'élève attend qu'on lui dise ce
 * qui manque.
 */
function derivativeOfUnusable(session: CalcSession, input: string): string | null {
	for (const match of input.matchAll(/([A-Za-z](?:_\d+)?)['\u2019]/g)) {
		const object = session.atelier.get(match[1]);
		// `u_3'` : le terme d'une suite, `f_3'` : f(3) — des nombres, sans dérivée
		const term = object === undefined ? indexedTermOf(session.atelier, match[1]) : null;
		if (term !== null) {
			return term.kind === 'sequence'
				? `« ${match[1]} » est le terme de rang ${term.index} de la suite ${term.base} : un nombre, il n'a pas de dérivée.`
				: `« ${match[1]} » désigne ${term.base}(${term.index}) : un nombre, il n'a pas de dérivée. Pour la dérivée en ${term.index} : ${term.base}'(${term.index}).`;
		}
		if (object === undefined) {
			return `« ${match[1]} » n'existe pas : sa dérivée non plus.`;
		}
		// ⚠️ **Seule une définition ILLISIBLE bloque la dérivation.**
		//
		// Un objet « en attente » se dérive très bien : `k(x) = bx` ne peut pas
		// être ÉVALUÉ — on ne connaît pas `b` — mais `k'(x) = b` se calcule sans
		// rien savoir de `b`. Mesuré : `mathAST` rend `b*x → b`, `a*x+b → a`,
		// `b*sin(x) → b·cos(x)`.
		//
		// Mon premier garde confondait les deux et refusait une dérivée
		// parfaitement légitime — relevé par David.
		if (object.status === 'error') {
			return object.message ?? `« ${match[1]} » ne se lit pas : sa dérivée non plus.`;
		}
		// Q3 (fonctions-par-morceaux) : la dérivée d'une fonction par morceaux, pas encore
		const piecewise = piecewiseCitedIn(session.atelier, match[1]);
		if (piecewise !== null) return piecewiseCommandMessage(piecewise, 'la dérivée');
	}
	return null;
}

/**
 * Traiter ce que l'élève vient de taper.
 *
 * ⚠️ Chaque calcul reçoit le contexte de calcul de la mémoire des objets
 * (`calculate`, ADR 0048) : c'est ce qui fait que `f(2)` répond sans que l'élève
 * redéclare `f` (§2 N3, option B).
 */
export function runInput(
	session: CalcSession,
	text: string,
	provenance: Provenance = 'text'
): CalcResult {
	// `avec x ≠ 0` / `dans ]0;+∞[` (tidy-conditions, § 3) : l'hypothèse est
	// coupée AVANT tout calcul, la ligne se calcule sans elle, puis la lit
	const split = provenance === 'text' ? hypothesisOf(session, text) : null;
	if (split !== null && !split.reading.ok) return { kind: 'refus', message: split.reading.message };
	const line = split === null ? text : split.split.expression;
	const computed = computeInput(session, line, provenance);
	const assumed =
		split === null || !split.reading.ok
			? computed
			: split.command === 'diff'
				? derivativeUnder(computed, text, split.reading.hypotheses)
				: withHypotheses(computed, text, split.reading.hypotheses, split.split.written);
	return resultWithDegreeSign(
		resultWithDecimalComma(
			measureLine(
				session.atelier,
				line,
				approximatedResult(
					session.atelier,
					line,
					withDomainMode(assumed, session.atelier.domainMode, split !== null)
				)
			)
		)
	);
}

/** Les commandes qui lisent `avec` / `dans` comme une hypothèse (§ 3). */
const HYPOTHESIS_COMMANDS = new Set(['simplify', 'factor', 'expand', 'diff']);

/**
 * L'hypothèse d'une ligne, lue ; `null` si la ligne n'en porte pas : pas de
 * mot-clé, une commande qui a son propre `dans` (`.résoudre`), une
 * définition ou une équation (`f(x) = … sur …`).
 */
function hypothesisOf(
	session: CalcSession,
	text: string
): {
	readonly split: HypothesisSplit;
	readonly reading: HypothesesReading;
	/** La commande de la ligne (`diff`), absente pour une expression seule */
	readonly command?: string;
} | null {
	const split = splitHypotheses(text);
	if (split === null) return null;
	const command = /^\.(\S+)\s*(.*)$/s.exec(split.expression);
	let expression = split.expression;
	let name: string | undefined;
	let variable: string | null = null;
	if (command !== null) {
		name = catalogCommandOf(session.engine, command[1])?.name ?? command[1];
		if (!HYPOTHESIS_COMMANDS.has(name)) return null;
		expression = command[2];
		// `.dériver ln(t) pour t dans ]0;+∞[` : `dans` vaut pour la variable tapée
		const typed = name === 'diff' ? readCommandArguments('diff', expression) : null;
		if (typed?.ok === true) ({ expression, variable } = typed.args);
	} else if (expression.includes('=')) {
		return null;
	}
	const ast = astOf(expression, 'text', session.atelier.functionNames);
	const letters =
		variable !== null ? new Set([variable]) : ast === null ? new Set<string>() : getVariables(ast);
	return {
		split,
		reading: readHypotheses(split, letters),
		...(name !== undefined && { command: name })
	};
}

/**
 * `.dériver … avec x > 0` : la restriction effacée que l'hypothèse garantit
 * n'est plus dite ; le reste l'est encore, sans phrase à côté (le même calcul
 * que le registre, `conditionsLeft`). La saisie reste écrite avec son hypothèse.
 */
function derivativeUnder(result: CalcResult, typed: string, hypotheses: Hypotheses): CalcResult {
	if (result.kind !== 'commande') return result;
	const { restriction, ...rest } = { ...result, input: typed };
	if (restriction === undefined) return rest;
	const left = conditionsLeft(restriction.conditions, hypotheses);
	return {
		...rest,
		output: rest.output.replace(restrictionSuffix(restriction.conditions), restrictionSuffix(left)),
		latex: answerShown(answerForConditions(restriction.answer, left)),
		...(left.length > 0 && { restriction: { ...restriction, conditions: left } })
	};
}

/**
 * Une ligne lue sous hypothèse : la simplification du bouton a lieu si
 * l'hypothèse garantit chacune de ses conditions ; sinon la ligne garde et
 * le dit. La saisie reste écrite telle quelle, hypothèse comprise.
 */
function withHypotheses(
	result: CalcResult,
	typed: string,
	hypotheses: Hypotheses,
	written: string
): CalcResult {
	if (result.kind !== 'calcul' && result.kind !== 'commande') return result;
	const echoed = { ...result, input: typed };
	const alternative = result.alternative;
	// Le verdict est celui du moteur (`mathAST/hypotheses`), le même que le registre
	const verdict = hypothesisVerdict(alternative?.domain, hypotheses, written);
	if (alternative === undefined || verdict.kind !== 'applied') {
		// Une expression tapée ne factorise pas : `.simplifier` le fait (revue)
		const note =
			verdict.kind === 'useless' && result.kind === 'calcul'
				? `« ${written} » ne change rien à cette ligne : pour simplifier, écris « .simplifier ${typed} ».`
				: 'note' in verdict
					? verdict.note
					: `« ${written} » ne change rien ici.`;
		return { ...echoed, note: joinedNote(result.note, note) };
	}
	const facts = verdict.under;
	// Les étapes de la ligne mènent à l'écriture gardée : sans celles du bouton,
	// aucune (revue : `.développer x(1/x−1) avec x ≠ 0` finissait sur `−x + x/x`)
	const { alternative: _used, steps: _steps, ...kept } = echoed;
	const rest = kept.kind === 'commande' ? (({ summary: _summary, ...r }) => r)(kept) : kept;
	return {
		...rest,
		latex: facts.answer,
		// Le texte de la ligne (historique, export) suit la réponse affichée :
		// `.développer x(1/x−1) avec x ≠ 0` gardait `-x+x/x` sous `−x + 1`
		...(rest.kind === 'commande' && { output: toCustom(facts.ast) }),
		...(alternative.steps !== undefined && { steps: alternative.steps }),
		...(alternative.summary !== undefined && { summary: alternative.summary }),
		...(rest.kind === 'calcul' && { ast: facts.ast })
	} as CalcResult;
}

/**
 * Le réglage « Simplifications qui changent le domaine », lu à la création de
 * la ligne (Q8) : « garder l'écriture » ajoute la note qui propose `avec` (Q5) ;
 * « simplifier en disant la condition » montre la simplification, le bouton
 * revient (Q7). Une ligne sous hypothèse a déjà sa note.
 */
function withDomainMode(result: CalcResult, mode: DomainMode, assumed: boolean): CalcResult {
	if (result.kind !== 'calcul' && result.kind !== 'commande') return result;
	const alternative = result.alternative;
	const facts = alternative?.domain;
	if (alternative === undefined || facts === undefined) return result;
	// L'hypothèse n'a pas suffi : la ligne garde l'écriture, comme sa note le
	// dit, dans les deux modes (tidy-conditions § 5, L1)
	if (assumed) return result;
	if (mode === 'keep') {
		const further = simplifyFurtherNote(facts.conditions, facts.narrows ? facts.ast : undefined);
		return {
			...result,
			note: joinedNote(result.note, further),
			alternative: { ...alternative, outdatedNote: further }
		};
	}
	// Sans écriture mathématique de départ (« rien à factoriser »), rien à basculer
	if (result.latex === undefined) return result;
	// Les étapes de la ligne passent au bouton ; celles du bouton, sur la ligne
	const { steps: _steps, ...rest } =
		result.kind === 'commande' ? (({ summary: _summary, ...r }) => r)(result) : result;
	return {
		...rest,
		latex: alternative.latex,
		...(alternative.steps !== undefined && { steps: alternative.steps }),
		...(alternative.summary !== undefined && { summary: alternative.summary }),
		...(rest.kind === 'calcul' && { ast: facts.ast }),
		alternative: {
			label: alternative.back ?? alternative.label,
			back: alternative.label,
			latex: result.latex,
			...(result.steps !== undefined && { steps: result.steps }),
			// Une ligne de calcul n'a pas de résumé : seules les commandes en portent
			...(result.kind === 'commande' && result.summary !== undefined && { summary: result.summary })
		}
	} as CalcResult;
}

/** Deux notes d'une ligne, l'une après l'autre. */
function joinedNote(first: string | undefined, second: string): string {
	return first === undefined ? second : `${first} ${second}`;
}

/** Un angle s'écrit `60°` dans la réponse, sans espace (`degrees.ts`). */
function resultWithDegreeSign(result: CalcResult): CalcResult {
	if (result.kind !== 'calcul' && result.kind !== 'commande') return result;
	return {
		...result,
		output: degreeSignWritten(result.output),
		...(result.latex !== undefined && { latex: degreeSignWritten(result.latex) }),
		...(result.alternative !== undefined && {
			alternative: {
				...result.alternative,
				latex: degreeSignWritten(result.alternative.latex)
			}
		})
	};
}

/** Une ligne qui cite une mesure (`AM`, `angle(…)`) ou une grandeur d'angle nommée. */
function citesMeasureOrAngle(atelier: Atelier, text: string): boolean {
	const isPoint = (name: string) => atelier.get(name)?.kind === 'point';
	if (citesMeasure(text, 'text', isPoint)) return true;
	const angles = atelier.angleQuantities();
	if (angles.size === 0) return false;
	const ast = astOf(withoutMeasureCalls(text, 'text'), 'text', atelier.functionNames);
	return (
		ast !== null && [...variablesOf(ast, atelier.functionNames)].some((name) => angles.has(name))
	);
}

/**
 * La réponse d'une ligne de mesure, lisible (revue de la PR 2) : `π/2 rad`, pas
 * `\pi/2 rad` ; une comparaison dit vrai ou faux, sans « ≈ » ; une PUISSANCE
 * d'un angle (`angle(…)^2` → `8100 °^2`) est refusée — choix prudent, noté.
 */
function measureLine(atelier: Atelier, text: string, result: CalcResult): CalcResult {
	if (result.kind !== 'calcul') return result;
	// Toute ligne, pas seulement une mesure : `(60°)^2` écrivait `3600{}^{\circ}^{2}`,
	// que KaTeX ne rend pas (revue de la PR « 60° », la décision des mesures)
	if (result.ast !== undefined && hasAnglePower(result.ast)) {
		return { kind: 'refus', message: ANGLE_POWER_MESSAGE };
	}
	if (!citesMeasureOrAngle(atelier, text)) return result;
	const bare = result.output.replace(/^≈ /, '');
	if (bare === 'true' || bare === 'false') {
		const word = bare === 'true' ? 'vrai' : 'faux';
		return { ...result, output: word, latex: `\\text{${word}}` };
	}
	return { ...result, output: result.output.replace(/\\pi(?![A-Za-z])/g, 'π') };
}

/** Une puissance d'un angle dans l'arbre d'un résultat (`°^2`, `rad^2`) : décidé sur l'ARBRE. */
function hasAnglePower(ast: MathNode): boolean {
	return findNodes(ast, isUnit).some((node) => {
		const unit = (node as Extract<MathNode, { type: 'unit' }>).unit;
		return [...unit.components].some(
			([symbol, exponent]) =>
				(symbol === '°' || symbol === 'rad' || symbol === 'deg') && exponent !== 1
		);
	});
}

/** Une session de calcul par atelier, pour les cartes (`valueAnswerOf`). */
const cardSessions = new WeakMap<Atelier, CalcSession>();

/**
 * Ce que Calcul répond quand on tape le nom de cette valeur — la carte d'une
 * mesure l'affiche tel quel : une seule source de vérité (revue de la PR 2).
 * `null` si Calcul refuse.
 */
export function valueAnswerOf(
	atelier: Atelier,
	name: string
): {
	readonly text: string;
	readonly latex: string;
	/** La valeur approchée que Calcul propose à côté (`≈ 1,4142`), en texte. */
	readonly approximate?: string;
	/** La même valeur en décimal, quand elle l'est exactement (`17/5` → `3{,}4`), en LaTeX. */
	readonly decimalLatex?: string;
	/** L'arbre de la réponse, pour la dire en clair (`√2` plutôt que `sqrt(2)`). */
	readonly ast?: MathNode;
} | null {
	let session = cardSessions.get(atelier);
	if (session === undefined) {
		session = { atelier, engine: new WebReplEngine(), seed: () => 1 };
		cardSessions.set(atelier, session);
	}
	// Le mode de la console (exact / décimal) : la carte dit ce que dit Calcul
	session.engine.getState().mode = atelier.calcMode;
	const result = runInput(session, name);
	if (result.kind !== 'calcul') return null;
	// « Valeur approchée » : `\approx 1{,}4142`, ou `= 3{,}4` quand le décimal est exact
	const alternative = result.alternative?.label === 'Valeur approchée' ? result.alternative : null;
	const shown = alternative?.latex.replace(/^\\approx\s*/, '').trim() ?? '';
	const exactDecimal = shown.startsWith('=');
	return {
		text: result.output,
		latex: result.latex ?? result.output,
		...(result.ast !== undefined && { ast: result.ast }),
		...(alternative !== null && exactDecimal && { decimalLatex: shown.slice(1).trim() }),
		...(alternative !== null && !exactDecimal && { approximate: `≈ ${plainApproximate(shown)}` })
	};
}

/**
 * Une valeur approchée en clair, depuis son LaTeX : `1{,}4142~\mathrm{cm}` →
 * `1,4142 cm`, `36{,}87~{}^{\circ}` → `36,87°` (revue de #1630 : le LaTeX
 * brut s'affichait).
 */
function plainApproximate(latex: string): string {
	return latex
		.replace(/\{,\}/g, ',')
		.replace(/~?\{\}\^\{\\circ\}/g, '°')
		.replace(/~\\(?:mathrm|text)\{([^{}]*)\}/g, ' $1')
		.replace(/\^2/g, '²')
		.replace(/\^3/g, '³');
}

/** Le LaTeX de l'unité d'une grandeur approchée : `°`, `rad` comme le moteur les écrit. */
const APPROXIMATE_UNIT_LATEX: Readonly<Record<string, string>> = {
	'°': '{}^{\\circ}',
	rad: '\\mathrm{rad}'
};

/** La valeur approchée d'un nombre qu'un flottant ne tient plus, tirée de sa valeur exacte. */
function largeApproximationOf(
	ast: MathNode
): { readonly text: string; readonly latex: string } | null {
	const digits = approximateDigitsOf(ast);
	if (digits === null) return null;
	const shown = approximationNode(digits);
	return { text: toCustom(shown), latex: toLatex(shown) };
}

/**
 * La valeur décimale d'un résultat, 4 décimales (`≈ 0,7071` du mode décimal),
 * unité comprise (`36.8699 °`, un angle — décision de David, 2026-10-18), ou `null`.
 */
function approximationOf(
	ast: MathNode | undefined
): { readonly text: string; readonly latex: string } | null {
	if (ast === undefined) return null;
	if (isUnit(ast)) {
		const inner = approximationOf(ast.expression);
		if (inner === null) return null;
		const symbol = formatUnit(ast.unit, 'original');
		const unitLatex = APPROXIMATE_UNIT_LATEX[symbol] ?? `\\text{${symbol}}`;
		return { text: `${inner.text} ${symbol}`, latex: `${inner.latex}~${unitLatex}` };
	}
	const value = evaluate(ast, { mode: 'decimal' });
	if (
		value.status !== 'value' ||
		typeof value.value !== 'number' ||
		!Number.isFinite(value.value)
	) {
		return null;
	}
	const shown = String(Number(value.value.toFixed(4)));
	return { text: shown, latex: shown };
}

/**
 * Une ligne qui cite un objet de valeur APPROCHÉE (`T = angle(B, A, C)`, puis
 * `2T`, `g(1)`) : le moteur rendait une fraction exacte (368699/10000) d'une
 * valeur qui ne l'est pas — elle se dit « ≈ », en décimal (revue de la PR 2).
 */
function approximatedResult(atelier: Atelier, text: string, result: CalcResult): CalcResult {
	if (result.kind !== 'calcul' || result.output.startsWith('≈ ')) return result;
	const approximate = atelier.approximateNames();
	if (approximate.size === 0) return result;
	const ast = astOf(withoutMeasureCalls(text, 'text'), 'text', atelier.functionNames);
	if (ast === null) return result;
	const cited = [
		...variablesOf(ast, atelier.functionNames),
		...findNodes(ast, (n) => n.type === 'function').map((n) => (n as { name?: string }).name ?? '')
	];
	if (!cited.some((name) => approximate.has(name))) return result;
	const shown = approximationOf(result.ast);
	if (shown === null) return result;
	return { ...result, output: `≈ ${shown.text}`, latex: `\\approx ${shown.latex}` };
}

/**
 * Ce qu'affiche une ligne, décimaux écrits à la française (`0,5`, `0{,}5`).
 *
 * L'arbre (`ast`) et l'écho (`input`) ne sont pas convertis.
 */
function resultWithDecimalComma(result: CalcResult): CalcResult {
	switch (result.kind) {
		case 'calcul':
			return {
				...result,
				output: decimalCommaText(result.output),
				...(result.latex !== undefined && { latex: decimalCommaLatex(result.latex) }),
				...(result.steps !== undefined && { steps: result.steps.map(decimalCommaStep) }),
				...alternativeWithDecimalComma(result.alternative),
				...(result.note !== undefined && { note: decimalCommaProse(result.note) })
			};
		case 'commande':
			return {
				...result,
				output: decimalCommaText(result.output),
				...(result.latex !== undefined && { latex: decimalCommaLatex(result.latex) }),
				...(result.steps !== undefined && { steps: result.steps.map(decimalCommaStep) }),
				...(result.summary !== undefined && { summary: result.summary.map(decimalCommaStep) }),
				...(result.table !== undefined && { table: decimalCommaDeep(result.table) }),
				...(result.note !== undefined && { note: decimalCommaProse(result.note) }),
				...alternativeWithDecimalComma(result.alternative)
			};
		// La commande que cite un refus se relit avec ses virgules
		// (`decimalCommaInput`) : il les écrit, comme le reste de la ligne
		case 'refus':
			return {
				...result,
				message: decimalCommaProse(result.message),
				...(result.note !== undefined && { note: decimalCommaProse(result.note) }),
				...(result.steps !== undefined && { steps: result.steps.map(decimalCommaStep) }),
				...(result.summary !== undefined && { summary: result.summary.map(decimalCommaStep) })
			};
		default:
			return result;
	}
}

/** L'autre écriture d'une ligne, décimaux à la française comme la ligne elle-même. */
function alternativeWithDecimalComma(alternative: Alternative | undefined): {
	alternative?: Alternative;
} {
	return alternative === undefined
		? {}
		: {
				alternative: {
					...alternative,
					latex: decimalCommaLatex(alternative.latex),
					// La note passe à la virgule (`decimalCommaProse`) : la phrase à
					// retirer aussi, sinon elle ne s'y retrouve plus (revue de E9)
					...(alternative.outdatedNote !== undefined && {
						outdatedNote: decimalCommaProse(alternative.outdatedNote)
					})
				}
			};
}

/**
 * La version résumée des étapes, quand la commande en a une (interrupteur
 * « Résumé / Détaillé » du dépliage) — sinon rien, pas de clé `undefined`.
 */
function summaryField(source: { readonly summary?: readonly RenderedStep[] }): {
	summary?: readonly RenderedStep[];
} {
	return source.summary === undefined ? {} : { summary: source.summary };
}

/** Le nom d'une carte dans les étapes : `f^-1` s'écrit `f^{-1}` en LaTeX. */
function latexName(name: string): string {
	const base = reciprocalOf(name);
	return base === null ? name : `${base}^{-1}`;
}

/**
 * « Réciproque » sur la carte de `name` : la même ligne que `.réciproque name`
 * (carte `f⁻¹` comprise), décimaux à la française.
 */
export function runReciprocal(session: CalcSession, name: string): CalcResult {
	return resultWithDecimalComma(
		reciprocalResult(session.atelier, name, undefined, `.réciproque ${name}`)
	);
}

/** Une action, décimaux à la française — même règle que `resultWithDecimalComma`. */
function outcomeWithDecimalComma(outcome: ActionOutcome): ActionOutcome {
	if (!outcome.ok) return outcome;
	return {
		...outcome,
		output: decimalCommaText(outcome.output),
		...(outcome.latex !== undefined && { latex: decimalCommaLatex(outcome.latex) }),
		...(outcome.steps !== undefined && { steps: outcome.steps.map(decimalCommaStep) }),
		...(outcome.summary !== undefined && { summary: outcome.summary.map(decimalCommaStep) }),
		...(outcome.table !== undefined && { table: decimalCommaDeep(outcome.table) }),
		...alternativeWithDecimalComma(outcome.alternative)
	};
}

/**
 * `u(1,5)` sur une suite EXPLICITE : la virgule est décimale, et un rang
 * décimal n'existe pas. Le moteur, lui, rendait 3 pour `u(n) = 2n`. Même
 * message que pour une récurrence (`recurrenceTermsIn`).
 */
function decimalRankMessage(atelier: Atelier, input: string): string | null {
	for (const [, name, rank] of input.matchAll(TERM)) {
		if (atelier.get(name)?.kind !== 'sequence') continue;
		if (/^\s*[-−]?\d+[.,]\d+\s*$/.test(rank)) {
			return `Le rang de ${name} doit être un entier positif : ${name}(5), pas ${name}(${rank.trim()}).`;
		}
	}
	return null;
}

/** `2,5 h en min` : une grandeur, « en », une unité — rien d'autre (pas de `=`). */
const NATURAL_CONVERSION = /^([^=]*\d[^=]*?)\s+en\s+([^\s=]+)$/;

/**
 * La grandeur et l'unité d'une conversion écrite d'un trait (décision 8 de
 * David, 2026-10-13 : « conversion naturelle `2,5 h en min` »), ou `null`.
 * Mesuré le 2026-10-14 : sans elle, la ligne se lisait comme un produit et
 * montrait « 2,5 h e n m i n », sans refus.
 */
function naturalConversion(input: string): { quantity: string; unit: string } | null {
	const match = NATURAL_CONVERSION.exec(input);
	if (match === null || parseUnit(match[2]) === null) return null;
	return { quantity: match[1].trim(), unit: match[2] };
}

/**
 * Le moteur où la partie gauche d'une conversion est d'abord ESSAYÉE : calculer
 * sur le moteur de l'élève change sa dernière grandeur (`3` l'efface), et une
 * ligne refusée ne doit rien changer (revue : `5 km`, `3 en m` refusé, puis
 * `.convertir m` ne trouvait plus les 5 km). Les objets de l'atelier y sont
 * donnés par le contexte de calcul, comme à tout moteur.
 */
let probeEngine: WebReplEngine | null = null;

/**
 * La grandeur calculée, puis convertie : la même réponse que la ligne suivie de
 * `.convertir`, qui convertit la DERNIÈRE grandeur du moteur. Une partie gauche
 * en erreur rend son erreur (`1/0`, `2 h 30`) ; un calcul juste qui n'est pas
 * une grandeur (`3 en m`) est refusé en la citant — le moteur dirait « calcule
 * d'abord une grandeur », qui ne parle pas de la ligne tapée.
 */
function convertNaturally(
	session: CalcSession,
	input: string,
	conversion: { quantity: string; unit: string },
	provenance: Provenance
): CalcResult {
	probeEngine ??= new WebReplEngine();
	const probe = computeInput({ ...session, engine: probeEngine }, conversion.quantity, provenance);
	if (probe.kind !== 'calcul' || probe.ast === undefined) return probe;
	if (findNodes(probe.ast, isUnit).length === 0) {
		return {
			kind: 'refus',
			message: `« ${conversion.quantity} » n'est pas une grandeur : il n'y a rien à convertir en ${conversion.unit}.`
		};
	}
	computeInput(session, conversion.quantity, provenance);
	const converted = runCommand(session, `.convertir ${conversion.unit}`);
	return converted.kind === 'commande' ? { ...converted, input } : converted;
}

function computeInput(session: CalcSession, text: string, provenance: Provenance): CalcResult {
	// `f^-1`, `f^(-1)`, `f⁻¹` d'une fonction de l'atelier : écrits `f^{-1}`, la
	// réciproque que lisent les parseurs (décision (1) de David, 2026-10-13)
	// `ln\left(x\right)` de MathLive : ln de x, pas l·n·(x) (`withLatexFunctionNames`)
	const written = withReciprocalNotation(
		session.atelier.memory,
		withLatexFunctionNames(text.trim())
	);
	if (written === '') return { kind: 'vide' };
	// `cos(60°)`, `\cos(60^{\circ})` : l'unité degré, avant toute lecture (`degrees.ts`).
	// Une commande le fait sur son argument de calcul (`runCommand`) : les
	// commandes de données lisent des modalités
	const input = written.startsWith('.') ? written : withDegreeUnits(written, 'detect');
	if (!input.startsWith('.')) {
		const stray = strayDegreeRefusal(input);
		if (stray !== null) return { kind: 'refus', message: stray };
		// `60°^2` : le parseur répondait en anglais (« Exponent after a unit… »)
		if (DEGREE_POWER.test(input)) return { kind: 'refus', message: ANGLE_POWER_MESSAGE };
	}

	// Avant tout chemin — commande, définition, calcul : tous lisent `pi` p·i
	if (PI_IN_LETTERS.test(input)) return { kind: 'refus', message: PI_IN_LETTERS_MESSAGE };

	// `b <- 5`, `a := 2` : l'Atelier définit par « = » seulement (V166)
	if (!input.startsWith('.')) {
		const assignment = engineAssignmentRefusal(input);
		if (assignment !== null) return { kind: 'refus', message: assignment };
	}

	// Avant tout chemin aussi : `racine(x)`, `acoss(x)` se lisaient en produits
	// de lettres, sans erreur. Une commande le vérifie sur son argument de
	// CALCUL (`runCommand`) : les commandes de données lisent des modalités.
	if (!input.startsWith('.')) {
		// Géométrie, lot 2 : `d = (AB)`, `milieu(A, B)` — avant toute lecture de
		// calcul, qui y voyait une fonction inconnue (`droite`) ou un produit A·B
		const construction = constructionLine(session, input, provenance);
		if (construction !== null) return construction;
		// `X suit B(10 ; 0,5)` recopié de la console : la commande à taper
		const typedLaw = typedLawRefusal(input);
		if (typedLaw !== null) return { kind: 'refus', message: typedLaw };
		// V59 : `ln x`, `sin x` se lisaient l·n·x, s·i·n·x, sans erreur — ligne
		// de calcul comme définition. Une commande le vérifie sur son argument
		// Sauf une liste de mots (`L = sin; cos; ln`), que la carte accepte aussi
		const bare = isSemicolonList(input) ? null : bareFunctionRefusal(input);
		if (bare !== null) return { kind: 'refus', message: bare };
		if (EVENT_PROBABILITY.test(input)) return eventProbability(session.atelier, input);
		// `f⁻¹(5)` : f sans réciproque, ou 5 hors de l'ensemble de départ de f⁻¹
		const defined = reciprocalDefinitionRefusal(session.atelier.memory, input);
		if (defined !== null) return { kind: 'refus', message: defined };
		const inverse = reciprocalRefusalIn(session.atelier.memory, input, provenance);
		if (inverse !== null) return { kind: 'refus', ...inverse };
		// Une fonction de la grille (`mediane(L)`, `médiane(L)`, `nb.si(…)`) : le
		// moteur la recopiait sans la calculer, ou lisait « diane » (2026-10-15)
		const gridCall = gridFunctionCalledIn(input);
		if (gridCall !== null) return { kind: 'refus', message: gridCall };
		// L3 : un mot du DSL hors catalogue (`2·aire(A, B, C)`), une construction
		// prise dans un calcul (`2·milieu(A, B)`)
		const later = laterWordIn(input);
		if (later !== null) return { kind: 'refus', message: laterWordMessage(later) };
		// Un argument d'une mesure peut être construit : `distance(A, milieu(B, C))`
		const inCalculation = constructionWordIn(withoutMeasureCalls(input, provenance));
		if (inCalculation !== null) {
			return {
				kind: 'refus',
				message: `« ${inCalculation} » construit un objet de la figure : écris-le seul, ou nomme-le (I = milieu(A, B)).`
			};
		}
		// Une mesure (`aire(…)`, lot 2) n'est pas une fonction inconnue
		const unknown = findUnknownFunctionCall(withoutMeasureCalls(input, provenance));
		if (unknown !== null) {
			// Une fonction de la grille (SOMME, RACINE…) : dire où elle vit (Q-L4-6)
			const grid = gridFunctionInCalcul(unknown);
			return { kind: 'refus', message: grid ?? unknownFunctionMessage(unknown) };
		}
	}

	// Entrée BRUTE : `runCommand` ne réécrit `π` qu'en argument d'une commande
	// de calcul (`.filtrer L = π` lit une modalité), et l'écho reste ce qui a
	// été tapé (revue #911)
	if (input.startsWith('.')) {
		const done = withListsByRow(session, input);
		// Un refus cite `u_3` tel que tapé, pas l'argument récrit `u(3)`
		return done.kind === 'refus'
			? { ...done, message: typedTermsIn(session.atelier, input, done.message) }
			: done;
	}

	const conversion = naturalConversion(input);
	if (conversion !== null) return convertNaturally(session, input, conversion, provenance);

	// La forme du membre gauche est garantie par la regex — `3 = 3` n'y entre
	// pas. Un nom RÉSERVÉ, lui, y entre et se fait refuser par `validateName` :
	// « x = 3 » doit expliquer pourquoi (§2 L2), pas se taire en test d'égalité.
	// §2 E1 : `f'(x) = 3x` ne définit rien — `f′` est la dérivée de `f`
	const derivativeDefinition = DERIVATIVE_DEFINITION.exec(input);
	if (derivativeDefinition !== null) {
		const typedName = derivativeDefinition[1];
		const base = derivativeOf(typedName)?.base ?? typedName;
		return {
			kind: 'refus',
			message: `${displayName(typedName)} est la dérivée de ${base} : elle se calcule, elle ne se définit pas. Pour l'obtenir : .dériver ${base}`
		};
	}

	// `u_n = …`, `u_{n+1} = 0,5u_n+3` : l'écriture du cours définit comme `u(n) = …`
	// (phase 0 des suites au registre, question 2, David, 2026-12-01)
	const courseNotation = withCallNotation(input);
	if (courseNotation !== input) return computeInput(session, courseNotation, provenance);

	// S3 : `u(n+1) = 0,5u(n) + 3` crée (ou modifie) une suite RÉCURRENTE ; son premier
	// terme peut suivre sur la ligne (`avec u(0) = 3`, question 1)
	const recurrence = RECURRENCE_DEFINITION.exec(input);
	if (recurrence !== null) {
		const [, name] = recurrence;
		const { relation: body, clause } = splitFirstTerm(recurrence[2]);
		const first = clause === null ? null : readFirstTermClause(clause, name);
		if (first !== null && !first.ok) return { kind: 'refus', message: first.message };
		// Le premier terme vérifié AVANT de créer la carte : refusé, rien n'est créé (S1)
		const firstValue =
			first === null ? null : firstTermValue(session.atelier.memory, first.value.termText.trim());
		if (typeof firstValue === 'string') return { kind: 'refus', message: firstValue };
		// Une suite se règle par son premier indice, pas par un ensemble
		if (splitInterval(body, readingMode(provenance)).written !== null) {
			return { kind: 'refus', message: ONLY_FUNCTIONS };
		}
		const result = defineObject(session, name, 'n', body, provenance);
		if (result.kind === 'definition' && session.atelier.get(name)?.kind === 'sequence') {
			const set = session.atelier.setSequence(name, {
				mode: 'recurrence',
				...(first !== null && {
					firstIndex: first.value.index,
					firstTerm: first.value.termText.trim()
				})
			});
			if (!set.ok) return { kind: 'refus', message: set.message };
		}
		return result.kind === 'definition'
			? { ...result, object: session.atelier.get(name) ?? result.object }
			: result;
	}

	// `u(0) = 3`, `u_0 = 3` quand u est une récurrence : son premier terme (question 1)
	const firstTerm = recurrenceFirstTerm(session, input);
	if (firstTerm !== null) return firstTerm;

	// Géométrie : `d : y = 3x − 2` (G0, G5), avant d'y lire une division
	const curve = defineCurve(session, input, provenance);
	if (curve !== null) return curve;

	const definition = DEFINITION.exec(input);
	if (definition !== null) {
		const [, name, parameter, typedBody] = definition;
		const existingObject = session.atelier.get(name);
		if (parameter === undefined) {
			// Q1 (a) : `y` est réservé aux équations (G5) — sauf un couple, refusé comme tout nom réservé
			if (name === 'y' && !looksLikePoint(typedBody)) {
				return { kind: 'refus', message: reservedYDefinition(session.atelier, typedBody) };
			}
			// `A = (1 ; 2)` : un point (G3), plus le refus des couples (#983)
			if (looksLikePoint(typedBody)) return definePoint(session, name, typedBody, provenance);
			// Un point, une courbe gardent leur type (V62) : `A = 5` ne les change pas
			if (existingObject?.kind === 'point' || existingObject?.kind === 'curve') {
				return kindKeptRefusal(name, existingObject.kind);
			}
		}
		// `f(x) = x^2 sur [0;+∞[` : l'ensemble est lu à part (`interval.ts`)
		const { body, written } = splitInterval(typedBody, readingMode(provenance));
		// Le type rangé ne change pas : `a = x^2 sur [0;1]` sur une valeur `a` perdait « sur » en silence
		const existingKind = session.atelier.get(name)?.kind;
		if (
			written !== null &&
			(kindOf(parameter, body) !== 'function' ||
				(existingKind !== undefined && existingKind !== 'function'))
		) {
			return { kind: 'refus', message: ONLY_FUNCTIONS };
		}
		// I4 aussi dans une définition : `a = f(5)` avec f sur [0 ; 2]
		const outsideInDefinition = outsideIntervalRefusal((n) => session.atelier.get(n), body);
		if (outsideInDefinition !== null) return { kind: 'refus', message: outsideInDefinition };
		const commaList = parameter === undefined ? commaListRefusal(name, body) : null;
		if (commaList !== null) return { kind: 'refus', message: commaList };
		const bracketed = parameter === undefined ? bracketedListRefusal(name, body) : null;
		if (bracketed !== null) return { kind: 'refus', message: bracketed };
		// `f(x) = max(1,2)+x` : la virgule est décimale, comme sur une ligne de calcul
		const commaRefused = commaRefusal(body, input);
		if (commaRefused !== null) return { kind: 'refus', message: commaRefused };
		// `A = (1 ; 2)` : le refus d'une saisie (#983), pas un objet en erreur
		const typed = coupleOrSetRefusal(body);
		if (typed !== null) return { kind: 'refus', message: typed };
		const result = defineObject(session, name, parameter, body, provenance, written);
		// `u(n) = …` dit « explicite » (S3) : le mode d'une suite étant gardé à la
		// modification, c'est ici qu'une récurrence retapée en explicite le devient
		// — sinon u(3) valait 5 au lieu de 7 (revue du lot 5a, B1)
		const defined = session.atelier.get(name);
		if (
			result.kind === 'definition' &&
			parameter === 'n' &&
			defined?.kind === 'sequence' &&
			defined.mode === 'recurrence'
		) {
			session.atelier.setSequence(name, { mode: 'explicit' });
		}
		return result;
	}

	// `u_3` avec u une suite (ou une fonction) : le terme de rang 3, comme dans une
	// définition (décision de David, 2026-10-19) — récrit `u(3)`, puis la ligne se
	// calcule ; l'écho reste ce qui a été tapé
	const withCalls = indexedTermsAsCalls(session.atelier, input);
	if (withCalls !== input) {
		const line = computeInput(session, withCalls, provenance);
		// L'écho, et une réponse restée en lettres (`u_3 + w`), gardent `u_3`
		if (line.kind === 'calcul') {
			return {
				...withoutSteps(line),
				input,
				output: typedTermsIn(session.atelier, input, line.output)
			};
		}
		// Un refus cite ce qui a été tapé (`u_3`), pas la ligne récrite (`u(3)`)
		return line.kind === 'refus'
			? { ...line, message: typedTermsIn(session.atelier, input, line.message) }
			: line;
	}

	// Lot 2, L4 : une mesure dans un calcul (`AM`, `aire(A, B, C)`, `2AE + 1`) est
	// remplacée par sa valeur exacte, puis la ligne se calcule ; l'écho reste ce
	// qui a été tapé. Une valeur approchée (un angle non remarquable) se dit « ≈ »
	const measured = measuredText(session.atelier.memory, input, provenance);
	if (!measured.ok) return { kind: 'refus', message: measured.message };
	if (measured.changed) {
		const line = computeInput(session, measured.text, provenance);
		if (line.kind !== 'calcul') return line;
		// Les étapes parleraient des valeurs mesurées, pas de ce qui a été tapé (Q1)
		if (!measured.approximate) {
			return { ...withoutSteps(line), input, measure: { definition: input.trim(), provenance } };
		}
		// Un angle non remarquable : le moteur en ferait une fraction (368699/10000) —
		// on montre le décimal, 4 décimales comme le mode décimal (`≈ 0,7071`)
		const approximation = approximationOf(line.ast);
		return {
			...withoutSteps(line),
			input,
			output: `≈ ${approximation?.text ?? line.output}`,
			latex: `\\approx ${approximation?.latex ?? line.latex ?? line.output}`,
			// « Garder » garde la MESURE, qui suit ses points (décision de David, 2026-10-18)
			measure: { definition: input.trim(), provenance }
		};
	}

	// P5 : `A(1 ; 2)` — l'aide, au lieu de « Il manque « ) » »
	const pointCall = pointCallRefusal(session.atelier, input);
	if (pointCall !== null) return { kind: 'refus', message: pointCall };
	// P4, P9 : `A` répond ses coordonnées, `A + 1` est refusé
	const figure = figureLine(session, input);
	if (figure !== null) return figure;

	// V58 : un objet en erreur cité (`f(2)`, `f'(2)`, `a+1`) — le moteur ne le
	// connaît pas et disait « Fonction inconnue : f — définis-la d'abord ».
	// `g(x) = f⁻¹(x)` en erreur (f plus bijective) : la carte g porte la raison
	const broken = brokenObjectRefusal(session.atelier, input);
	if (broken !== null) return { kind: 'refus', message: broken };
	// Une fonction par morceaux en attente (`k` pas encore là) : dit ce qu'elle attend
	const waiting = pendingPiecewiseRefusal(session.atelier, input);
	if (waiting !== null) return { kind: 'refus', message: waiting };
	// ⚠️ Une dérivée d'objet indisponible se refuse ICI, en français : laissée au
	// moteur, elle rendait « Unexpected token: ' » — un message de parseur.
	const blocked = derivativeOfUnusable(session, input);
	if (blocked !== null) return { kind: 'refus', message: blocked };

	// I4 : `f(5)` avec f sur [0 ; 2] se refuse, le moteur ne connaît pas l'ensemble
	const outside = outsideIntervalRefusal((n) => session.atelier.get(n), input);
	if (outside !== null) return { kind: 'refus', message: outside };

	// S3 : les termes d'une récurrence (`u(5)`) sont calculés ici, puis passés au
	// moteur comme des nombres — il ne sait pas itérer une récurrence
	const withTerms = recurrenceTermsIn(session.atelier, input);
	if (!withTerms.ok) return { kind: 'refus', message: withTerms.message };
	if (withTerms.scientific !== null) {
		const term = withTerms.scientific;
		return {
			kind: 'calcul',
			input,
			output: `≈ ${toCustom(term)}`,
			latex: `\\approx ${toLatex(term)}`,
			ast: term
		};
	}

	const citedList = listCitedAsNumber(session.atelier, input);
	if (citedList !== null) return { kind: 'refus', message: citedList };

	// Le moteur répondrait « Invalid backslash sequence », en anglais (revue #911)
	const mixed = mixedNotationMessage(input);
	if (mixed !== null) return { kind: 'refus', message: mixed };

	// `f'(2)` doit valoir 1 : le moteur ne sait pas lier `f'`, l'atelier traduit.
	// La règle de la virgule (décision de David, 2026-10-09) : `12,15,9`,
	// `max(1,2)` et le couple `(1 ; 2)` sont refusés en français, plutôt que de
	// montrer la réponse du moteur (« x\cdot .3 », une ligne jamais tapée)
	// `(1 ; 2)` seul : un point à qui il manque un nom (G3) — un triplet, un
	// couple dans un calcul gardent le refus des couples
	if (looksLikePoint(input) && splitCoordinates(input).ok) {
		return {
			kind: 'refus',
			message: `Pour définir un point, nomme-le : ${nextName('point', session.atelier.names)} = ${input.trim()}.`
		};
	}
	const typedRead = readTypedPart(withTerms.text, input, { couples: true });
	if (!typedRead.ok) return { kind: 'refus', message: typedRead.message };
	const rank = decimalRankMessage(session.atelier, withTerms.text);
	if (rank !== null) return { kind: 'refus', message: rank };

	// « un nombre, une espace, une unité » est une grandeur (lot C des grandeurs)
	const reading = readNaturalQuantities(typedRead.text, session.atelier.names);
	const misread = naturalReadingRefusal(session.atelier, reading);
	if (misread !== null) return misread;
	// `f(2)` d'une fonction à paramètre → `2a` (V56) ; AVANT `expandInput`,
	// qui développerait `f'(2)` en `2 a * 2`, sans le réduire
	const line = parameterizedLine(session, withPiCommand(reading.text));
	if (line.kind === 'refus') return { kind: 'refus', message: line.message };
	if (line.kind === 'division-by-zero') {
		return { kind: 'calcul', input, output: 'Erreur de calcul : Division par zéro' };
	}
	const expanded = expandInput(session.atelier.memory, line.text);
	const first = calculate(session, expanded);
	// `(2\pi )[m]` : lue en LaTeX, la ligne refuse ses crochets — relue en `\unit{m}`
	const rewritten = first.success ? expanded : latexUnitsWithPi(expanded);
	const result = rewritten === expanded ? first : calculate(session, rewritten);
	// Une cellule de la grille (`B2+1`) : Calcul ne la lit pas (tableur, Q1). Dit
	// seulement quand le calcul échoue — « Nombre 2 écrit après un facteur »
	// faisait chercher une faute de frappe
	const cell = result.success ? null : cellCitedIn(input);
	if (cell !== null) return { kind: 'refus', message: cellInCalculMessage(cell) };
	// Des grandeurs qui ne se combinent pas : un refus, en français (lot A),
	// avec l'aide d'une lettre lue comme unité (`3 t + 2`)
	if (!result.success && STUDENT_FACING_ERRORS.has(result.error?.code ?? '')) {
		const message = result.error?.message ?? UNREADABLE_COMMAND;
		return {
			kind: 'refus',
			message,
			...notesOf(message.includes(UNITLESS) ? singleLetterHint(reading.singleLetters) : null)
		};
	}
	const rendered = renderResult(result);
	const guarded = literalKeepingDomain(expanded, result, rendered.ast);
	const shownLatex = guarded === null ? rendered.latex : toLatex(guarded.shown);
	const latex = shownLatex ? approximatedLatex(result, shownLatex) : undefined;
	const steps = typedCalculationSteps(input, withTerms.text, result, latex);
	const kept = guarded?.shown ?? result.quantityAst ?? rendered.ast ?? result.ast;
	// V159 : un terme de récurrence sans valeur exacte (`√`, trop long) — la réponse
	// se dit « ≈ », sans « valeur approchée » à côté : elle en est déjà une
	if (withTerms.approximate && result.success && result.decimal !== undefined && latex) {
		// mêlé à une fraction (`u(3)+1/3`) ou au-delà de 15 chiffres (`u(1)^2`), le décimal
		// du mode décimal, comme une mesure
		// V160 : un terme au-delà du flottant (`u(12)+1`) — l'arrondi exact, comme le registre
		const decimal =
			kept !== undefined && !isFloatWriting(kept)
				? (approximationOf(kept) ?? largeApproximationOf(kept))
				: null;
		return {
			kind: 'calcul',
			input,
			output: `≈ ${decimal?.text ?? rendered.text}`,
			latex: `\\approx ${decimal?.latex ?? latex}`,
			...(kept !== undefined && { ast: kept })
		};
	}
	return {
		kind: 'calcul',
		input,
		output: rendered.text,
		...(latex !== undefined && { latex }),
		// « Garder » range la grandeur exacte, pas son écriture juxtaposée (`2 h 30 min`) ;
		// sinon l'écriture affichée (Q27, lot 5d : `2x+3x` se garde `5x`)
		...(result.success && kept !== undefined && { ast: kept }),
		...(guarded?.alternative !== undefined
			? { alternative: guarded.alternative }
			: calculationAlternative(result)),
		...notesOf(...reading.notes, tooLongNote(result)),
		...(steps !== null && { steps })
	};
}

/**
 * « Comment ? » d'une ligne de Calcul (phase 0 du retrait de `/calc`, 2026-10-24) :
 * seulement un calcul tapé tel quel — un terme de suite remplacé (`u(5)`), une
 * grandeur, une valeur de l'atelier n'en ont pas (Q1).
 */
function typedCalculationSteps(
	input: string,
	computed: string,
	result: ReplExecutionResult,
	latex: string | undefined
): readonly RenderedStep[] | null {
	if (computed !== input || !result.success || latex === undefined) return null;
	if (result.quantityAst !== undefined || result.exactTooLong !== undefined) return null;
	if (result.ast === undefined) return null;
	return calculationSteps(decimalCommaInput(input), result.ast, latex);
}

/** Une ligne de Calcul sans ses étapes : elle répond à une autre saisie que la sienne. */
function withoutSteps(
	line: Extract<CalcResult, { kind: 'calcul' }>
): Extract<CalcResult, { kind: 'calcul' }> {
	if (line.steps === undefined) return line;
	const { steps: _dropped, ...rest } = line;
	return rest;
}

/**
 * Pourquoi la ligne garde l'écriture tapée : son résultat exact serait trop long (option A
 * de David, 2026-10-12). Le nombre de chiffres, arrondi à deux chiffres significatifs, avec
 * une espace fine insécable dès 5 chiffres (« 60 000 » ne se coupe pas en fin de ligne ;
 * « 6000 » sans espace, BIPM).
 */
function tooLongNote(result: ReplExecutionResult): string | null {
	if (!result.success || result.exactTooLong === undefined) return null;
	const magnitude = 10 ** Math.max(0, Math.floor(Math.log10(result.exactTooLong)) - 1);
	const rounded = Math.round(result.exactTooLong / magnitude) * magnitude;
	const written = groupNumberText(String(rounded), '\u202f');
	return `Valeur exacte trop longue (environ ${written} chiffres) : elle reste écrite telle quelle.`;
}

/**
 * Le type d'un objet qu'on garde : il suit le CONTENU, pas le geste (§4 N2).
 *
 * Lu sur l'ARBRE, jamais sur le texte.
 */
function kindOfNode(ast: MathNode): ObjectKind {
	const variables = variablesOf(ast, undefined);
	if (variables.has('x')) return 'function';
	if (variables.has('n')) return 'sequence';
	return 'value';
}

/**
 * Garder un résultat sous un nom — décision D5, le geste « je tiens quelque
 * chose » de la recherche.
 *
 * Sans nom, l'atelier en propose un. Le type suit le contenu : un résultat en
 * `x` devient une **fonction**, donc traçable — c'est ce qui permet d'enchaîner
 * « je dérive » puis « je trace la dérivée ».
 */
export function promote(
	session: CalcSession,
	result: CalcResult,
	name?: string
): Created | Refused {
	const { atelier } = session;

	// Une mesure tapée seule (L4) : gardée par sa définition, elle suit ses points
	if (result.kind === 'calcul' && result.measure !== undefined) {
		const chosen = name ?? nextName('value', atelier.names);
		const rejection = validateName(chosen, atelier.names);
		if (rejection !== null) {
			return { ok: false, message: nameRejectionMessage(rejection, chosen) };
		}
		const created = atelier.create(
			{ kind: 'value', name: chosen, definition: result.measure.definition },
			result.measure.provenance
		);
		return created.ok ? { ...created, object: atelier.get(chosen) ?? created.object } : created;
	}

	// Une construction tapée seule (L2, D5) : gardée par sa définition, telle qu'écrite
	if (result.kind === 'calcul' && result.construction !== undefined) {
		const { kind, definition, provenance } = result.construction;
		const chosen = name ?? nextName(kind, atelier.names);
		const rejection = validateName(chosen, atelier.names);
		if (rejection !== null) {
			return { ok: false, message: nameRejectionMessage(rejection, chosen) };
		}
		return atelier.create({ kind, name: chosen, definition }, provenance);
	}

	// ⚠️ **Seul un calcul se garde, et seulement par son ARBRE.**
	//
	// Redériver l'objet depuis la sortie texte donnait des objets faux avec un
	// message de SUCCÈS — mesuré le 2026-09-16 :
	//   • `.résoudre x^2-4=0` gardait « 0 », pas les racines ;
	//   • `.variations x^2-3x+1` créait une FONCTION traçable nommée
	//     « Expression : x^2-3x+1 », le mot lu comme un produit de lettres ;
	//   • `.aide` gardait « MathAST CAS - Commandes disponibles ».
	//
	// Une commande ne porte pas l'arbre de son résultat — celui qu'elle rend est
	// l'arbre de l'ENTRÉE. On refuse donc, plutôt que de deviner.
	// … et une comparaison tranchée (`2=2` → vrai) n'est pas une valeur : `a = true` (revue de #2303)
	if (result.kind !== 'calcul' || result.ast === undefined || isBoolean(result.ast)) {
		return {
			ok: false,
			message:
				result.kind === 'commande'
					? 'Le résultat d’une commande ne peut pas encore être gardé. Écris le calcul directement pour le garder.'
					: 'Il n’y a rien à garder dans cette ligne.'
		};
	}

	const kind = kindOfNode(result.ast);
	const definition = toCustom(result.ast);

	const chosen = name ?? nextName(kind, atelier.names);
	const rejection = validateName(chosen, atelier.names);
	if (rejection !== null) {
		return { ok: false, message: nameRejectionMessage(rejection, chosen) };
	}

	const created = atelier.create({ kind, name: chosen, definition });
	if (!created.ok) return created;
	// « Garder… » suit la même règle que la frappe : une fonction ou une suite
	// gardée se voit tout de suite (décision de David, 2026-10-04)
	if (tracedOnCreation(kind)) atelier.setPlotted(chosen, true);
	return { ...created, object: atelier.get(chosen) ?? created.object };
}

/** Ce qui se trace : une fonction ou une suite — pas une valeur ni une liste. */
function tracedOnCreation(kind: ObjectKind): boolean {
	return kind === 'function' || kind === 'sequence';
}

// =============================================================================
// Les actions attachées aux objets (§6)
// =============================================================================

/** Ce que chaque action demande au moteur, à partir de l'expression substituée. */
const ACTION_COMMANDS: Readonly<Record<string, (expression: string) => string>> = {
	// Une fonction de l'atelier est en x : la variable est dite, pas devinée
	derive: (e) => `.diff ${e} ; x`,
	solve: (e) => `.solve ${e}=0`,
	variations: (e) => `.variations ${e}`
};

/**
 * Lancer une action du panneau sur un objet.
 *
 * ⚠️ **L'expression est substituée avant l'appel** (§6 bis) : passer `f(x)` au
 * moteur rendait un résultat faux SANS erreur — `.variations f(x)` annonçait
 * « Points critiques : aucun » pour une parabole qui en a un. Depuis
 * fix/solve-facteur-commun, le moteur dit « non déterminés » quand il ne sait
 * pas résoudre f'(x) = 0 : la substitution reste nécessaire pour qu'il sache.
 *
 * @param actionId - L'identifiant de `actionsFor`, pas un libellé
 * @param name - L'objet sur lequel l'élève a cliqué
 * @param argument - Le nombre demandé, pour « image d'un nombre »
 */
export function runAction(
	session: CalcSession,
	actionId: string,
	name: string,
	argument?: string
): ActionOutcome {
	return outcomeWithDecimalComma(computeAction(session, actionId, name, argument));
}

function computeAction(
	session: CalcSession,
	actionId: string,
	name: string,
	argument?: string
): ActionOutcome {
	const { atelier } = session;

	// Une fonction à paramètre (`f(x) = a x`) : son expression, a gardé en
	// lettre — le bouton dit ce que dit la commande (Q4, David, 2026-10-14)
	const object = atelier.get(name);
	const parameters = object === undefined ? null : parametersOf(object);
	const substituted = expressionOf(atelier.memory, name, { forDerivation: parameters !== null });
	// Le message vient de l'objet : le panneau et l'action disent la même chose.
	if (!substituted.ok) return { ok: false, message: substituted.message };
	// « Résoudre f(x) = 0 » d'une fonction par morceaux : morceau par morceau,
	// comme `.résoudre f(x) = 0` (PR 2, `piecewise-solve.ts`)
	if (actionId === 'solve') {
		const letter = (object?.kind === 'function' ? object.letter : undefined) ?? INTERNAL_LETTER;
		const equation = piecewiseEquationOf(atelier, `${name}(${letter}) = 0`);
		if (equation.kind === 'refusal') return { ok: false, message: equation.message };
		if (equation.kind === 'solvable') {
			const outcome = solvePiecewiseEquation(
				atelier,
				equation,
				`${name}(${equation.letter}) = 0`,
				(text) => substituteNames(session, text)
			);
			if (!outcome.ok) return { ok: false, message: outcome.message };
			return {
				ok: true,
				output: outcome.solved.answer,
				latex: outcome.solved.answer,
				steps: outcome.solved.steps
			};
		}
	}
	// Q3 (fonctions-par-morceaux) : seule l'image d'une fonction par morceaux se calcule
	if (actionId !== 'image') {
		const piecewise = piecewiseCitedIn(atelier, name);
		if (piecewise !== null) {
			return { ok: false, message: piecewiseCommandMessage(piecewise, 'ce bouton') };
		}
	}
	if (parameters !== null && (actionId === 'solve' || actionId === 'variations')) {
		return { ok: false, message: dependsOnMessage(parameters) };
	}

	if (actionId === 'image') {
		const value = argument === undefined ? null : readNumber(argument);
		if (value === null) {
			return { ok: false, message: `« ${argument ?? ''} » n'est pas un nombre.` };
		}
		// I4 : hors de l'ensemble de la fonction, pas d'image
		const domain = intervalDomainOf(atelier.get(name));
		if (domain !== null && !containsValue(domain, value)) {
			return {
				ok: false,
				message: outsideIntervalMessage(displayName(name), (argument ?? '').trim(), domain)
			};
		}
		// À paramètre : `f(2)` → `2a`, comme la ligne tapée (`parameterizedLine`)
		if (parameters !== null) {
			const line = parameterizedLine(session, `${name}(${value})`);
			if (line.kind === 'refus') return { ok: false, message: line.message };
			const computed = line.kind === 'text' ? calculate(session, line.text) : null;
			if (computed === null || !computed.success) {
				return { ok: false, message: `Impossible de calculer ${displayName(name)}(${argument}).` };
			}
			return { ok: true, output: renderResult(computed).text };
		}
		// Ici, citer le nom est SÛR et mesuré : `f(2)` rend `-1`. C'est le chemin
		// d'évaluation, pas une commande symbolique — la substitution du §6 bis ne
		// concerne que les secondes.
		// La carte `f⁻¹` s'appelle `f^-1`, que le moteur lirait comme une puissance :
		// on lui donne sa formule, x remplacé (lot 3 de la réciproque). De même la
		// carte `f′` : le moteur lit `f'(1)` comme la dérivée d'une fonction qu'il
		// n'a pas, « Impossible de calculer f′(1) » (mesuré le 2026-10-14)
		const byFormula = reciprocalOf(name) !== null || derivativeOf(name) !== null;
		const formula = byFormula ? astOf(substituted.expression, 'text') : null;
		if (byFormula && formula === null) {
			return { ok: false, message: `Impossible de calculer ${displayName(name)}(${argument}).` };
		}
		const result = calculate(
			session,
			formula === null
				? `${name}(${value})`
				: toCustom(substitute(formula, { [INTERNAL_LETTER]: numericNode(value) }))
		);
		if (!result.success) {
			return { ok: false, message: `Impossible de calculer ${displayName(name)}(${argument}).` };
		}
		const rendered = renderResult(result);
		// La ligne de l'image a son bouton ≈, comme `f(2)` tapé
		return {
			ok: true,
			output: rendered.text,
			...(rendered.latex && { latex: approximatedLatex(result, rendered.latex) }),
			...calculationAlternative(result)
		};
	}

	const build = ACTION_COMMANDS[actionId];
	if (build === undefined) {
		return { ok: false, message: `L'action « ${actionId} » n'est pas encore disponible.` };
	}

	// Lot 2 de l'intervalle : « Résoudre » et « Variations » sur l'ensemble de
	// la fonction (f′ a celui de f), passé au moteur par `dans`, comme la commande
	const studied =
		actionId === 'solve' || actionId === 'variations' ? intervalDomainOf(atelier.get(name)) : null;
	const within = studied === null ? null : formatInterval(studied);
	const command = build(substituted.expression) + (within === null ? '' : ` dans ${within}`);
	const result = calculate(session, command);
	const rendered = renderResult(result, { fromCommand: true });

	// ⚠️ **Le bouton et la commande doivent dire la MÊME chose.** Depuis que
	// `.résoudre` passe par `pedagogical-solve`, l'élève qui TAPE reçoit le
	// raisonnement en français ; celui qui CLIQUE recevait encore le bloc de
	// terminal. Le même geste, deux résultats — la forme exacte du défaut que
	// `substituteNames` documente plus haut.
	//
	// On ne conditionne pas au succès du moteur : sur une inéquation il échoue
	// et ne rend rien, alors que les étapes, elles, existent.
	if (actionId === 'solve') {
		const solved = solveSteps(`${substituted.expression}=0`, studied ?? undefined);
		if (solved !== null) {
			return {
				ok: true,
				output: rendered.text,
				latex: solved.answer,
				steps: solved.steps,
				...summaryField(solved),
				...stepsAlternative(solved)
			};
		}
		// Pas d'étapes : les solutions du moteur en LaTeX, comme `.résoudre`
		if (result.success && result.latex !== undefined) {
			return {
				ok: true,
				output: rendered.text,
				latex: result.latex,
				...solutionsAlternative(result)
			};
		}
	}

	// ⚠️ Même histoire pour les variations : le moteur rendait « Derivee »,
	// « decroissante », « Signe de f'(x) » alignés à l'espace, sans un accent —
	// alors que `VariationTable.svelte` dessine le tableau depuis toujours.
	// ⚠️ « Dériver » rendait la notation d'un terminal : `d/dx(x^2*sin(x)) = …`,
	// avec un `:/` parasite sur les quotients et aucune règle nommée.
	if (actionId === 'derive') {
		const derived = deriveSteps(substituted.expression, latexName(name));
		if (derived !== null) {
			return {
				ok: true,
				output: rendered.text,
				// La réponse du registre, comme `.dériver` tapé (registre-reference, D1)
				latex:
					result.success && result.answer !== undefined
						? `${latexName(name)}'(x) = ${result.answer}`
						: derived.answer,
				steps: derived.steps,
				...summaryField(derived)
			};
		}
	}

	// Le même rendu que `.variations` tapé : dérivée, détail, tableau
	if (actionId === 'variations') {
		const rendering = variationsRendering(substituted.expression, latexName(name), 'x', within);
		if (rendering !== null) {
			return {
				ok: true,
				output: rendered.text,
				latex: rendering.answer,
				steps: rendering.steps,
				...(rendering.table !== undefined && { table: rendering.table })
			};
		}
	}

	// Un refus que le moteur adresse à l'élève (`floor` : « la partie entière
	// n'est pas dérivable partout ») : le même que celui de `.dériver`
	if (!result.success && STUDENT_FACING_ERRORS.has(result.error?.code ?? '')) {
		return { ok: false, message: result.error?.message ?? 'Le calcul n’a pas abouti.' };
	}
	if (!result.success) {
		return { ok: false, message: rendered.text || 'Le calcul n’a pas abouti.' };
	}
	return { ok: true, output: rendered.text };
}
