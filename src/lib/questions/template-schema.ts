/**
 * Zod schema for QuestionTemplate — strict structural validation.
 *
 * Mirrors the QuestionTemplate interface from types.ts with .strict() at every
 * object level to reject unknown/misspelled keys.
 *
 * Building blocks are exported WITHOUT .strict() for reuse by server-side
 * validation schemas (questions.ts). The strict versions
 * are used only locally for the questionTemplateSchema (JsonEditor validation).
 *
 * Used by:
 * - QuestionTemplateForm JSON mode (client-side validation)
 * - Server-side API validation (imports building blocks)
 */

import { z } from 'zod';
import { TEMPLATE_INTENTS } from './template-intent';
import { SUPERFLU_RULE_IDS, bySuperfluRule } from '#lib/mathAST/superflu/rules.ts';
import { findRulesSufficeBlanksWithoutRules } from './rules-suffice';
import { answerAssumptionsSchema, refineAssumptionCollisions } from './answer-assumptions';
import {
	ANGLE_MODULOS,
	ANSWER_KINDS,
	COMPLEX_FORMS,
	PRIME_FACTOR_FORMS,
	EXACT_FORMS,
	EQUATION_FORMS,
	SOLUTION_MODES,
	VECTOR_MODES,
	FINAL_FORMS
} from './types';
import { genericFunctionNamesSchema } from './generic-functions';
import { capitalPairsSchema } from './capital-pairs';
import { hintSchema, refineHints } from './hint';
import { IMPOSSIBLE_LABEL_MAX, IMPOSSIBLE_LABEL_PATTERN } from './impossible-answer';
import { RESOLUTION_MAX_LINES } from './resolution/resolution-lines';
import { hasEnoughWords, NOT_ENOUGH_WORDS_MESSAGE } from './word-pool';
import { calculatorOptionSchema } from '#lib/calculator/question.ts';

// ============================================================================
// BUILDING BLOCKS (exported, non-strict)
// ============================================================================

// === Primitives ===

export const constraintModeSchema = z.enum(['strict', 'warn', 'off']);

/** Longueur maximale du message de forme écrit par l'auteur (outils-manquants n° 75) */
const REQUIRED_FORM_MESSAGE_MAX = 500;

/** Message de forme : non vide, borné */
const requiredFormMessageSchema = z
	.string()
	.trim()
	.min(1, 'Message de forme vide')
	.max(REQUIRED_FORM_MESSAGE_MAX);

export const requiredFormSchema = z.union([
	z.enum([
		'product',
		'sum',
		'additionOnly',
		'fraction',
		'reducedFraction',
		'power',
		...EQUATION_FORMS,
		...COMPLEX_FORMS,
		...PRIME_FACTOR_FORMS,
		...EXACT_FORMS
	]),
	z.object({
		pattern: z.string(),
		acceptable: z.string().optional(),
		message: requiredFormMessageSchema.optional()
	})
]);

export const unitSchema = z.object({ expected: z.boolean(), required: z.string().optional() });

// --- Precision: individual members for strict reuse ---
const precisionNone = z.object({ type: z.literal('none') });
const precisionDecimal = z.object({ type: z.literal('decimal'), digits: z.number() });
const precisionSignificant = z.object({ type: z.literal('significant'), digits: z.number() });
const precisionMagnitude = z.object({ type: z.literal('magnitude'), digits: z.number() });
const precisionTolerance = z.object({
	type: z.literal('tolerance'),
	tolerance: z.number(),
	mode: z.enum(['absolute', 'relative'])
});

export const precisionSchema = z.discriminatedUnion('type', [
	precisionNone,
	precisionDecimal,
	precisionSignificant,
	precisionMagnitude,
	precisionTolerance
]);

// --- Validation rules: individual members for strict reuse ---
const validationRuleDivisor = z.object({ type: z.literal('divisor'), dividend: z.string() });
const validationRuleMultiple = z.object({ type: z.literal('multiple'), base: z.string() });
const validationRuleRange = z.object({
	type: z.literal('range'),
	min: z.string(),
	max: z.string(),
	inclusive: z.boolean().optional()
});
const validationRuleEquationRoot = z.object({
	type: z.literal('equation_root'),
	equation: z.string(),
	variable: z.string().optional()
});
const validationRuleEquivalent = z.object({
	type: z.literal('equivalent'),
	expression: z.string()
});
const validationRulePredicate = z.object({
	type: z.literal('predicate'),
	predicate: z.enum([
		'isPrime',
		'isComposite',
		'isEven',
		'isOdd',
		'isPositive',
		'isNegative',
		'isInteger'
	])
});
const validationRuleCustom = z.object({
	type: z.literal('custom'),
	expression: z.string(),
	description: z.string().optional()
});

