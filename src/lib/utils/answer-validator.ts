/**
 * Answer Validation Utilities
 * ============================
 *
 * Provides validation functions for different question types,
 * en s'appuyant sur mathAST (`#lib/math/index.ts`, `#lib/mathAST/index.ts`) pour lire et comparer les expressions.
 *
 * @module utils/answer-validator
 */

import { isFuzzyTextMatch } from './text-answer.ts';
import { isCombinatorialNotationLatex } from '#lib/questions/combinatorial-notation.ts';
import type {
	QuestionInstance,
	InstanceBlank,
	PrecisionType,
	ValidationStatus,
	ConfigurableConstraintId,
	ConstraintId,
	ConstraintMode,
	ConstraintOptions,
	RequiredForm,
	ValidationRule
} from '#lib/questions/types.ts';
import {
	DEFAULT_CONSTRAINT_MODE,
	DEFAULT_FORM_CONSTRAINT_MODE,
	getQuestionType
} from '#lib/questions/types.ts';
import type { ValidationResult } from '#lib/types/question-display.ts';
import { gradedPart } from '#lib/questions/graded-part.ts';
import { evaluateExpression, areEquivalent, type AnswerAssumptions } from '#lib/math/index.ts';
import { checkUnit } from '#lib/questions/constraint-validators.ts';
import { SUPERFLU_RULE_IDS, withInheritedSuperfluSettings } from '#lib/mathAST/superflu/rules.ts';
import { parseLatexSafe } from '#lib/mathAST/parser/index.ts';
import { numberAfterFactorIn } from '#lib/mathAST/parser/number-after-factor.ts';
import { bareDecimalCommaToPoint, expectsSeparatorComma } from '#lib/mathAST/decimal-comma.ts';
import {
	checkForm as checkFormUnified,
	type CheckFormOptions,
	cosmeticViolations,
	isSimpleNumberLatex,
	isDecimalComplexLatex,
	isSingleTermLatex,
	isNumberOrNumberFractionLatex,
	isQuantityValueLatex,
	forgotPercentSign,
	forgotPercentSignOfProportion,
	type ConstraintSeverity
} from '#lib/mathAST/cosmetic-transforms.ts';
import { extractUnitFromLatex } from '#lib/questions/units/parser.ts';
import { normalizeStudentQuantity } from '#lib/questions/units/student-input.ts';
import { studentValueLatex } from '#lib/questions/units/student-calculation.ts';
import {
	CONSTRAINT_FEEDBACK,
	FORGOTTEN_PERCENT_SIGN,
	MISSING_CHOICES_FEEDBACK,
	numberAfterFactorFeedback
} from '#lib/questions/feedback.ts';
import { evaluateRule, type EvaluationContext } from '#lib/questions/validation-rule-evaluator.ts';
import { readingOf, type FormulaReading } from '#lib/questions/formula-reading.ts';
import { statusFromChoices } from '#lib/questions/choices.ts';
import {
	judgeRequiredForm,
	REQUIRED_FORM_FEEDBACK
} from '#lib/questions/required-form-validator.ts';
import { isPrimeFactorForm } from '#lib/questions/prime-factors-form.ts';
import { validateQuantityAnswer } from '#lib/questions/units/validator.ts';
import type { DurationFormIssue } from '#lib/questions/units/composite-duration.ts';
import { rulesDecide } from '#lib/questions/rules-suffice.ts';
import { matchesAngleModulo2Pi } from '#lib/questions/angle-modulo.ts';
import {
	judgeIntervalAnswer,
	DEFAULT_INTERVAL_FORM_MODE
} from '#lib/questions/intervals/interval-answer.ts';
import { judgeEquationAnswer } from '#lib/questions/equations/equation-answer.ts';
import { coordinateTexts, judgeVectorAnswer } from '#lib/questions/vectors/vector-answer.ts';
import { judgeMatrixAnswer, matrixEntryTexts } from '#lib/questions/matrices/matrix-answer.ts';
import { judgePrimitiveAnswer } from '#lib/questions/calculus/primitive-answer.ts';
import { judgeDifferentialEquationAnswer } from '#lib/questions/calculus/differential-equation-answer.ts';
import type { CalculusVerdict } from '#lib/questions/calculus/calculus-reading.ts';
import {
	expectedResolutionValues,
	judgeResolutionAnswer
} from '#lib/questions/resolution/resolution-answer.ts';
import { judgeParametricLineAnswer } from '#lib/questions/parametric/parametric-line-answer.ts';
import { judgeRounding, roundingFeedback, roundToPrecision } from '#lib/questions/rounding.ts';
import {
	centsZerosMeaningful,
	roundingZerosVerdict,
	writtenRoundedValue,
	type RoundingZerosVerdict
} from '#lib/questions/meaningful-zeros.ts';
import {
	ANSWER_TOO_COMPLEX_FEEDBACK,
	isAnswerTooComplex
} from '#lib/questions/answer-complexity.ts';
import { expectsValue, withoutVariablePrefix } from '#lib/questions/answer-variable-prefix.ts';
import { expectsUnitlessValue, withoutDegreeSuffix } from '#lib/questions/answer-degree-suffix.ts';
import { judgeConstruction } from '#lib/questions/construction/judge.ts';
import { isPlacedTimeCorrect } from '#lib/ubumark/utils/horloge-placer.ts';
import { isCourbeAnswerCorrect } from '#lib/ubumark/utils/courbe-tracer.ts';
import { staircaseChains } from '#lib/ubumark/utils/courbe-construire.ts';
import { isPlacedAngleCorrect } from '#lib/ubumark/utils/trig-placer.ts';
import { isTortueAnswerCorrect, tortueAnswerVerdict } from '#lib/ubumark/utils/tortue-answer.ts';
import { calculAnswerVerdict, isCalculAnswerCorrect } from '#lib/ubumark/utils/calcul-answer.ts';
import { pythonAnswerVerdict } from '#lib/questions/python/python-answer.ts';
import { isRobotAnswerCorrect, robotAnswerVerdict } from '#lib/ubumark/utils/robot-answer.ts';
import {
	isLabyrintheAnswerCorrect,
	labyrintheAnswerVerdict
} from '#lib/ubumark/utils/labyrinthe-answer.ts';
import { isRayerAnswerCorrect, rayerAnswerVerdict } from '#lib/ubumark/utils/rayer-answer.ts';
import {
	isTraverserAnswerCorrect,
	traverserAnswerVerdict
} from '#lib/ubumark/utils/traverser-answer.ts';
import { isYohakuAnswerCorrect, yohakuAnswerVerdict } from '#lib/ubumark/utils/yohaku-answer.ts';
import { isTableurAnswerCorrect, tableurAnswerVerdict } from '#lib/ubumark/utils/tableur-answer.ts';
import {
	echiquierAnswerVerdict,
	isEchiquierAnswerCorrect
} from '#lib/ubumark/utils/echiquier-answer.ts';
import { isMotifAnswerCorrect, motifAnswerVerdict } from '#lib/ubumark/utils/motif-answer.ts';
import {
	isLineToRepresentBlank,
	isRepresentedIntervalCorrect
} from '#lib/ubumark/utils/number-line-representer.ts';
import { isColoringCorrect } from '#lib/ubumark/utils/partage-colorier.ts';
import { placementVerdict } from '#lib/ubumark/utils/operation-answer.ts';
import { isCubesAnswerCorrect } from '#lib/ubumark/utils/cubes-gestes.ts';
import { isPatronAnswerCorrect } from '#lib/ubumark/utils/patron-gestes.ts';
import { isSolideAnswerCorrect } from '#lib/ubumark/utils/solide-gestes.ts';
import {
	constructionExpected,
	constructionPositions,
	constructionShapes
} from '#lib/questions/construction/positions.ts';
import {
	correctChoiceIndexesOf,
	displayedChoiceLetter,
	isChoiceBlank,
	parseChoiceAnswer
} from '#lib/questions/choice-case.ts';
import {
	infiniteCellVerdict,
	isSignCellCorrect,
	isSignTableCell
} from '#lib/questions/sign-table-case.ts';
import { isImpossibleAnswer, isImpossibleExpected } from '#lib/questions/impossible-answer.ts';
import { isRatioEqualityExpected, judgeRatioEquality } from '#lib/questions/ratio-equality.ts';

// ============================================================================
// CONSTRAINT CHECKING
// ============================================================================

/**
 * Build constraint severity map from ConstraintOptions for the unified checkForm.
 */
function buildConstraintSeverities(
	constraints: ConstraintOptions
): Record<string, ConstraintSeverity> {
	const severities: Record<string, ConstraintSeverity> = {};
	// Règle détachée sans réglage propre : celui de sa règle d'origine, AVANT le défaut
	// (`numberFirst` coupé avec `products`)
	const settings = withInheritedSuperfluSettings(constraints);

	// Les règles de superflu du registre, et le pourcentage oublié
	const constraintIds: ConfigurableConstraintId[] = [...SUPERFLU_RULE_IDS, 'percent'];

	for (const id of constraintIds) {
		const mode = (settings[id] as ConstraintMode | undefined) ?? DEFAULT_CONSTRAINT_MODE;
		severities[id] = mode;
	}

	return severities;
}

/**
 * Map raw cosmetic violations (from `cosmeticViolations`) into the
 * `ValidationResult.constraintViolations` shape, computing the worst status.
 *
 * Mirrors the violation-handling loop in `applyConstraints` but without any
 * form-vs-expected comparison — used by blanks whose form is validated by
 * another stage (requiredForm / precision / unit).
 */
function mapCosmeticViolations(
	rawViolations: Array<{ id: string; severity: 'strict' | 'warn' }>,
	isMultiple: boolean
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	const violations: NonNullable<ValidationResult['constraintViolations']> = [];
	let worstStatus: ValidationStatus = 'correct';

	for (const v of rawViolations) {
		const constraintId = v.id as ConstraintId;
		if (!CONSTRAINT_FEEDBACK[constraintId]) continue;
		const feedback = CONSTRAINT_FEEDBACK[constraintId][isMultiple ? 'multiple' : 'single'];

		if (v.severity === 'strict') {
			violations.push({ constraint: constraintId, severity: 'error', feedback });
			worstStatus = 'bad_form';
		} else {
			violations.push({ constraint: constraintId, severity: 'warning', feedback });
			if (worstStatus === 'correct') {
				worstStatus = 'unoptimal_form';
			}
		}
	}

	return { status: worstStatus, violations };
}

/**
 * Extract the numeric (value) part of a quantity LaTeX string by stripping the
 * `\unit{...}` wrapper. Returns the trimmed remainder, or the original trimmed
 * string when no unit wrapper is present.
 *
 * Used so the cosmetic pipeline never has to parse `\unit{}` (the LaTeX parser
 * chokes on it) — we feed it only the numeric part.
 */
function extractNumericLatexPart(latex: string): string {
	const unit = extractUnitFromLatex(latex);
	if (unit === null) return latex.trim();
	// Remove the \unit{...} wrapper (only the unit we found) and trim.
	// Accolades imbriquées admises : `3\unit{m.s^{-1}}` → `3`.
	return latex.replace(/\\unit\{(?:[^{}]|\{[^{}]*\})*\}/, '').trim();
}

/**
 * Options du contrôle de forme : parenthèses du premier terme négatif, et fonctions
 * déclarées par le modèle (`P'(2)` relu comme une fonction ; absent : défauts du parseur).
 */
function formOptionsOf(
	constraints: ConstraintOptions,
	reading: FormulaReading,
	assumptions?: AnswerAssumptions
): CheckFormOptions {
	return {
		allowFirstNegative: constraints.allowBracketsInFirstNegativeTerm === true,
		// Règle de l'école pour la numération : espaces exigées dès 4 chiffres
		...(constraints.spacesFromFourDigits === true && { spacesFromFourDigits: true }),
		...(reading.genericFunctions && { genericFunctions: reading.genericFunctions }),
		// Sens de `AB` (longueur ou produit) : celui de l'instance, pour la réponse ET l'attendu
		...(reading.capitalPairs && { capitalPairs: reading.capitalPairs }),
		// Hypothèses de l'énoncé (ADR 0012) : `|x|` s'écrit `x` quand x > 0 est déclaré
		...(assumptions && { assumptions })
	};
}

/**
 * Apply constraint checks to a mathematically correct answer
 *
 * Uses the unified checkForm pipeline for cosmetic constraints,
 * plus separate unit matching.
 *
 * @param answers - Plain text answers
 * @param answersLatex - LaTeX versions of answers (from MathLive)
 * @param expectedAnswers - Expected answers for form comparison
 * @param constraints - Constraint configuration from question
 * @returns Status and list of violations
 */
function applyConstraints(
	answers: string[],
	answersLatex: string[],
	expectedAnswers: string[],
	constraints: ConstraintOptions,
	reading: FormulaReading = {},
	assumptions?: AnswerAssumptions
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	const violations: NonNullable<ValidationResult['constraintViolations']> = [];
	let worstStatus: ValidationStatus = 'correct';
	const isMultiple = answers.length > 1;
	const severities = buildConstraintSeverities(constraints);
	const formMode = (constraints.form as ConstraintMode | undefined) ?? DEFAULT_FORM_CONSTRAINT_MODE;
	const formOptions = formOptionsOf(constraints, reading, assumptions);

	// Apply unified checkForm for each answer/expected pair
	for (let i = 0; i < answersLatex.length; i++) {
		const expected = expectedAnswers[i];
		if (!expected) continue;

		const formResult = checkFormUnified(answersLatex[i], expected, severities, formOptions);

		// Collect violations from checkForm
		for (const v of formResult.violations) {
			const constraintId = v.id as ConstraintId;
			if (CONSTRAINT_FEEDBACK[constraintId]) {
				const feedback = CONSTRAINT_FEEDBACK[constraintId][isMultiple ? 'multiple' : 'single'];

				if (v.severity === 'strict') {
					violations.push({ constraint: constraintId, severity: 'error', feedback });
					worstStatus = 'bad_form';
				} else {
					violations.push({ constraint: constraintId, severity: 'warning', feedback });
					if (worstStatus === 'correct') {
						worstStatus = 'unoptimal_form';
					}
				}
			}
		}

		// Comparaison de fin de pipeline : la réponse retouchée n'est pas l'attendue
		// retouchée (400+80 contre 480). Gouvernée par `form`, `strict` par défaut
		// (ADR 0013) : `warn` → juste avec avertissement, `off` → juste sans remarque.
		if (!formResult.valid && formResult.status === 'bad_form' && formMode !== 'off') {
			const feedback = CONSTRAINT_FEEDBACK['form'][isMultiple ? 'multiple' : 'single'];
			if (formMode === 'strict') {
				violations.push({ constraint: 'form', severity: 'error', feedback });
				worstStatus = 'bad_form';
			} else {
				violations.push({ constraint: 'form', severity: 'warning', feedback });
				if (worstStatus === 'correct') worstStatus = 'unoptimal_form';
			}
		}
	}

	// Unit matching (separate — not part of cosmetic transforms)
	const unitMode = (constraints['unit'] as ConstraintMode | undefined) ?? DEFAULT_CONSTRAINT_MODE;
	if (unitMode !== 'off') {
		const unitProblematic = checkUnit(answersLatex, expectedAnswers);
		if (unitProblematic.length > 0) {
			const feedback = CONSTRAINT_FEEDBACK['unit'][isMultiple ? 'multiple' : 'single'];
			if (unitMode === 'strict') {
				violations.push({ constraint: 'unit', severity: 'error', feedback });
				worstStatus = 'bad_form';
			} else {
				violations.push({ constraint: 'unit', severity: 'warning', feedback });
				if (worstStatus === 'correct') {
					worstStatus = 'unoptimal_form';
				}
			}
		}
	}

	return { status: worstStatus, violations };
}

// ============================================================================
// VALIDATION RULES EVALUATION
// ============================================================================

/**
 * Valeur numérique de la réponse pour les règles : `12/2` vaut 6 (la forme
 * est jugée ailleurs). NaN si la réponse n'est pas un nombre calculable.
 */
function toNumericAnswer(userAnswer: string): number {
	const direct = Number(userAnswer);
	if (userAnswer.trim() !== '' && !isNaN(direct)) return direct;
	try {
		const evaluated = evaluateExpression(userAnswer);
		return typeof evaluated === 'number' ? evaluated : NaN;
	} catch {
		return NaN;
	}
}

