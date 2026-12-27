/**
 * La conduite d'une ligne — commune à l'Atelier, à la calculatrice et à `pnpm math`
 *
 * Un seul champ : ce qui est tapé est une **définition** (elle crée ou met à
 * jour un objet), un **calcul** (il produit une réponse) ou une **commande**
 * (elle commence par un point). La même ligne reçoit la même réponse dans tous
 * les outils : chacun donne sa mémoire des objets et ce qu'il sait faire de plus
 * (`CalcHolder`, `holder.ts`), la conduite fait le reste (ADR 0048, troisième
 * étage ; sortie de `atelier/calcul.ts` au chantier `conduite-commune`).
 *
 * Spécification d'origine : `docs/archive/wip/atelier-vue-calcul-phase0.md` §2 et §4.
 *
 * @module conduite/line
 */

import type { Created, ObjectMemory, Refused } from '#lib/object-memory/object-memory.ts';
import type { CalcHolder } from './holder.ts';
import type { AtelierObject, ObjectKind } from '#lib/atelier/types.ts';
import { dependsOnMessage, parametersOf } from '#lib/atelier/types.ts';
import type { MathNode } from '#lib/mathAST/types.ts';
import { assignmentRefusal } from '#lib/mathAST/cli/core/assignment-refusal.ts';
import type { Provenance } from '#lib/atelier/parse.ts';
import { RELATION_UNDECIDABLE, WebReplEngine } from '#lib/mathAST/cli/web/web-repl-engine.ts';
import type { AnswerQuantity, ReplExecutionResult } from '#lib/mathAST/cli/web/types.ts';
import type { CalculationContext, LastAnswer } from '#lib/mathAST/cli/core/calculation-context.ts';
import { displayUnitsInLatex } from '#lib/mathAST/units/display.ts';
import { getVariables, substitute } from '#lib/mathAST/eval/substitute.ts';
import { numericNode } from '#lib/mathAST/common/numeric.ts';
import {
	citedReciprocalRefusal,
	NOT_BIJECTIVE,
	reciprocalsWrittenIn
} from '#lib/mathAST/cli/core/context-reciprocals.ts';
import { intervalWord } from '#lib/mathAST/cli/core/interval-words.ts';
import { reciprocalLine, reciprocalResult } from '#lib/atelier/reciprocal-command.ts';
import {
	validateName,
	nameRejectionMessage,
	nextName,
	derivativeOf,
	displayName,
	reciprocalOf
} from '#lib/atelier/names.ts';
import {
	astOf,
	readingMode,
	readNumber,
	readListValue,
	variablesOf,
	latexUnitsWithPi,
	mixedNotationMessage,
	withLatexFunctionNames
} from '#lib/atelier/parse.ts';
import { INTERNAL_LETTER, renameVariable, typedLetterOf } from '#lib/atelier/letter.ts';
import { calculationContextOf, consoleContextOf, expressionOf } from '#lib/atelier/engine.ts';
import { solvePiecewiseEquation } from '#lib/atelier/piecewise-solve.ts';
import { piecewiseEquationOf } from '#lib/mathAST/cli/core/piecewise-solve.ts';
import { intervalDomainOf, ONLY_FUNCTIONS, outsideIntervalMessage } from '#lib/atelier/interval.ts';
import { containsValue } from '#lib/mathAST/domain/algebra.ts';
import { formatInterval } from '#lib/mathAST/domain/format.ts';
import { toCustom } from '#lib/mathAST/custom-generator.ts';
import {
	approximateDigitsOf,
	approximationNode,
	isFloatWriting
} from '#lib/mathAST/cli/approximation.ts';
import { reducedUnderCondition } from '#lib/mathAST/pedagogical-simplify/reduced.ts';
import { getPolynomialDegree } from '#lib/mathAST/analysis/expression-classify.ts';
import { findNodes } from '#lib/mathAST/transforms.ts';
import { parse as parseUnit } from '#lib/mathAST/units/parser.ts';
import {
	resolveCommand,
	suggestFor,
	commandCatalog,
	ATELIER_ONLY_COMMANDS
} from '#lib/atelier/commands.ts';
import { renderResult } from '#lib/atelier/render.ts';
import { figureCitedMessage, looksLikePoint, splitCoordinates } from '#lib/atelier/geometry.ts';
import { DEV_HELP_ARGUMENT, studentHelpText } from '#lib/atelier/help.ts';
import { frequencyCommand, samplesCommand, simulateCommand } from '#lib/atelier/simulate.ts';
import { tabulateCommand } from '#lib/atelier/tabulate.ts';
import { surveyCommand } from '#lib/atelier/survey.ts';
import { gridFunctionCalledIn, gridFunctionInCalcul } from '#lib/atelier/grid-functions.ts';
import { citesMeasure, withoutMeasureCalls } from '#lib/atelier/measures.ts';
import { evaluate } from '#lib/mathAST/eval/index.ts';
import { format as formatUnit } from '#lib/mathAST/units/index.ts';
import {
	constructionWordIn,
	laterWordIn,
	laterWordMessage
} from '#lib/atelier/construction-read.ts';
import {
	ANGLE_POWER_MESSAGE,
	DEGREE_POWER,
	PI_IN_LETTERS,
	PI_IN_LETTERS_MESSAGE,
	withPiCommand
} from '#lib/mathAST/cli/core/typed-line.ts';
import { crossCommand } from '#lib/atelier/cross.ts';
import { compareCommand } from '#lib/atelier/compare.ts';
import { testCommand } from '#lib/atelier/test-command.ts';
import { confidenceCommand } from '#lib/atelier/confidence-command.ts';
import { classesCommand } from '#lib/atelier/classes-command.ts';
import { centerCommand, drawCommand } from '#lib/atelier/center-draw.ts';
import {
	LAW_COMMAND_NAMES,
	lawHeadSentence,
	lawMomentOf,
	lawQueriesOf,
	declaredLawLine,
	FRENCH_LAW_COMMANDS,
	lawDeclarationOf,
	type LawCommandName
} from '#lib/mathAST/cli/core/law-lines.ts';
import { lawQuantities, lawSum } from '#lib/mathAST/cli/core/law-commands.ts';
import { lawCallsIn } from '#lib/mathAST/cli/core/law-calls.ts';
import { combinationRefusal, readSumLine } from '#lib/ubumark/utils/law-sum.ts';
import { filterCommand } from '#lib/atelier/filter.ts';
import type {
	LawScene,
	ScatterScene,
	StatChartScene
} from '#lib/ubumark/utils/stat-chart-scene.ts';
import { scatterDragScene } from '#lib/atelier/scatter-drag.ts';
import { solveSteps, type SolvedSteps } from '#lib/atelier/solve-steps.ts';
import {
	readNaturalQuantities,
	singleLetterHint,
	type NaturalReading
} from '#lib/atelier/natural-quantities.ts';
import {
	degreeSignWritten,
	strayDegreeRefusal,
	withDegreeUnits
} from '#lib/mathAST/cli/core/degrees.ts';
import { evaluatedTermLine, withCallNotation } from '#lib/mathAST/cli/core/session-sequences.ts';
import { sequencesCalledAtRank } from '#lib/mathAST/cli/core/integer-ranks.ts';
import { sequenceNamed } from '#lib/mathAST/cli/core/sequence-variations.ts';
import {
	NO_NAMES,
	readDefinitionLine,
	type DefinitionLine
} from '#lib/mathAST/cli/core/definition-line.ts';
import {
	definedKindOf,
	derivativeDefinitionRefusal,
	KIND_NAMES,
	planDefinition,
	storeDefinition,
	storeFirstTerm,
	type DefinitionPlan
} from '#lib/object-memory/definition.ts';
import { radiansInLatex, radiansInText } from '#lib/atelier/angle-radians.ts';
import { quantityProblem } from '#lib/mathAST/cli/quantities.ts';
import {
	EQUATION_UNSOLVED,
	INEQUALITY_UNSOLVED,
	PARAMETER_DEPENDS
} from '#lib/mathAST/cli/commands/solve.command.ts';
import { systemEquations } from '#lib/mathAST/cli/commands/solve-system.ts';
import { VALUE_AWAITED } from '#lib/mathAST/cli/core/context-calls.ts';
import {
	awaitedRefusalIn,
	recurrenceRefusalIn,
	citesName,
	contextExpression,
	piecewiseRefusalIn,
	refusedObjectIn,
	withContextArgument
} from '#lib/mathAST/cli/core/context-arguments.ts';
import { listCitedRefusal } from '#lib/mathAST/cli/core/context-lists.ts';
import {
	bracketedListRefusal,
	constructionAnswer,
	figureAnswer,
	kindKeptMessage,
	measuredArgument,
	measuredLine,
	pointNotationRefusal,
	storeCurve,
	storePoint,
	type FigureAnswer,
	type FigureDesk
} from '#lib/object-memory/figure-line.ts';
import { VALUE_FORBIDDEN, typedValueLatex } from '#lib/mathAST/cli/commands/eval.command.ts';
import { hasUnitDescendant, isBoolean, isNumber, isOpposite, isUnit } from '#lib/mathAST/guards.ts';
import { deriveSteps } from '#lib/atelier/derive-steps.ts';
import { variationsRendering } from '#lib/atelier/variations-steps.ts';
import { simplifySteps } from '#lib/atelier/simplify-steps.ts';
import { factorSteps } from '#lib/atelier/factor-steps.ts';
import { writtenKeepingDomain } from '#lib/mathAST/pedagogical-simplify/keep-domain.ts';
import { numberCalculationRemark } from '#lib/mathAST/pedagogical-simplify/number-calculation.ts';
import { guardedAnswer, literalGuarded, type DomainFacts } from '#lib/atelier/domain-guard.ts';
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
	lineUnderSigns,
	outputWithTypedExpression,
	type SignedLine
} from '#lib/mathAST/hypotheses/signed-line.ts';
import {
	answerForConditions,
	restrictionSuffix,
	type UnderCondition
} from '#lib/mathAST/pedagogical-simplify/under-condition.ts';
import type { DomainMode } from '#lib/atelier/domain-mode.ts';
import { expandExpression, type ExpandMode } from '#lib/atelier/expand.ts';
import { integrateRefusalSteps, integrateSteps } from '#lib/atelier/integrate-steps.ts';
import { typedAngleWriting } from '#lib/atelier/steps-angles.ts';
import { calculationSteps, evaluateSteps } from '#lib/atelier/evaluate-steps.ts';
import { domainLine, domainLineWithin } from '#lib/atelier/domain-steps.ts';
import { limitCommand } from '#lib/atelier/limit.ts';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import {
	DEFAULT_VARIABLE,
	bareFunctionRefusal,
	guessedVariable,
	mapCommandArguments,
	isKeywordCommand,
	readCommandArguments,
	writeCommandArguments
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
	displayLatex,
	displayStep,
	displayText,
	commaRefusal,
	coupleOrSetRefusal
} from '#lib/mathAST/cli/core/decimal-comma.ts';
import { readTypedPart } from '#lib/mathAST/cli/core/door.ts';
import { namedDerivative } from '#lib/mathAST/cli/core/derivative-name.ts';
import { cellCitedIn, cellInCalculMessage } from '#lib/atelier/grid.ts';
import { functionsListing, valuesListing } from '#lib/atelier/listing.ts';
import { groupNumberText, ungroupNumbers } from '#lib/mathAST/digit-grouping.ts';

// =============================================================================
// Types
// =============================================================================

/**
 * Ce sur quoi la conduite d'une ligne travaille : l'outil devant elle (l'Atelier,
 * ou `pnpm math` sur sa mémoire nue — étape D, PR D1), et le moteur.
 */