// Outil 90 : réponse jugée par appartenance à un ensemble (`]-1;0[ \cup ]2;3[`)
const validationRuleEnsemble = z.object({
	type: z.literal('ensemble'),
	ensemble: z.string().trim().min(1).max(500),
	description: z.string().max(500).optional()
});

export const validationRuleSchema = z.discriminatedUnion('type', [
	validationRuleDivisor,
	validationRuleMultiple,
	validationRuleRange,
	validationRuleEquationRoot,
	validationRuleEquivalent,
	validationRulePredicate,
	validationRuleCustom,
	validationRuleEnsemble
]);

/**
 * Champ du QCM de modèle retiré (ADR 0033, lot 5) : le QCM est une case.
 * Reçu, il est refusé avec ce message — jamais retiré en silence (un schéma
 * non strict retirerait la clé sans rien dire). `null` (champ vidé, que
 * renvoie un éditeur ouvert avant le retrait) est admis : il ne dit rien, et
 * devient `undefined` pour que la clé ne soit jamais écrite en base.
 */
export const QCM_RETIRED_MESSAGE =
	'le QCM est une case : écrire une case choix (bloc ```choix dans l’énoncé)';

export const retiredQcmFieldSchema = z
	.null({ error: QCM_RETIRED_MESSAGE })
	.transform(() => undefined)
	.optional();

// === Test Specs ===

export const constraintIdSchema = z.enum([
	// Règles de superflu (`mathAST/superflu/rules.ts`)
	...SUPERFLU_RULE_IDS,
	'form',
	'percent',
	'unit',
	'intervalForm',
	'rounding'
]);

/** Longueur maximale d'une réponse ou d'un message d'erreur prévue */
const EXPECTED_ERROR_TEXT_MAX = 500;
/** Longueur maximale du nom court d'une erreur prévue */
const EXPECTED_ERROR_LABEL_MAX = 80;
/** Nombre maximal d'erreurs prévues d'une case */
const EXPECTED_ERRORS_MAX = 10;
/** Autres réponses justes d'une case texte (`alsoAccepted`) */
const ALSO_ACCEPTED_MAX = 10;
const ALSO_ACCEPTED_TEXT_MAX = 500;
const alsoAcceptedSchema = z
	.array(z.string().trim().min(1).max(ALSO_ACCEPTED_TEXT_MAX))
	.max(ALSO_ACCEPTED_MAX);

/** Mots proposés pendant la frappe dans une case texte (`pool`) */
const WORD_POOL_MAX = 30;
const WORD_POOL_TEXT_MAX = 200;
const wordPoolSchema = z
	.array(z.string().trim().min(1).max(WORD_POOL_TEXT_MAX))
	.max(WORD_POOL_MAX, `Mots proposés : ${WORD_POOL_MAX} au maximum`);

/**
 * Trop peu de mots proposés, bonne réponse comprise. Sur les textes écrits : deux
 * entrées à `{{…}}` différentes comptent pour deux, le tirage refait le compte.
 */
function refineWordPool(
	blank: { expectedAnswer: string; alsoAccepted?: string[]; pool?: string[] },
	ctx: z.RefinementCtx
): void {
	if (!blank.pool?.length || hasEnoughWords(blank.pool, blank.expectedAnswer, blank.alsoAccepted))
		return;
	ctx.addIssue({ code: 'custom', message: NOT_ENOUGH_WORDS_MESSAGE, path: ['pool'] });
}

/** Erreur prévue d'une case (cf. `ExpectedError`) ; message et réponse non vides */
const expectedErrorSchema = z
	.object({
		answer: z
			.string()
			.trim()
			.min(1, 'Réponse de l’erreur prévue vide')
			.max(EXPECTED_ERROR_TEXT_MAX),
		message: z
			.string()
			.trim()
			.min(1, 'Message de l’erreur prévue vide')
			.max(EXPECTED_ERROR_TEXT_MAX),
		label: z.string().trim().min(1).max(EXPECTED_ERROR_LABEL_MAX).optional()
	})
	.strict();