/**
 * Instance en cours de correction, avec la réponse de chacune de ses cases
 * (outil 80) : une règle `custom` y lit `case1`, `case2`… Posée à l'entrée de la
 * correction (`validateBlanks`, `detailBlanks`), gardée par les copies `{ ...instance }`.
 */
type InstanceWithBlankAnswers = QuestionInstance & { readonly blankAnswers?: readonly string[] };

/**
 * L'instance, avec les réponses de toutes ses cases dans l'ordre du modèle : sans
 * « x = » ni « ° » recopiés (comme la case jugée), LaTeX de la case de préférence
 */
function withBlankAnswers(
	instance: QuestionInstance,
	answers: string[],
	latex: string[] | undefined
): InstanceWithBlankAnswers {
	const clean = withoutCopiedDecorations(answers, instance, latex);
	return {
		...instance,
		blankAnswers: clean.answers.map((answer, i) => clean.latex?.[i] || answer)
	};
}

/** Valeur de chaque case (`case1` = indice 0) ; une case vide ou illisible : `undefined` */
function blankAnswerValues(instance: InstanceWithBlankAnswers): (number | undefined)[] | undefined {
	return instance.blankAnswers?.map((answer) => {
		if (!answer.trim()) return undefined;
		const value = toNumericAnswer(answer);
		return Number.isFinite(value) ? value : undefined;
	});
}

/**
 * Échec d'une règle de validation. `authoredFeedback` : la `description` écrite
 * par l'auteur d'une règle `custom` qui a jugé un nombre (« Ce nombre n'est pas
 * un contre-exemple… ») — le seul message montré en mode `rulesSuffice`.
 */
interface RuleFailure extends ValidationResult {
	authoredFeedback?: string;
}

/**
 * Evaluate custom validation rules (testAnswers-style)
 *
 * Used for questions where the correct answer depends on generated variables
 * (e.g., "find a divisor of n other than 1 and n itself")
 *
 * @param rules - Array of validation rules
 * @param userAnswer - User's answer as string
 * @param instance - Question instance with resolved variables
 * @returns Validation result or undefined if all rules pass
 */
function evaluateValidationRules(
	rules: ValidationRule[],
	userAnswer: string,
	instance: QuestionInstance
): RuleFailure | undefined {
	// Build context from resolved variables
	const variables: Record<string, number | string> = {};
	if (instance.resolvedVariables) {
		for (const v of instance.resolvedVariables) {
			// Try to parse as number, otherwise keep as string
			const numValue = Number(v.value);
			variables[v.name] = isNaN(numValue) ? v.value : numValue;
		}
	}

	const ctx: EvaluationContext = {
		variables,
		answer: userAnswer,
		// Valeur du LaTeX tapé : `12/2` vaut 6, `2{,}5` vaut 2,5, `12\,000` vaut
		// 12000 pour les règles (la forme est jugée ensuite). `Number()` seul
		// rendait NaN pour toute saisie MathLive non triviale.
		numericAnswer: toNumericAnswer(userAnswer),
		// Hypothèses de l'énoncé (ADR 0012), pour la règle `equivalent`
		assumptions: instance.options?.answerAssumptions,
		// Fonctions déclarées (`P'(2)`) et sens de `AB`, pour la règle `equivalent`
		...readingOf(instance),
		// Réponses des autres cases, pour `case1`, `case2`… d'une règle `custom` (outil 80)
		blankAnswers: blankAnswerValues(instance)
	};

	// Evaluate each rule
	for (const rule of rules) {
		const result = evaluateRule(rule, ctx);
		if (!result.valid) {
			const failure: RuleFailure = {
				isCorrect: false,
				feedback: result.reason || 'La réponse ne satisfait pas les critères demandés.'
			};
			// Message de l'auteur : seulement si la règle a VRAIMENT jugé un nombre
			// (une saisie illisible rend la règle inévaluable, pas « fausse »)
			if (
				(rule.type === 'custom' || rule.type === 'ensemble') &&
				rule.description &&
				result.reason === rule.description &&
				Number.isFinite(ctx.numericAnswer)
			) {
				failure.authoredFeedback = rule.description;
			}
			return failure;
		}
	}

	// All rules passed
	return undefined;
}

/** Nombre seul dont le séparateur décimal n'a pas de chiffre après (`58,`) ou avant (`,5`) */
const MALFORMED_BARE_NUMBER = /^[+-]?(?:\d+(?: \d+)*[.,]|[.,]\d+)$/;

/** Case texte : l'attendu ou l'une des autres réponses justes (`alsoAccepted`, outil 101) */
export function isTextBlankMatch(userAnswer: string, blank: InstanceBlank): boolean {
	return [blank.expectedAnswer, ...(blank.alsoAccepted ?? [])].some((expected) =>
		isFuzzyTextMatch(userAnswer, expected)
	);
}

// ============================================================================
// MAIN VALIDATION FUNCTION
// ============================================================================

/**
 * Validate user answer against correct answer based on question type
 *
 * @param userAnswer - User's submitted answer
 * @param instance - Question instance with correct answer
 * @param userAnswerLatex - Optional LaTeX version of user answer (for constraint checking)
 * @returns Validation result with correctness and feedback
 */
export function validateAnswer(
	userAnswer: string | string[],
	instance: QuestionInstance,
	userAnswerLatex?: string | string[]
): ValidationResult {
	const questionType = getQuestionType(instance);

	// ---- COURSE_CARD : aucune réponse à valider (auto-évaluation de l'élève) ----
	if (questionType === 'course_card') {
		return {
			isCorrect: false,
			message: 'Carte de cours : pas de réponse à valider (auto-évaluation)'
		};
	}

	try {
		// ---- FILL_IN_BLANKS: per-blank pipeline ----
		// Global validationRules and requiredForm are NOT used here;
		// each blank carries its own validation config.
		const answers = Array.isArray(userAnswer) ? userAnswer.map(String) : [String(userAnswer)];
		const latex = userAnswerLatex
			? Array.isArray(userAnswerLatex)
				? userAnswerLatex
				: [userAnswerLatex]
			: undefined;

		if (!instance.blanks || instance.blanks.length === 0) {
			return answers.length === 0
				? { isCorrect: true }
				: { isCorrect: false, message: 'Pas de blanks[] définis' };
		}

		return validateBlanks(answers, instance, latex);
	} catch (error) {
		return {
			isCorrect: false,
			message: error instanceof Error ? error.message : 'Erreur de validation'
		};
	}
}

// ============================================================================
// NUMERICAL VALIDATION
// ============================================================================

/**
 * Validate numerical answer with precision tolerance
 *
 * @param userAnswer - User's answer (string or number)
 * @param correctAnswer - Correct answer from instance
 * @param precision - Precision specification
 * @param studentLatex - Écriture tapée (LaTeX MathLive), pour compter les
 *   décimales d'un arrondi ; `userAnswer` à défaut
 * @returns Validation result
 */
export function validateNumerical(
	userAnswer: string | number,
	correctAnswer: string,
	precision?: PrecisionType,
	studentLatex?: string
): ValidationResult {
	return numericalVerdict(userAnswer, correctAnswer, precision, studentLatex).result;
}

/**
 * Verdict numérique, avec l'indication qu'un ARRONDI est en cause (trop de
 * décimales ou de chiffres significatifs) : son message est alors destiné à
 * l'élève (« Arrondis au centième. »). `onlyRoundingMissing` : la réponse,
 * arrondie, redonne l'attendu → mauvaise forme (cf. questions/rounding).
 */
function numericalVerdict(
	userAnswer: string | number,
	correctAnswer: string,
	precision?: PrecisionType,
	studentLatex?: string
): { result: ValidationResult; roundingAtFault: boolean; onlyRoundingMissing: boolean } {
	const { onlyRoundingMissing = false, ...result } = numericalResult(
		userAnswer,
		correctAnswer,
		precision,
		studentLatex
	);
	const roundingAtFault =
		!result.isCorrect &&
		(precision?.type === 'decimal' || precision?.type === 'significant') &&
		result.feedback === roundingFeedback(precision);
	return { result, roundingAtFault, onlyRoundingMissing };
}

/** Valeur de la saisie de l'élève, `undefined` si elle ne s'évalue pas */
function evaluatedStudentNumber(answer: string): ReturnType<typeof evaluateExpression> | undefined {
	try {
		return evaluateExpression(answer);
	} catch {
		return undefined;
	}
}

function numericalResult(
	userAnswer: string | number,
	correctAnswer: string,
	precision?: PrecisionType,
	studentLatex?: string
): ValidationResult & { onlyRoundingMissing?: boolean } {
	// Convert to string if number
	const userStr = typeof userAnswer === 'number' ? String(userAnswer) : userAnswer;

	// Evaluate both answers. La saisie de l'élève peut ne pas s'évaluer (`58,5,`, `(`) :
	// c'est une réponse non numérique, jamais une exception — elle ferait perdre le verdict
	// des AUTRES cases (V126). L'attendu, lui, garde son exception (erreur de modèle)
	const userNum = evaluatedStudentNumber(userStr);
	const correctNum = evaluateExpression(correctAnswer);

	// Check if evaluation succeeded
	if (typeof userNum !== 'number') {
		return {
			isCorrect: false,
			message: 'Réponse invalide (non numérique)',
			feedback: 'Vérifier que la réponse est un nombre valide'
		};
	}

	if (typeof correctNum !== 'number') {
		return {
			isCorrect: false,
			message: 'Erreur: réponse correcte invalide'
		};
	}

	// Exact match (no precision specified)
	if (!precision || precision.type === 'none') {
		const isCorrect = userNum === correctNum;
		return {
			isCorrect,
			message: isCorrect ? 'Correct !' : 'Incorrect',
			feedback: isCorrect ? undefined : `La réponse exacte est ${correctNum}`
		};
	}

	// Arrondi (décimales ou chiffres significatifs) : la réponse de l'élève n'est
	// PAS arrondie — trop de chiffres est faux (cf. questions/rounding)
	if (precision.type === 'decimal' || precision.type === 'significant') {
		const verdict = judgeRounding(studentLatex ?? userStr, userNum, correctNum, precision);
		if (verdict.feedback) {
			// Trop de chiffres : message destiné à l'élève (cf. numericalVerdict)
			return {
				isCorrect: false,
				message: 'Incorrect',
				feedback: verdict.feedback,
				...(verdict.onlyRoundingMissing ? { onlyRoundingMissing: true } : {})
			};
		}
		// Bonne réponse écrite avec les zéros de son arrondi (« 3,0 » au dixième)
		const correctRounded = writtenRoundedValue(roundToPrecision(correctNum, precision), precision);
		return {
			isCorrect: verdict.isCorrect,
			message: verdict.isCorrect ? 'Correct !' : 'Incorrect',
			feedback: verdict.isCorrect
				? undefined
				: precision.type === 'decimal'
					? `La réponse arrondie à ${precision.digits} ${precision.digits > 1 ? 'décimales' : 'décimale'} est ${correctRounded}`
					: `La réponse avec ${precision.digits} ${precision.digits > 1 ? 'chiffres significatifs' : 'chiffre significatif'} est ${correctRounded}`
		};
	}

	// Magnitude (order of magnitude)
	if (precision.type === 'magnitude') {
		const userMag = roundToMagnitude(userNum, precision.digits);
		const correctMag = roundToMagnitude(correctNum, precision.digits);
		const isCorrect = userMag === correctMag;

		return {
			isCorrect,
			message: isCorrect ? 'Correct !' : 'Incorrect',
			feedback: isCorrect
				? undefined
				: `La réponse arrondie à l'ordre de grandeur 10^${precision.digits} est ${correctMag}`
		};
	}

	// Tolerance (absolute or relative)
	if (precision.type === 'tolerance') {
		const { tolerance, mode } = precision;
		const diff = Math.abs(userNum - correctNum);

		const isCorrect =
			mode === 'absolute' ? diff <= tolerance : diff <= Math.abs(correctNum * tolerance);

		return {
			isCorrect,
			message: isCorrect ? 'Correct !' : 'Incorrect',
			feedback: isCorrect
				? undefined
				: mode === 'absolute'
					? `La réponse correcte est ${correctNum} (tolérance ±${tolerance})`
					: `La réponse correcte est ${correctNum} (tolérance ±${tolerance * 100}%)`
		};
	}

	// Fallback: exact match
	const isCorrect = userNum === correctNum;
	return {
		isCorrect,
		message: isCorrect ? 'Correct !' : 'Incorrect'
	};
}

/**
 * Round number to order of magnitude
 *
 * @param num - Number to round
 * @param magnitude - Power of 10 (e.g., 1 = nearest 10, 2 = nearest 100)
 * @returns Rounded number
 */
function roundToMagnitude(num: number, magnitude: number): number {
	const scale = Math.pow(10, magnitude);
	return Math.round(num / scale) * scale;
}

// ============================================================================
// ALGEBRAIC VALIDATION
// ============================================================================

/**
 * Validate algebraic expression using equivalence checking
 *
 * @param userAnswer - User's algebraic expression (LaTeX)
 * @param correctAnswer - Correct expression (LaTeX)
 * @returns Validation result
 */
export function validateAlgebraic(
	userAnswer: string,
	correctAnswer: string,
	assumptions?: AnswerAssumptions
): ValidationResult {
	// Bound wall-clock time so a pathological learner input cannot freeze the UI.
	// On timeout, areEquivalent returns false → answer treated as incorrect.
	const isCorrect = areEquivalent(userAnswer, correctAnswer, { timeoutMs: 500, assumptions });

	return {
		isCorrect,
		message: isCorrect ? 'Correct !' : 'Incorrect',
		feedback: isCorrect ? undefined : `Une forme correcte est: $$${correctAnswer}$$`
	};
}

// ============================================================================
// FILL-IN-BLANKS VALIDATION (PER-BLANK PIPELINE)
// ============================================================================

/**
 * Case à forme exigée : le motif a déjà jugé la forme, seules restent les contraintes
 * cosmétiques (parenthèses inutiles, facteur 1…). L'attendu n'est pas un modèle de forme.
 */
function requiredFormCosmetics(
	latex: string,
	requiredForm: RequiredForm,
	constraints: ConstraintOptions,
	reading: FormulaReading = {}
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	// Produit de facteurs premiers : 2² × 3 × 7 s'écrit avec ses ×, la remarque
	// « produits » est coupée pour cette case (outils-manquants n° 76).
	// Fraction irréductible : la forme juge déjà la réduction et la place du signe (−12 au
	// numérateur juste, phase 0 du 2026-12-02), la remarque « fractions réduites » est coupée
	// (outils-manquants n° 113)
	const severities = buildConstraintSeverities(
		isPrimeFactorForm(requiredForm)
			? { ...constraints, products: 'off' }
			: requiredForm === 'reducedFraction'
				? { ...constraints, reducedFractions: 'off' }
				: constraints
	);
	const formOptions = formOptionsOf(constraints, reading);
	return mapCosmeticViolations(cosmeticViolations(latex, severities, formOptions), false);
}

/**
 * Contrôle de forme d'une réponse qui doit être un nombre simple (éventuellement
 * négatif) : cases à précision, et cases `rulesSuffice` — dont `expectedAnswer`
 * n'est qu'un exemple et ne peut pas servir de modèle de forme.
 *
 * `allowFraction` : une fraction de nombres est aussi une écriture de nombre
 * (cases `rulesSuffice`, décision de David du 2026-10-03) ; une fraction à
 * simplifier y est jugée par les contraintes cosmétiques (`reducedFractions`),
 * comme en case positionnelle. Les cases à précision (arrondis) n'en profitent
 * pas : un arrondi s'écrit en nombre décimal.
 */