export interface LineSession {
	readonly atelier: CalcHolder;
	readonly engine: WebReplEngine;
	/**
	 * La graine d'une simulation (Q76) : une nouvelle à chaque fois, affichée.
	 * Injectée par les tests pour vérifier une simulation au chiffre près.
	 */
	readonly seed?: () => number;
	/**
	 * Une session qui calcule POUR quelqu'un — la carte d'une mesure, l'essai d'une
	 * conversion : ses lignes ne changent ni le mode ni la dernière réponse de la
	 * mémoire (PR C9a, C9-L1). Absent : la console de l'élève.
	 */
	readonly quiet?: true;
	/**
	 * La dernière réponse d'une ligne `quiet`, que la mémoire ne garde pas, rendue
	 * à l'appelant qui la relit aussitôt : la conversion d'un aperçu (L149).
	 */
	readonly quietAnswer?: (answer: LastAnswer) => void;
	/**
	 * La valeur approchée à pleine précision du registre (`fullDecimal`), portée
	 * par les lignes de calcul : la calculatrice écrit ses chiffres significatifs
	 * avec (chantier `conduite-commune`, Q3). Absent : rien de plus, la réponse
	 * est la même.
	 */
	readonly fullPrecision?: true;
	/**
	 * Des réponses aux chiffres NON groupés (`250000`, pas `250 000`) : la
	 * calculatrice relit la réponse comme une donnée (`Ans`, comparaison exacte /
	 * approchée) et a ses propres affichages (V341, David, 2026-12-22). Absent :
	 * chiffres groupés, règle du BIPM (`displayLatex`).
	 */
	readonly ungrouped?: true;
	/**
	 * Le contexte de calcul tel que l'outil le lit : la calculatrice en degrés y
	 * relit le corps de ses fonctions en degrés (chantier `calculatrice`, B1).
	 * Appliqué à chaque calcul du registre (`calculate`). Absent : le contexte de
	 * la mémoire, tel quel.
	 */
	readonly readContext?: (context: CalculationContext) => CalculationContext;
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
			/** La valeur à pleine précision du registre, en LaTeX ; seulement si `fullPrecision`. */
			readonly fullDecimal?: string;
			/** `true` : `fullDecimal` est la valeur exacte ; `false` : un arrondi. Avec `fullDecimal`. */
			readonly fullDecimalExact?: boolean;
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
			/**
			 * La réponse seule, en texte, quand `output` dit autre chose autour
			 * (`.simplifier`, `.taylor`, `.intégrer`) : ce qu'écrit `pnpm math`.
			 */
			readonly answerText?: string;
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
			/**
			 * Les grandeurs rangées d'une loi (`.binomiale`, `P(X ⩽ 3)`) ou les solutions de
			 * `.résoudre` (K9a), sans arrondi quand le registre les a ; seulement si
			 * `fullPrecision` (calculatrice, K12a).
			 */
			readonly quantities?: readonly AnswerQuantity[];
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

/**
 * Ce qu'une ligne ferait, sans rien ranger (`previewInput`) :
 * - `definition` : elle rangerait cette définition (`plan.existing` : l'objet
 *   qu'elle remplacerait) — un refus du rangement lui-même ne se lit qu'au vrai passage ;
 * - `ranger` : elle range autre chose (un point, une courbe, un premier terme,
 *   une loi, une carte, la grille) : à lancer pour de vrai ;
 * - `reponse` : elle ne range rien, voici sa réponse, celle du vrai passage —
 *   sauf la dernière réponse, que l'aperçu ne retient pas : la relancer par
 *   `runInput` pour la retenir. Une ligne qui change le mode (`.décimal`) est `ranger`.
 */
export type LinePreview =
	| { readonly kind: 'definition'; readonly plan: DefinitionPlan }
	| { readonly kind: 'ranger' }
	| { readonly kind: 'reponse'; readonly result: CalcResult };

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

/** Ce qu'un aperçu n'appelle jamais sur l'outil : ce qui range ou montre. */
const HOLDER_WRITES: ReadonlySet<PropertyKey> = new Set([
	'create',
	'update',
	'setSequence',
	'setPlotted',
	'createDerivative',
	'rememberLaw'
]);

/** Ce qu'un aperçu n'appelle jamais sur la mémoire des objets. */
const MEMORY_WRITES: ReadonlySet<PropertyKey> = new Set([
	'create',
	'update',
	'rename',
	'remove',
	'removeWithDependents',
	'setSequence',
	'setCalcMode',
	'setLastAnswer',
	'setAngleUnit',
	'setLaws',
	'rememberLaw',
	'setPouch',
	'setReciprocalOn',
	'editCells',
	'nameColumn',
	'unnameColumn',
	'restore',
	'setTitle',
	'setSeed',
	'recomputeAll',
	'sweep'
]);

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
	RELATION_UNDECIDABLE,
	// `f(2) = 4` avec f(x) = a x : « Le résultat dépend de a… » (PR C3)
	VALUE_AWAITED,
	// Un refus du registre écrit pour l'élève : le rang d'un terme de récurrence
	// (« u(3) n'existe pas : la suite commence au rang 5. », PR C5)
	'INPUT_REFUSED'
]);

// `PI_IN_LETTERS` : la règle, partagée avec la grille et le registre, vit dans
// `mathAST/cli/core/typed-line.ts`

/**
 * `P(X ⩽ 3)`, `E(X)`, `P(X ⩽ 3) ; P(X ⩽ 4)` tapés seuls (V187, V191) — sauf
 * `E(X)` quand l'élève a un objet `E` : c'est le sien, la ligne se calcule.
 */
function isLawQueryLine(atelier: CalcHolder, input: string): boolean {
	const pieces = lawQueriesOf(input);
	if (pieces === null) return false;
	// Plusieurs questions : le registre refuse le mélange avec une fonction `E` (revue)
	if (pieces.length > 1) return true;
	const moment = lawMomentOf(pieces[0]);
	return moment === null || atelier.get(moment.letter) === undefined;
}

/**
 * L'atelier RETIENT la loi d'une variable aléatoire (décision de David,
 * 2026-10-09) : `P(X ⩽ 3)` tapé seul se calcule sur la loi posée par
 * `.binomiale X 10 0,3` (`lawEvent`, au registre depuis la PR C8b). Avant, un refus renvoyait à la ligne de
 * la loi ; sans lui, `P(X ⩽ 3)` répondait « Nombre « 3 » écrit après un
 * facteur… » et `P(X\leqslant 3)` se recopiait tel quel.
 */
function eventProbability(session: LineSession, input: string): CalcResult {
	// Le registre relit la loi dans le contexte de calcul (`lawOf`, PR C8b)
	const result = calculate(session, input);
	if (!result.success) return { kind: 'refus', message: result.error?.message ?? result.output };
	return {
		kind: 'commande',
		input,
		output: result.output,
		...(session.fullPrecision === true &&
			result.quantities !== undefined && { quantities: result.quantities })
	};
}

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

/**
 * `u(5)`, `2u(3)` : un nom suivi d'une parenthèse. ⚠️ Pas de `\b` devant : il ne
 * coupe pas entre `2` et `u`, et `2u(3)` repartait en erreur anglaise (revue
 * du lot 5a, C2). L'argument est lu à part : un rang non entier se refuse.
 */
const TERM = /(?<![A-Za-z_])([A-Za-z](?:_\d+)?)\(([^()]*)\)/g;

/**
 * `u_3` est-il le terme d'une suite (ou une valeur d'une fonction) de l'atelier ?
 * Oui quand u est une suite ou une fonction et qu'aucun objet ne s'appelle `u_3`.
 */