const expectedErrorsSchema = z.array(expectedErrorSchema).max(EXPECTED_ERRORS_MAX);

export const testSpecExpectedSchema = z.object({
	status: z.enum(['correct', 'unoptimal_form', 'bad_form', 'incorrect', 'empty']),
	constraintViolations: z.array(constraintIdSchema).optional(),
	expectedErrorMessage: z.string().min(1).max(EXPECTED_ERROR_TEXT_MAX).optional()
});

export const testSpecSchema = z.object({
	description: z.string().min(1),
	variationIndex: z.number().int().nonnegative().optional(),
	variables: z.record(z.string(), z.string()),
	answers: z.array(z.string()).optional(),
	selectedChoices: retiredQcmFieldSchema,
	expected: testSpecExpectedSchema
});

// === Nested objects ===

// === Mode B — Generated steps ===

const schoolLevelSchema = z.union([
	z.literal('auto'),
	z.enum(['primaire', 'college', 'lycee', 'superieur'])
]);

export const generatedStepsOptionsSchema = z.object({
	schoolLevel: schoolLevelSchema.optional(),
	verbosity: z.enum(['summarized', 'detailed']).optional()
});

const generatedStepsArithmetic = z.object({
	kind: z.literal('arithmetic'),
	expression: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsLinearEquation = z.object({
	kind: z.literal('linear-equation'),
	equation: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsQuadraticEquation = z.object({
	kind: z.literal('quadratic-equation'),
	equation: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsDifferentiate = z.object({
	kind: z.literal('differentiate'),
	expression: z.string().min(1),
	variable: z.string().min(1).optional(),
	finalForm: z.enum(FINAL_FORMS).optional(),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsLinearInequality = z.object({
	kind: z.literal('linear-inequality'),
	inequality: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsQuadraticInequality = z.object({
	kind: z.literal('quadratic-inequality'),
	inequality: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsRationalInequality = z.object({
	kind: z.literal('rational-inequality'),
	inequality: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsIntegrate = z.object({
	kind: z.literal('integrate'),
	expression: z.string().min(1),
	variable: z.string().min(1).optional(),
	definite: z
		.object({
			lower: z.string().min(1),
			upper: z.string().min(1)
		})
		.optional(),
	finalForm: z.enum(FINAL_FORMS).optional(),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsSimplify = z.object({
	kind: z.literal('simplify'),
	expression: z.string().min(1),
	intent: z.enum(['factored', 'expanded', 'reduced', 'cleanest']),
	variable: z.string().min(1).optional(),
	enableTrig: z.boolean().optional(),
	enableLogExp: z.boolean().optional(),
	enableAbs: z.boolean().optional(),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsArithmeticFromBlank = z.object({
	kind: z.literal('arithmetic-from-blank'),
	expressionName: z.string().min(1),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsLimit = z.object({
	kind: z.literal('limit'),
	expression: z.string().min(1),
	variable: z.string().min(1).optional(),
	approach: z.string().min(1),
	direction: z.enum(['left', 'right', 'both']).optional(),
	options: generatedStepsOptionsSchema.optional()
});

const generatedStepsDomain = z.object({
	kind: z.literal('domain'),
	expression: z.string().min(1),
	variable: z.string().min(1).optional(),
	options: generatedStepsOptionsSchema.optional()
});

export const generatedStepsSchema = z.discriminatedUnion('kind', [
	generatedStepsArithmetic,
	generatedStepsLinearEquation,
	generatedStepsQuadraticEquation,
	generatedStepsDifferentiate,
	generatedStepsLinearInequality,
	generatedStepsQuadraticInequality,
	generatedStepsRationalInequality,
	generatedStepsIntegrate,
	generatedStepsSimplify,
	generatedStepsArithmeticFromBlank,
	generatedStepsLimit,
	generatedStepsDomain
]);

/**
 * FIX: correctionZ only had `steps` (required). The TypeScript QuestionCorrection
 * interface has `feedback` (optional) + `steps` (optional).
 */
export const correctionSchema = z.object({
	feedback: z
		.object({
			correct: z.string().optional(),
			incorrect: z.string().optional(),
			partial: z.string().optional()
		})
		.optional(),
	steps: z.array(z.string()).optional(),
	generatedSteps: generatedStepsSchema.optional()
});

export const displayOptionsSchema = z.object({
	shuffleTerms: z.boolean().optional(),
	shuffleFactors: z.boolean().optional(),
	shuffleTermsAndFactors: z.boolean().optional(),
	shallowShuffleTerms: z.boolean().optional(),
	shallowShuffleFactors: z.boolean().optional(),
	removeNullTerms: z.boolean().optional(),
	removeUnnecessaryBrackets: z.boolean().optional(),
	removeSpaces: z.boolean().optional()
});

export const variableSchema = z.object({
	name: z.string().regex(/^[a-zA-Z_][a-zA-Z0-9_]*$/, 'Variable name must be valid identifier'),
	expression: z.string().min(1, 'Expression is required'),
	displayOptions: displayOptionsSchema.optional()
});

/** Longueur maximale d'un champ de case « primitive » / « solution-ed » */
const CALCULUS_TEXT_MAX = 500;

/** Variable ou fonction inconnue d'une case « primitive » / « solution-ed » : une lettre */
const singleLetterSchema = z.string().regex(/^[A-Za-z]$/, 'Une seule lettre attendue');

/** Champs des cases « primitive » et « solution-ed » (cf. `CalculusBlankFields`) */
const calculusFieldsShape = {
	integrand: z.string().min(1).max(CALCULUS_TEXT_MAX).optional(),
	variable: singleLetterSchema.optional(),
	interval: z.string().min(1).max(CALCULUS_TEXT_MAX).optional(),
	equation: z.string().min(1).max(CALCULUS_TEXT_MAX).optional(),
	solutionMode: z.enum(SOLUTION_MODES).optional(),
	function: singleLetterSchema.optional(),
	initial: z.string().min(1).max(CALCULUS_TEXT_MAX).optional(),
	minLines: z.number().int().min(1).max(RESOLUTION_MAX_LINES).optional()
};

/** Texte du bouton « impossible » : rien qui casse le `\text{…}` écrit dans la case */
const impossibleLabelSchema = z
	.string()
	.trim()
	.min(1)
	.max(IMPOSSIBLE_LABEL_MAX)
	.regex(
		IMPOSSIBLE_LABEL_PATTERN,
		'Texte du bouton : lettres, espaces, apostrophes et traits d’union seulement'
	);

export const blankDefaultsSchema = z.object({
	precision: precisionSchema.optional(),
	requiredForm: requiredFormSchema.optional(),
	removeSpaces: z.boolean().optional(),
	rulesSuffice: z.boolean().optional(),
	acceptDecimal: z.boolean().optional(),
	acceptCombinatorialNotation: z.boolean().optional(),
	acceptPercent: z.boolean().optional(),
	answerKind: z.enum(ANSWER_KINDS).optional(),
	impossibleLabel: impossibleLabelSchema.optional(),
	vectorMode: z.enum(VECTOR_MODES).optional(),
	openableBounds: z.boolean().optional(),
	angleModulo: z.enum(ANGLE_MODULOS).optional(),
	...calculusFieldsShape,
	unit: unitSchema.optional()
});

export const blankSchema = z
	.object({
		expectedAnswer: z.string(),
		alsoAccepted: alsoAcceptedSchema.optional(),
		prefilled: z.string().optional(),
		pool: wordPoolSchema.optional(),
		precision: precisionSchema.optional(),
		requiredForm: requiredFormSchema.optional(),
		removeSpaces: z.boolean().optional(),
		validationRules: z.array(validationRuleSchema).optional(),
		rulesSuffice: z.boolean().optional(),
		acceptDecimal: z.boolean().optional(),
		acceptCombinatorialNotation: z.boolean().optional(),
		acceptPercent: z.boolean().optional(),
		answerKind: z.enum(ANSWER_KINDS).optional(),
		impossibleLabel: impossibleLabelSchema.optional(),
		vectorMode: z.enum(VECTOR_MODES).optional(),
		openableBounds: z.boolean().optional(),
		angleModulo: z.enum(ANGLE_MODULOS).optional(),
		expectedErrors: expectedErrorsSchema.optional(),
		neverChoice: z.boolean().optional(),
		...calculusFieldsShape,
		unit: unitSchema.optional()
	})
	.superRefine(refineWordPool);

export const constraintsSchema = z.object({
	// Une clé par règle de superflu (`mathAST/superflu/rules.ts`)
	...bySuperfluRule(() => constraintModeSchema.optional()),
	form: constraintModeSchema.optional(),
	allowBracketsInFirstNegativeTerm: z.boolean().optional(),
	spacesFromFourDigits: z.boolean().optional(),
	percent: constraintModeSchema.optional(),
	unit: constraintModeSchema.optional(),
	intervalForm: constraintModeSchema.optional()
});

export const optionsSchema = z.object({
	orderIndependent: z.boolean().optional(),
	constraints: constraintsSchema.optional(),
	shuffleChoices: retiredQcmFieldSchema,
	// Carte de cours (#617) : recto = énoncé, verso = correction
	courseCard: z.boolean().optional(),
	// Intention du modèle (ADR 0057), cf. `readIntent`
	intent: z.enum(TEMPLATE_INTENTS, { error: 'Intention inconnue' }).optional(),
	// Hypothèses de l'énoncé (ADR 0012) : validées, jamais transmises sans contrôle
	answerAssumptions: answerAssumptionsSchema.optional(),
	// Calculatrice (chantier calculatrice, K3) : préréglage et applications du prof
	calculator: calculatorOptionSchema.optional()
});

// ============================================================================
// STRICT VERSIONS (local, for questionTemplateSchema only)
// ============================================================================

const requiredFormStrictZ = z.union([
	z.enum([
		'product',
		'sum',
		'additionOnly',
		'fraction',
		'reducedFraction',
		'power',
		...EQUATION_FORMS,
		...COMPLEX_FORMS,
		...PRIME_FACTOR_FORMS,
		...EXACT_FORMS
	]),
	z
		.object({
			pattern: z.string(),
			acceptable: z.string().optional(),
			message: requiredFormMessageSchema.optional()
		})
		.strict()
]);

const unitStrictZ = unitSchema.strict();

const precisionStrictZ = z.discriminatedUnion('type', [
	precisionNone.strict(),
	precisionDecimal.strict(),
	precisionSignificant.strict(),
	precisionMagnitude.strict(),
	precisionTolerance.strict()
]);

const validationRuleStrictZ = z.discriminatedUnion('type', [
	validationRuleDivisor.strict(),
	validationRuleMultiple.strict(),
	validationRuleRange.strict(),
	validationRuleEquationRoot.strict(),
	validationRuleEquivalent.strict(),
	validationRulePredicate.strict(),
	validationRuleCustom.strict(),
	validationRuleEnsemble.strict()
]);

const generatedStepsOptionsStrictZ = generatedStepsOptionsSchema.strict();

const generatedStepsArithmeticStrictZ = z
	.object({
		kind: z.literal('arithmetic'),
		expression: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsLinearEquationStrictZ = z
	.object({
		kind: z.literal('linear-equation'),
		equation: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsQuadraticEquationStrictZ = z
	.object({
		kind: z.literal('quadratic-equation'),
		equation: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsDifferentiateStrictZ = z
	.object({
		kind: z.literal('differentiate'),
		expression: z.string().min(1),
		variable: z.string().min(1).optional(),
		finalForm: z.enum(FINAL_FORMS).optional(),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsLinearInequalityStrictZ = z
	.object({
		kind: z.literal('linear-inequality'),
		inequality: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsQuadraticInequalityStrictZ = z
	.object({
		kind: z.literal('quadratic-inequality'),
		inequality: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsRationalInequalityStrictZ = z
	.object({
		kind: z.literal('rational-inequality'),
		inequality: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsIntegrateStrictZ = z
	.object({
		kind: z.literal('integrate'),
		expression: z.string().min(1),
		variable: z.string().min(1).optional(),
		definite: z
			.object({
				lower: z.string().min(1),
				upper: z.string().min(1)
			})
			.strict()
			.optional(),
		finalForm: z.enum(FINAL_FORMS).optional(),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsSimplifyStrictZ = z
	.object({
		kind: z.literal('simplify'),
		expression: z.string().min(1),
		intent: z.enum(['factored', 'expanded', 'reduced', 'cleanest']),
		variable: z.string().min(1).optional(),
		enableTrig: z.boolean().optional(),
		enableLogExp: z.boolean().optional(),
		enableAbs: z.boolean().optional(),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsArithmeticFromBlankStrictZ = z
	.object({
		kind: z.literal('arithmetic-from-blank'),
		expressionName: z.string().min(1),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsLimitStrictZ = z
	.object({
		kind: z.literal('limit'),
		expression: z.string().min(1),
		variable: z.string().min(1).optional(),
		approach: z.string().min(1),
		direction: z.enum(['left', 'right', 'both']).optional(),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsDomainStrictZ = z
	.object({
		kind: z.literal('domain'),
		expression: z.string().min(1),
		variable: z.string().min(1).optional(),
		options: generatedStepsOptionsStrictZ.optional()
	})
	.strict();

const generatedStepsStrictZ = z.discriminatedUnion('kind', [
	generatedStepsArithmeticStrictZ,
	generatedStepsLinearEquationStrictZ,
	generatedStepsQuadraticEquationStrictZ,
	generatedStepsDifferentiateStrictZ,
	generatedStepsLinearInequalityStrictZ,
	generatedStepsQuadraticInequalityStrictZ,
	generatedStepsRationalInequalityStrictZ,
	generatedStepsIntegrateStrictZ,
	generatedStepsSimplifyStrictZ,
	generatedStepsArithmeticFromBlankStrictZ,
	generatedStepsLimitStrictZ,
	generatedStepsDomainStrictZ
]);

const correctionStrictZ = z
	.object({
		feedback: z
			.object({
				correct: z.string().optional(),
				incorrect: z.string().optional(),
				partial: z.string().optional()
			})
			.strict()
			.optional(),
		steps: z.array(z.string()).optional(),
		generatedSteps: generatedStepsStrictZ.optional()
	})
	.strict();

const displayOptionsStrictZ = displayOptionsSchema.strict();

const variableStrictZ = z
	.object({
		name: z.string().regex(/^[a-zA-Z_][a-zA-Z0-9_]*$/, 'Variable name must be valid identifier'),
		expression: z.string().min(1, 'Expression is required'),
		displayOptions: displayOptionsStrictZ.optional()
	})
	.strict();

const blankDefaultsStrictZ = z
	.object({
		precision: precisionStrictZ.optional(),
		requiredForm: requiredFormStrictZ.optional(),
		removeSpaces: z.boolean().optional(),
		rulesSuffice: z.boolean().optional(),
		acceptDecimal: z.boolean().optional(),
		acceptCombinatorialNotation: z.boolean().optional(),
		acceptPercent: z.boolean().optional(),
		answerKind: z.enum(ANSWER_KINDS).optional(),
		impossibleLabel: impossibleLabelSchema.optional(),
		vectorMode: z.enum(VECTOR_MODES).optional(),
		openableBounds: z.boolean().optional(),
		angleModulo: z.enum(ANGLE_MODULOS).optional(),
		...calculusFieldsShape,
		unit: unitStrictZ.optional()
	})
	.strict();

const blankStrictZ = z
	.object({
		expectedAnswer: z.string(),
		alsoAccepted: alsoAcceptedSchema.optional(),
		prefilled: z.string().optional(),
		pool: wordPoolSchema.optional(),
		precision: precisionStrictZ.optional(),
		requiredForm: requiredFormStrictZ.optional(),
		removeSpaces: z.boolean().optional(),
		validationRules: z.array(validationRuleStrictZ).optional(),
		rulesSuffice: z.boolean().optional(),
		acceptDecimal: z.boolean().optional(),
		acceptCombinatorialNotation: z.boolean().optional(),
		acceptPercent: z.boolean().optional(),
		answerKind: z.enum(ANSWER_KINDS).optional(),
		impossibleLabel: impossibleLabelSchema.optional(),
		vectorMode: z.enum(VECTOR_MODES).optional(),
		openableBounds: z.boolean().optional(),
		angleModulo: z.enum(ANGLE_MODULOS).optional(),
		expectedErrors: expectedErrorsSchema.optional(),
		neverChoice: z.boolean().optional(),
		...calculusFieldsShape,
		unit: unitStrictZ.optional()
	})
	.strict()
	.superRefine(refineWordPool);

const constraintsStrictZ = constraintsSchema.strict();

const optionsStrictZ = z
	.object({
		orderIndependent: z.boolean().optional(),
		constraints: constraintsStrictZ.optional(),
		courseCard: z.boolean().optional(),
		intent: z.enum(TEMPLATE_INTENTS).optional(),
		answerAssumptions: answerAssumptionsSchema.optional(),
		calculator: calculatorOptionSchema.optional()
	})
	.strict();

const sharedStrictZ = z
	.object({
		statement: z.string().optional(),
		variables: z.array(variableStrictZ).optional(),
		correction: correctionStrictZ.optional().nullable(),
		validationRules: z.array(validationRuleStrictZ).optional(),
		requiredForm: requiredFormStrictZ.optional(),
		blankDefaults: blankDefaultsStrictZ.optional(),
		answerFormats: z.record(z.string(), z.string()).optional(),
		conditions: z.array(z.string()).optional(),
		// Fonctions déclarées (`P`, `C`) : complètent f, g, h… (cf. generic-functions.ts)
		genericFunctions: genericFunctionNamesSchema.optional(),
		// 1x → x, +0 retiré dans les formules (cf. clean-coefficients.ts)
		cleanCoefficients: z.boolean().optional(),
		// `AB` : longueur ou produit ; absent → contexte, puis longueur (cf. capital-pairs.ts)
		capitalPairs: capitalPairsSchema.optional()
	})
	.strict();

const variationStrictZ = z
	.object({
		statement: z.string().optional(),
		variables: z.array(variableStrictZ).optional(),
		correction: correctionStrictZ.optional().nullable(),
		blanks: z.array(blankStrictZ).optional(),
		blankDefaults: blankDefaultsStrictZ.optional(),
		answerFormats: z.record(z.string(), z.string()).optional(),
		validationRules: z.array(validationRuleStrictZ).optional(),
		requiredForm: requiredFormStrictZ.optional(),
		conditions: z.array(z.string()).optional(),
		// Coup de pouce (idée 5) : indice écrit, ou première étape de la correction
		hint: hintSchema.optional(),
		hintFromFirstStep: z.boolean().optional()
	})
	.strict();

// ============================================================================
// QuestionTemplate schema (strict — for JsonEditor validation)
// ============================================================================

/**
 * Strict Zod schema matching QuestionTemplate (without audit fields: id, created_at, etc.)
 *
 * Every object level uses .strict() to reject unknown/misspelled keys.
 */
export const questionTemplateSchema = z
	.object({
		title: z.string(),
		description: z.string().optional().nullable(),
		shared: sharedStrictZ.optional().nullable(),
		defaultDisplayOptions: displayOptionsStrictZ.optional().nullable(),
		variations: z.array(variationStrictZ),
		exerciseInstruction: z.string().optional().nullable(),
		options: optionsStrictZ.optional().nullable(),
		grades: z.array(z.string()),
		classification_node_id: z.string().optional().nullable(),
		level: z.number(),
		status: z.enum(['draft', 'published']),
		delay: z.number().optional().nullable(),
		testSpecs: z.array(testSpecSchema).optional().nullable()
	})
	.strict()
	.refine(
		(data) => {
			const hasSharedStatement = data.shared?.statement && data.shared.statement.trim().length > 0;
			return data.variations.every(
				(v) => (v.statement && v.statement.trim().length > 0) || hasSharedStatement
			);
		},
		{
			message:
				'Chaque variation doit avoir un énoncé, ou un énoncé partagé doit être défini dans shared',
			path: ['variations']
		}
	)
	// Hypothèse de l'énoncé posée sur une variable tirée : refusée
	.superRefine(refineAssumptionCollisions)
	// Coup de pouce qui donnerait la réponse : refusé (cf. hint.ts)
	.superRefine(refineHints)
	.superRefine((data, ctx) => {
		// rulesSuffice sans aucune règle : toute réponse serait juste
		data.variations.forEach((variation, variationIndex) => {
			for (const blankIndex of findRulesSufficeBlanksWithoutRules(variation, data.shared)) {
				ctx.addIssue({
					code: 'custom',
					message:
						'rulesSuffice exige au moins une règle de validation (sinon toute réponse serait juste)',
					path: ['variations', variationIndex, 'blanks', blankIndex, 'rulesSuffice']
				});
			}
		});
	});