function checkSimpleNumberForm(
	latex: string,
	constraints: ConstraintOptions,
	reading: FormulaReading = {},
	allowFraction = false,
	precision?: PrecisionType
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	const severities = buildConstraintSeverities(constraints);
	// Arrondi demandé : ses zéros finaux ne sont pas superflus (cf. questions/meaningful-zeros)
	const roundingZeros = roundingZerosOf(latex, precision);
	const formOptions = {
		...formOptionsOf(constraints, reading),
		...(roundingZeros.trailingZerosMeaningful && { meaningfulTrailingZeros: true })
	};
	const raw = cosmeticViolations(latex, severities, formOptions);
	const { status, violations } = withMissingRoundingZeros(
		mapCosmeticViolations(raw, false),
		roundingZeros
	);

	const isNumberWriting = allowFraction
		? isNumberOrNumberFractionLatex(latex)
		: isSimpleNumberLatex(latex);
	if (!isNumberWriting) {
		const feedback = CONSTRAINT_FEEDBACK['form'].single;
		return {
			status: 'bad_form',
			violations: [{ constraint: 'form', severity: 'error', feedback }, ...violations]
		};
	}

	return { status, violations };
}

/**
 * Écriture d'un angle juste à 2kπ près (`angleModulo`) : une somme ou une différence
 * (`\frac{\pi}{4}+2\pi`, calcul non fait) est de mauvaise forme ; sinon la réponse est
 * comparée à elle-même, seules restent les contraintes d'écriture.
 */
function angleWritingForm(
	latex: string,
	constraints: ConstraintOptions,
	reading: FormulaReading = {}
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	const severities = buildConstraintSeverities(constraints);
	const raw = cosmeticViolations(latex, severities, formOptionsOf(constraints, reading));
	const { status, violations } = mapCosmeticViolations(raw, false);
	if (!isSingleTermLatex(latex)) {
		const feedback = CONSTRAINT_FEEDBACK['form'].single;
		return {
			status: 'bad_form',
			violations: [{ constraint: 'form', severity: 'error', feedback }, ...violations]
		};
	}
	return { status, violations };
}

/**
 * Case `rulesSuffice` sans précision : un nombre en fraction (`\\frac{1}{2}`) y
 * est une réponse au même titre qu'un nombre simple (décision de David du
 * 2026-10-03). Avec une précision, l'exigence d'un nombre simple (arrondi) reste.
 */
function allowsNumberFraction(blank: InstanceBlank): boolean {
	return rulesDecide(blank) && !blank.precision;
}

/**
 * Case `acceptDecimal` dont la réponse est un décimal (écriture décimale finie,
 * signe compris) : la valeur, vérifiée avant, suffit — l'écriture attendue
 * (`\frac{1}{2}`) n'est pas un modèle de forme. Un décimal arrondi n'arrive
 * jamais ici : sa valeur diffère, il est refusé dès le contrôle de valeur.
 */
function acceptsExactDecimal(blank: InstanceBlank, latex: string): boolean {
	return blank.acceptDecimal === true && isSimpleNumberLatex(latex);
}

/** Fin d'écriture en pourcentage : `%` (échappé ou non), espaces LaTeX après */
const PERCENT_END = /\\?%(?:\s|\\[,;: ]|~)*$/;

/**
 * Case `acceptPercent` dont la réponse est le pourcentage d'un nombre simple
 * (`12{,}5\,\%` pour `\frac{1}{8}`) : rend ce nombre, `null` sinon. Un pourcentage est
 * une écriture d'une proportion (décision de David du 2026-11-30) ; la valeur, vérifiée
 * avant, suffit. Attendu déjà en pourcentage : rien ne change (jugé comme avant).
 */
function percentOfSimpleNumber(blank: InstanceBlank, latex: string): string | null {
	if (blank.acceptPercent !== true || PERCENT_END.test(blank.expectedAnswer)) return null;
	const match = /^(.*?)(?:\s|\\[,;: ]|~)*\\?%(?:\s|\\[,;: ]|~)*$/.exec(latex.trim());
	if (!match) return null;
	const number = match[1].trim();
	return isSimpleNumberLatex(number) ? number : null;
}

/**
 * Symbole % oublié (« N'oublie pas le symbole % ») : attendu en pourcentage (`20` pour
 * `20 %`), ou case `acceptPercent` dont la réponse, nombre simple, est le pourcentage
 * de l'attendu (`12,5` pour `\frac{1}{8}`, accord de David du 2026-12-01). Une fraction
 * (`\frac{25}{2}`) n'y a pas droit : suivie de %, elle reste refusée ; une case à
 * précision, unité ou forme imposée non plus.
 */
function percentSignForgotten(blank: InstanceBlank, latex: string): boolean {
	if (blank.type === 'text') return false;
	if (forgotPercentSign(latex, blank.expectedAnswer)) return true;
	// Précision, unité ou forme imposée : la réponse suivie de % n'y serait pas juste
	if (blank.precision || blank.unit || blank.requiredForm) return false;
	return (
		blank.acceptPercent === true &&
		isSimpleNumberLatex(latex.trim()) &&
		forgotPercentSignOfProportion(latex, blank.expectedAnswer)
	);
}

/**
 * Case `acceptDecimal` dont la réponse est un complexe écrit en décimaux (`0.5-0.5i`
 * pour `\frac{1-i}{2}`) : même règle que pour un réel (décision de David du 2026-10-05).
 */
function acceptsExactDecimalComplex(blank: InstanceBlank, latex: string): boolean {
	return blank.acceptDecimal === true && isDecimalComplexLatex(latex);
}

/**
 * Verdict d'une seule case sur la VALEUR (sans contrôle de forme), avec le même
 * pipeline que la correction : règles, `rulesSuffice`, mode inféré.
 * Sert à colorer chaque case après soumission.
 */
export function isBlankValueCorrect(
	userAnswer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): boolean {
	if (!userAnswer.trim()) return false;
	return validateBlankValue(userAnswer, blank, instance);
}

/**
 * Check if a single answer matches a blank's expected value (value only, no form/constraints).
 * Uses inferred validation mode based on blank configuration.
 * Used for order-independent matching.
 */
function validateBlankValue(
	userAnswer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): boolean {
	// Bouton « impossible » ou tirage sans réponse : jugé sans rien lire
	const impossible = impossibleVerdict(userAnswer, undefined, blank);
	if (impossible !== undefined) return impossible;
	// Droite à représenter : borne(s), côté et crochets
	if (isLineToRepresentBlank(blank)) {
		return isRepresentedIntervalCorrect(userAnswer, blank.expectedAnswer);
	}
	// Opération à placer (outil 119) : une valeur qui porte des décalages est fausse
	if (blank.operation && placementVerdict(userAnswer) !== null) return false;
	// Horloge à placer : la même lecture des aiguilles que la correction
	if (blank.construire === 'horloge') return isPlacedTimeCorrect(userAnswer, blank.expectedAnswer);
	// Repère : les coordonnées exactes du nœud posé, ou deux points distincts de la droite à tracer
	if (blank.construire === 'courbe') return isCourbeAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Point du cercle trigonométrique : le même cran, modulo 2π
	if (blank.construire === 'trig') return isPlacedAngleCorrect(userAnswer, blank.expectedAnswer);
	// Programme tortue : son tracé, rejoué par l'interpréteur, contre celui de l'attendu
	if (blank.construire === 'tortue') return isTortueAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Programme de calcul : ses affichages, rejoués sur chaque essai, contre ceux de l'attendu
	if (blank.construire === 'calcul') return isCalculAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Programme Python : le verdict calculé dans le navigateur avant la validation (rangé dans la valeur)
	if (blank.construire === 'python') return pythonAnswerVerdict(userAnswer).juste;
	// Robot à produire : le code de l'élève rejoué sur la scène, juste s'il finit sur l'arrivée
	if (blank.construire === 'robot') return isRobotAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Grille yohaku : chaque ligne et chaque colonne donne son total, quel que soit le remplissage
	if (blank.construire === 'yohaku') return isYohakuAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Formule de tableur : recalculée avec celle de l'auteur sur la grille et des grilles d'essai
	if (blank.construire === 'tableur')
		return isTableurAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Échiquier : mêmes en-têtes (ordre indifférent), chaque donnée à son croisement
	if (blank.construire === 'echiquier')
		return isEchiquierAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Motif à continuer : l'étape attendue, à une translation près
	if (blank.construire === 'motif') return isMotifAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Labyrinthe : le chemin de l'élève, de l'entrée à une sortie par des cases qui suivent la règle
	if (blank.construire === 'labyrinthe')
		return isLabyrintheAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Grille à rayer : chaque ligne et chaque colonne, sans ses cases rayées, donne son total
	if (blank.construire === 'rayer') return isRayerAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Grille à traverser : le calcul du chemin refait, contrôles passés, valeur demandée à la sortie
	if (blank.construire === 'traverser')
		return isTraverserAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Figure à colorier : le nombre de parts coloriées, quelles qu'elles soient
	if (blank.construire === 'partage') return isColoringCorrect(userAnswer, blank.expectedAnswer);
	// Assemblage de cubes : la vue à une translation près, ou les mêmes vues
	if (blank.construire === 'cubes') return isCubesAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Patron : mêmes faces, ou toute pose qui se plie en cube
	if (blank.construire === 'patron') return isPatronAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Vecteur sur un solide : l'un des couples de points justes
	if (blank.construire === 'solide') return isSolideAnswerCorrect(userAnswer, blank.expectedAnswer);
	// Étiquettes à ranger : l'étiquette posée (sa position affichée), jamais sa valeur
	if (
		blank.construire === 'ranger' ||
		blank.construire === 'associer' ||
		blank.construire === 'trous'
	) {
		return userAnswer.trim() === blank.expectedAnswer;
	}
	// Signe ou marque d'un tableau de signes : le même jeton
	if (isSignTableCell(blank)) return isSignCellCorrect(userAnswer, blank.expectedAnswer);
	// Limite infinie d'un tableau : le même infini, signe compris
	const infinite = infiniteCellVerdict(blank, userAnswer);
	if (infinite !== null) return infinite;

	// Ensemble en notation intervalle : jugé sur l'ensemble (ni règles ni expression)
	if (blank.answerKind === 'intervalles') {
		const { status } = judgeIntervalAnswer(
			userAnswer,
			blank.expectedAnswer,
			DEFAULT_INTERVAL_FORM_MODE,
			{ openableBounds: blank.openableBounds }
		);
		return status !== 'incorrect' && status !== 'empty';
	}

	// Résolution ligne par ligne : lignes de mêmes solutions, conclusion « x = … »
	// (garde de complexité appliquée à CHAQUE ligne par le juge)
	if (blank.answerKind === 'resolution') {
		return judgeResolutionAnswer(userAnswer, blank).status === 'correct';
	}

	// Droite paramétrique : même droite (point sur la droite, vecteur colinéaire) ; trois
	// lignes dans une valeur, garde de complexité appliquée à CHAQUE ligne par le juge
	if (blank.answerKind === 'droite-parametrique') {
		return judgeParametricLineAnswer(userAnswer, blank.expectedAnswer).status === 'correct';
	}

	// Réponse hostile ou démesurée : fausse, sans être lue (garde Q58)
	if (isAnswerTooComplex(userAnswer)) return false;

	// Égalité de rapports de longueurs (Thalès) : comparée en noms de segments
	if (isRatioEqualityBlank(blank, instance)) {
		return judgeRatioEquality(userAnswer, blank.expectedAnswer).status === 'correct';
	}

	// Équation (droite, cercle) : jugée sur l'ensemble de points, une écriture à
	// simplifier ou une forme exigée non respectée garde une valeur juste
	if (blank.answerKind === 'equation') {
		const { status } = judgeEquationAnswer(userAnswer, blank.expectedAnswer);
		return status === 'correct' || status === 'unoptimal_form';
	}

	// Vecteur (coordonnées, colonne) : jugé sur ses coordonnées, exactes ou colinéaires
	if (blank.answerKind === 'vecteur') {
		return (
			judgeVectorAnswer(userAnswer, blank.expectedAnswer, blank.vectorMode).status === 'correct'
		);
	}

	// Matrice : dimensions, puis coefficients comparés par valeur
	if (blank.answerKind === 'matrice') {
		const { status } = judgeMatrixAnswer(userAnswer, blank.expectedAnswer);
		return status === 'correct' || status === 'unoptimal_form';
	}

	// Primitive, solution d'équation différentielle : jugées sur la dérivée / par substitution
	if (isCalculusBlank(blank)) return calculusVerdict(userAnswer, blank).status === 'correct';

	// Check validation rules first (pre-condition)
	if (blank.validationRules && blank.validationRules.length > 0) {
		const ruleResult = evaluateValidationRules(blank.validationRules, userAnswer, instance);
		if (ruleResult) return false;
	}

	// Plusieurs bonnes réponses : les règles, déjà passées, suffisent
	if (rulesDecide(blank)) return true;

	// Inferred mode
	if (blank.type === 'text') {
		return isTextBlankMatch(userAnswer, blank);
	}

	if (blank.unit?.expected) {
		const result = validateQuantityAnswer(
			userAnswer,
			blank.expectedAnswer,
			blank.precision,
			blank.unit.required
		);
		return result.isCorrect;
	}

	if (blank.precision) {
		const result = validateNumerical(userAnswer, blank.expectedAnswer, blank.precision);
		return result.isCorrect;
	}

	return (
		isAnswerMatch(userAnswer, blank.expectedAnswer, instance) ||
		isAngleModuloMatch(userAnswer, blank, instance)
	);
}

/**
 * Case `angleModulo: '2pi'` : la réponse vaut l'attendue plus 2kπ, k entier non nul
 * (cf. questions/angle-modulo). Faux sans l'option.
 */
function isAngleModuloMatch(
	userAnswer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): boolean {
	return (
		blank.angleModulo === '2pi' &&
		matchesAngleModulo2Pi(userAnswer, blank.expectedAnswer, (answer, expected) =>
			isAnswerMatch(answer, expected, instance)
		)
	);
}

/**
 * Réponse juste à l'arrondi près pour cette case (trop de chiffres, mais la
 * réponse arrondie redonne l'attendu : 1,136 pour 1,14) : le message d'arrondi
 * (« Arrondis au centième. »), sinon `undefined`. Sert à l'appariement
 * `orderIndependent`, APRÈS les réponses exactes (cf. questions/rounding).
 */
function roundingOnlyFeedback(
	userAnswer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): string | undefined {
	if (
		!blank.precision ||
		impossibleVerdict(userAnswer, undefined, blank) !== undefined ||
		blank.answerKind === 'intervalles' ||
		blank.answerKind === 'vecteur' ||
		blank.answerKind === 'matrice' ||
		blank.answerKind === 'resolution' ||
		blank.answerKind === 'droite-parametrique' ||
		isCalculusBlank(blank) ||
		blank.type === 'text' ||
		isRatioEqualityBlank(blank, instance)
	) {
		return undefined;
	}
	if (isAnswerTooComplex(userAnswer) || rulesDecide(blank)) return undefined;
	if (blank.validationRules && blank.validationRules.length > 0) {
		if (evaluateValidationRules(blank.validationRules, userAnswer, instance)) return undefined;
	}
	if (blank.unit?.expected) {
		const result = validateQuantityAnswer(
			userAnswer,
			blank.expectedAnswer,
			blank.precision,
			blank.unit.required
		);
		return result.onlyRoundingMissing ? (result.feedback ?? undefined) : undefined;
	}
	const { result, onlyRoundingMissing } = numericalVerdict(
		userAnswer,
		blank.expectedAnswer,
		blank.precision
	);
	return onlyRoundingMissing ? result.feedback : undefined;
}

/**
 * Forme juste mais pas celle demandée (motif `acceptable`) : perfectible. S'ajoute au
 * résultat des contraintes cosmétiques, sans jamais rendre juste un refus.
 */
function withAcceptableForm(
	status: ValidationStatus,
	violations: NonNullable<ValidationResult['constraintViolations']>,
	feedback: string = REQUIRED_FORM_FEEDBACK.acceptable
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	// Refusée pour une autre raison : l'avertissement « juste » n'a rien à dire
	if (status === 'bad_form') return { status, violations };
	return {
		status: 'unoptimal_form',
		violations: [...violations, { constraint: 'form', severity: 'warning', feedback }]
	};
}

/**
 * Durée composée de valeur juste mais mal écrite : `warning` = perfectible
 * (« 2 h 75 min »), `error` = mauvaise forme (« 2 h 15 mn »). Le message de la
 * durée passe en tête : c'est lui que l'élève lit.
 */