function indexedTermOf(
	atelier: CalcHolder,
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

// =============================================================================
// Variables
// =============================================================================

/** Les outils gardés d'un aperçu (`previewInput`) : rien ne s'y range. */
const previewHolders = new WeakSet<CalcHolder>();

/**
 * La mémoire gardée de chaque mémoire, faite une fois : le contexte de calcul
 * est mis en cache par mémoire (`engine.ts`), une garde neuve à chaque aperçu
 * le referait à chaque touche (revue).
 */
const guardedMemories = new WeakMap<ObjectMemory, ObjectMemory>();

/** L'aperçu s'arrête là où la ligne rangerait : ce qu'elle aurait fait. */
class PreviewHalt {
	constructor(readonly preview: LinePreview) {}
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * `L = sin; cos; ln` : un nom sans paramètre, puis des entrées séparées par
 * « ; » — la forme d'une liste, de nombres ou de mots. La carte n'y cherche
 * pas de fonction sans parenthèses (`parseDefinition` : une liste sort avant).
 */
function isSemicolonList(input: string): boolean {
	const read = readDefinitionLine(input, NO_NAMES);
	return (
		read?.reads === 'definition' &&
		read.line.parameter === undefined &&
		read.line.body.includes(';')
	);
}

/** `u = 3` quand u est une suite récurrente : rien ne change (V177, David, 2026-12-04). */
function recurrenceKeptMessage(name: string): string {
	return `${name} est une suite : pour changer sa relation, écris ${name}(n+1) = … ; son premier terme se règle sur sa carte.`;
}

function kindKeptRefusal(name: string, kind: ObjectKind): CalcResult {
	return { kind: 'refus', message: kindKeptMessage(name, kind) };
}
/** L'outil devant la figure (`figure-line.ts`) : l'Atelier range, sa mémoire calcule la géométrie. */
function figureDeskOf(session: LineSession): FigureDesk {
	return {
		holder: session.atelier,
		memory: session.atelier.memory,
		calculate: (text, provenance) => {
			const line = computeInput(session, text, provenance);
			if (line.kind === 'calcul') {
				return {
					ok: true,
					text: line.output,
					...(line.latex !== undefined && { latex: line.latex })
				};
			}
			return { ok: false, message: line.kind === 'refus' ? line.message : null };
		}
	};
}

/** La réponse de la figure, habillée en ligne de Calcul (« Garder » d'une construction). */
function figureResult(answer: FigureAnswer): CalcResult {
	if (answer.reads === 'refusal') return { kind: 'refus', message: answer.message };
	if (answer.reads === 'defined') {
		return { kind: 'definition', name: answer.name, object: answer.object };
	}
	return {
		kind: 'calcul',
		input: answer.input,
		output: answer.output,
		...(answer.latex !== undefined && { latex: answer.latex }),
		...(answer.keep !== undefined && { construction: answer.keep })
	};
}

// =============================================================================
// Géométrie (v2, lot 1) : points et courbes
// =============================================================================

/** x écrit comme une lettre seule (pas celui de `max`). */
const CITES_X = /(?<![A-Za-z\\])x(?![A-Za-z])/;

/**
 * Q1 (a) : `y = …` sans nom de courbe. `y` est réservé (G5) : le refus propose
 * les deux écritures, avec des noms LIBRES et la saisie de l'élève.
 */
function reservedYDefinition(atelier: CalcHolder, typedBody: string): string {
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
function naturalReadingRefusal(atelier: CalcHolder, reading: NaturalReading): CalcResult | null {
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
 * Une ligne qui définit, lue par le registre (`readDefinitionLine`) : la ranger
 * dans la mémoire — les deux temps du module commun (`object-memory/definition.ts`),
 * enchaînés : un objet redéfini est toujours remplacé — puis l'habiller pour la
 * ligne de Calcul (grandeur écrite naturellement, tracé d'office, notes).
 */
function storedDefinition(
	session: LineSession,
	line: DefinitionLine,
	provenance: Provenance
): CalcResult {
	const { atelier } = session;
	const { name, parameter } = line;
	let body = line.body;

	// Une VALEUR tapée dans Calcul s'écrit naturellement : `d = 5 km` (lot C des
	// grandeurs) — jamais une fonction ni une suite, où une lettre est une variable
	let notes: readonly string[] = [];
	if (
		parameter === undefined &&
		provenance === 'text' &&
		definedKindOf(undefined, body) === 'value'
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

	const planned = planDefinition(atelier, { ...line, body }, provenance);
	if (!planned.ok) return { kind: 'refus', message: planned.message };
	// L'aperçu : ce qui serait rangé, juste avant de ranger
	if (previewHolders.has(atelier)) {
		throw new PreviewHalt({ kind: 'definition', plan: planned.plan });
	}
	const stored = storeDefinition(atelier, planned.plan);
	if (!stored.ok) return { kind: 'refus', message: stored.message };
	// Ce qui se trace (fonction, suite) et qu'on CRÉE dans Calcul est tracé
	// d'office (décisions de David) : on le définit pour le voir. Redéfini, il
	// garde son état — retiré du graphique, il ne revient pas en douce.
	if (stored.created && tracedOnCreation(stored.object.kind)) atelier.setPlotted?.(name, true);
	return {
		kind: 'definition',
		name,
		// Relu APRÈS le tracé : l'objet rendu doit dire qu'il est tracé (revue)
		object: stored.created ? (atelier.get(name) ?? stored.object) : stored.object,
		...notesOf(...notes, stored.note)
	};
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
function derivedSequence(session: LineSession, argument: string): string | null {
	for (const match of argument.matchAll(/(?<![A-Za-z_])([A-Za-z](?:_\d+)?)'+/g)) {
		if (session.atelier.get(match[1])?.kind === 'sequence') return match[1];
	}
	return null;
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

/** Une commande de données : elle lit des noms de listes ou des modalités, pas un calcul. */
type DataCommand = (
	atelier: CalcHolder,
	argument: string,
	seed: number,
	session: LineSession
) => ReturnType<typeof simulateCommand> | LawLineOutcome;

/** Une ligne de loi réussie : comme une simulation, avec ses grandeurs rangées */
type LawLineOutcome = {
	readonly ok: true;
	readonly text: string;
	readonly chart: StatChartScene;
	readonly quantities?: readonly AnswerQuantity[];
};

/**
 * Une commande de loi : le registre la calcule (PR C8b) — la phrase, la scène du
 * bloc ```loi, la ligne de tête que l'Atelier RETIENT (`P(X ⩽ 3)` tapé seul la
 * relit, 2026-10-09). Une ligne refusée ne touche à rien.
 */
function lawLine(name: LawCommandName): DataCommand {
	return (atelier, argument, _seed, session) => {
		const result = calculate(session, `.${name} ${argument}`);
		if (!result.success || result.law === undefined || result.chart === undefined) {
			return { ok: false, message: result.error?.message ?? result.output };
		}
		// `.binomiale L 10 0,3` quand L est déjà une liste (V187) : un nom, un objet.
		// L'autre sens, `X = 5` APRÈS la loi : V202, dans `computeInput`.
		// ⚠️ Dans l'Atelier seulement : `pnpm math` ne refuse pas
		const taken = atelier.get(result.law.variable);
		if (taken !== undefined) {
			return {
				ok: false,
				message: `${result.law.variable} est déjà ${KIND_NAMES[taken.kind]} : choisis une autre lettre pour la variable aléatoire`
			};
		}
		atelier.rememberLaw(result.law.variable, result.law.head);
		// Sans écran (`pnpm math`), la scène ne se voit pas : ses indicateurs (E, V, σ)
		// s'écrivent sous la phrase, comme le registre les rend (étape D, PR D2)
		const text = atelier.screen === undefined ? result.output : result.law.sentence;
		return {
			ok: true,
			text,
			chart: result.chart,
			...(session.fullPrecision === true &&
				result.quantities !== undefined && { quantities: result.quantities })
		};
	};
}

/**
 * Une ligne de loi refaite avec les valeurs du moment (L1h, phase 0 § 6h) :
 * `.normale Y m s` après qu'on a glissé `m`. `text` : « Avec m = 11 : Y suit
 * N(11 ; 16) » ; `cited` : les valeurs que la ligne cite, dans l'ordre de
 * l'atelier. Refusée (`s` glissé à 0) : le refus qu'aurait la ligne tapée.
 */
export type FollowedLaw =
	| {
			readonly ok: true;
			readonly variable: string;
			readonly head: string;
			/** La phrase de la ligne refaite (« Y suit N(11 ; 16) »), comparable à la ligne tapée */
			readonly sentence: string;
			readonly text: string;
			readonly chart: LawScene;
			readonly cited: readonly string[];
	  }
	| { readonly ok: false; readonly message: string; readonly cited: readonly string[] };

/** Les commandes de loi qui ne suivent pas de curseur (Q-H-3 : deux lois superposées) */
const UNFOLLOWED_LAWS: ReadonlySet<string> = new Set(['approximate']);

/**
 * La commande de loi de `line` et les valeurs qu'elle cite (L1h), ou `null` : une
 * ligne qui n'est pas une commande de loi, une approximation (Q-H-3), une loi aux
 * nombres écrits (`.normale Y 10 4`)
 */
export function followedLawLine(
	session: LineSession,
	line: string
): { readonly argument: string; readonly cited: readonly string[] } | null {
	const typed = /^\s*\.(\S+)(?:\s+([\s\S]*))?$/.exec(line);
	if (typed === null) return null;
	const known = catalogCommandOf(session.engine, typed[1]);
	if (known === undefined || !LAW_COMMAND_NAMES.has(known.name)) return null;
	if (UNFOLLOWED_LAWS.has(known.name)) return null;
	const argument = typed[2] ?? '';
	const cited = session.atelier.names.filter(
		(name) => session.atelier.get(name)?.kind === 'value' && citesName(argument, name)
	);
	return cited.length === 0 ? null : { argument, cited };
}

/**
 * La ligne de loi `line` refaite avec les valeurs du moment (L1h), sans rien
 * écrire : ni loi retenue, ni mode, ni dernière réponse. `null` : la ligne ne
 * suit aucune valeur (`followedLawLine`).
 */
export function followLaw(session: LineSession, line: string): FollowedLaw | null {
	const followed = followedLawLine(session, line);
	if (followed === null) return null;
	const { cited } = followed;
	let remembered: { readonly variable: string; readonly head: string } | null = null;
	// L'outil vu par la ligne refaite : tout se lit ; la loi qu'elle retiendrait est
	// gardée ici, l'atelier ne change pas (la loi retenue suit au calcul suivant, Q-H-2)
	const atelier = new Proxy(session.atelier, {
		get(target, key) {
			if (key === 'rememberLaw') {
				return (variable: string, head: string) => {
					remembered = { variable, head };
				};
			}
			const value: unknown = Reflect.get(target, key, target);
			return typeof value === 'function'
				? (value as (...args: unknown[]) => unknown).bind(target)
				: value;
		}
	});
	const quiet: LineSession = { ...session, atelier, quiet: true };
	const result = runInput(quiet, line);
	if (result.kind === 'refus') return { ok: false, message: result.message, cited };
	const law = remembered as { readonly variable: string; readonly head: string } | null;
	if (result.kind !== 'commande' || result.chart?.kind !== 'loi' || law === null) return null;
	const values = cited.map((name) => {
		const value = runInput(quiet, name);
		// Le vrai signe moins, comme la loi l'écrit (`N(−5 ; 1)`)
		return `${name} = ${value.kind === 'calcul' ? value.output.replace(/-/g, '−') : '?'}`;
	});
	return {
		ok: true,
		variable: law.variable,
		head: law.head,
		sentence: result.output,
		text: `Avec ${values.join(', ')} : ${result.output}`,
		chart: result.chart,
		cited
	};
}

/** `P(X ⩽ 3)`, `E(X)`, `V(X)` dans une ligne : la lettre, puis ce qu'elle interroge */
const LAW_CALL = /(?<![A-Za-z_\\])([PEV])\(([^()]*)\)/g;

/** La grandeur rangée de chaque question (`AnswerQuantity.id`) */
const LAW_CALL_QUANTITY: Readonly<Record<string, (id: string) => boolean>> = {
	P: (id) => id.startsWith('probability'),
	E: (id) => id === 'expectation',
	V: (id) => id === 'variance'
};

/** L'événement d'un exemple, aux signes du cours (`T <= 2` → `T ⩽ 2`) */
function shownLawInside(inside: string): string {
	return inside
		.replace(/\s*(?:<=|\\leqslant|\\leq|\\le)\s*/g, ' ⩽ ')
		.replace(/\s*(?:>=|\\geqslant|\\geq|\\ge)\s*/g, ' ⩾ ')
		.trim();
}

/** Un flottant écrit pour la ligne de définition, sans « e-16 » que la lecture ne connaît pas */
function storedFloat(value: number): string {
	const plain = String(value);
	if (!plain.includes('e')) return plain;
	const [mantissa, exponent] = value.toExponential(15).split('e');
	return `(${mantissa}\\times10^{${Number(exponent)}})`;
}

/** Chiffres au plus du numérateur ou du dénominateur d'une fraction rangée (David, 2026-12-06) */
const STORED_FRACTION_DIGITS = 15;

/** `406006699/625000000` se range ; une fraction de 100 chiffres, non */
function tooLongFraction(fraction: string): boolean {
	return fraction
		.replace(/^-/, '')
		.split('/')
		.some((part) => part.length > STORED_FRACTION_DIGITS);
}

/**
 * `A = P(X ⩽ 3)`, `M = E(X)`, `B = 1 − P(X ⩽ 2)` (validé par David le 2026-12-06,
 * après #3724) : chaque question sur une loi retenue est calculée comme tapée seule,
 * puis remplacée par sa valeur sans arrondi — la fraction d'une loi exacte, le
 * flottant entier sinon ou quand elle passe 15 chiffres ; la ligne réécrite se
 * range comme une définition. La note dit l'arrondi montré (« P(X ⩽ 1) ≈ 0,841,
 * rangée sans arrondi »). Une fonction `E` ou `P` de l'élève reste la sienne. null : aucune question sur une loi.
 */
function lawValueLine(
	session: LineSession,
	input: string
):
	| { readonly rewritten: string; readonly note: string | null }
	| { readonly refusal: string }
	| null {
	const written = input.replace(/\\(?:left|right)/g, '').trim();
	const definition = /^([A-Za-z](?:_\d+)?)\s*=\s*(.+)$/.exec(written);
	if (definition === null) return null;
	const { atelier } = session;
	const calls = [...definition[2].matchAll(LAW_CALL)].filter(
		([, letter, inside]) =>
			atelier.get(letter) === undefined &&
			(inside.match(/[A-Z]/g) ?? []).some((name) => atelier.lawOf(name) !== undefined)
	);
	if (calls.length === 0) {
		// `P(X ⩽ (1+2))` : l'appel n'est pas lu, la raison est l'écriture (revue)
		const opened = /(?<![A-Za-z_\\])[PEV]\(/.test(definition[2]);
		const law = (definition[2].match(/[A-Z]/g) ?? []).some(
			(name) => atelier.lawOf(name) !== undefined
		);
		return opened && law
			? {
					refusal: `${written} : écris l’événement sans parenthèses, par exemple P(${(definition[2].match(/[A-Z]/g) ?? []).find((name) => atelier.lawOf(name) !== undefined)} ⩽ 3)`
				}
			: null;
	}
	// `A = P(X ⩽ ?) = 0,95` : le quantile se tape seul
	const quantile = calls.find(([, , inside]) => inside.includes('?'));
	if (quantile !== undefined) {
		const asked = definition[2].trim();
		return { refusal: `un quantile ne se range pas encore dans une lettre : tape ${asked} seul` };
	}
	// `A = P(T ⩽ 2) = 0,5` : sans ce refus, A rangeait « false » (revue)
	const outside = calls.reduce((rest, [call]) => rest.replace(call, ''), definition[2]);
	if (/[=<>⩽⩾≤≥]|\\(?:le|ge|leq|geq|leqslant|geqslant|neq|lt|gt)\b/.test(outside)) {
		const [, letter, inside] = calls[0];
		return {
			refusal: `${written} : à droite du « = », écris seulement le calcul à ranger, par exemple ${definition[1]} = ${letter}(${shownLawInside(inside)})`
		};
	}
	// Le calcul seul, sans toucher la dernière réponse ni le mode (`quiet`)
	const asking: LineSession = {
		atelier,
		engine: session.engine,
		...(session.readContext !== undefined && { readContext: session.readContext }),
		quiet: true,
		fullPrecision: true
	};
	const notes: string[] = [];
	let right = definition[2];
	for (const [call, letter] of calls) {
		const result = calculate(asking, call);
		if (!result.success) return { refusal: result.error?.message ?? result.output };
		const quantity = result.quantities?.find((q) => LAW_CALL_QUANTITY[letter](q.id));
		if (quantity === undefined) {
			return { refusal: `${call} : cette valeur ne se range pas encore dans une lettre` };
		}
		// Une fraction trop longue (B(100 ; 0,3) : ~100 chiffres) se range en flottant entier
		const fraction =
			quantity.fraction !== undefined && !tooLongFraction(quantity.fraction)
				? quantity.fraction
				: undefined;
		const capped = quantity.fraction !== undefined && fraction === undefined;
		const value = fraction ?? (quantity.exact && !capped ? null : storedFloat(quantity.value));
		const text = value ?? quantity.text.replace(',', '.');
		const note = `${quantity.label} ≈ ${quantity.text}, rangée sans arrondi`;
		if ((!quantity.exact || capped) && !notes.includes(note)) notes.push(note);
		right = right.replace(call, right.trim() === call ? text : `(${text})`);
	}
	return {
		rewritten: `${definition[1]} = ${right}`,
		note: notes.length === 0 ? null : notes.join(' ; ')
	};
}

/**
 * `S = X + Y`, X et Y des variables aléatoires retenues (L1e ; phase 0, § 5) : la
 * loi de S, retenue comme celle d'une commande de loi. Une autre écriture qui
 * nomme une variable aléatoire (`S = X − Y`, `S = 2X + 1`) est refusée : elle
 * aurait fait de S un calcul en attente de « X ». null : aucune variable aléatoire.
 */
function lawSumLine(session: LineSession, input: string): CalcResult | null {
	const written = input
		.replace(/\\(?:left|right)/g, '')
		.replace(/\\times/g, ' × ')
		.replace(/\\cdot/g, ' · ')
		.replace(/\s+/g, ' ')
		.trim();
	const definition = /^([A-Z])\s*=\s*(.+)$/.exec(written);
	if (definition === null) return null;
	const { atelier } = session;
	const letters = definition[2].replace(/\\[a-zA-Z]+/g, '').match(/[A-Z]/g) ?? [];
	if (!letters.some((letter) => atelier.lawOf(letter) !== undefined)) return null;
	// `C = B + X`, B une valeur : dire ce qu'est B plutôt que « B n'a pas de loi »
	const other = letters.find((letter) => atelier.lawOf(letter) === undefined);
	const otherObject = other === undefined ? undefined : atelier.get(other);
	if (other !== undefined && otherObject !== undefined) {
		return {
			kind: 'refus',
			message: `${written} : ${other} est déjà ${KIND_NAMES[otherObject.kind]}, pas une variable aléatoire ; seule la somme de deux variables aléatoires se calcule pour l’instant, par exemple S = X + Y`
		};
	}
	if (readSumLine(written) === null) {
		return {
			kind: 'refus',
			message:
				combinationRefusal(written) ??
				`${written} : seule la somme de deux variables aléatoires se calcule pour l’instant, par exemple S = X + Y`
		};
	}
	const result = lawSum(written, (variable) => atelier.lawOf(variable));
	if (!result.ok) return { kind: 'refus', message: result.message };
	// Un nom, un objet (V187) : S déjà une liste, une fonction…
	const taken = atelier.get(result.variable);
	if (taken !== undefined) {
		return {
			kind: 'refus',
			message: `${result.variable} est déjà ${KIND_NAMES[taken.kind]} : choisis une autre lettre pour la somme`
		};
	}
	atelier.rememberLaw(result.variable, result.head);
	const scene = result.chart;
	return {
		kind: 'commande',
		input,
		// Sans écran (`pnpm math`) : E, V, σ sous la phrase, comme une commande de loi
		output:
			atelier.screen === undefined ? [result.text, ...scene.indicators].join('\n') : result.text,
		chart: scene,
		...(session.fullPrecision === true && {
			quantities: lawQuantities(
				scene.indicators,
				scene.kind === 'loi' ? scene.indicatorValues : undefined
			)
		})
	};
}

/** Les simulations, servies par l'atelier (Q72-Q83) */
const SIMULATIONS: Readonly<Record<string, DataCommand>> = {
	simulate: simulateCommand,
	frequency: frequencyCommand,
	samples: samplesCommand,
	// Tableau croisé (Q89) : lit des NOMS de listes, pas de hasard
	cross: (atelier, argument) => crossCommand(atelier, argument),
	// Filtre (Q90) : lit des NOMS de listes, pas de hasard
	filter: (atelier, argument) => filterCommand(atelier, argument),
	// Comparer deux séries (Q112) : lit des NOMS de listes, pas de hasard
	compare: (atelier, argument) => compareCommand(atelier, argument),
	// Test d'hypothèse (lois-post-bac, L2b) : lit H₁ et des NOMS de listes ; du texte
	// seul, servi aussi sans écran (`pnpm math`)
	test: (atelier, argument) => testCommand(atelier, argument),
	// Intervalle de confiance (lois-post-bac, L2g) : du texte seul, comme `.test` ; cent
	// intervalles tirés à graine et dessinés (L2h), comme `.échantillons`
	confidence: (atelier, argument, seed) => confidenceCommand(atelier, argument, seed),
	// Regrouper en classes (lois-post-bac, L3b) : lit un NOM de liste ; le tableau en
	// texte, servi aussi sans écran (`pnpm math`), l'histogramme dessous
	classes: (atelier, argument) => classesCommand(atelier, argument),
	// Centrer-réduire, tirer dans une liste (lois-post-bac, L3h) : lisent un NOM de
	// liste et en créent une ; servies aussi sans écran (`pnpm math`), la liste écrite
	center: (atelier, argument) => centerCommand(atelier, argument),
	draw: (atelier, argument, seed) => drawCommand(atelier, argument, seed),
	// Loi binomiale (Q142) : la scène du bloc ```loi, sans liste créée
	binomial: lawLine('binomial'),
	// Lois de maths complémentaires (manche 13, PR c) : même chemin que `.binomiale`
	geometric: lawLine('geometric'),
	uniform: lawLine('uniform'),
	exponential: lawLine('exponential'),
	// Loi normale (2026-10-09) : `gaussian`, `normal` est la forme normale du moteur
	gaussian: lawLine('gaussian'),
	// Loi donnée par un tableau (K12b du chantier calculatrice) : même chemin
	distribution: lawLine('distribution'),
	// Lois post-bac (chantier lois-post-bac, L1b) : même chemin
	poisson: lawLine('poisson'),
	student: lawLine('student'),
	chisquared: lawLine('chisquared'),
	// Lot 4 (L4b) : F(d₁ ; d₂), Γ(k ; λ), Bêta(a ; b) ; même chemin
	fisher: lawLine('fisher'),
	gamma: lawLine('gamma'),
	beta: lawLine('beta'),
	// L4b-H : H(N ; K ; n) ; même chemin
	hypergeometric: lawLine('hypergeometric'),
	// `.approcher X par N` (L1d) : la loi retenue de X, approchée ; même chemin
	approximate: lawLine('approximate'),
	// `.tabuler f` (tableur, lot 3) : lit un NOM de fonction, écrit dans la grille ;
	// sans grille (`pnpm math`), le tableau du registre, en texte (Q-C8c, PR D2)
	tabulate: (atelier, argument, _seed, session) =>
		atelier.screen === undefined
			? tabulationText(session, argument)
			: tabulateCommand(atelier.screen, argument),
	// `.relever` (géométrie lot 2, PR 4) : lit le NOM de ce qui varie et des
	// mesures (`AM`) que la substitution des noms défigurerait ; crée deux listes
	survey: (atelier, argument) =>
		atelier.screen === undefined
			? { ok: false, message: screenOnly('relever') }
			: surveyCommand(atelier.screen, argument)
};

/**
 * Les commandes servies par l'écran seul (Q-D2 de `registre-reference`) : les
 * données, qui rangent des listes pour la grille et les graphiques, et l'export
 * de l'historique. `pnpm math` les refuse d'une phrase et ne les montre pas
 * dans `.aide`. `.tabuler` n'en est pas : sans grille, le tableau s'écrit en texte.
 */
export const SCREEN_COMMANDS: ReadonlySet<string> = new Set([
	'simulate',
	'frequency',
	'samples',
	'cross',
	'filter',
	'compare',
	'survey',
	'export'
]);

/** Une commande qui écrit dans la grille ou pose une carte, tapée sans écran (Q-D2). */
function screenOnly(command: string): string {
	return `.${command} : seulement dans l'Atelier.`;
}

/** Le tableau de valeurs du registre, en texte : `.tabuler` sans grille. */
function tabulationText(
	session: LineSession,
	argument: string
): ReturnType<typeof simulateCommand> {
	// La porte qui lit la virgule décimale (`pas 0,5`), à l'aller et au retour
	const live = consoleContextOf(session.atelier.memory);
	const context = session.readContext === undefined ? live : session.readContext(live);
	const result = session.engine.executeTyped(`.tabulate ${argument}`, context);
	return result.success
		? { ok: true, text: result.output }
		: { ok: false, message: result.error?.message ?? result.output };
}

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
 * Les solutions rangées de `.résoudre` (C10a), pour la calculatrice seule
 * (`fullPrecision`, K9a) : elle en écrit l'approchée à 7 chiffres.
 */
function solutionQuantities(
	session: LineSession,
	result: ReplExecutionResult
): { quantities?: readonly AnswerQuantity[] } {
	return session.fullPrecision === true && result.success && result.quantities !== undefined
		? { quantities: result.quantities }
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
	// Lue avec le contexte de calcul (`f'(x)`, `f(x+1)` remplacés, PR C3) : la ligne
	// lue par le registre, pas le texte tapé — `f'(x)` gardait son écriture, avec une
	// note « on peut écrire −1/(x−2)² »
	const written = result.contextCalls === true ? result.ast : astOf(typed, 'text');
	if (written === null || written === undefined) return null;
	return literalGuarded(written, shown);
}

/** Ce que répond `.exporter` suivi d'autre chose. */
const EXPORT_ALONE =
	'« .exporter » s’écrit seul : il télécharge l’historique en JSON, pour le rejouer.';

/** La commande du catalogue qu'un nom tapé désigne (français, nom moteur ou raccourci). */
export function catalogCommandOf(engine: WebReplEngine, typed: string) {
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
 * Un calcul du registre, avec le contexte de calcul de la mémoire des objets
 * (ADR 0048 ; étape C, PR C1) : le registre lit les objets PRÊTS dans ce
 * contexte, et ne retient rien de la ligne. Plus de recopie dans son sac.
 */
function calculate(
	session: LineSession,
	line: string,
	options?: { readonly argumentRead?: boolean }
): ReplExecutionResult {
	const memory = session.atelier.memory;
	const live = consoleContextOf(memory);
	const context = session.readContext === undefined ? live : session.readContext(live);
	const result = session.engine.execute(
		line,
		session.fullPrecision === true ? { ...context, fullPrecision: true } : context,
		options
	);
	// `.décimal`, `.exact` changent le mode de la mémoire : l'aperçu s'arrête (revue)
	if (result.mode !== undefined && previewHolders.has(session.atelier)) halt();
	// Le mode réglé et la dernière réponse : la mémoire les garde, pas le registre (PR C9a)
	if (session.quiet !== true) {
		if (result.mode !== undefined) memory.setCalcMode(result.mode);
		if (result.lastAnswer !== undefined) memory.setLastAnswer(result.lastAnswer);
	} else if (result.lastAnswer !== undefined) {
		session.quietAnswer?.(result.lastAnswer);
	}
	return result;
}

/**
 * Une expression tapée dans une commande, prête pour les étapes de l'Atelier : les
 * noms, les appels, les dérivées et les réciproques remplacés par le registre
 * d'après le contexte de calcul (`context-arguments.ts`, PR C4 et C6b). `null` si
 * elle cite un objet mais ne se lit pas.
 */
function namesReplaced(session: LineSession, text: string): string | null {
	return contextExpression(text, sessionContextOf(session));
}

/**
 * Le contexte de calcul de la mémoire, tel que l'outil le lit (`readContext`) :
 * pour chaque lecture qui remplace un nom par sa formule, comme pour le calcul
 * (`calculate`). Sinon la calculatrice en degrés lirait `f(x) = cos(x)` en
 * radians dans `.intégrer f`, `.dériver f` (revue de B1).
 */
function sessionContextOf(session: LineSession): CalculationContext {
	const context = calculationContextOf(session.atelier.memory);
	return session.readContext === undefined ? context : session.readContext(context);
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
 * Une commande tapée. Le registre répond ; l'Atelier habille :
 *
 * - `.évaluer u en n=3` d'une suite récurrente : son terme, la ligne `u(3)` (Q-C5-2) ;
 * - `.résoudre` d'une ligne qui appelle une suite explicite au rang n : le registre
 *   répond sur les rangs entiers (à partir du premier rang de la carte, qu'il lit
 *   dans le contexte), et l'Atelier montre au-dessus les étapes de la résolution
 *   sur ℝ — sauf quand la réponse du registre est déjà celle sur ℝ (seuil en ln).
 */
function runCommand(session: LineSession, input: string): CalcResult {
	const typedLine = resolveCommand(input);
	const space = typedLine.indexOf(' ');
	const name =
		space === -1
			? undefined
			: catalogCommandOf(session.engine, typedLine.slice(1, space).trim())?.name.toLowerCase();
	if (name === 'eval') {
		const recurrences = sessionContextOf(session).recurrences;
		const term = evaluatedTermLine(typedLine.slice(space + 1), (n) => recurrences?.has(n) === true);
		if (term !== null) {
			const line = computeInput(session, term, 'text');
			// Une ligne de commande, comme `.évaluer u en n=3` d'une suite explicite
			return line.kind === 'calcul'
				? {
						kind: 'commande',
						input,
						output: line.output,
						...(line.latex !== undefined && { latex: line.latex })
					}
				: line;
		}
	}
	return sequenceCommand(session, input) ?? runEngineCommand(session, input);
}

/**
 * `.variations u` (`u(n)`, `u_n`) d'une suite explicite de l'atelier, ou
 * `.résoudre` d'une ligne qui en appelle une au rang n : la réponse du registre
 * sur les rangs entiers, habillée ; `null` pour toute autre ligne, et quand le
 * registre répond sur ℝ (seuil en ln) — le chemin de toujours.
 */
function sequenceCommand(session: LineSession, input: string): CalcResult | null {
	const typedLine = resolveCommand(input);
	const space = typedLine.indexOf(' ');
	if (space === -1) return null;
	const known = catalogCommandOf(session.engine, typedLine.slice(1, space).trim());
	const name = known?.name.toLowerCase();
	if (name !== 'variations' && name !== 'solve') return null;
	const typed = readTypedPart(typedLine.slice(space + 1), input);
	if (!typed.ok) return null;
	const explicit = (n: string): boolean => isExplicitSequenceIn(session.atelier, n);
	if (name === 'variations') {
		const sequence = sequenceNamed(typed.text);
		if (sequence === null || !explicit(sequence)) return null;
	} else if (sequencesCalledAtRank(typed.text, explicit).length === 0) {
		return null;
	}
	const result = calculate(session, `.${name} ${typed.text}`);
	if (result.onRanks !== true) return null;
	if (!result.success) {
		return { kind: 'refus', message: result.error?.message ?? UNREADABLE_COMMAND };
	}
	const ranked = {
		output: result.output,
		...(result.latex !== undefined && { latex: result.latex }),
		...(result.note !== undefined && { note: result.note })
	};
	if (name === 'variations') return { kind: 'commande', input, ...ranked };
	// Les étapes de la résolution sur ℝ, puis la réponse sur les rangs
	const solved = runEngineCommand(session, input, { onReals: true });
	if (solved.kind !== 'commande') return { kind: 'commande', input, ...ranked };
	const { alternative: _real, note: _realNote, ...steps } = solved;
	return { ...steps, input, ...ranked };
}

/** Une suite explicite de l'atelier, prête à calculer ? */
function isExplicitSequenceIn(atelier: CalcHolder, name: string): boolean {
	const object = atelier.get(name);
	return object?.kind === 'sequence' && object.mode === 'explicit' && object.status === 'ok';
}

/**
 * @param options.onReals - La lecture sur ℝ d'une ligne qui cite une suite explicite :
 *   pour les étapes de `.résoudre` (`runCommand`).
 */
function runEngineCommand(
	session: LineSession,
	input: string,
	options?: { readonly onReals?: boolean }
): CalcResult {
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
	// Sans écran (`pnpm math`) : les commandes de données, qui rangent des listes
	// pour la grille et les graphiques, et l'export de l'historique (Q-D2)
	if (session.atelier.screen === undefined && SCREEN_COMMANDS.has(known.name)) {
		return { kind: 'refus', message: screenOnly(known.french) };
	}
	// `.évaluer cos(60°)*x en x=2` : l'unité degré dans l'argument d'une commande
	// de CALCUL (`degrees.ts`) ; les commandes de données (`SIMULATIONS`) lisent
	// des modalités. Rien ne change avant la première espace : `space` tient
	// `.convertir °` : un `°` CIBLE de conversion, pas un angle (revue)
	const calculation = SIMULATIONS[known.name] === undefined && name !== 'convert';
	const resolved = calculation ? withDegreeUnits(typedLine, 'detect') : typedLine;
	const stray = calculation && space !== -1 ? strayDegreeRefusal(resolved.slice(space + 1)) : null;
	if (stray !== null) return { kind: 'refus', message: stray };
	// Q3 (fonctions-par-morceaux) : une fonction par morceaux ne s'étudie pas encore —
	// le refus du registre (`piecewiseRefusalIn`), avant les commandes que l'Atelier
	// sert lui-même. Se calculent : son ensemble (`.domaine f`), ses images
	// (`.évaluer`, Q-C6-1), son tableau de valeurs (`.tabuler f`), une équation
	// (`.résoudre f(x) = 4`, morceau par morceau)
	if (space !== -1) {
		const piecewise = piecewiseRefusalIn(
			name,
			resolved.slice(space + 1),
			sessionContextOf(session),
			`.${known.french}`
		);
		if (piecewise !== null) return { kind: 'refus', message: piecewise };
	}

	// `.latex` et `.texte` SANS expression : le registre les refuse (PR C9a)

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
			const hidden = session.atelier.screen === undefined ? SCREEN_COMMANDS : undefined;
			return { kind: 'commande', input, output: studentHelpText(engine, hidden) };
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

	// `.mode`, `.exact`, `.décimal` : le registre lit la ligne et la dit en français,
	// la mémoire range le mode (PR C9a ; phrases de David, 2026-10-09)
	if (name === 'mode' || name === 'exact' || name === 'decimal') {
		const result = calculate(session, resolved);
		return result.success
			? { kind: 'commande', input, output: result.output }
			: { kind: 'refus', message: result.output };
	}

	// Les simulations lisent des NOMS de listes : elles passent avant la substitution
	// des noms par leurs expressions, qui en ferait des listes de nombres
	// C6 : une commande traite une expression ; une récurrence n'en est pas une
	// (`.dériver u(2)` rendait « d/dx((u(n)-5)(2)) = 0 »)
	const typedTail = space === -1 ? '' : resolved.slice(space + 1);
	// Q-C7-1 (a) : une mesure vaut sa valeur dans une commande comme sur une ligne
	// (`.résoudre AC x = 10` → `S = {2}`), avant le refus d'un point cité (P9) ;
	// l'écho reste ce qui a été tapé ; une série aussi (`.stats AC ; 3`, Q-C8-1). Pas
	// dans une commande de données : elle lit des noms de listes. Pas dans
	// une commande d'ÉCRITURE non plus (`.latex`, `.texte`…) : elle montre
	// l'expression telle quelle, pas sa valeur (revue de C7b). Une loi est une commande
	// de données qui prend des VALEURS : `.binomiale X AC 0,5` (Q-C8-1, revue de C8b).
	// `.tabuler f de 0 à AC` lit ses mesures borne par borne (`askTabulation`, Q-C8c-4)
	const readsNames = SIMULATIONS[known.name] !== undefined && !LAW_COMMAND_NAMES.has(known.name);
	const measured =
		readsNames || WRITING_COMMANDS.has(known.name)
			? null
			: measuredArgument(session.atelier.memory, typedTail);
	if (measured !== null && !measured.ok) return { kind: 'refus', message: measured.message };
	const typedArgument = measured === null ? typedTail : measured.text;
	// V59 : `.évaluer ln x en x=1` réclamait « les valeurs de l et n ». Le même
	// refus que sur une ligne de calcul, pour TOUTE commande de calcul (y
	// compris `.taylor sin ordre 5`, que l'atelier ne lisait déjà pas). Les
	// simulations lisent des noms de listes, pas des expressions
	if (SIMULATIONS[known.name] === undefined) {
		const bare = bareFunctionRefusal(typedArgument);
		if (bare !== null) return { kind: 'refus', message: bare };
		// V184 : `.simplifier 90° + 1` répondait `90° + 1`, la ligne le refuse. Un
		// argument lu en entier (sans mot-clé), avec une unité et sans lettre, jugé sur
		// ses unités comme une ligne (`naturalReadingRefusal`) : `cos(20°)x` se calcule
		// Pas dans une commande d'ÉCRITURE (`.latex 90° + 1`) : elle montre ce qui est tapé
		const argumentAst = WRITING_COMMANDS.has(known.name)
			? null
			: astOf(typedArgument, 'text', session.atelier.functionNames);
		const units =
			argumentAst === null ||
			!hasUnitDescendant(argumentAst) ||
			variablesOf(argumentAst, session.atelier.functionNames).size > 0
				? null
				: quantityProblem(argumentAst);
		if (units !== null) return { kind: 'refus', message: units };
	}
	// V58 : `.dériver f` avec f en erreur répondait `d/dx(f) = 0`. Les
	// simulations lisent des noms de listes, pas des objets à calculer
	if (SIMULATIONS[known.name] === undefined) {
		const broken = refusedObjectIn(typedArgument, sessionContextOf(session));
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
	// C6 : une récurrence ne se lit dans aucune commande de calcul — le refus du
	// registre, avant les commandes que l'Atelier sert lui-même. Dans une série, un
	// terme (`.stats v(1) ; 3`) est une valeur comme une autre (Q-C8-1)
	if (SIMULATIONS[known.name] === undefined && !SERIES_COMMANDS.has(known.name)) {
		const recurrence = recurrenceRefusalIn(known.name, typedArgument, sessionContextOf(session));
		if (recurrence !== null) return { kind: 'refus', message: recurrence };
	}

	// Un objet en attente d'une valeur cité (V56, Q-C4-5) par une commande dont
	// la réponse en dépend : refus, avant toute substitution. Les simulations
	// lisent des noms de listes
	if (SIMULATIONS[known.name] === undefined) {
		const pendingRefused = awaitedRefusalIn(known.name, typedArgument, sessionContextOf(session));
		if (pendingRefused !== null) return { kind: 'refus', message: pendingRefused };
	}

	// `.réciproque f [sur I]` lit un NOM de fonction ou une expression : le registre
	// répond (`context-reciprocals.ts`, PR C6b), l'Atelier pose la carte `f⁻¹`.
	// L'expression est mise au propre (virgule décimale, π), pas l'intervalle
	if (known.name === 'reciprocal') {
		const word = intervalWord(typedArgument, 'detect');
		const clean = (text: string) => withPiCommand(decimalCommaInput(text));
		const set = word !== null && typedArgument.endsWith(word.after) ? word.after : '';
		const argument = clean(typedArgument.slice(0, typedArgument.length - set.length)) + set;
		return reciprocalLine(
			session.atelier.screen,
			input,
			calculate(session, `.reciprocal ${argument}`)
		);
	}

	const simulation = SIMULATIONS[known.name];
	if (simulation !== undefined) {
		const seed = (session.seed ?? randomSeed)();
		const outcome = simulation(session.atelier, typedArgument, seed, session);
		return outcome.ok
			? {
					kind: 'commande',
					input,
					output: outcome.text,
					...(outcome.chart && { chart: outcome.chart }),
					...('quantities' in outcome &&
						outcome.quantities !== undefined && { quantities: outcome.quantities })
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
	// `.dériver u_3 x^2` : le terme u_3 est lu `u(3)` par le registre (`withContextArgument`)
	const rawArgument = typedRaw;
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
	const substitute = (text: string): string | null => inRadians(namesReplaced(session, text));
	// `.limite EXPR en POINT` : lue AVANT la substitution des noms — `en 0 à
	// droite` n'est pas une expression, et `a` (une valeur) y est le mot `à`
	if (known.name === 'limit') {
		// `.limite x en L` : une liste n'est pas un point non plus (revue de C7a)
		const list = listCitedRefusal(rawArgument, sessionContextOf(session));
		if (list !== null) return { kind: 'refus', message: list };
		return limitCommand(
			{ atelier: session.atelier, substitute, unreadable: UNREADABLE_COMMAND },
			input,
			rawArgument
		);
	}
	// L'argument lu par le registre avec le contexte de calcul (PR C4) : les noms
	// remplacés partie par partie, la lettre de la fonction, les refus (une lettre
	// nommée qui vaut déjà quelque chose, la dérivée d'une suite)
	const read = withContextArgument(name, rawArgument, sessionContextOf(session), {
		label: `.${known.french}`,
		...(options?.onReals === true && { onReals: true })
	});
	if (read.reads === 'refusal') {
		return {
			kind: 'refus',
			message: read.message,
			// `.variations f⁻¹`, f pas bijective : le refus cite ses réciproques en formules
			...(read.code === NOT_BIJECTIVE && { formulas: true as const }),
			...notesOf(read.note ?? null)
		};
	}
	if (read.reads === 'unreadable') return { kind: 'refus', message: UNREADABLE_COMMAND };
	// Décision a : `.domaine f` d'une fonction définie sur un intervalle, ou par morceaux
	if (read.reads === 'answer') return { kind: 'commande', input, output: read.text };
	// `.résoudre f(x) = 4`, f par morceaux : la réponse du registre, les étapes de
	// l'Atelier, une par morceau (`piecewise-solve.ts`)
	if (read.pieces !== null) {
		const outcome = solvePiecewiseEquation(session.atelier, read.pieces, rawArgument, substitute);
		if (!outcome.ok) return { kind: 'refus', message: outcome.message };
		const answered = calculate(session, `.${known.name} ${read.text}`, { argumentRead: true });
		return {
			kind: 'commande',
			input,
			output: answered.success ? answered.output : outcome.solved.answer,
			latex: outcome.solved.answer,
			steps: outcome.solved.steps
		};
	}
	// Une commande de séries (`.stats L`) : le registre y lit les listes lui-même (PR C7a)
	const argument =
		inRadians(read.args === null ? read.text : read.args.expression) ?? UNREADABLE_COMMAND;
	// ⚠️ **Certaines commandes ne vont PAS au moteur.** Il ne les connaît pas
	// et répondrait « Unknown command », en anglais (ou, pour `factor` et
	// `expand`, l'Atelier appelle le même calcul que le registre et y ajoute ses
	// étapes). On sort donc ici, avant `engine.execute` — sans repli : ce que
	// rend `runAtelierCommand` est tout ce que l'élève verra.
	if (ATELIER_ONLY_COMMANDS.has(known.name)) {
		const mode = session.atelier.memory.calcMode;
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
	// `.équivalent` à un seul membre : le registre le refuse (PR C9a)
	// Chaque partie, un angle pris par un sin, cos, tan en nombre de radians
	const args =
		read.args === null ? null : mapCommandArguments(read.args, (part) => inRadians(part) ?? part);

	// `.dériver f` : la cible tapée, sans sa variable ni son `(x)`. Une
	// fonction de l'atelier est rangée en x (#905), même quand son expression
	// n'en contient pas : `f(x) = k` se dériverait sinon en k, et répondrait 1.
	const typedTarget = typedArgs?.expression ?? typedArgument;
	const diffTarget = /^(.+?)\s*(?:\(\s*x\s*\))?$/.exec(typedTarget)?.[1] ?? typedTarget;
	const derivesFunction = name === 'diff' && session.atelier.get(diffTarget)?.kind === 'function';

	// La variable : tapée, sinon la lettre de la fonction citée seule (#905), sinon
	// x pour une fonction de l'atelier, sinon devinée (x présent → x ; une seule
	// lettre → elle ; plusieurs sans x → refus). Le registre a récrit la formule
	// dans la lettre de la fonction (`context-arguments.ts`)
	let finalArgs = args;
	const letterNote = read.note;
	// Un système (`.résoudre a + b = 3 et a − b = 1`, K9b) : ses inconnues sont ses
	// deux lettres libres, lues par le registre — rien à deviner
	const isSystem =
		name === 'solve' && finalArgs !== null && systemEquations(finalArgs.expression) !== null;
	if (
		finalArgs !== null &&
		finalArgs.variable === null &&
		name !== 'eval' &&
		name !== 'equiv' &&
		!isSystem
	) {
		const parsed = parseCommandExpression(finalArgs.expression).ast;
		if (derivesFunction) finalArgs = { ...finalArgs, variable: INTERNAL_LETTER };
		else if (parsed !== undefined) {
			const guessed = guessedVariable(
				parsed,
				sessionContextOf(session).values.keys(),
				`.${known.french}`
			);
			if (!guessed.ok) return { kind: 'refus', message: guessed.message };
			if (guessed.variable !== 'x') finalArgs = { ...finalArgs, variable: guessed.variable };
		}
	}
	// L'ensemble des fonctions citées (`f(x) = x^2 sur [0;+∞[`) : le registre l'a lu
	// avec l'argument (PR C6a) — `.résoudre` et `.variations` y travaillent, le
	// `dans` est déjà dans `finalArgs`
	const studied = read.study?.domain ?? null;
	const commandArgument = finalArgs === null ? argument : writeCommandArguments(finalArgs);
	// `.résoudre` reçoit les degrés tels quels : le registre les lit (valeur
	// remarquable calculée, angle quelconque gardé — registre-reference, PR 2c)
	const engineArgument = commandArgument;
	const executed = space === -1 ? `.${known.name}` : `.${known.name} ${engineArgument}`;

	// `.évaluer sin(x) en x=30°` : le moteur remplace x et rend `sin((π/6)[rad])`,
	// non calculé ; l'angle y devient un nombre de radians (revue de la PR « 60° »)
	const executedResult = calculate(session, executed, { argumentRead: true });
	// `.dériver f` : la fonction citée par son nom seul garde son nom, `f'(x) = 2x`
	// (David, 2026-11-30) ; l'Atelier a remplacé f par sa formule, il la nomme lui-même
	const derivativeName = read.derivative;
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
	// refusée par le registre depuis la PR `.intégrer` (`integral-parameters.ts`).
	// Toute commande dit ce refus (V253, V268) : `.asymptotes a/x`, `.tangente a x^2
	// en 1` répondaient « Je n'ai pas su lire » (David, 2026-12-18)
	if (!result.success && result.error?.code === PARAMETER_DEPENDS) {
		return { kind: 'refus', message: result.error.message, ...notesOf(letterNote) };
	}
	// `fromCommand` : pour une commande, `result.ast` porte l'ENTRÉE. Le rendre
	// afficherait « x^2 » là où `.dériver x^2` répond « 2x » (voir `render.ts`).
	const rendered = renderResult(result, { fromCommand: true });
	// La note du registre : les lignes écartées de `.stats L : M` (PR C7a)
	const noted = notesOf(letterNote, result.note ?? null);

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
			? derivativeNote(session.atelier.createDerivative?.(diffTarget) ?? null)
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
		// L'argument est en langue interne (`readTypedPart` : `binom(10;2)` → `binom(10,2)`) :
		// relu en saisie d'élève, `10,2` devenait 10,2 (revue de l'outil 122)
		const simplified = simplifySteps(argument, 'url');
		if (simplified !== null) {
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				...answerTextField(result),
				latex: simplified.answer,
				...(simplified.steps.length > 0 && { steps: simplified.steps }),
				...summaryField(simplified),
				...(simplified.alternative !== undefined && { alternative: simplified.alternative })
			};
		}
		// Rien à simplifier pour le moteur pédagogique (`2(x+3)`, `ln(x) − ln(x)`) :
		// le registre a gardé le domaine ; le bouton montre l'expression réduite
		// puis simplifiée sous condition, comme le registre (`simplifyWithCondition`)
		if (answer !== undefined) {
			const typed = astOf(argument, 'url');
			const guarded =
				typed === null
					? undefined
					: guardedAnswer(writtenKeepingDomain(typed), reducedUnderCondition(typed));
			// `arcsin(2)`, `(1,5)!` restent écrits : la note dit pourquoi (outil 122)
			const remark = typed === null ? null : numberCalculationRemark(typed);
			return {
				kind: 'commande',
				input,
				output: rendered.text,
				...answerTextField(result),
				// `cos(20°)`, gardé en degrés depuis que `.simplifier` les lit lui-même
				latex: answer,
				...(guarded?.alternative !== undefined && { alternative: guarded.alternative }),
				...(remark !== null && { note: remark })
			};
		}
	}

	// `.seuil` (K10b du chantier calculatrice) : `n = 7`, et en note les termes qui
	// l'encadrent ; `.somme` : la réponse d'un calcul (exacte, approchée en dessous),
	// comme `u(5)` tapé seul
	if (name === 'threshold' && result.success && result.answer !== undefined) {
		return { kind: 'commande', input, output: result.answer, latex: result.answer, ...noted };
	}
	if (name === 'sum' && result.success && result.answer !== undefined) {
		return {
			kind: 'calcul',
			input,
			output: result.output,
			latex: result.answer,
			...(result.ast !== undefined && { ast: result.ast }),
			...fullDecimalOf(result)
		};
	}

	// `.tangente` (PR C10b-3) : la réponse du registre en LaTeX — `y = -2 x`,
	// `y \approx x - 2` (pente mesurée), `x = 0` (tangente verticale)
	// `.asymptotes` (PR C10b-4) : de même, une phrase par asymptote
	if (
		(name === 'tangent' || name === 'asymptotes') &&
		result.success &&
		result.answer !== undefined
	) {
		return { kind: 'commande', input, output: rendered.text, latex: result.answer, ...noted };
	}

	// ⚠️ `.variations` rendait le bloc d'un terminal (`{-2}/{(2x-1)^2}`, `-inf`,
	// « decroissante ») : la dérivée en LaTeX, le tableau quand il se dessine,
	// le détail à déplier — comme le bouton « Variations » (2026-10-09)
	// Réponse en extremums APPROCHÉS (PR C10b-2) : l'étude exacte en a manqué
	// ou n'a pas conclu — la réponse du registre, jamais son tableau (faux)
	if (name === 'variations' && result.success && result.approached === true) {
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			latex: result.answer ?? rendered.latex,
			...noted
		};
	}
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
					read.study?.conditions ?? []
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
			...solutionQuantities(session, result),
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
			...solutionQuantities(session, result),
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
			...answerTextField(result),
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
			...answerTextField(result),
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
		const variable = finalArgs?.variable ?? DEFAULT_VARIABLE;
		// L'ensemble choisi des fonctions citées compte (`.domaine f(x+1)`, Q-C6-2)
		const line =
			studied === null
				? domainLine(result.ast, variable)
				: domainLineWithin(result.ast, variable, studied);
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

	// `.diviser`, `.décomposer` (K6 du chantier calculatrice) : la réponse du registre,
	// une égalité ou un produit qu'aucun arbre ne porte
	if ((name === 'divide' || name === 'decompose') && result.success && result.answer) {
		return {
			kind: 'commande',
			input,
			output: rendered.text,
			latex: answerShown(result.answer),
			...noted
		};
	}

	// `.ajustement` (lois-post-bac, L3e) : le nuage aux points qu'on déplace, sous la
	// ligne, à l'écran seulement — `pnpm math` garde le texte
	const cloud =
		name === 'linreg' && result.success && session.atelier.screen !== undefined
			? cloudChart(session.atelier, typedArgument, result.cloud)
			: null;
	return {
		kind: 'commande',
		input,
		output: rendered.text,
		...(rendered.latex && { latex: rendered.latex }),
		...(cloud !== null && { chart: cloud }),
		...noted
	};
}

/**
 * Le dessin du nuage de `.ajustement` (L3e), ou null : un changement de variable,
 * plus de 50 points. Les axes portent les noms des listes de `.ajustement L : M`.
 */
function cloudChart(
	atelier: CalcHolder,
	typedArgument: string,
	cloud: ReplExecutionResult['cloud']
): ScatterScene | null {
	if (cloud === undefined) return null;
	const sides = /^\s*([^\s:;]+)\s*:\s*([^\s:;]+)\s*(?:$|;|\s(?:en|pour)\s)/i.exec(typedArgument);
	const listName = (name: string | undefined) =>
		name !== undefined && atelier.get(name)?.kind === 'list' ? name : undefined;
	const x = listName(sides?.[1]);
	const y = listName(sides?.[2]);
	return scatterDragScene(cloud, {
		...(x !== undefined && { x }),
		...(y !== undefined && { y })
	});
}

/**
 * La fonction de l'atelier qu'évalue `.évaluer f en x=3` (ou `f(x)`), sinon
 * `null` : une expression qui la contient (`f(x)+1`) n'est pas `f`.
 */
function evaluatedFunctionName(session: LineSession, typed: string | null): string | null {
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
	session: LineSession,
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
function derivativeOfUnusable(session: LineSession, input: string): string | null {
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
	session: LineSession,
	text: string,
	provenance: Provenance = 'text'
): CalcResult {
	const line = withoutDigitGroups(session, text);
	const result = runUngrouped(session, line, provenance);
	// L'écho reste ce qui a été tapé
	return line !== text && 'input' in result && result.input === line
		? { ...result, input: text }
		: result;
}

/**
 * Les commandes où l'espace sépare les arguments (`.binomiale X 10 500`,
 * `.simuler L M 100`), ou qui lisent des modalités (`.filtrer`) : `10 500` n'y
 * est pas un nombre (V353, David, 2026-12-22).
 */
const SPACED_ARGUMENT_COMMANDS = new Set([
	'simulate',
	'frequency',
	'samples',
	'draw',
	'filter',
	'binomial',
	'geometric',
	'uniform',
	'exponential',
	'gaussian',
	'poisson',
	'student',
	'chisquared',
	'fisher',
	'gamma',
	'beta',
	'hypergeometric'
]);

/**
 * Les commandes qui se tapent aussi sans mots, un nombre après l'autre
 * (`.intégrer x 1 100`, `.taylor exp(x) 2 100`) : les
 * milliers ne s'y lisent qu'avec leurs mots (`.intégrer x de 0 à 1 000`).
 */
const WORDS_FOR_GROUPS: ReadonlyMap<string, RegExp> = new Map([
	['integrate', /\sde\s.*\sà\s/s],
	['taylor', /\sordre\s/]
]);

/** Une ligne qui définit : `a = …`, `f(x) = …`, `u_{n+1} = …`. */
const DEFINITION_LINE = /^\s*\p{L}[\p{L}\d]*(?:_(?:\w|\{[^{}]*\}))?['′]*\s*(?:\([^()]*\))?\s*=/u;

/**
 * `123 450 + 1` se lit `123450 + 1` (V353). Une définition garde son écriture,
 * que l'élève réédite et que le parseur lit déjà ; sauf une liste
 * (`L = 1 000 ; 2 000`), que les commandes de données relisent case par case.
 */
function withoutDigitGroups(session: LineSession, text: string): string {
	const command = /^\.(\S+)/.exec(resolveCommand(text.trim()))?.[1];
	if (command !== undefined) {
		const name = catalogCommandOf(session.engine, command)?.name ?? command;
		if (SPACED_ARGUMENT_COMMANDS.has(name)) return text;
		return WORDS_FOR_GROUPS.get(name)?.test(text) === false ? text : ungroupNumbers(text);
	}
	return DEFINITION_LINE.test(text) && !text.includes(';') ? text : ungroupNumbers(text);
}

function runUngrouped(session: LineSession, text: string, provenance: Provenance): CalcResult {
	// `avec x ≠ 0` / `dans ]0;+∞[` (tidy-conditions, § 3) : l'hypothèse est
	// coupée AVANT tout calcul, la ligne se calcule sans elle, puis la lit
	const split = provenance === 'text' ? hypothesisOf(session, text) : null;
	if (split !== null && !split.reading.ok) return { kind: 'refus', message: split.reading.message };
	const line = split === null ? text : split.split.expression;
	// V151 : sous l'hypothèse, |u| vaut u ou −u quand le signe de u est connu
	const signed =
		split !== null && split.reading.ok
			? lineUnderSigns(line, split.command, split.reading.hypotheses, (expression) =>
					astOf(expression, 'text', session.atelier.functionNames)
				)
			: null;
	const computed = withTypedExpression(
		computeInput(session, signed?.line ?? line, provenance),
		signed
	);
	const assumed =
		split === null || !split.reading.ok
			? computed
			: split.command === 'diff'
				? derivativeUnder(computed, text, split.reading.hypotheses)
				: withHypotheses(
						computed,
						text,
						split.reading.hypotheses,
						split.split.written,
						signed !== null
					);
	return resultWithDegreeSign(
		resultWithDecimalComma(
			session,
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

/**
 * Ce que ferait la ligne, sans rien ranger ni rien changer à la mémoire
 * (chantier `conduite-commune`, Q3) : la calculatrice demande « Remplacer f ? »
 * avant de ranger, puis relance la ligne par `runInput`.
 *
 * La ligne passe par la même conduite que `runInput`, sur un outil gardé : elle
 * s'arrête juste avant de ranger une définition (`definition`), ou dès qu'elle
 * voudrait ranger autre chose ou toucher l'écran (`ranger`). Sinon, sa réponse
 * est celle du vrai passage, sans dernière réponse ni mode retenus (`quiet`).
 */
export function previewInput(
	session: LineSession,
	text: string,
	provenance: Provenance = 'text'
): LinePreview {
	const atelier = guardedHolder(session.atelier);
	previewHolders.add(atelier);
	try {
		return {
			kind: 'reponse',
			result: runInput({ ...session, atelier, quiet: true }, text, provenance)
		};
	} catch (halt) {
		if (halt instanceof PreviewHalt) return halt.preview;
		throw halt;
	}
}

/** L'outil vu par un aperçu : tout se lit, rien ne s'écrit (l'écran non plus). */
function guardedHolder(holder: CalcHolder): CalcHolder {
	let memory = guardedMemories.get(holder.memory);
	if (memory === undefined) {
		memory = guarded(holder.memory, MEMORY_WRITES);
		guardedMemories.set(holder.memory, memory);
	}
	const guardedMemory = memory;
	return new Proxy(holder, {
		get(target, key) {
			if (key === 'memory') return guardedMemory;
			// L'écran (`.tabuler`, `.relever`, la carte f⁻¹) : la ligne y écrirait
			if (key === 'screen' && target.screen !== undefined) halt();
			return guardedValue(target, key, HOLDER_WRITES);
		}
	});
}

/** Un objet dont les méthodes `writes` arrêtent l'aperçu ; les autres, liées à lui. */
function guarded<T extends object>(target: T, writes: ReadonlySet<PropertyKey>): T {
	return new Proxy(target, { get: (t, key) => guardedValue(t, key, writes) });
}

function guardedValue(target: object, key: PropertyKey, writes: ReadonlySet<PropertyKey>): unknown {
	const value: unknown = Reflect.get(target, key, target);
	if (typeof value !== 'function') return value;
	if (writes.has(key)) return halt;
	return (value as (...args: unknown[]) => unknown).bind(target);
}

/** La ligne rangerait quelque chose : l'aperçu s'arrête, elle est à lancer pour de vrai. */
function halt(): never {
	throw new PreviewHalt({ kind: 'ranger' });
}

/** Les commandes qui lisent `avec` / `dans` comme une hypothèse (§ 3). */
const HYPOTHESIS_COMMANDS = new Set(['simplify', 'factor', 'expand', 'diff']);

/**
 * L'hypothèse d'une ligne, lue ; `null` si la ligne n'en porte pas : pas de
 * mot-clé, une commande qui a son propre `dans` (`.résoudre`), une
 * définition ou une équation (`f(x) = … sur …`).
 */
function hypothesisOf(
	session: LineSession,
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

/** La réponse calculée sur l'écriture remplacée (V151) dit l'expression tapée. */
function withTypedExpression(result: CalcResult, signed: SignedLine | null): CalcResult {
	if (signed === null || result.kind !== 'commande') return result;
	return { ...result, output: outputWithTypedExpression(result.output, signed) };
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
	written: string,
	signed = false
): CalcResult {
	if (result.kind !== 'calcul' && result.kind !== 'commande') return result;
	const echoed = { ...result, input: typed };
	const alternative = result.alternative;
	// Le verdict est celui du moteur (`mathAST/hypotheses`), le même que le registre
	const verdict = hypothesisVerdict(alternative?.domain, hypotheses, written);
	// L'hypothèse a déjà servi, au signe de |u| (V151) : « ne change rien » serait faux
	if (signed && verdict.kind === 'useless') return echoed;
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
	// Le texte de la réponse gardée ne vaut plus : `output` porte la simplifiée
	const rest =
		kept.kind === 'commande'
			? (({ summary: _summary, answerText: _answerText, ...r }) => r)(kept)
			: kept;
	return {
		...rest,
		latex: facts.answer,
		// Le texte de la ligne (historique, export) suit la réponse affichée :
		// `.développer x(1/x−1) avec x ≠ 0` gardait `-x+x/x` sous `−x + 1`, et une
		// ligne de calcul aussi : `x/x avec x ≠ 0` écrivait `x/x` sous `1` (L179)
		output: toCustom(facts.ast),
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
		...(rest.kind === 'commande' &&
			rest.answerText !== undefined && { answerText: toCustom(facts.ast) }),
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
		...(result.kind === 'commande' &&
			result.answerText !== undefined && { answerText: degreeSignWritten(result.answerText) }),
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
function citesMeasureOrAngle(atelier: CalcHolder, text: string): boolean {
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
function measureLine(atelier: CalcHolder, text: string, result: CalcResult): CalcResult {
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
function approximatedResult(atelier: CalcHolder, text: string, result: CalcResult): CalcResult {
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
	// La pleine précision est celle du calcul exact : ce n'est plus qu'un arrondi (revue)
	return {
		...result,
		output: `≈ ${shown.text}`,
		latex: `\\approx ${shown.latex}`,
		...(result.fullDecimal !== undefined && { fullDecimalExact: false })
	};
}

/**
 * Les écritures d'une réponse : chiffres groupés (V341), sauf pour une session
 * `ungrouped` (la calculatrice), qui garde la virgule seule.
 */
function writersOf(session: LineSession): {
	readonly text: (written: string) => string;
	readonly latex: (written: string) => string;
	readonly step: (written: RenderedStep) => RenderedStep;
} {
	return session.ungrouped === true
		? { text: decimalCommaText, latex: decimalCommaLatex, step: decimalCommaStep }
		: { text: displayText, latex: displayLatex, step: displayStep };
}

/**
 * Ce qu'affiche une ligne, décimaux écrits à la française (`0,5`, `0{,}5`).
 *
 * L'arbre (`ast`) et l'écho (`input`) ne sont pas convertis.
 */
function resultWithDecimalComma(session: LineSession, result: CalcResult): CalcResult {
	const { text, latex, step } = writersOf(session);
	switch (result.kind) {
		case 'calcul':
			return {
				...result,
				output: text(result.output),
				...(result.latex !== undefined && { latex: latex(result.latex) }),
				// Le LaTeX promis (`fullPrecision`) : `0{,}9166…`, comme la porte du registre
				...(result.fullDecimal !== undefined && {
					fullDecimal: decimalCommaLatex(result.fullDecimal)
				}),
				...(result.steps !== undefined && { steps: result.steps.map(step) }),
				...alternativeWithDecimalComma(result.alternative, latex),
				...(result.note !== undefined && { note: decimalCommaProse(result.note) })
			};
		case 'commande':
			return {
				...result,
				output: text(result.output),
				...(result.answerText !== undefined && { answerText: text(result.answerText) }),
				...(result.latex !== undefined && { latex: latex(result.latex) }),
				...(result.steps !== undefined && { steps: result.steps.map(step) }),
				...(result.summary !== undefined && { summary: result.summary.map(step) }),
				...(result.table !== undefined && { table: decimalCommaDeep(result.table) }),
				...(result.note !== undefined && { note: decimalCommaProse(result.note) }),
				...alternativeWithDecimalComma(result.alternative, latex)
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
function alternativeWithDecimalComma(
	alternative: Alternative | undefined,
	latex: (written: string) => string
): {
	alternative?: Alternative;
} {
	return alternative === undefined
		? {}
		: {
				alternative: {
					...alternative,
					latex: latex(alternative.latex),
					// La note passe à la virgule (`decimalCommaProse`) : la phrase à
					// retirer aussi, sinon elle ne s'y retrouve plus (revue de E9)
					...(alternative.outdatedNote !== undefined && {
						outdatedNote: decimalCommaProse(alternative.outdatedNote)
					})
				}
			};
}

/** La réponse seule en texte, quand le registre la donne — sinon rien, pas de clé `undefined`. */
function answerTextField(source: { readonly answerText?: string }): { answerText?: string } {
	return source.answerText === undefined ? {} : { answerText: source.answerText };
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
export function runReciprocal(session: LineSession, name: string): CalcResult {
	const { screen } = session.atelier;
	if (screen === undefined) return { kind: 'refus', message: screenOnly('réciproque') };
	return resultWithDecimalComma(
		session,
		reciprocalResult(screen, name, undefined, `.réciproque ${name}`)
	);
}

/** Une action, décimaux à la française — même règle que `resultWithDecimalComma`. */
function outcomeWithDecimalComma(session: LineSession, outcome: ActionOutcome): ActionOutcome {
	if (!outcome.ok) return outcome;
	const { text, latex, step } = writersOf(session);
	return {
		...outcome,
		output: text(outcome.output),
		...(outcome.latex !== undefined && { latex: latex(outcome.latex) }),
		...(outcome.steps !== undefined && { steps: outcome.steps.map(step) }),
		...(outcome.summary !== undefined && { summary: outcome.summary.map(step) }),
		...(outcome.table !== undefined && { table: decimalCommaDeep(outcome.table) }),
		...alternativeWithDecimalComma(outcome.alternative, latex)
	};
}

/**
 * `u(1,5)` sur une suite EXPLICITE : la virgule est décimale, et un rang
 * décimal n'existe pas. Le moteur, lui, rendait 3 pour `u(n) = 2n`. Même
 * message que pour une récurrence (le registre, `withRecurrenceTerms`).
 */
function decimalRankMessage(atelier: CalcHolder, input: string): string | null {
	for (const [, name, rank] of input.matchAll(TERM)) {
		if (atelier.get(name)?.kind !== 'sequence') continue;
		if (/^\s*[-−]?\d+[.,]\d+\s*$/.test(rank)) {
			return `Le rang de ${name} doit être un entier positif : ${name}(5), pas ${name}(${rank.trim()}).`;
		}
	}
	return null;
}

/**
 * `2,5 h en min`, `d en m` (d = 5 km, V328) : un calcul, « en », une unité — rien
 * d'autre (pas de `=`). Ce qui n'est pas une grandeur est refusé en le citant.
 */
const NATURAL_CONVERSION = /^([^=]*[^\s=])\s+en\s+([^\s=]+)$/;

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
	session: LineSession,
	input: string,
	conversion: { quantity: string; unit: string },
	provenance: Provenance
): CalcResult {
	probeEngine ??= new WebReplEngine();
	const probe = computeInput(
		{ ...session, engine: probeEngine, quiet: true },
		conversion.quantity,
		provenance
	);
	if (probe.kind !== 'calcul' || probe.ast === undefined) return probe;
	if (findNodes(probe.ast, isUnit).length === 0) {
		return {
			kind: 'refus',
			message: `« ${conversion.quantity} » n'est pas une grandeur : il n'y a rien à convertir en ${conversion.unit}.`
		};
	}
	// Une session `quiet` (l'aperçu de la calculatrice) ne range pas la grandeur :
	// `.convertir` la relit dans le contexte, où elle est posée (L149)
	let answer: LastAnswer | undefined;
	const computing =
		session.quiet === true
			? { ...session, quietAnswer: (last: LastAnswer) => (answer = last) }
			: session;
	computeInput(computing, conversion.quantity, provenance);
	const reading = session.quiet === true ? withPrevious(session, answer) : session;
	const converted = runCommand(reading, `.convertir ${conversion.unit}`);
	return converted.kind === 'commande' ? { ...converted, input } : converted;
}

/**
 * La session qui lit `previous` comme dernière réponse — aucune s'il n'y en a
 * pas : jamais l'ancienne grandeur de la console (revue de L149).
 */
function withPrevious(session: LineSession, previous: LastAnswer | undefined): LineSession {
	const read = session.readContext;
	return {
		...session,
		readContext: (live) => {
			const { previous: _older, ...context } = read === undefined ? live : read(live);
			return previous === undefined ? context : { ...context, previous };
		}
	};
}

/**
 * `3 parmi 10`, `3\text{ parmi }10` (MathLive) : k parmi n, deux entiers SEULS — ni
 * après un indice, un exposant ou une lettre (`x_3`, `2^3`), ni suivis d'un exposant,
 * d'une factorielle, d'une lettre, d'une parenthèse ou d'un groupe de chiffres
 * (`10^2`, `2n`, `1 000`), revue de V185.
 */
const CHOOSE_WRITTEN =
	/(?<![\w^_.,{])(\d+)\s*(?:\\text\{\s*parmi\s*\}|\bparmi\b)\s*(\d+)(?![\d^!(A-Za-z_.,]|\s\d)/g;

/** Le mot « parmi » laissé par `withChooseWritten` : une écriture qu'il ne lit pas. */
const CHOOSE_LEFT = /\bparmi\b/;

/** Le refus d'un « k parmi n » que l'atelier ne lit pas (`2 parmi 2n`, `3 parmi 10^2`). */
const CHOOSE_REFUSED = 'Écris « k parmi n » avec deux entiers, par exemple 3 parmi 10.';

/**
 * `3 parmi 10` écrit `binom(10 ; 3)`, la seule écriture que lisent les parseurs :
 * « k parmi n » est celle du cours (V185, David, 2026-12-04).
 */
function withChooseWritten(text: string): string {
	return text.replace(CHOOSE_WRITTEN, (_, k: string, n: string) => `binom(${n} ; ${k})`);
}

function computeInput(session: LineSession, text: string, provenance: Provenance): CalcResult {
	// `f^-1`, `f^(-1)`, `f⁻¹` d'une fonction de l'atelier : écrits `f^{-1}`, la
	// réciproque que lisent les parseurs (décision (1) de David, 2026-10-13)
	// `ln\left(x\right)` de MathLive : ln de x, pas l·n·(x) (`withLatexFunctionNames`)
	const written = reciprocalsWrittenIn(
		withChooseWritten(withLatexFunctionNames(text.trim())),
		sessionContextOf(session)
	);
	if (written === '') return { kind: 'vide' };
	if (!written.startsWith('.') && CHOOSE_LEFT.test(written)) {
		return { kind: 'refus', message: CHOOSE_REFUSED };
	}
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
		const assignment = assignmentRefusal(input);
		if (assignment !== null) return { kind: 'refus', message: assignment };
	}

	// Avant tout chemin aussi : `racine(x)`, `acoss(x)` se lisaient en produits
	// de lettres, sans erreur. Une commande le vérifie sur son argument de
	// CALCUL (`runCommand`) : les commandes de données lisent des modalités.
	if (!input.startsWith('.')) {
		// Géométrie, lot 2 : `d = (AB)`, `milieu(A, B)` — avant toute lecture de
		// calcul, qui y voyait une fonction inconnue (`droite`) ou un produit A·B
		const construction = constructionAnswer(figureDeskOf(session), input, provenance);
		if (construction !== null) return figureResult(construction);
		// `binomiale(10 ; 0,5 ; 3)`, `binomialecumul(…)` : leur valeur dans la ligne, un
		// nombre comme un autre, puis la ligne se relit (outil 118)
		const calls = lawCallsIn(input, (name) => session.atelier.objects.some((o) => o.name === name));
		if (calls !== null) {
			if (!calls.ok) return { kind: 'refus', message: calls.message };
			return computeInput(session, calls.text, provenance);
		}
		// `X ~ B(10 ; 0,5)`, `X suit B(10 ; 0,5)` : l'écriture du cours, lue comme
		// `.binomiale X 10 0,5` (outil 117) ; `X = B(10 ; 0,5)` refusé, sauf si B est un
		// objet de l'atelier (fonction, suite…, revue)
		const declared = lawDeclarationOf(input, (name) =>
			session.atelier.objects.some((o) => o.name === name)
		);
		if (declared !== null) {
			if ('refusal' in declared) return { kind: 'refus', message: declared.refusal };
			return runCommand(session, declaredLawLine(declared, FRENCH_LAW_COMMANDS));
		}
		// V59 : `ln x`, `sin x` se lisaient l·n·x, s·i·n·x, sans erreur — ligne
		// de calcul comme définition. Une commande le vérifie sur son argument
		// Sauf une liste de mots (`L = sin; cos; ln`), que la carte accepte aussi
		const bare = isSemicolonList(input) ? null : bareFunctionRefusal(input);
		if (bare !== null) return { kind: 'refus', message: bare };
		if (isLawQueryLine(session.atelier, input)) return eventProbability(session, input);
		// `f⁻¹(5)` : f sans réciproque, ou 5 hors de l'ensemble de départ de f⁻¹
		// `f⁻¹(x) = 2x` ne définit rien — la lecture du registre (`context-reciprocals.ts`)
		const inverse = citedReciprocalRefusal(input, sessionContextOf(session), true);
		if (inverse !== null) {
			return {
				kind: 'refus',
				message: inverse.message,
				...(inverse.code === NOT_BIJECTIVE && { formulas: true as const })
			};
		}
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
		return runCommand(session, input);
	}

	const conversion = naturalConversion(input);
	if (conversion !== null) return convertNaturally(session, input, conversion, provenance);

	// La forme du membre gauche est garantie par la regex — `3 = 3` n'y entre
	// pas. Un nom RÉSERVÉ, lui, y entre et se fait refuser par `validateName` :
	// « x = 3 » doit expliquer pourquoi (§2 L2), pas se taire en test d'égalité.
	// §2 E1 : `f'(x) = 3x` ne définit rien — `f′` est la dérivée de `f`
	const derivativeDefinition = derivativeDefinitionRefusal(input, (name) =>
		session.atelier.objects.some(
			(o) => o.name === name && o.kind === 'function' && o.status === 'ok'
		)
	);
	if (derivativeDefinition !== null) return { kind: 'refus', message: derivativeDefinition };

	// `u_n = …`, `u_{n+1} = 0,5u_n+3` : l'écriture du cours définit comme `u(n) = …`
	// (phase 0 des suites au registre, question 2, David, 2026-12-01)
	const courseNotation = withCallNotation(input);
	if (courseNotation !== input) return computeInput(session, courseNotation, provenance);

	// Géométrie : `d : y = 3x − 2` (G0, G5), avant d'y lire une division
	const curve = storeCurve(figureDeskOf(session), input, provenance);
	if (curve !== null) return figureResult(curve);

	// `A = P(X ⩽ 3)` : la valeur rangée, la ligne réécrite se lit comme une définition
	const lawValue = lawValueLine(session, input);
	if (lawValue !== null) {
		if ('refusal' in lawValue) return { kind: 'refus', message: lawValue.refusal };
		const stored = computeInput(session, lawValue.rewritten, provenance);
		if (stored.kind !== 'definition' || lawValue.note === null) return stored;
		return { ...stored, ...notesOf(stored.note ?? null, lawValue.note) };
	}

	// `S = X + Y` quand X et Y sont des variables aléatoires (L1e) : la loi de la somme
	const sum = lawSumLine(session, input);
	if (sum !== null) return sum;

	// LA lecture d'une ligne qui définit, celle du registre (PR C2) : la forme du
	// membre de gauche décide, « == » demande toujours, `f(a) = 4` avec a et f
	// existants est une question
	const definition = readDefinitionLine(input, sessionContextOf(session), readingMode(provenance));
	if (definition?.reads === 'refusal') return { kind: 'refus', message: definition.message };
	// `u(0) = 3`, `u_0 = 3` quand u est une récurrence : son premier terme (question 1)
	if (definition?.reads === 'first-term') {
		const set = storeFirstTerm(session.atelier, definition.name, definition);
		return set.ok
			? { kind: 'definition', name: definition.name, object: set.object }
			: { kind: 'refus', message: set.message };
	}
	// `u(n+1) = 0,5u(n) + 3 [avec u(0) = 3]` crée (ou modifie) une suite RÉCURRENTE (S3) :
	// la même lecture, le rangement commun la dit récurrente et pose son premier terme
	if (definition?.reads === 'definition') {
		const { name, parameter, body: typedBody } = definition.line;
		// `X = 5` après `.binomiale X 10 0,3` (V202, miroir de V187) : un nom, un objet
		const law = session.atelier.lawOf(name);
		if (law !== undefined) {
			return {
				kind: 'refus',
				message: `${name} est déjà une variable aléatoire (${lawHeadSentence(law)}) : choisis une autre lettre`
			};
		}
		const existingObject = session.atelier.get(name);
		if (parameter === undefined) {
			// Q1 (a) : `y` est réservé aux équations (G5) — sauf un couple, refusé comme tout nom réservé
			if (name === 'y' && !looksLikePoint(typedBody)) {
				return { kind: 'refus', message: reservedYDefinition(session.atelier, typedBody) };
			}
			// `A = (1;2) sur [0;1]` : la lecture commune a mis l'ensemble à part, un point n'en a pas
			if (definition.line.set !== undefined && looksLikePoint(typedBody)) {
				return { kind: 'refus', message: ONLY_FUNCTIONS };
			}
			// `A = (1 ; 2)` : un point (G3), plus le refus des couples (#983)
			if (looksLikePoint(typedBody)) {
				return figureResult(storePoint(figureDeskOf(session), name, typedBody, provenance));
			}
			// Un point, une courbe gardent leur type (V62) : `A = 5` ne les change pas
			if (existingObject?.kind === 'point' || existingObject?.kind === 'curve') {
				return kindKeptRefusal(name, existingObject.kind);
			}
			// `u = 3` sur une récurrence : une faute de frappe effaçait sa relation (V177)
			if (existingObject?.kind === 'sequence' && existingObject.mode === 'recurrence') {
				return { kind: 'refus', message: recurrenceKeptMessage(name) };
			}
		}
		// `f(x) = x^2 sur [0;+∞[` : l'ensemble est lu à part par la lecture commune
		// (`line.set`), le rangement refuse ce qui n'est pas une fonction (PR C6a)
		const body = typedBody;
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
		return storedDefinition(session, definition.line, provenance);
	}

	// Lot 2, L4 : une mesure dans un calcul (`AM`, `aire(A, B, C)`, `2AE + 1`) est
	// remplacée par sa valeur exacte, puis la ligne se calcule ; l'écho reste ce
	// qui a été tapé. Une valeur approchée (un angle non remarquable) se dit « ≈ »
	const measured = measuredLine(session.atelier.memory, input, provenance);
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
	const pointCall = pointNotationRefusal(session.atelier, input);
	if (pointCall !== null) return { kind: 'refus', message: pointCall };
	// P4, P9 : `A` répond ses coordonnées, `A + 1` est refusé
	const figure = figureAnswer(figureDeskOf(session), input);
	if (figure !== null) return figureResult(figure);

	// V58 : un objet en erreur cité (`f(2)`, `f'(2)`, `a+1`) — le moteur ne le
	// connaît pas et disait « Fonction inconnue : f — définis-la d'abord ».
	// `g(x) = f⁻¹(x)` en erreur (f plus bijective) : la carte g porte la raison
	const broken = refusedObjectIn(input, sessionContextOf(session));
	if (broken !== null) return { kind: 'refus', message: broken };
	// ⚠️ Une dérivée d'objet indisponible se refuse ICI, en français : laissée au
	// moteur, elle rendait « Unexpected token: ' » — un message de parseur.
	const blocked = derivativeOfUnusable(session, input);
	if (blocked !== null) return { kind: 'refus', message: blocked };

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
	const typedRead = readTypedPart(input, input, { couples: true });
	if (!typedRead.ok) return { kind: 'refus', message: typedRead.message };
	const rank = decimalRankMessage(session.atelier, input);
	if (rank !== null) return { kind: 'refus', message: rank };

	// « un nombre, une espace, une unité » est une grandeur (lot C des grandeurs)
	const reading = readNaturalQuantities(typedRead.text, session.atelier.names);
	const misread = naturalReadingRefusal(session.atelier, reading);
	if (misread !== null) return misread;
	// `f'(2)`, `f(2)` d'une fonction à paramètre (`2a`, V56), `f(x+1)` : le registre les
	// lit dans le contexte de calcul (PR C3), la réciproque `f⁻¹(5)` aussi (PR C6b)
	const expanded = withPiCommand(reading.text);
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
	const steps = typedCalculationSteps(input, result, latex);
	const kept = guarded?.shown ?? result.quantityAst ?? rendered.ast ?? result.ast;
	// V159 : un terme de récurrence sans valeur exacte (`√`, trop long) — le registre
	// le dit « ≈ », sans « valeur approchée » à côté : elle en est déjà une
	if (result.success && result.approximateTerms === true) {
		// V160 : le terme au-delà du flottant tapé seul (`u(12)`), tel que le registre l'écrit
		if (result.decimal === undefined || !latex) {
			return {
				kind: 'calcul',
				input,
				output: result.output,
				...(result.answer !== undefined && { latex: result.answer }),
				...(result.ast !== undefined && { ast: result.ast }),
				...fullDecimalOf(result)
			};
		}
		// mêlé à une fraction (`u(3)+1/3`) ou au-delà de 15 chiffres (`u(1)^2`), le décimal
		// du mode décimal, comme une mesure ; au-delà du flottant (`u(12)+1`), l'arrondi exact
		const decimal =
			kept !== undefined && !isFloatWriting(kept)
				? (approximationOf(kept) ?? largeApproximationOf(kept))
				: null;
		return {
			kind: 'calcul',
			input,
			output: `≈ ${decimal?.text ?? rendered.text.replace(/^≈\s*/, '')}`,
			latex: `\\approx ${decimal?.latex ?? latex.replace(/^\\approx\s*/, '')}`,
			...(kept !== undefined && { ast: kept }),
			...fullDecimalOf(result)
		};
	}
	return {
		kind: 'calcul',
		input,
		output: rendered.text,
		...(latex !== undefined && { latex }),
		...fullDecimalOf(result),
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

/** La valeur à pleine précision du registre, quand l'outil l'a demandée (`fullPrecision`). */
function fullDecimalOf(result: ReplExecutionResult): {
	fullDecimal?: string;
	fullDecimalExact?: boolean;
} {
	if (result.fullDecimal === undefined) return {};
	return {
		fullDecimal: result.fullDecimal,
		...(result.fullDecimalExact !== undefined && { fullDecimalExact: result.fullDecimalExact })
	};
}

/**
 * « Comment ? » d'une ligne de Calcul (phase 0 du retrait de `/calc`, 2026-10-24) :
 * seulement un calcul tapé tel quel — un terme de suite remplacé (`u(5)`), une
 * grandeur, une valeur de l'atelier n'en ont pas (Q1).
 */
function typedCalculationSteps(
	input: string,
	result: ReplExecutionResult,
	latex: string | undefined
): readonly RenderedStep[] | null {
	if (!result.success || latex === undefined) return null;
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
	session: LineSession,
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
	if (tracedOnCreation(kind)) atelier.setPlotted?.(chosen, true);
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
const ACTION_COMMANDS: Readonly<Record<string, (expression: string, letter: string) => string>> = {
	// La variable est dite, pas devinée : la lettre de la fonction (`g(t) = t^3`)
	derive: (e, letter) => `.diff ${e} ; ${letter}`,
	solve: (e) => `.solve ${e}=0`,
	variations: (e, letter) => `.variations ${e} ; ${letter}`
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
	session: LineSession,
	actionId: string,
	name: string,
	argument?: string
): ActionOutcome {
	return outcomeWithDecimalComma(session, computeAction(session, actionId, name, argument));
}

function computeAction(
	session: LineSession,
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
	const context = calculationContextOf(atelier.memory);
	if (actionId === 'solve') {
		const letter = (object?.kind === 'function' ? object.letter : undefined) ?? INTERNAL_LETTER;
		const equation = piecewiseEquationOf(context.piecewise, `${name}(${letter}) = 0`, '.résoudre');
		if (equation.kind === 'refusal') return { ok: false, message: equation.message };
		if (equation.kind === 'solvable') {
			const outcome = solvePiecewiseEquation(
				atelier,
				equation,
				`${name}(${equation.letter}) = 0`,
				(text) => namesReplaced(session, text)
			);
			if (!outcome.ok) return { ok: false, message: outcome.message };
			// La réponse en texte (`S = {2}`) est celle du registre, comme pour la commande
			const answered = calculate(session, `.solve ${name}(${equation.letter}) = 0`);
			return {
				ok: true,
				output: answered.success ? answered.output : outcome.solved.answer,
				latex: outcome.solved.answer,
				steps: outcome.solved.steps
			};
		}
	}
	// Q3 (fonctions-par-morceaux) : seule l'image d'une fonction par morceaux se calcule
	if (actionId !== 'image') {
		const piecewise = piecewiseRefusalIn('action', name, context, 'ce bouton');
		if (piecewise !== null) return { ok: false, message: piecewise };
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
		// À paramètre : `f(2)` → `2a`, comme la ligne tapée — le registre remplace
		// l'appel d'après le contexte de calcul (PR C3)
		if (parameters !== null) {
			const computed = calculate(session, `${name}(${value})`);
			if (!computed.success) {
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
	// « Dériver » et « Variations » répondent dans la lettre de la fonction, comme
	// la commande tapée (`g'(t) = 3t^2`, PR C4) ; « Résoudre f(x) = 0 » reste en x
	const letter =
		object === undefined || actionId === 'solve' ? INTERNAL_LETTER : typedLetterOf(atelier, object);
	const expression = renameVariable(
		substituted.expression,
		INTERNAL_LETTER,
		letter,
		'url',
		atelier.functionNames
	);
	const built = build(expression, letter);
	// `dans` avant la variable : `.variations e dans I ; t`
	const command = within === null ? built : built.replace(/( ; [A-Za-z])?$/, ` dans ${within}$1`);
	// La formule vient de la mémoire, les noms déjà remplacés
	const result = calculate(session, command, { argumentRead: true });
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
		const derived = deriveSteps(expression, latexName(name), letter);
		if (derived !== null) {
			return {
				ok: true,
				output: rendered.text,
				// La réponse du registre, comme `.dériver` tapé (registre-reference, D1)
				latex:
					result.success && result.answer !== undefined
						? `${latexName(name)}'(${letter}) = ${result.answer}`
						: derived.answer,
				steps: derived.steps,
				...summaryField(derived)
			};
		}
	}

	// Le même rendu que `.variations` tapé : dérivée, détail, tableau. Réponse
	// en extremums APPROCHÉS (PR C10b-3, R1) : celle du registre, jamais le
	// tableau, qui serait faux (sin(x²)) ou absent (|x − 2|)
	if (actionId === 'variations' && result.success && result.approached === true) {
		return { ok: true, output: rendered.text, latex: result.answer ?? rendered.latex };
	}
	// Le tableau seulement quand le registre a répondu, comme la commande tapée
	if (actionId === 'variations' && result.success) {
		const rendering = variationsRendering(expression, latexName(name), letter, within);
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