function withDurationFormIssue(
	status: ValidationStatus,
	violations: NonNullable<ValidationResult['constraintViolations']>,
	issue: DurationFormIssue
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	const violation = {
		constraint: 'form' as const,
		severity: issue.severity,
		feedback: issue.feedback
	};
	const worse: ValidationStatus =
		issue.severity === 'error' ? 'bad_form' : status === 'correct' ? 'unoptimal_form' : status;
	return { status: worse, violations: [violation, ...violations] };
}

/**
 * Zéros finaux d'une réponse à arrondir (`precision` decimal / significant) :
 * utiles ou manquants (cf. questions/meaningful-zeros). Autre précision : rien à dire.
 */
function roundingZerosOf(
	latex: string,
	precision: PrecisionType | undefined
): RoundingZerosVerdict {
	return precision?.type === 'decimal' || precision?.type === 'significant'
		? roundingZerosVerdict(latex, precision)
		: { trailingZerosMeaningful: false };
}

/**
 * Arrondi juste, mais des décimales manquent (« 3 » au dixième de 3,04) : perfectible,
 * avec le message de l'arrondi en tête (décision de l'auteur, 2026-11-26).
 */
function withMissingRoundingZeros(
	form: {
		status: ValidationStatus;
		violations: NonNullable<ValidationResult['constraintViolations']>;
	},
	roundingZeros: RoundingZerosVerdict
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	const feedback = roundingZeros.missingFeedback;
	if (feedback === undefined) return form;
	const violation = { constraint: 'rounding' as const, severity: 'warning' as const, feedback };
	if (form.status === 'bad_form') {
		return { status: form.status, violations: [...form.violations, violation] };
	}
	return { status: 'unoptimal_form', violations: [violation, ...form.violations] };
}

/** Message d'un résultat : celui d'une ERREUR s'il est refusé, jamais un avertissement */
function feedbackOf(
	status: ValidationStatus,
	violations: NonNullable<ValidationResult['constraintViolations']>
): string | undefined {
	const first =
		status === 'bad_form' ? violations.find((v) => v.severity === 'error') : violations[0];
	return (first ?? violations[0])?.feedback;
}

/**
 * Case « intervalles » : verdict de `judgeIntervalAnswer` dans la forme de
 * `validateSingleBlank`. Une écriture à reprendre (juste) porte la contrainte
 * `intervalForm`, avec la sévérité de son réglage.
 */
function intervalBlankResult(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const mode = instance.options?.constraints?.intervalForm ?? DEFAULT_INTERVAL_FORM_MODE;
	const { status, feedback } = judgeIntervalAnswer(answer, blank.expectedAnswer, mode, {
		openableBounds: blank.openableBounds
	});
	switch (status) {
		case 'correct':
			return { isCorrect: true, status: 'correct' };
		case 'empty':
			return { isCorrect: false, status: 'empty' };
		case 'unoptimal_form':
		case 'bad_form': {
			const severity = status === 'bad_form' ? 'error' : 'warning';
			const message = feedback ?? CONSTRAINT_FEEDBACK.intervalForm.single;
			return {
				isCorrect: status === 'unoptimal_form',
				status,
				feedback: message,
				constraintViolations: [{ constraint: 'intervalForm', severity, feedback: message }]
			};
		}
		default:
			return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
	}
}

/**
 * Case « égalité de rapports de longueurs » (outil 68) : case maths ordinaire dont
 * l'attendue est une égalité de rapports de segments, modèle en mode longueur.
 */
function isRatioEqualityBlank(blank: InstanceBlank, instance: QuestionInstance): boolean {
	return (
		blank.type !== 'text' &&
		blank.type !== 'choice' &&
		blank.answerKind === undefined &&
		blank.construire === undefined &&
		isRatioEqualityExpected(blank.expectedAnswer, instance.capitalPairs)
	);
}

/** Verdict de `judgeRatioEquality` dans la forme de `validateSingleBlank` */
function ratioEqualityBlankResult(
	answer: string,
	blank: InstanceBlank
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback } = judgeRatioEquality(answer, blank.expectedAnswer);
	if (status === 'correct') return { isCorrect: true, status: 'correct' };
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
}

/**
 * Case « équation » : verdict de `judgeEquationAnswer` dans la forme de
 * `validateSingleBlank`. Forme exigée non respectée (`bad_form`) et équation de
 * cercle à simplifier (`unoptimal_form`) portent la contrainte `form`.
 */
function equationBlankResult(
	answer: string,
	blank: InstanceBlank
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback } = judgeEquationAnswer(
		answer,
		blank.expectedAnswer,
		blank.requiredForm
	);
	switch (status) {
		case 'correct':
			return { isCorrect: true, status: 'correct' };
		case 'empty':
			return { isCorrect: false, status: 'empty' };
		case 'unoptimal_form':
		case 'bad_form': {
			const severity = status === 'bad_form' ? 'error' : 'warning';
			const message = feedback ?? REQUIRED_FORM_FEEDBACK.pattern;
			return {
				isCorrect: status === 'unoptimal_form',
				status,
				feedback: message,
				constraintViolations: [{ constraint: 'form', severity, feedback: message }]
			};
		}
		default:
			return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
	}
}

/**
 * Case « vecteur » : verdict de `judgeVectorAnswer` dans la forme de
 * `validateSingleBlank`. Un vecteur juste voit ensuite l'écriture de ses
 * coordonnées jugée (cf. vectorCoordinatesForm).
 */
function vectorBlankResult(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback } = judgeVectorAnswer(answer, blank.expectedAnswer, blank.vectorMode);
	if (status === 'correct') return vectorCoordinatesForm(answer, blank, instance);
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
}

/**
 * Écriture des coordonnées d'un vecteur JUSTE, chacune jugée comme une case
 * ordinaire (`\frac{2}{4}` pour ½ : même verdict que dans une case seule). Le
 * pire verdict l'emporte : mauvaise forme, sinon forme non optimale, sinon juste.
 *
 * Colinéaire : la valeur de chaque coordonnée est libre (comme une case à
 * plusieurs bonnes réponses) ; elle est comparée à elle-même, il ne reste donc
 * que les contraintes d'écriture (fraction simplifiable…).
 */
function vectorCoordinatesForm(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const correct = { isCorrect: true, status: 'correct' as const };
	const answers = coordinateTexts(answer);
	const expected = coordinateTexts(blank.expectedAnswer);
	if (!answers || !expected || answers.length !== expected.length) return correct;

	let verdict: ReturnType<typeof validateSingleBlank> = correct;
	for (const [i, coordinate] of answers.entries()) {
		const coordinateBlank: InstanceBlank = {
			expectedAnswer: blank.vectorMode === 'colineaire' ? coordinate : expected[i],
			type: 'math',
			// `acceptDecimal` de la case vaut pour chaque coordonnée (comme pour une matrice)
			...(blank.acceptDecimal && { acceptDecimal: true })
		};
		const result = validateSingleBlank(coordinate, coordinateBlank, coordinate, instance);
		if (result.status === 'bad_form') return result;
		if (result.status === 'unoptimal_form' && verdict.status === 'correct') verdict = result;
		// Autre verdict (valeur lue autrement qu'en vecteur) : celui du vecteur fait foi
	}
	return verdict;
}

/**
 * Case « matrice » : verdict de `judgeMatrixAnswer` dans la forme de
 * `validateSingleBlank`. Une matrice juste voit ensuite l'écriture de ses
 * coefficients jugée (cf. matrixEntriesForm).
 */
function matrixBlankResult(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback } = judgeMatrixAnswer(answer, blank.expectedAnswer);
	if (status === 'correct') return matrixEntriesForm(answer, blank, instance);
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	// Facteur devant une matrice juste : perfectible (distribuer le facteur)
	if (status === 'unoptimal_form' && feedback) {
		return {
			isCorrect: true,
			status,
			feedback,
			constraintViolations: [{ constraint: 'form', severity: 'warning', feedback }]
		};
	}
	return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
}

/**
 * Écriture des coefficients d'une matrice JUSTE, chacun jugé comme une case
 * ordinaire contre le coefficient attendu (`\frac{4}{2}` pour 2 : même verdict
 * que dans une case seule). Même règle que les coordonnées d'un vecteur exact
 * (cf. vectorCoordinatesForm) : mauvaise forme, sinon forme non optimale, sinon juste.
 */
function matrixEntriesForm(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const correct = { isCorrect: true, status: 'correct' as const };
	const answers = matrixEntryTexts(answer)?.flat();
	const expected = matrixEntryTexts(blank.expectedAnswer)?.flat();
	if (!answers || !expected || answers.length !== expected.length) return correct;

	let verdict: ReturnType<typeof validateSingleBlank> = correct;
	for (const [i, entry] of answers.entries()) {
		// `acceptDecimal` de la case vaut pour chaque coefficient (attendue exacte, décimal exact juste)
		const entryBlank: InstanceBlank = {
			expectedAnswer: expected[i],
			type: 'math',
			...(blank.acceptDecimal && { acceptDecimal: true })
		};
		const result = validateSingleBlank(entry, entryBlank, entry, instance);
		if (result.status === 'bad_form') return result;
		if (result.status === 'unoptimal_form' && verdict.status === 'correct') verdict = result;
		// Autre verdict (valeur lue autrement qu'en matrice) : celui de la matrice fait foi
	}
	return verdict;
}

/** Case « primitive » ou « solution-ed » (cf. questions/calculus/) */
function isCalculusBlank(blank: InstanceBlank): boolean {
	return blank.answerKind === 'primitive' || blank.answerKind === 'solution-ed';
}

/** Verdict mathématique d'une case « primitive » ou « solution-ed » */
function calculusVerdict(answer: string, blank: InstanceBlank): CalculusVerdict {
	return blank.answerKind === 'primitive'
		? judgePrimitiveAnswer(answer, blank)
		: judgeDifferentialEquationAnswer(answer, blank);
}

/**
 * Case « primitive » ou « solution-ed » : verdict de `questions/calculus/` dans
 * la forme de `validateSingleBlank`. Une réponse juste voit ensuite son écriture
 * jugée comme une case ordinaire comparée à ELLE-MÊME (seules restent les
 * contraintes d'écriture : fraction simplifiable…), comme les coordonnées d'un
 * vecteur colinéaire (cf. vectorCoordinatesForm).
 */
function calculusBlankResult(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback } = calculusVerdict(answer, blank);
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	if (status !== 'correct') return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
	const correct = { isCorrect: true, status: 'correct' as const };
	const form = validateSingleBlank(
		answer,
		{ expectedAnswer: answer, type: 'math' },
		answer,
		instance
	);
	// Autre verdict (réponse lue autrement qu'en expression) : celui du calcul fait foi
	return form.status === 'bad_form' || form.status === 'unoptimal_form' ? form : correct;
}

/**
 * Case « résolution » : verdict de `questions/resolution/` dans la forme de
 * `validateSingleBlank`. Lignes justes et conclusion (`x = valeur`, `x ⩽ valeur`,
 * `x = a ou x = b`) : chaque valeur est ensuite jugée comme une case ordinaire
 * (`x = \frac{12}{3}` : fraction à simplifier, ½).
 */
function resolutionBlankResult(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback, finalValues } = judgeResolutionAnswer(answer, blank);
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	if (status !== 'correct' || finalValues === undefined || finalValues.length === 0) {
		return feedback
			? { isCorrect: false, status: 'incorrect', feedback }
			: { isCorrect: false, status: 'incorrect' };
	}
	// Chaque valeur finale est une case ordinaire : comparée aux valeurs de l'attendue
	// (`x={{s}}` → `{{s}}`, `x=1\text{ ou }x=-2` → `1` et `-2`, dans n'importe quel ordre),
	// avec les réglages de la case (`acceptDecimal`, règles, forme exigée…). `x = 7+5`
	// (calcul non fait), `x = 0,5` sans `acceptDecimal` : `bad_form`
	const {
		answerKind: _kind,
		equation: _equation,
		variable: _variable,
		minLines: _minLines,
		...rest
	} = blank;
	const expectedValues = expectedResolutionValues(blank.expectedAnswer, blank);
	const results = finalValues.map((value) => {
		const verdicts = expectedValues.map((expectedValue) =>
			validateSingleBlank(value, { ...rest, expectedAnswer: expectedValue }, value, instance)
		);
		// La valeur attendue qui lui correspond : juste, sinon mal écrite, sinon la première
		return (
			verdicts.find((verdict) => verdict.isCorrect) ??
			verdicts.find((verdict) => verdict.status !== 'incorrect') ??
			verdicts[0]
		);
	});
	// Le pire verdict : faux ou mal écrit, puis à simplifier (½, `isCorrect` vrai), puis juste
	return (
		results.find((result) => !result.isCorrect) ??
		results.find((result) => result.status === 'unoptimal_form') ??
		results[0]
	);
}

/**
 * Case « droite paramétrique » : verdict de `questions/parametric/` dans la forme de
 * `validateSingleBlank`. Seule la droite est jugée, jamais l'écriture (décision de
 * David, 2026-11-28) : pas de forme à juger ensuite.
 */
function parametricLineBlankResult(
	answer: string,
	blank: InstanceBlank
): ReturnType<typeof validateSingleBlank> {
	const { status, feedback } = judgeParametricLineAnswer(answer, blank.expectedAnswer);
	if (status === 'correct') return { isCorrect: true, status: 'correct' };
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	return feedback
		? { isCorrect: false, status: 'incorrect', feedback }
		: { isCorrect: false, status: 'incorrect' };
}

/**
 * Case « figure » : verdict de `questions/construction/` dans la forme de
 * `validateSingleBlank`. Positions des points lues dans le registre (inscrit
 * par l'écran de l'élève et la correction serveur) ; sans lui, une erreur.
 */
function constructionBlankResult(
	answer: string,
	construction: NonNullable<InstanceBlank['construction']>
): ReturnType<typeof validateSingleBlank> {
	const points = constructionPositions(construction.source);
	const { status, feedback } = judgeConstruction(
		construction.checks,
		points,
		answer,
		constructionShapes(construction.source),
		constructionExpected(construction.source),
		construction.source
	);
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	// Épure juste mais trop longue : juste, avec son message
	if (status === 'correct')
		return { isCorrect: true, status: 'correct', ...(feedback && { feedback }) };
	return feedback ? { isCorrect: false, feedback } : { isCorrect: false };
}

/**
 * Case « choix » (bloc ```choix) : barème `statusFromChoices` (1 / ½ / 0, celui de l'ancien QCM),
 * réponse en indices d'ORIGINE (« 0;2 »). Bons choix seulement, pas tous : ½
 * (`unoptimal_form`, case acceptée ; la question n'est pas juste pour autant,
 * cf. `aggregateOrderedBlanks`). Réponse illisible : fausse.
 */
function choiceBlankResult(
	answer: string,
	blank: InstanceBlank & { choice: NonNullable<InstanceBlank['choice']> }
): ReturnType<typeof validateSingleBlank> {
	const correct = correctChoiceIndexesOf(blank);
	const letters = correct
		.map((index) => displayedChoiceLetter(blank, index))
		.sort()
		.join(', ');
	// Lettres AFFICHÉES : celles que l'élève voit
	const wrong = {
		isCorrect: false,
		feedback: blank.choice.multiple
			? `Les choix corrects sont: ${letters}`
			: `Le choix correct est: ${letters}`
	};
	const selected = parseChoiceAnswer(answer, blank.choice.choices.length);
	if (selected === null) return wrong;
	const status = statusFromChoices(selected, correct);
	if (status === 'empty') return { isCorrect: false, status: 'empty' };
	if (status === 'correct') return { isCorrect: true, status: 'correct' };
	if (status === 'unoptimal_form') {
		return { isCorrect: true, status: 'unoptimal_form', feedback: MISSING_CHOICES_FEEDBACK };
	}
	return wrong;
}

/**
 * Case à bouton « impossible » (`impossibleLabel`), jugée AVANT toute lecture mathématique :
 * bouton ET tirage sans réponse → juste ; l'un sans l'autre → faux (ni message de forme ni
 * « trop complexe ») ; ni l'un ni l'autre → `undefined`, la chaîne habituelle juge.
 * L'attendue `impossible` n'atteint ainsi jamais le parseur.
 */
function impossibleVerdict(
	userAnswer: string,
	userAnswerLatex: string | undefined,
	blank: InstanceBlank
): boolean | undefined {
	const label = blank.impossibleLabel;
	if (label === undefined) return undefined;
	const pressed = isImpossibleAnswer(userAnswer) || isImpossibleAnswer(userAnswerLatex);
	const expected = isImpossibleExpected(blank.expectedAnswer);
	if (!pressed && !expected) return undefined;
	return pressed && expected;
}

/** Garde Q58 sur la réponse ET sur son LaTeX (celui qui juge la forme) */
function isBlankAnswerTooComplex(answer: string, latex: string | undefined): boolean {
	return isAnswerTooComplex(answer) || (latex !== undefined && isAnswerTooComplex(latex));
}

/**
 * Nombre SEUL mal écrit : séparateur décimal sans chiffre après (`58,`, `58{,}`) ou sans
 * chiffre avant (`,5`). Rend le nombre RELU (`58`, `0.5`), null pour toute autre saisie.
 * Lecture seulement : l'appelant refuse toujours la saisie (forme ou valeur).
 */
function malformedBareNumber(answer: string): string | null {
	const cleaned = answer
		.replace(/\{,\}/g, ',')
		.replace(/\\[,;: ]/g, ' ')
		.trim();
	if (!MALFORMED_BARE_NUMBER.test(cleaned)) return null;
	return cleaned
		.replace(/\s/g, '')
		.replace(',', '.')
		.replace(/\.$/, '')
		.replace(/^([+-]?)\./, (_, sign: string) => `${sign}0.`);
}

/**
 * Message à l'élève si la réponse est refusée par le parseur pour un nombre collé derrière
 * un facteur (`(n+2)4^n`, `x2` : règle du 2026-10-08), `undefined` pour toute autre saisie.
 * Lecture seulement : le verdict (faux) ne change pas.
 */
function numberAfterFactorRefusal(answer: string, instance: QuestionInstance): string | undefined {
	const num = numberAfterFactorOf(answer, instance);
	if (num === null) return undefined;
	// `12 500`, `1 2` : une espace entre deux nombres n'est pas un facteur suivi d'un
	// nombre ; sans ses espaces, la saisie doit être refusée pour la même raison
	const withoutSpaces = answer.replace(/\\[,;: ]|\s/g, '');
	if (numberAfterFactorOf(withoutSpaces, instance) === null) return undefined;
	return numberAfterFactorFeedback(num.replace('.', ','));
}

/** Nombre mis en cause par le refus « nombre après un facteur » du parseur, sinon `null` */
function numberAfterFactorOf(answer: string, instance: QuestionInstance): string | null {
	// Virgule nue décimale (`x0,5`), comme pour le juge de valeur
	const latex = expectsSeparatorComma(answer) ? answer : bareDecimalCommaToPoint(answer);
	const { errors } = parseLatexSafe(latex, readingOf(instance));
	for (const error of errors) {
		const num = error.code === 'MISSING_OPERATOR' ? numberAfterFactorIn(error.message) : null;
		if (num !== null) return num;
	}
	return null;
}

/** Case de formule nue : ni unité, ni figure, ni réponse écrite par un composant */
function isBareFormulaBlank(blank: InstanceBlank): boolean {
	return blank.type === 'math' && !blank.unit && !blank.construction && !blank.construire;
}

/**
 * Jugement d'une case. Un nombre seul mal écrit (`58,`, `,5`) dans une case sans unité,
 * refusé par la chaîne, est relu : valeur relue juste → mauvaise forme et message de
 * forme (même règle que devant une unité, `numberWritingAtFault`) ; sinon le refus reste.
 */
function validateSingleBlank(
	userAnswer: string,
	blank: InstanceBlank,
	userAnswerLatex: string | undefined,
	instance: QuestionInstance
): SingleBlankVerdict {
	// Opération à placer (outil 119) : une valeur qui porte des décalages (`1332@0;-2`) est
	// fausse, sans remarque ni relecture (la lire comme une formule inventerait un message)
	if (blank.operation && placementVerdict(userAnswer) !== null) return { isCorrect: false };
	const rereadable = isBareFormulaBlank(blank);
	const repaired = rereadable ? malformedBareNumber(userAnswer) : null;
	let verdict: SingleBlankVerdict;
	try {
		verdict = judgeSingleBlank(userAnswer, blank, userAnswerLatex, instance);
	} catch (thrown) {
		// Nombre seul mal écrit que la chaîne ne sait pas lire → un refus, relu comme les
		// autres ; toute autre exception (erreur de modèle) reste visible
		if (repaired === null) throw thrown;
		verdict = { isCorrect: false };
	}
	if (verdict.isCorrect || verdict.status === 'bad_form' || verdict.status === 'empty') {
		return verdict;
	}
	if (repaired === null) {
		// Faux sans un mot : si l'écriture est refusée pour un nombre collé derrière un
		// facteur, le dire (écart E76)
		if (!rereadable || verdict.status !== undefined || verdict.feedback !== undefined) {
			return verdict;
		}
		const feedback = numberAfterFactorRefusal(userAnswerLatex || userAnswer, instance);
		return feedback === undefined ? verdict : { ...verdict, feedback };
	}
	const reread = judgeSingleBlank(repaired, blank, repaired, instance);
	if (!reread.isCorrect) return verdict;
	const feedback = CONSTRAINT_FEEDBACK['form'].single;
	return {
		isCorrect: false,
		status: 'bad_form',
		feedback,
		constraintViolations: [{ constraint: 'form', severity: 'error', feedback }]
	};
}

interface SingleBlankVerdict {
	isCorrect: boolean;
	status?: ValidationStatus;
	feedback?: string;
	constraintViolations?: NonNullable<ValidationResult['constraintViolations']>;
}

/**
 * Full per-blank pipeline: validationRules -> inferred mode -> requiredForm -> constraints.
 */
function judgeSingleBlank(
	userAnswer: string,
	blank: InstanceBlank,
	userAnswerLatex: string | undefined,
	instance: QuestionInstance
): SingleBlankVerdict {
	// 0. Empty answer — skip all checks
	if (!userAnswer.trim()) {
		return { isCorrect: false, status: 'empty' };
	}

	// Bouton « impossible » ou tirage sans réponse : jugé sans rien lire
	const impossible = impossibleVerdict(userAnswer, userAnswerLatex, blank);
	if (impossible !== undefined) {
		return impossible ? { isCorrect: true, status: 'correct' } : { isCorrect: false };
	}

	// Case « figure » (bloc ```figure-a-completer) : chaîne à part, cf. questions/construction/
	if (blank.construction) {
		return constructionBlankResult(userAnswer, blank.construction);
	}

	// Droite à représenter : borne(s), côté et crochets, sans règle ni forme
	if (isLineToRepresentBlank(blank)) {
		return isRepresentedIntervalCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Opération à placer (outil 119) : un nombre mal placé, ou bien placés sans résultat. Pas
	// de remarque : la grille dit « Ce nombre est mal placé » et le corrigé « (nombre mal placé) »
	// (déjà écartée par `validateSingleBlank` ; gardée pour les autres appelants)
	if (blank.operation && placementVerdict(userAnswer) !== null) return { isCorrect: false };

	// Horloge à placer : les deux aiguilles de l'élève, petite aiguille jugée sur son secteur
	if (blank.construire === 'horloge') {
		return isPlacedTimeCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Repère : les coordonnées exactes du nœud posé, ou deux points distincts de la droite à tracer
	if (blank.construire === 'courbe') {
		return isCourbeAnswerCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Programme tortue : son tracé contre celui de l'attendu ; un programme qui ne se lit pas ou
	// ne s'arrête pas dit pourquoi
	if (blank.construire === 'tortue') {
		const verdict = tortueAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Robot à produire : le code rejoué sur la scène ; faux, il dit pourquoi (sortie, case
	// grise, arrivée manquée, instruction inconnue)
	if (blank.construire === 'robot') {
		const verdict = robotAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Labyrinthe : faux, le chemin dit pourquoi (entrée, case sautée, intrus, sortie manquée)
	if (blank.construire === 'labyrinthe') {
		const verdict = labyrintheAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Grille à rayer : faux, le message dit quelles lignes ou colonnes ne donnent pas leur total
	if (blank.construire === 'rayer') {
		const verdict = rayerAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Grille à traverser : faux, le message dit où le chemin casse (contrôle, sortie, valeur)
	if (blank.construire === 'traverser') {
		const verdict = traverserAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Motif à continuer : faux, le message dit ce qui manque, ce qui est en trop, ou la forme
	if (blank.construire === 'motif') {
		const verdict = motifAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Formule de tableur : faux, le message dit sur quelle grille elle ne donne pas la valeur juste
	if (blank.construire === 'tableur') {
		const verdict = tableurAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Grille yohaku : faux, le message dit quelles lignes ou colonnes ne donnent pas leur total
	if (blank.construire === 'yohaku') {
		const verdict = yohakuAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Échiquier : faux, le message dit quels en-têtes manquent ou ne servent pas, ou quelles cases
	if (blank.construire === 'echiquier') {
		const verdict = echiquierAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Programme de calcul : ses affichages sur chaque essai contre ceux de l'attendu ; un
	// programme illisible, muet ou en erreur sur un essai dit pourquoi
	if (blank.construire === 'calcul') {
		const verdict = calculAnswerVerdict(userAnswer, blank.expectedAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Programme Python : le verdict rangé dans la valeur par la case, qui a fait tourner le
	// programme dans le navigateur avant la validation ; sans verdict (temps écoulé) : faux
	if (blank.construire === 'python') {
		const verdict = pythonAnswerVerdict(userAnswer);
		if (verdict.juste) return { isCorrect: true, status: 'correct' };
		return verdict.message ? { isCorrect: false, feedback: verdict.message } : { isCorrect: false };
	}

	// Point du cercle trigonométrique : le même cran, modulo 2π
	if (blank.construire === 'trig') {
		return isPlacedAngleCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Figure à colorier : le nombre de parts coloriées, quelles qu'elles soient
	if (blank.construire === 'partage') {
		return isColoringCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Assemblage de cubes : la vue à une translation près, ou les mêmes vues
	if (blank.construire === 'cubes') {
		return isCubesAnswerCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Patron : mêmes faces, ou toute pose qui se plie en cube
	if (blank.construire === 'patron') {
		return isPatronAnswerCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Vecteur sur un solide : l'un des couples de points justes
	if (blank.construire === 'solide') {
		return isSolideAnswerCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Étiquettes à ranger, éléments à associer, texte à trous : l'étiquette posée (sa position
	// affichée), jamais sa valeur
	if (
		blank.construire === 'ranger' ||
		blank.construire === 'associer' ||
		blank.construire === 'trous'
	) {
		return userAnswer.trim() === blank.expectedAnswer
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Signe ou marque d'un tableau de signes : le même jeton (`0` vaut `z`)
	if (isSignTableCell(blank)) {
		return isSignCellCorrect(userAnswer, blank.expectedAnswer)
			? { isCorrect: true, status: 'correct' }
			: { isCorrect: false };
	}

	// Limite infinie d'un tableau de variations : le même infini, signe compris (∞ seul : faux)
	const infinite = infiniteCellVerdict(blank, userAnswerLatex || userAnswer);
	if (infinite !== null) {
		return infinite ? { isCorrect: true, status: 'correct' } : { isCorrect: false };
	}

	// Case « choix » (bloc ```choix) : indices cochés, barème du QCM
	if (isChoiceBlank(blank)) {
		return choiceBlankResult(userAnswer, blank);
	}

	// Ensemble en notation intervalle (inéquation) : chaîne à part, cf. interval-answer.ts
	if (blank.answerKind === 'intervalles') {
		return intervalBlankResult(userAnswerLatex || userAnswer, blank, instance);
	}

	// Résolution ligne par ligne : chaîne à part, cf. resolution/resolution-answer.ts.
	// Avant la garde de complexité : plusieurs lignes dépassent vite la longueur d'UNE
	// réponse ; le juge mesure chaque ligne
	if (blank.answerKind === 'resolution') {
		return resolutionBlankResult(userAnswerLatex || userAnswer, blank, instance);
	}

	// Droite paramétrique : chaîne à part, cf. parametric/parametric-line-answer.ts. Avant la
	// garde de complexité, comme la résolution : le juge mesure chaque ligne
	if (blank.answerKind === 'droite-parametrique') {
		return parametricLineBlankResult(userAnswerLatex || userAnswer, blank);
	}

	// Réponse hostile ou démesurée : fausse AVANT toute lecture (garde Q58, cf.
	// answer-complexity.ts). Le LaTeX sert aussi à juger la forme : il est mesuré.
	if (isBlankAnswerTooComplex(userAnswer, userAnswerLatex)) {
		return { isCorrect: false, feedback: ANSWER_TOO_COMPLEX_FEEDBACK };
	}

	// Égalité de rapports de longueurs (Thalès) : chaîne à part, cf. questions/ratio-equality.ts
	if (isRatioEqualityBlank(blank, instance)) {
		return ratioEqualityBlankResult(userAnswerLatex || userAnswer, blank);
	}

	// Équation de droite ou de cercle : chaîne à part, cf. equations/equation-answer.ts
	if (blank.answerKind === 'equation') {
		return equationBlankResult(userAnswerLatex || userAnswer, blank);
	}

	// Vecteur dans une case : chaîne à part, cf. vectors/vector-answer.ts
	if (blank.answerKind === 'vecteur') {
		return vectorBlankResult(userAnswerLatex || userAnswer, blank, instance);
	}

	// Matrice dans une case : chaîne à part, cf. matrices/matrix-answer.ts
	if (blank.answerKind === 'matrice') {
		return matrixBlankResult(userAnswerLatex || userAnswer, blank, instance);
	}

	// Primitive, solution d'équation différentielle : chaîne à part, cf. questions/calculus/
	if (isCalculusBlank(blank)) {
		return calculusBlankResult(userAnswerLatex || userAnswer, blank, instance);
	}

	// 1. Validation rules (pre-condition)
	if (blank.validationRules && blank.validationRules.length > 0) {
		const ruleResult = evaluateValidationRules(blank.validationRules, userAnswer, instance);
		if (ruleResult) {
			// rulesSuffice : la règle EST le verdict ; son message générique (« 5 n'est
			// pas un diviseur de 12 ») répéterait la consigne → retour ordinaire d'une
			// réponse fausse. Seule la description écrite par l'auteur est montrée.
			if (rulesDecide(blank)) {
				return ruleResult.authoredFeedback
					? { isCorrect: false, feedback: ruleResult.authoredFeedback }
					: { isCorrect: false };
			}
			return { isCorrect: false, feedback: ruleResult.feedback };
		}
	}

	// 2. Inferred mode (value correctness)
	let isCorrect: boolean;
	// Durée composée juste mais mal écrite (« 2 h 75 min », « 2 h 15 mn ») : jugée à l'étape 4
	let durationFormIssue: DurationFormIssue | undefined;
	// Juste à un multiple non nul de 2π près (`angleModulo`) : la forme de l'attendue
	// n'est pas un modèle, seule l'écriture de la réponse est jugée
	let angleShifted = false;

	if (rulesDecide(blank)) {
		// Plusieurs bonnes réponses : les règles, déjà passées, suffisent.
		isCorrect = true;
	} else if (blank.type === 'text') {
		isCorrect = isTextBlankMatch(userAnswer, blank);
	} else if (blank.unit?.expected) {
		const result = validateQuantityAnswer(
			userAnswer,
			blank.expectedAnswer,
			blank.precision,
			blank.unit.required
		);
		// L'unité, l'écriture d'une durée composée ou l'arrondi est en cause :
		// l'élève doit lire pourquoi (message figé, cf. units/feedback,
		// units/composite-duration et questions/rounding)
		// Trop de chiffres mais bon arrondi : mauvaise forme (cf. questions/rounding)
		if (!result.isCorrect && result.onlyRoundingMissing && result.feedback) {
			return roundingBadForm(result.feedback);
		}
		// Nombre mal écrit devant l'unité (`36, mm`, `36{,}\mathrm{mm}`, `,036 m`), valeur
		// relue juste : mauvaise forme (une valeur fausse arrive ici `incorrect`, sans ce drapeau)
		if (!result.isCorrect && result.numberWritingAtFault) {
			const feedback = CONSTRAINT_FEEDBACK['form'].single;
			return {
				isCorrect: false,
				status: 'bad_form',
				feedback,
				constraintViolations: [{ constraint: 'form', severity: 'error', feedback }]
			};
		}
		if (
			!result.isCorrect &&
			(result.unitAtFault || result.durationWritingAtFault || result.roundingAtFault) &&
			result.feedback
		) {
			return { isCorrect: false, feedback: result.feedback };
		}
		isCorrect = result.isCorrect;
		durationFormIssue = result.durationFormIssue;
	} else if (blank.precision) {
		const { result, roundingAtFault, onlyRoundingMissing } = numericalVerdict(
			userAnswer,
			blank.expectedAnswer,
			blank.precision,
			userAnswerLatex || userAnswer
		);
		// Trop de chiffres mais bon arrondi : mauvaise forme (cf. questions/rounding)
		if (onlyRoundingMissing && result.feedback) {
			return roundingBadForm(result.feedback);
		}
		// Trop de décimales / de chiffres significatifs : l'élève doit lire pourquoi
		if (roundingAtFault && result.feedback) {
			return { isCorrect: false, feedback: result.feedback };
		}
		isCorrect = result.isCorrect;
	} else {
		isCorrect = isAnswerMatch(userAnswer, blank.expectedAnswer, instance);
		// Argument « à 2π près » : juste en valeur, écriture jugée seule (étape 4)
		if (!isCorrect && isAngleModuloMatch(userAnswer, blank, instance)) {
			isCorrect = true;
			angleShifted = true;
		}
	}

	if (!isCorrect) {
		// Pourcentage attendu, symbole oublié (`20` pour `20 %`) : faux, mais on dit pourquoi
		if (percentSignForgotten(blank, userAnswerLatex || userAnswer)) {
			return { isCorrect: false, feedback: FORGOTTEN_PERCENT_SIGN };
		}
		return { isCorrect: false };
	}

	// Case à construire ou à placer (`construire:`, `placer:`) : la valeur est écrite
	// par le composant (`4635`), jamais tapée ; sa forme n'est pas jugée (espaces dès
	// 4 chiffres compris, outils-manquants n° 15)
	if (blank.construire) return { isCorrect: true, status: 'correct' };

	// 3. Required form check (per-blank)
	const formJudgement =
		blank.requiredForm && userAnswerLatex
			? judgeRequiredForm(userAnswerLatex, blank.requiredForm, { ...readingOf(instance) })
			: { verdict: 'ok' as const };
	const formVerdict = formJudgement.verdict;
	if (blank.requiredForm && formVerdict === 'violated') {
		const feedback = formJudgement.feedback ?? REQUIRED_FORM_FEEDBACK.pattern;
		return {
			isCorrect: false,
			status: 'bad_form',
			feedback,
			constraintViolations: [{ constraint: 'form', severity: 'error', feedback }]
		};
	}

	// 4. Form check (mode-aware) + cosmetic violations.
	//
	// The form a blank must satisfy depends on its mode:
	//   - text       → no form constraint at all (value already validated step 2)
	//   - requiredForm → form already checked at step 3; here we only surface
	//                    cosmetic violations (e.g. (2)×3 with brackets:'strict')
	//   - unit       → numeric part must be a simple number; the unit (conversion
	//                  + required symbol) is already handled at step 2 by
	//                  validateQuantityAnswer. We never feed \unit{} to checkForm.
	//   - precision / rulesSuffice → the answer must be a simple (possibly negative) number
	//   - exact      → compare normalised form against the expected answer
	//
	// Use userAnswer as fallback when userAnswerLatex is empty (e.g., prefilled
	// blanks where MathLive never fired an input event).
	const constraints = instance.options?.constraints ?? {};
	const effectiveLatex = userAnswerLatex || userAnswer;
	// Fonctions déclarées par le modèle (`P'(2)`) : la forme se relit avec elles
	const reading = readingOf(instance);

	// text: no form check — value was already validated at step 2.
	if (blank.type === 'text') {
		return { isCorrect: true, status: 'correct' };
	}

	const severities = buildConstraintSeverities(constraints);
	const formOptions = formOptionsOf(constraints, reading);

	// requiredForm: form handled at step 3 → only cosmetic violations here.
	if (blank.requiredForm) {
		const cosmetic = requiredFormCosmetics(
			effectiveLatex,
			blank.requiredForm,
			constraints,
			reading
		);
		const { status, violations } =
			formVerdict === 'acceptable'
				? withAcceptableForm(cosmetic.status, cosmetic.violations, formJudgement.feedback)
				: cosmetic;
		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// unit: numeric part must be a simple number; cosmetic checks on numeric part.
	if (blank.unit?.expected) {
		// Saisie MathLive (`5\operatorname{\mathrm{km}}`…) ramenée à `valeur\unit{…}`
		// avant d'isoler la partie numérique, comme à l'étape 2.
		// Partie numérique telle que tapée (`2{,}5`, `12\\,500`) : la forme normalisée
		// (`2,5`, `12500`) serait refusée ou jugée mal espacée par le contrôle de forme.
		// Un calcul (`2\times3\,m`) y arrive sans ses unités (`2\times3`) : refusé comme
		// dans une case sans unité (PR 2 bis de correction-cases-unite)
		const numericLatex =
			studentValueLatex(effectiveLatex) ??
			extractNumericLatexPart(normalizeStudentQuantity(effectiveLatex));
		// Zéros finaux utiles : arrondi demandé, ou centimes d'une somme en euros
		// (cf. questions/meaningful-zeros)
		const roundingZeros = roundingZerosOf(numericLatex, blank.precision);
		const meaningfulTrailingZeros =
			roundingZeros.trailingZerosMeaningful ||
			centsZerosMeaningful(
				numericLatex,
				extractUnitFromLatex(normalizeStudentQuantity(effectiveLatex))
			);
		const raw = cosmeticViolations(numericLatex, severities, {
			...formOptions,
			...(meaningfulTrailingZeros && { meaningfulTrailingZeros: true })
		});
		const cosmetic = withMissingRoundingZeros(mapCosmeticViolations(raw, false), roundingZeros);
		const { status, violations } = durationFormIssue
			? withDurationFormIssue(cosmetic.status, cosmetic.violations, durationFormIssue)
			: cosmetic;

		// Nombre, fraction de nombres ou notation scientifique (cf. isQuantityValueLatex)
		if (!isQuantityValueLatex(numericLatex)) {
			const feedback = CONSTRAINT_FEEDBACK['form'].single;
			return {
				isCorrect: false,
				status: 'bad_form',
				feedback,
				constraintViolations: [{ constraint: 'form', severity: 'error', feedback }, ...violations]
			};
		}

		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// precision: the answer must be a simple (possibly negative) number.
	// rulesSuffice : même exigence — `expectedAnswer` n'est qu'un exemple, il
	// ne peut pas servir de modèle au contrôle « exact » ci-dessous, qui exige
	// l'identité (3 contre 2 y serait jugé de mauvaise forme).
	// Fraction admise en rulesSuffice seulement (cf. allowsNumberFraction).
	if (blank.precision || rulesDecide(blank)) {
		const { status, violations } = checkSimpleNumberForm(
			effectiveLatex,
			constraints,
			reading,
			allowsNumberFraction(blank),
			blank.precision
		);
		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// acceptCombinatorialNotation : `\binom{32}{5}`, `6!`, `\frac{10!}{7!}` (valeur déjà
	// vérifiée à l'étape 2) sont justes ; sans l'option, jugés comme `10\times9\times8`
	// par le contrôle « exact » ci-dessous (calcul non effectué).
	if (blank.acceptCombinatorialNotation === true && isCombinatorialNotationLatex(effectiveLatex)) {
		return { isCorrect: true, status: 'correct', constraintViolations: [] };
	}

	// acceptDecimal : un décimal exact (valeur déjà vérifiée à l'étape 2) n'a pas à
	// reproduire l'écriture attendue (`0{,}5` pour `\frac{1}{2}`) ; seules restent
	// les contraintes cosmétiques d'un nombre simple (zéros inutiles, espaces).
	if (acceptsExactDecimal(blank, effectiveLatex)) {
		const { status, violations } = checkSimpleNumberForm(effectiveLatex, constraints, reading);
		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// acceptPercent : le pourcentage d'un nombre simple (valeur déjà vérifiée à l'étape 2)
	// est juste ; seules restent les contraintes cosmétiques du nombre (zéros inutiles).
	const percentNumber = percentOfSimpleNumber(blank, effectiveLatex);
	if (percentNumber !== null) {
		const { status, violations } = checkSimpleNumberForm(percentNumber, constraints, reading);
		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// acceptDecimal, complexe en décimaux : seules restent les contraintes cosmétiques
	if (acceptsExactDecimalComplex(blank, effectiveLatex)) {
		const { status, violations } = mapCosmeticViolations(
			cosmeticViolations(effectiveLatex, severities, formOptions),
			false
		);
		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// angleModulo : réponse juste à 2kπ près (k ≠ 0). Un calcul laissé en somme
	// (`\frac{\pi}{4}+2\pi`) est de mauvaise forme ; sinon seules les contraintes
	// d'écriture comptent (`-\frac{14\pi}{8}` : fraction à simplifier).
	if (angleShifted) {
		const { status, violations } = angleWritingForm(effectiveLatex, constraints, reading);
		return {
			isCorrect: status !== 'bad_form',
			status,
			feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
			constraintViolations: violations
		};
	}

	// exact: compare normalised form against expected answer (unchanged).
	const { status, violations } = applyConstraints(
		[userAnswer],
		[effectiveLatex],
		[blank.expectedAnswer],
		constraints,
		reading,
		instance.options?.answerAssumptions
	);

	return {
		isCorrect: status !== 'bad_form',
		status,
		feedback: status !== 'correct' ? violations[0]?.feedback : undefined,
		constraintViolations: violations
	};
}

/**
 * Arrondi demandé non fait, réponse arrondie juste (1,136 pour « au centième »
 * de 1,136) : mauvaise forme, violation `rounding` (décision de David, 2026-10-03).
 */
function roundingBadForm(feedback: string): {
	isCorrect: false;
	status: 'bad_form';
	feedback: string;
	constraintViolations: NonNullable<ValidationResult['constraintViolations']>;
} {
	return {
		isCorrect: false,
		status: 'bad_form',
		feedback,
		constraintViolations: [{ constraint: 'rounding', severity: 'error', feedback }]
	};
}

/** Une case où un « x = » recopié devant la valeur est ignoré (cf. answer-variable-prefix) */
function acceptsVariablePrefix(blank: InstanceBlank): boolean {
	return (
		blank.type !== 'text' &&
		blank.type !== 'choice' &&
		blank.answerKind === undefined &&
		expectsValue(blank.expectedAnswer)
	);
}

/**
 * Une case où un « ° » recopié derrière la valeur est ignoré (cf.
 * answer-degree-suffix) : comme le préfixe, mais jamais pour une case à unité,
 * qui garde le traitement des unités (° y est une unité).
 */
function acceptsDegreeSuffix(blank: InstanceBlank): boolean {
	return (
		acceptsVariablePrefix(blank) &&
		!blank.unit?.expected &&
		expectsUnitlessValue(blank.expectedAnswer)
	);
}

/**
 * Réponses (et leur LaTeX) passées par `transform` dans les cases qui l'admettent.
 * Case par case en mode positionnel ; en `orderIndependent`, seulement si TOUTES
 * les cases l'admettent (la case d'une réponse n'est pas encore connue).
 */
function transformAcceptedAnswers(
	userAnswers: string[],
	instance: QuestionInstance,
	userAnswersLatex: string[] | undefined,
	accepts: (blank: InstanceBlank) => boolean,
	transform: (answer: string, expected: string) => string
): { answers: string[]; latex: string[] | undefined } {
	const blanks = instance.blanks ?? [];
	// Ordre libre : la case d'une réponse n'est pas connue → toutes doivent l'admettre
	const orderFree = instance.options?.orderIndependent === true;
	const allAccept = blanks.every(accepts);
	const strip = (answer: string, i: number): string => {
		const blank = blanks[i];
		const accepted = orderFree ? allAccept : blank !== undefined && accepts(blank);
		return accepted && blank ? transform(answer, blank.expectedAnswer) : answer;
	};
	return {
		answers: userAnswers.map(strip),
		latex: userAnswersLatex?.map(strip)
	};
}

/** Réponses sans « variable = » recopié en tête ni « ° » recopié en fin */
function withoutCopiedDecorations(
	userAnswers: string[],
	instance: QuestionInstance,
	userAnswersLatex: string[] | undefined
): { answers: string[]; latex: string[] | undefined } {
	const prefixFree = transformAcceptedAnswers(
		userAnswers,
		instance,
		userAnswersLatex,
		acceptsVariablePrefix,
		withoutVariablePrefix
	);
	return transformAcceptedAnswers(
		prefixFree.answers,
		instance,
		prefixFree.latex,
		acceptsDegreeSuffix,
		withoutDegreeSuffix
	);
}

/**
 * Validate fill-in-blanks answers using per-blank pipeline
 */
export function validateBlanks(
	allUserAnswers: string[],
	fullInstance: QuestionInstance,
	allUserAnswersLatex?: string[]
): ValidationResult {
	if (allUserAnswers.length !== fullInstance.blanks!.length) {
		return { isCorrect: false, message: 'Nombre de réponses incorrect' };
	}
	// Figures de travail retirées AVANT toute règle : jamais notées (cf. graded-part.ts) ;
	// réponses de TOUTES les cases gardées pour `case1`, `case2`… (numéros du modèle)
	const part = gradedPart(
		withBlankAnswers(fullInstance, allUserAnswers, allUserAnswersLatex),
		allUserAnswers,
		allUserAnswersLatex
	);
	const result = validateGradedBlanks(part.values, part.instance, part.latex);
	return result.blankFeedback
		? { ...result, blankFeedback: part.spread(result.blankFeedback, undefined) }
		: result;
}

/** `validateBlanks` sur les seules cases notées */
function validateGradedBlanks(
	rawUserAnswers: string[],
	instance: QuestionInstance,
	rawUserAnswersLatex?: string[]
): ValidationResult {
	const blanks = instance.blanks!;

	// « x = » recopié devant la valeur, « ° » recopié derrière : ignorés (2026-10-02)
	const { answers: userAnswers, latex: userAnswersLatex } = withoutCopiedDecorations(
		rawUserAnswers,
		instance,
		rawUserAnswersLatex
	);

	if (instance.options?.orderIndependent) {
		return validateBlanksOrderIndependent(userAnswers, instance, userAnswersLatex);
	}

	// Escalier à construire : toutes ses cases jugées sur la chaîne de sa dernière case
	const judged = staircaseChains(
		userAnswers,
		blanks.map((b) => b.expectedAnswer)
	);
	return aggregateOrderedBlanks(
		blanks.map((blank, i) =>
			validateSingleBlank(judged[i], blank, userAnswersLatex?.[i], instance)
		),
		blanks
	);
}

type SingleBlankResult = ReturnType<typeof validateSingleBlank>;

/**
 * Verdict global d'une question à cases ordonnées, depuis le verdict de chaque case.
 * `cases` : les cases de l'instance (repère une case « figure »).
 */
function aggregateOrderedBlanks(
	results: readonly SingleBlankResult[],
	cases: readonly InstanceBlank[]
): ValidationResult {
	// Seul le nombre de cases sert ici
	const blanks = results;
	// Ordered: per-blank pipeline
	let worstStatus: ValidationStatus | undefined;
	const allViolations: NonNullable<ValidationResult['constraintViolations']> = [];
	const incorrectIndexes: number[] = [];
	// Message propre au trou unique, s'il en a un (unité en cause, règle de validation…)
	let singleBlankFeedback: string | undefined;
	// Message propre à chaque trou incorrect (index = index du trou), affiché près du trou
	const blankFeedback: (string | undefined)[] = new Array(blanks.length).fill(undefined);
	let hasConstraintResults = false;
	let emptyCount = 0;
	let anyIncorrectValue = false;

	for (let i = 0; i < results.length; i++) {
		const result = results[i];

		if (result.status === 'empty') {
			emptyCount++;
		}

		if (!result.isCorrect) {
			incorrectIndexes.push(i + 1);
			if (blanks.length === 1) singleBlankFeedback = result.feedback;
			blankFeedback[i] = result.feedback;
			// Case fausse (valeur) : sans statut propre, le statut global restait celui
			// des cases justes (« correct ») alors que isCorrect valait false
			if (result.status === undefined) anyIncorrectValue = true;
		}

		// Aggregate worst status (priority: bad_form > unoptimal_form > correct)
		// Skip 'empty' — handled separately below
		if (result.status !== undefined && result.status !== 'empty') {
			if (worstStatus === undefined) {
				worstStatus = result.status;
			} else if (result.status === 'bad_form') {
				worstStatus = 'bad_form';
			} else if (result.status === 'unoptimal_form' && worstStatus !== 'bad_form') {
				worstStatus = 'unoptimal_form';
			}
		}

		if (result.constraintViolations) {
			hasConstraintResults = true;
			allViolations.push(...result.constraintViolations);
		}
	}

	// All blanks empty → early return
	if (emptyCount === blanks.length) {
		return { isCorrect: false, status: 'empty', feedback: "Tu n'as rien répondu." };
	}

	// Some blanks empty among multiple: apply old system's ratio logic
	if (emptyCount > 0) {
		if (emptyCount <= blanks.length / 2) {
			// ≤ half empty → unoptimal_form (unless already worse)
			if (worstStatus !== 'bad_form') {
				worstStatus = 'unoptimal_form';
			}
		}
		// > half empty → stays incorrect via incorrectIndexes
	}

	const allCorrect = incorrectIndexes.length === 0;
	const result: ValidationResult = { isCorrect: allCorrect };
	if (blankFeedback.some((message) => message !== undefined)) {
		result.blankFeedback = blankFeedback;
	}

	// Include constraint results when constraint checking occurred
	if (hasConstraintResults || worstStatus !== undefined) {
		if (worstStatus === 'bad_form') {
			result.isCorrect = false;
		}
		result.status = worstStatus;
		result.constraintViolations = allViolations;
	}
	if (anyIncorrectValue && result.status !== undefined) result.status = 'incorrect';

	// Figure laissée vide (temps écoulé) : 0, pas ½ — « oui » sans vérifier est un pari
	const figureLeftEmpty = cases.some((c, i) => c.construction && results[i]?.status === 'empty');
	if (figureLeftEmpty) {
		result.isCorrect = false;
		result.status = 'incorrect';
	}

	// Case choix cochée en partie (bons choix seulement) : ½ PARTIEL, comme le QCM —
	// la question n'est pas juste (SRS : à revoir) ; son message, s'il n'y en a pas d'autre
	const partialChoice = cases.findIndex(
		(c, i) => c.choice !== undefined && results[i]?.status === 'unoptimal_form'
	);
	if (partialChoice !== -1) {
		result.isCorrect = false;
		if (result.status === undefined || result.status === 'correct') {
			result.status = 'unoptimal_form';
		}
	}

	// Question à figure (CP) : le message du juge passe avant tout autre, jamais de numéros de case
	const hasFigureCase = cases.some((c) => c.construction);
	const figureFeedback = cases
		.map((c, i) => (c.construction ? blankFeedback[i] : undefined))
		.find((message) => message !== undefined);
	if (!allCorrect) {
		if (figureFeedback) {
			result.feedback = figureFeedback;
		} else if (emptyCount > 0 && blanks.length > 1) {
			result.feedback = "Tu n'as pas tout complété.";
		} else if (worstStatus === 'bad_form') {
			result.feedback = feedbackOf('bad_form', allViolations);
		} else if (singleBlankFeedback) {
			result.feedback = singleBlankFeedback;
		} else if (hasFigureCase) {
			result.feedback = undefined;
		} else {
			result.feedback = `Les blancs suivants sont incorrects: ${incorrectIndexes.join(', ')}`;
		}
	} else if (worstStatus === 'unoptimal_form') {
		result.feedback = allViolations[0]?.feedback ?? results[partialChoice]?.feedback;
	} else {
		// Épure juste mais trop longue (chantier `epures-achras`) : « on peut en 4 »
		const epureFeedback = results.find((r, i) => cases[i]?.construction && r.feedback)?.feedback;
		if (epureFeedback) result.feedback = epureFeedback;
	}

	return result;
}

/**
 * Match a single answer against expected (algebraic equivalence or case-insensitive string).
 * L'instance fournit les hypothèses de l'énoncé (ADR 0012), qui restreignent le domaine
 * de comparaison, les fonctions déclarées par le modèle (`P'(2)`) et le sens de `AB`
 * (longueur ou produit), le même pour la réponse et l'attendu.
 */
function isAnswerMatch(userAns: string, correctAns: string, instance: QuestionInstance): boolean {
	// Same UI-protection rationale as validateAlgebraic: bound the equivalence
	// check so a malicious or accidental pathological input cannot freeze the UI.
	const options = {
		timeoutMs: 500,
		assumptions: instance.options?.answerAssumptions,
		...readingOf(instance)
	};
	if (areEquivalent(userAns, correctAns, options)) return true;
	return userAns.trim().toLowerCase() === correctAns.trim().toLowerCase();
}

/**
 * Appariement maximal réponses → cases (chemins augmentants de Kuhn) : exact,
 * et largement assez rapide pour le nombre de cases d'une question.
 *
 * @param accepts - `accepts[a][b]` : la case `b` accepte la réponse `a`
 * @param initial - appariement de départ (même forme que le résultat), complété
 * @returns `matching[a]` = case attribuée à la réponse `a`, `-1` si aucune
 */
function maximumMatching(accepts: boolean[][], blankCount: number, initial?: number[]): number[] {
	const answerOfBlank: number[] = Array.from({ length: blankCount }, () => -1);
	// Appariement de départ : ses réponses restent appariées (un chemin augmentant
	// peut les déplacer, jamais les détacher)
	initial?.forEach((b, a) => {
		if (b !== -1) answerOfBlank[b] = a;
	});

	const tryAssign = (a: number, visited: boolean[]): boolean => {
		for (let b = 0; b < blankCount; b++) {
			if (!accepts[a][b] || visited[b]) continue;
			visited[b] = true;
			// Case libre, ou sa réponse actuelle peut se reloger ailleurs
			if (answerOfBlank[b] === -1 || tryAssign(answerOfBlank[b], visited)) {
				answerOfBlank[b] = a;
				return true;
			}
		}
		return false;
	};

	for (let a = 0; a < accepts.length; a++) {
		if (initial && initial[a] !== -1) continue;
		tryAssign(
			a,
			Array.from({ length: blankCount }, () => false)
		);
	}

	const matching: number[] = Array.from({ length: accepts.length }, () => -1);
	answerOfBlank.forEach((a, b) => {
		if (a !== -1) matching[a] = b;
	});
	return matching;
}

/** Réponse appariée sans être juste telle quelle : ce qui lui manque, et son message */
interface LooseMatch {
	constraint: 'rounding' | 'form';
	feedback: string;
}

/**
 * Réponse acceptée par cette case à un défaut d'écriture près, sinon `undefined` :
 * - trop de chiffres, mais la réponse arrondie redonne l'attendu (cf. questions/rounding) ;
 * - nombre seul mal écrit (`58,`, `,5`) dont la valeur relue est juste (même règle qu'en
 *   ordre fixé, cf. `validateSingleBlank`).
 */
function looseMatchOf(
	answer: string,
	blank: InstanceBlank,
	instance: QuestionInstance
): LooseMatch | undefined {
	const repaired = isBareFormulaBlank(blank) ? malformedBareNumber(answer) : null;
	if (repaired !== null) {
		return validateBlankValue(repaired, blank, instance)
			? { constraint: 'form', feedback: CONSTRAINT_FEEDBACK['form'].single }
			: undefined;
	}
	const feedback = roundingOnlyFeedback(answer, blank, instance);
	return feedback === undefined ? undefined : { constraint: 'rounding', feedback };
}

/**
 * Appariement réponses → cases (`orderIndependent`), en deux temps : d'abord les
 * réponses justes, puis — sans en détacher aucune — celles qui ne sont justes
 * qu'à un défaut d'écriture près (trop de chiffres, nombre mal écrit : `looseMatchOf`).
 * Une réponse exacte passe donc avant une mal écrite pour la même case.
 *
 * @returns `matching[a]` = case de la réponse `a` (`-1` si aucune) ;
 *   `looseMatch[a]` = son défaut d'écriture si elle n'y est juste qu'à ce défaut près
 */
function matchAnswersToBlanks(
	userAnswers: string[],
	instance: QuestionInstance
): { matching: number[]; looseMatch: (LooseMatch | undefined)[] } {
	const blanks = instance.blanks ?? [];
	const accepts = userAnswers.map((answer) =>
		blanks.map((blank) => answer.trim() !== '' && validateBlankValue(answer, blank, instance))
	);
	const exactMatching = maximumMatching(accepts, blanks.length);
	if (exactMatching.every((b, a) => b !== -1 || !userAnswers[a].trim())) {
		return { matching: exactMatching, looseMatch: userAnswers.map(() => undefined) };
	}

	const looseMatches = userAnswers.map((answer, a) =>
		blanks.map((blank, b) =>
			answer.trim() !== '' && !accepts[a][b] ? looseMatchOf(answer, blank, instance) : undefined
		)
	);
	const looseAccepts = accepts.map((row, a) =>
		row.map((ok, b) => ok || looseMatches[a][b] !== undefined)
	);
	const matching = maximumMatching(looseAccepts, blanks.length, exactMatching);
	return {
		matching,
		looseMatch: matching.map((b, a) =>
			b !== -1 && !accepts[a][b] ? looseMatches[a][b] : undefined
		)
	};
}

/**
 * Forme d'une réponse appariée à sa case (`orderIndependent`) : forme exigée,
 * puis contraintes cosmétiques. La valeur est déjà jugée juste.
 */
function matchedAnswerForm(
	userAnswer: string,
	blankLatex: string | undefined,
	blank: InstanceBlank,
	instance: QuestionInstance,
	looseMatch?: LooseMatch
): { status: ValidationStatus; violations: NonNullable<ValidationResult['constraintViolations']> } {
	// Appariée à un défaut d'écriture près (arrondi non fait, nombre mal écrit) : mauvaise
	// forme, violation `rounding` ou `form` (cf. `looseMatchOf`)
	if (looseMatch) {
		return {
			status: 'bad_form',
			violations: [{ ...looseMatch, severity: 'error' }]
		};
	}

	// Case à construire appariée : valeur écrite par le composant, forme jamais jugée
	if (blank.construire) return { status: 'correct', violations: [] };
	// Bouton « impossible » apparié (tirage sans réponse) : rien à lire ni à mettre en forme
	if (impossibleVerdict(userAnswer, blankLatex, blank) === true) {
		return { status: 'correct', violations: [] };
	}

	// Case « intervalles » appariée (valeur déjà juste) : écriture jugée par son propre module,
	// jamais par la comparaison d'expressions (qui la dirait de mauvaise forme)
	if (blank.answerKind === 'intervalles') {
		const result = intervalBlankResult(blankLatex || userAnswer, blank, instance);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}
	// Case « équation » appariée : même jugement que seule (forme exigée, cercle à simplifier)
	if (blank.answerKind === 'equation') {
		const result = equationBlankResult(blankLatex || userAnswer, blank);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}
	// Case « vecteur » appariée : même jugement que seule (écriture des coordonnées)
	if (blank.answerKind === 'vecteur') {
		const result = vectorBlankResult(blankLatex || userAnswer, blank, instance);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}
	// Case « matrice » appariée : même jugement que seule (écriture des coefficients)
	if (blank.answerKind === 'matrice') {
		const result = matrixBlankResult(blankLatex || userAnswer, blank, instance);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}
	// Case « droite paramétrique » appariée : même jugement que seule
	if (blank.answerKind === 'droite-parametrique') {
		const result = parametricLineBlankResult(blankLatex || userAnswer, blank);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}
	// Case « résolution » appariée : même jugement que seule
	if (blank.answerKind === 'resolution') {
		const result = resolutionBlankResult(blankLatex || userAnswer, blank, instance);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}
	// Case « primitive » / « solution-ed » appariée : même jugement que seule
	if (isCalculusBlank(blank)) {
		const result = calculusBlankResult(blankLatex || userAnswer, blank, instance);
		return { status: result.status ?? 'incorrect', violations: result.constraintViolations ?? [] };
	}

	// Égalité de rapports appariée : sa forme est son verdict, jamais l'écriture de l'attendue
	if (isRatioEqualityBlank(blank, instance)) {
		const result = ratioEqualityBlankResult(blankLatex || userAnswer, blank);
		return { status: result.status ?? 'incorrect', violations: [] };
	}

	// Grandeur appariée (valeur déjà juste) : même jugement qu'en mode positionnel
	// (partie numérique + unité), jamais la comparaison à l'écriture de l'attendu
	if (blank.unit?.expected) {
		const result = validateSingleBlank(userAnswer, blank, blankLatex, instance);
		return { status: singleBlankStatus(result), violations: result.constraintViolations ?? [] };
	}

	// Argument juste à 2kπ près (k ≠ 0, `angleModulo`) : même jugement que seule
	if (
		!blank.requiredForm &&
		blankLatex &&
		!isAnswerMatch(userAnswer, blank.expectedAnswer, instance) &&
		isAngleModuloMatch(userAnswer, blank, instance)
	) {
		return angleWritingForm(blankLatex, instance.options?.constraints ?? {}, readingOf(instance));
	}

	let worstStatus: ValidationStatus = 'correct';
	const allViolations: NonNullable<ValidationResult['constraintViolations']> = [];

	if (blank.requiredForm && blankLatex) {
		const { verdict, feedback: formFeedback } = judgeRequiredForm(blankLatex, blank.requiredForm, {
			...readingOf(instance)
		});
		if (verdict === 'violated') {
			const feedback = formFeedback ?? REQUIRED_FORM_FEEDBACK.pattern;
			allViolations.push({ constraint: 'form', severity: 'error', feedback });
			worstStatus = 'bad_form';
		} else if (verdict === 'acceptable') {
			const feedback = formFeedback ?? REQUIRED_FORM_FEEDBACK.acceptable;
			allViolations.push({ constraint: 'form', severity: 'warning', feedback });
			worstStatus = 'unoptimal_form';
		}
	}

	// acceptPercent : seules les contraintes cosmétiques du nombre, comme une case seule
	// Précision et `rulesSuffice` passent avant, comme pour une case seule (`judgeSingleBlank`)
	const percentNumber =
		!blank.requiredForm && !blank.precision && !rulesDecide(blank) && blankLatex
			? percentOfSimpleNumber(blank, blankLatex)
			: null;
	if (percentNumber !== null) {
		return checkSimpleNumberForm(
			percentNumber,
			instance.options?.constraints ?? {},
			readingOf(instance)
		);
	}

	if (blankLatex) {
		const reading = readingOf(instance);
		// rulesSuffice : pas de modèle de forme, cf. checkSimpleNumberForm
		// Forme exigée : déjà jugée par le motif ; ici seules les contraintes cosmétiques,
		// comme pour une case seule (l'attendu n'est pas LA forme à reproduire)
		const { status, violations } = blank.requiredForm
			? requiredFormCosmetics(
					blankLatex,
					blank.requiredForm,
					instance.options?.constraints ?? {},
					reading
				)
			: blank.precision || rulesDecide(blank) || acceptsExactDecimal(blank, blankLatex)
				? checkSimpleNumberForm(
						blankLatex,
						instance.options?.constraints ?? {},
						reading,
						allowsNumberFraction(blank),
						blank.precision
					)
				: applyConstraints(
						[userAnswer],
						[blankLatex],
						[blank.expectedAnswer],
						instance.options?.constraints ?? {},
						reading,
						instance.options?.answerAssumptions
					);
		if (status === 'bad_form') worstStatus = 'bad_form';
		else if (status === 'unoptimal_form' && worstStatus === 'correct')
			worstStatus = 'unoptimal_form';
		allViolations.push(...violations);
	}

	return { status: worstStatus, violations: allViolations };
}

/** Order-independent matching: answers matched to blanks by maximum bipartite matching */
function validateBlanksOrderIndependent(
	userAnswers: string[],
	instance: QuestionInstance,
	userAnswersLatex?: string[]
): ValidationResult {
	const blanks = instance.blanks!;

	// Count empty answers first
	let emptyCount = 0;
	for (const ans of userAnswers) {
		if (!ans.trim()) emptyCount++;
	}

	// All empty → early return
	if (emptyCount === blanks.length) {
		return { isCorrect: false, status: 'empty', feedback: "Tu n'as rien répondu." };
	}

	// Réponse hostile ou démesurée (garde Q58) : fausse, avec son message. Les cases
	// « intervalles » ont leur propre garde (dans `validateBlankValue`) ; les cases à
	// plusieurs lignes (« resolution », « droite-parametrique ») mesurent chaque ligne.
	const ordinaryBlanks = blanks.every(
		(blank) =>
			blank.answerKind !== 'intervalles' &&
			blank.answerKind !== 'resolution' &&
			blank.answerKind !== 'droite-parametrique'
	);
	// Le bouton « impossible » (sa marque) n'est pas une expression : jamais mesuré
	const isButton = (answer: string, latex: string | undefined) =>
		blanks.some((blank) => blank.impossibleLabel !== undefined) &&
		(isImpossibleAnswer(answer) || isImpossibleAnswer(latex));
	if (
		ordinaryBlanks &&
		userAnswers.some(
			(answer, i) =>
				!isButton(answer, userAnswersLatex?.[i]) &&
				isBlankAnswerTooComplex(answer, userAnswersLatex?.[i])
		)
	) {
		return { isCorrect: false, feedback: ANSWER_TOO_COMPLEX_FEEDBACK };
	}

	// Compatibilités réponse × case (valeur seule), puis appariement MAXIMAL.
	// Un appariement glouton (première case libre qui accepte) pouvait prendre
	// la seule case d'une autre réponse et refuser une copie juste.
	const { matching, looseMatch } = matchAnswersToBlanks(userAnswers, instance);
	const used = new Set(matching.filter((b) => b !== -1));

	// Count unmatched non-empty answers
	const unmatchedNonEmpty = userAnswers.filter((a, i) => a.trim() && matching[i] === -1).length;
	if (unmatchedNonEmpty > 0) {
		if (emptyCount > 0 && blanks.length > 1) {
			return { isCorrect: false, feedback: "Tu n'as pas tout complété." };
		}
		// Pourcentage attendu, symbole oublié sur une réponse non appariée : même
		// rappel qu'en mode positionnel
		const forgotPercent = userAnswers.some(
			(answer, i) =>
				answer.trim() &&
				matching[i] === -1 &&
				blanks.some(
					(blank, b) => !used.has(b) && percentSignForgotten(blank, userAnswersLatex?.[i] || answer)
				)
		);
		if (forgotPercent) return { isCorrect: false, feedback: FORGOTTEN_PERCENT_SIGN };
		// Nombre collé derrière un facteur sur une réponse non appariée : même message
		// qu'en mode positionnel
		const refusal = userAnswers
			.map((answer, i) =>
				answer.trim() &&
				matching[i] === -1 &&
				blanks.some((blank, b) => !used.has(b) && isBareFormulaBlank(blank))
					? numberAfterFactorRefusal(userAnswersLatex?.[i] || answer, instance)
					: undefined
			)
			.find((feedback) => feedback !== undefined);
		if (refusal !== undefined) return { isCorrect: false, feedback: refusal };
		return { isCorrect: false, message: 'Incorrect' };
	}

	// Some blanks empty among multiple: apply ratio logic
	if (emptyCount > 0) {
		if (emptyCount > blanks.length / 2) {
			return { isCorrect: false, feedback: "Tu n'as pas tout complété." };
		}
		// ≤ half empty: matched answers are correct but form is suboptimal
		return {
			isCorrect: false,
			status: 'unoptimal_form',
			feedback: "Tu n'as pas tout complété."
		};
	}

	// All matched, no empty. Apply form/constraints on matched pairs.
	let worstStatus: ValidationStatus = 'correct';
	const allViolations: NonNullable<ValidationResult['constraintViolations']> = [];

	for (let a = 0; a < userAnswers.length; a++) {
		const form = matchedAnswerForm(
			userAnswers[a],
			userAnswersLatex?.[a],
			blanks[matching[a]],
			instance,
			looseMatch[a]
		);
		if (form.status === 'bad_form') worstStatus = 'bad_form';
		else if (form.status === 'unoptimal_form' && worstStatus === 'correct')
			worstStatus = 'unoptimal_form';
		allViolations.push(...form.violations);
	}

	if (worstStatus === 'correct') {
		return { isCorrect: true, message: 'Correct !' };
	}

	return {
		isCorrect: worstStatus !== 'bad_form',
		status: worstStatus,
		feedback: feedbackOf(worstStatus, allViolations),
		constraintViolations: allViolations
	};
}

// ============================================================================
// STATUT PAR CASE (évaluation notée, barème du chantier 5)
// ============================================================================

/** Verdict d'une case → son statut (une valeur fausse n'a pas de statut propre) */
function singleBlankStatus(result: {
	isCorrect: boolean;
	status?: ValidationStatus;
}): ValidationStatus {
	if (result.status === 'empty') return 'empty';
	if (result.isCorrect) return result.status === 'unoptimal_form' ? 'unoptimal_form' : 'correct';
	return result.status === 'bad_form' ? 'bad_form' : 'incorrect';
}

/**
 * Statut de CHAQUE case d'une question à trous, par la même chaîne que
 * `validateAnswer` (validateSingleBlank ; appariement maximal si
 * `orderIndependent`). Le barème d'une évaluation en a besoin : l'agrégat de
 * `validateAnswer` ne dit pas combien de cases sont vides ni lesquelles sont
 * fausses. N'altère aucun verdict existant.
 *
 * `orderIndependent` : un statut par RÉPONSE (rang de saisie), la case qui
 * l'accepte étant trouvée par appariement.
 *
 * @returns un statut par case ; `[]` si la question n'a pas de case. Nombre de
 *   réponses différent du nombre de cases : toutes `incorrect`.
 */
export function blankStatuses(
	userAnswers: string[],
	instance: QuestionInstance,
	userAnswersLatex?: string[]
): ValidationStatus[] {
	return validateBlanksDetailed(userAnswers, instance, userAnswersLatex).statuses;
}

/**
 * Verdict global (celui de `validateAnswer`) ET statut de chaque case, en UNE
 * validation par case (le barème d'une évaluation a besoin des deux).
 * `orderIndependent` : l'appariement est refait pour les statuts (cas rare).
 */
export function validateBlanksDetailed(
	rawUserAnswers: string[],
	instance: QuestionInstance,
	rawUserAnswersLatex?: string[]
): { result: ValidationResult; statuses: ValidationStatus[] } {
	const { result, statuses } = detailBlanks(rawUserAnswers, instance, rawUserAnswersLatex);
	return { result, statuses };
}

/** Remarques d'une case : messages de forme puis message propre, sans doublon */
function remarksOf(
	feedback: string | undefined,
	violations: NonNullable<ValidationResult['constraintViolations']> | undefined
): string[] {
	const messages = [...(violations ?? []).map((v) => v.feedback), ...(feedback ? [feedback] : [])];
	return [...new Set(messages)];
}

/**
 * Verdict global + statut ET remarques de chaque case, en une validation par
 * case (cœur de `validateBlanksDetailed` et de `validateAnswerDetailed`).
 */
interface BlanksDetail {
	result: ValidationResult;
	statuses: ValidationStatus[];
	remarks: string[][];
	/** Réponses retenues (sans « x = » ni « ° » recopiés), LaTeX de préférence */
	answers: string[];
	/** Cases jamais notées (figures de travail) : leur statut ne veut rien dire */
	ungraded: boolean[];
}

function detailBlanks(
	allUserAnswers: string[],
	fullInstance: QuestionInstance,
	allUserAnswersLatex?: string[]
): BlanksDetail {
	const blanks = fullInstance.blanks ?? [];
	if (blanks.length === 0 || allUserAnswers.length !== blanks.length) {
		const detail = detailGradedBlanks(allUserAnswers, fullInstance, allUserAnswersLatex);
		return { ...detail, ungraded: blanks.map(() => false) };
	}
	// Figures de travail retirées AVANT toute règle (cf. graded-part.ts), remises à leur
	// place ensuite : statut « vide », réponse = le tracé, marquées non notées
	const part = gradedPart(
		withBlankAnswers(fullInstance, allUserAnswers, allUserAnswersLatex),
		allUserAnswers,
		allUserAnswersLatex
	);
	const detail = detailGradedBlanks(part.values, part.instance, part.latex);
	const graded = new Set(part.gradedIndexes);
	return {
		result: detail.result.blankFeedback
			? { ...detail.result, blankFeedback: part.spread(detail.result.blankFeedback, undefined) }
			: detail.result,
		statuses: part.spread<ValidationStatus>(detail.statuses, 'empty'),
		remarks: part.spread<string[]>(detail.remarks, []),
		answers: part
			.spread<string | null>(detail.answers, null)
			.map((answer, i) => answer ?? allUserAnswers[i]),
		ungraded: blanks.map((_, i) => !graded.has(i))
	};
}

/** `detailBlanks` sur les seules cases notées */
function detailGradedBlanks(
	rawUserAnswers: string[],
	instance: QuestionInstance,
	rawUserAnswersLatex?: string[]
): Omit<BlanksDetail, 'ungraded'> {
	const blanks = instance.blanks ?? [];
	if (blanks.length === 0) {
		return {
			result: { isCorrect: rawUserAnswers.length === 0 },
			statuses: [],
			remarks: [],
			answers: []
		};
	}
	if (rawUserAnswers.length !== blanks.length) {
		return {
			result: { isCorrect: false, message: 'Nombre de réponses incorrect' },
			statuses: blanks.map(() => 'incorrect'),
			remarks: blanks.map(() => []),
			answers: blanks.map((_, i) => rawUserAnswersLatex?.[i] || rawUserAnswers[i] || '')
		};
	}

	// « x = » et « ° » recopiés : ignorés, comme dans validateBlanks
	const { answers: userAnswers, latex: userAnswersLatex } = withoutCopiedDecorations(
		rawUserAnswers,
		instance,
		rawUserAnswersLatex
	);
	const answers = userAnswers.map((answer, i) => userAnswersLatex?.[i] || answer);

	if (!instance.options?.orderIndependent) {
		// Escalier à construire : toutes ses cases jugées sur la chaîne de sa dernière case
		const judged = staircaseChains(
			userAnswers,
			blanks.map((b) => b.expectedAnswer)
		);
		const results = blanks.map((blank, i) =>
			validateSingleBlank(judged[i], blank, userAnswersLatex?.[i], instance)
		);
		return {
			result: aggregateOrderedBlanks(results, blanks),
			statuses: results.map(singleBlankStatus),
			remarks: results.map((r) => remarksOf(r.feedback, r.constraintViolations)),
			answers
		};
	}

	const perAnswer = orderIndependentDetails(userAnswers, instance, userAnswersLatex);
	return {
		result: validateBlanksOrderIndependent(userAnswers, instance, userAnswersLatex),
		statuses: perAnswer.map((d) => d.status),
		remarks: perAnswer.map((d) => d.remarks),
		answers
	};
}

/** Statut et remarques de chaque RÉPONSE (rang de saisie), case trouvée par appariement */
function orderIndependentDetails(
	userAnswers: string[],
	instance: QuestionInstance,
	userAnswersLatex?: string[]
): { status: ValidationStatus; remarks: string[] }[] {
	const blanks = instance.blanks ?? [];

	const { matching, looseMatch } = matchAnswersToBlanks(userAnswers, instance);
	const used = new Set(matching.filter((b) => b !== -1));
	const freeBlanks = blanks.filter((_, b) => !used.has(b));
	return userAnswers.map((answer, a) => {
		if (!answer.trim()) return { status: 'empty', remarks: [] };
		if (matching[a] === -1) {
			return {
				status: 'incorrect',
				remarks: unmatchedRemarks(answer, userAnswersLatex?.[a], freeBlanks, instance)
			};
		}
		const form = matchedAnswerForm(
			answer,
			userAnswersLatex?.[a],
			blanks[matching[a]],
			instance,
			looseMatch[a]
		);
		return { status: form.status, remarks: remarksOf(undefined, form.violations) };
	});
}

/**
 * Message propre d'une réponse non appariée (`orderIndependent`) : le message
 * (% oublié, unité, réponse démesurée…) que lui donnent les cases libres, s'il
 * est le seul. Messages différents selon la case : aucun, la case visée n'étant
 * pas connue.
 */
function unmatchedRemarks(
	answer: string,
	latex: string | undefined,
	freeBlanks: readonly InstanceBlank[],
	instance: QuestionInstance
): string[] {
	if (freeBlanks.length === 0) return [];
	const messages = new Set(
		freeBlanks.flatMap(
			(blank) => validateSingleBlank(answer, blank, latex, instance).feedback ?? []
		)
	);
	return messages.size === 1 ? [...messages] : [];
}

// ============================================================================
// VERDICT DÉTAILLÉ (résultat attendu, R11)
// ============================================================================

/** Réponse d'un élève, telle que la correction la relit */
export interface StudentAnswer {
	/** Une valeur par case (chaîne vide = case vide) ; absent → valeurs préremplies */
	values?: string[];
	/** LaTeX tapé (MathLive), une entrée par case ; sert à juger la forme */
	latex?: string[];
	/**
	 * Cases commencées mais incomplètes (opération posée à trou, E113) : leur valeur reste
	 * vide et jugée vide ; seul le verso montré juste après « Valider » les lit
	 * (« Ta réponse : incomplète »). Jamais enregistré.
	 */
	incomplete?: number[];
}

export interface BlankVerdict {
	index: number;
	status: ValidationStatus;
	/** Remarques propres à CETTE case (forme, unité…), en français */
	remarks: string[];
	/** Réponse retenue (LaTeX saisi, sans « x = » ni « ° » recopiés) ; brute, non neutralisée */
	answer: string;
	/**
	 * Figure de travail : jamais notée (`status` vaut « vide » sans rien dire,
	 * `answer` est le tracé) ; à écarter de tout calcul de statut
	 */
	ungraded?: true;
}

export interface DetailedVerdict {
	/** Statut global : celui de `validateAnswer` (`status`, sinon juste / faux) */
	status: ValidationStatus;
	/** Une entrée par case (`orderIndependent` : par rang de saisie) */
	blanks: BlankVerdict[];
	/** Message global de `validateAnswer`, s'il y en a un */
	feedback?: string;
}

/** Statut global d'un `ValidationResult` (même lecture que le lanceur de specs) */
function statusOfResult(result: ValidationResult): ValidationStatus {
	return result.status ?? (result.isCorrect ? 'correct' : 'incorrect');
}

/**
 * Verdict d'une réponse avec le statut et les remarques de CHAQUE case (R11) :
 * même chaîne que `validateAnswer` (statut global identique), sans rien changer
 * à la notation. Ne lève jamais.
 */
export function validateAnswerDetailed(
	instance: QuestionInstance,
	answer: StudentAnswer
): DetailedVerdict {
	try {
		const type = getQuestionType(instance);
		if (type === 'course_card') return { status: 'incorrect', blanks: [] };

		const blanks = instance.blanks ?? [];
		const values = answer.values ?? blanks.map((b) => b.prefilled ?? '');
		const { result, statuses, remarks, answers, ungraded } = detailBlanks(
			values,
			instance,
			answer.latex
		);
		return {
			status: statusOfResult(result),
			blanks: statuses.map((status, index) => ({
				index,
				status,
				remarks: remarks[index] ?? [],
				answer: answers[index] ?? '',
				...(ungraded[index] && { ungraded: true as const })
			})),
			...(result.feedback && { feedback: result.feedback })
		};
	} catch {
		const blanks = instance?.blanks ?? [];
		return {
			status: 'incorrect',
			blanks: blanks.map((_, index) => ({
				index,
				status: 'incorrect' as const,
				remarks: [],
				answer: answer.latex?.[index] || answer.values?.[index] || ''
			}))
		};
	}
}
