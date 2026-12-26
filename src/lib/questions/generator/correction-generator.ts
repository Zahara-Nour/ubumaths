/**
 * Correction Generator (Mode B)
 * ==============================
 *
 * Glue between `QuestionInstance.correction.generatedSteps` (declarative,
 * authored on the template) and the mathAST pedagogical pipelines
 * (`pedagogical-arithmetic`, `pedagogical-solve/linear`).
 *
 * Called automatically at the tail of `generateInstance()`. Strict early-return
 * when `generatedSteps` is absent — coupling between `instance-generator.ts`
 * and this module is intentional and unidirectional.
 *
 * On success, returns a NEW instance with `correction._renderedSteps` populated.
 * On any failure (parse error, pipeline throw, unsupported kind), returns the
 * input instance UNCHANGED and emits a `console.warn` for author debugging —
 * the UI layer (CorrectionCard) detects the absence and falls back to Mode A
 * (manual `correction.steps`) or feedback-only.
 *
 * @module questions/generator/correction-generator
 */

import { parseCustomSafe } from '#lib/mathAST/index.ts';
import { bareDecimalCommaToPoint, expectsSeparatorComma } from '#lib/mathAST/decimal-comma.ts';
import { templateGenericFunctions } from '../generic-functions';
import { readingOf } from '../formula-reading';
import type { MathNode, RelationNode } from '#lib/mathAST/types.ts';
import { isRelation } from '#lib/mathAST/guards.ts';
import { parseLatexSafe } from '#lib/mathAST/parser/index.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import type {
	PedagogicalRenderOptions,
	RenderedStep,
	SchoolLevel
} from '#lib/mathAST/common/step-renderer-base.ts';
import { generatePedagogicalArithmeticSteps } from '#lib/mathAST/pedagogical-arithmetic/pipeline.ts';
import { PedagogicalArithmeticRenderer } from '#lib/mathAST/pedagogical-arithmetic/renderer.ts';
import { extractPedagogicalTarget } from '#lib/mathAST/pedagogical-arithmetic/target-extractor.ts';
import { generatePedagogicalDifferentiationSteps } from '#lib/mathAST/pedagogical-differentiation/pipeline.ts';
import { PedagogicalDifferentiationRenderer } from '#lib/mathAST/pedagogical-differentiation/renderer.ts';
import {
	withRequestedFormStep,
	withTidyStep
} from '#lib/mathAST/pedagogical-differentiation/tidy-step.ts';
import {
	generatePedagogicalIntegrationSteps,
	PedagogicalIntegrationNotImplemented,
	PedagogicalIntegrationRenderer
} from '#lib/mathAST/pedagogical-integration/index.ts';
import type { IntegrationSchoolLevel } from '#lib/mathAST/pedagogical-integration/index.ts';
import {
	generateRemarkableValueSteps,
	rewrite
} from '#lib/mathAST/pedagogical-simplify/pipeline.ts';
import { PedagogicalSimplifyRenderer } from '#lib/mathAST/pedagogical-simplify/renderer.ts';
import {
	explainExpansion,
	type ExplainExpansionOptions
} from '#lib/mathAST/pedagogical-simplify/expand-explained.ts';
import {
	PedagogicalSimplifyNotImplemented,
	type RewriteToward
} from '#lib/mathAST/pedagogical-simplify/types.ts';
import {
	dispatchPedagogicalLimit,
	PedagogicalLimitNotImplemented,
	PedagogicalLimitRenderer
} from '#lib/mathAST/pedagogical-limits/index.ts';
import {
	generatePedagogicalDomainSteps,
	PedagogicalDomainNotImplemented,
	PedagogicalDomainRenderer,
	type PedagogicalDomainSchoolLevel
} from '#lib/mathAST/pedagogical-domain/index.ts';
import { generateLinearEquationSteps } from '#lib/mathAST/pedagogical-solve/linear.ts';
import { LinearEquationRenderer } from '#lib/mathAST/pedagogical-solve/linear-renderer.ts';
import {
	generateQuadraticEquationSteps,
	PedagogicalQuadraticNotImplemented
} from '#lib/mathAST/pedagogical-solve/quadratic.ts';
import { QuadraticEquationRenderer } from '#lib/mathAST/pedagogical-solve/quadratic-renderer.ts';
import { stepsAsShown } from '#lib/mathAST/pedagogical-solve/shown-steps.ts';
import {
	generateLinearInequalitySteps,
	UnsupportedInequalityDegree,
	PedagogicalInequalityError
} from '#lib/mathAST/pedagogical-solve/linear-inequality.ts';
import { generateQuadraticInequalitySteps } from '#lib/mathAST/pedagogical-solve/quadratic-inequality.ts';
import { generateRationalInequalitySteps } from '#lib/mathAST/pedagogical-solve/rational-inequality.ts';
import { InequalityNotSolvable } from '#lib/mathAST/solve/inequality/types.ts';
import type {
	LinearSchoolLevel,
	QuadraticSchoolLevel
} from '#lib/mathAST/pedagogical-solve/types.ts';

import type { FinalForm, GeneratedSteps, GeneratedStepsOptions, QuestionInstance } from '../types';
import { gradeLevelToSchoolLevel } from '../grade-level-to-school-level';
import { resolveExpression } from './content-resolver';
import { cleanCoefficientsAst, cleanCoefficientsCustom } from '../clean-coefficients';

// =============================================================================
// Public API
// =============================================================================

/**
 * Pre-render the pedagogical correction described by
 * `instance.correction.generatedSteps`.
 *
 * Returns a NEW instance with `correction._renderedSteps` populated, or the
 * INPUT instance unchanged when no work is needed (early-return) or when
 * generation fails (silent fallback).
 *
 * Wired into `generateInstance()`'s tail; can also be called directly on a
 * pre-built instance (e.g. tests, CLI demos).
 */
export function generateCorrection(
	instance: QuestionInstance,
	options: { cleanCoefficients?: boolean } = {}
): QuestionInstance {
	const generatedSteps = instance.correction?.generatedSteps;
	// `shared.cleanCoefficients` : les étapes partent de la formule nettoyée (`x = 5`), comme
	// l'énoncé, et non de l'écriture brute du tirage (`1x + 0 = 5`)
	const cleanCoefficients = options.cleanCoefficients === true;
	// Strict early-return : zero allocation, zero log, zero copy when Mode B
	// is not declared. Most existing questions hit this path.
	if (!generatedSteps) return instance;

	try {
		const opts: GeneratedStepsOptions = generatedSteps.options ?? {};
		const verbosity = opts.verbosity ?? 'detailed';
		const schoolLevel = resolveSchoolLevel(opts.schoolLevel, instance.grades);

		let renderedSteps: readonly RenderedStep[] | null;

		switch (generatedSteps.kind) {
			case 'arithmetic':
				renderedSteps = renderArithmetic({
					expression: generatedSteps.expression,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'linear-equation':
				renderedSteps = renderLinearEquation({
					equation: generatedSteps.equation,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'quadratic-equation':
				renderedSteps = renderQuadraticEquation({
					equation: generatedSteps.equation,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'differentiate':
			case 'integrate':
				renderedSteps =
					calculusCorrection(generatedSteps, instance, cleanCoefficients, schoolLevel, verbosity)
						?.steps ?? null;
				break;
			case 'linear-inequality':
				renderedSteps = renderLinearInequality({
					inequality: generatedSteps.inequality,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'quadratic-inequality':
				renderedSteps = renderQuadraticInequality({
					inequality: generatedSteps.inequality,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'rational-inequality':
				renderedSteps = renderRationalInequality({
					inequality: generatedSteps.inequality,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'simplify':
				renderedSteps = renderSimplify({
					expression: generatedSteps.expression,
					toward: generatedSteps.intent,
					variable: generatedSteps.variable,
					enableTrig: generatedSteps.enableTrig,
					enableLogExp: generatedSteps.enableLogExp,
					enableAbs: generatedSteps.enableAbs,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'arithmetic-from-blank':
				renderedSteps = renderArithmeticFromBlank({
					expressionName: generatedSteps.expressionName,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'limit':
				renderedSteps = renderLimit({
					expression: generatedSteps.expression,
					variable: generatedSteps.variable,
					approach: generatedSteps.approach,
					direction: generatedSteps.direction,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
			case 'domain':
				renderedSteps = renderDomain({
					expression: generatedSteps.expression,
					variable: generatedSteps.variable,
					instance,
					cleanCoefficients,
					schoolLevel,
					verbosity
				});
				break;
		}

		if (renderedSteps === null) return instance;

		return {
			...instance,
			correction: {
				...instance.correction,
				_renderedSteps: renderedSteps
			}
		};
	} catch (err) {
		console.warn(
			`[generateCorrection] failed to generate steps for template ${instance.templateId}:`,
			err
		);
		return instance;
	}
}

// =============================================================================
// Internal — pipeline dispatchers
// =============================================================================

interface ArithmeticDispatch {
	readonly expression: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderArithmetic({
	expression,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: ArithmeticDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(expression, instance, cleanCoefficients);
	if (node === null) return null;

	// Refuse a relation node in the arithmetic kind — the author meant to use
	// `linear-equation`. Silent fallback so a swap-of-kind doesn't crash the UI.
	if (node.type === 'relation') return null;

	const target = extractPedagogicalTarget(instance);
	const result = generatePedagogicalArithmeticSteps(node, {
		schoolLevel,
		target,
		verbosity
	});

	const renderer = new PedagogicalArithmeticRenderer();
	const renderOptions: PedagogicalRenderOptions = { schoolLevel, verbosity };
	return renderer.renderAll(result.steps, renderOptions);
}

interface ArithmeticFromBlankDispatch {
	readonly expressionName: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

/**
 * Reuse a named expression already declared in the statement (via the
 * `<<expr:NAME>>` marker convention) instead of requiring the author to
 * duplicate it on the correction.
 *
 * `expr.value` is captured post variable resolution by `instance-generator.ts`,
 * so we parse it directly with `parseCustomSafe` instead of going through
 * `parseExpression` — the latter would re-run `resolveExpression`, which also
 * runs `resolveColorReferences` and could mutate a string that happens to
 * resemble a color/template reference. Direct parsing keeps the contract crisp.
 *
 * Silent fallback to Mode A on any of:
 *   - expressionName not declared on `instance.expressions[]`
 *   - `expr.value` undefined (test mocks may omit it)
 *   - parse failure
 *   - parsed node is a relation (use `linear-equation` / `quadratic-equation`)
 */
function renderArithmeticFromBlank({
	expressionName,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: ArithmeticFromBlankDispatch): readonly RenderedStep[] | null {
	const expr = instance.expressions?.find((e) => e.name === expressionName);
	if (!expr || !expr.value) return null;

	const parseResult = parseCustomSafe(expr.value.trim(), readingOf(instance));
	const node =
		parseResult.ast && cleanCoefficients ? cleanCoefficientsAst(parseResult.ast) : parseResult.ast;
	if (!node) return null;
	if (node.type === 'relation') return null;

	const target = extractPedagogicalTarget(instance);
	const result = generatePedagogicalArithmeticSteps(node, {
		schoolLevel,
		target,
		verbosity
	});

	const renderer = new PedagogicalArithmeticRenderer();
	const renderOptions: PedagogicalRenderOptions = { schoolLevel, verbosity };
	return renderer.renderAll(result.steps, renderOptions);
}

interface LinearEquationDispatch {
	readonly equation: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderLinearEquation({
	equation,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: LinearEquationDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(equation, instance, cleanCoefficients);
	if (node === null) return null;

	// Linear equations require a relation; reject anything else silently.
	if (node.type !== 'relation') return null;
	// TypeScript does not narrow MathNode to RelationNode via the .type check
	// above (MathNode is a structural union without a single discriminator that
	// the compiler can fold). The cast is safe — the guard guarantees the type.
	const typedRelation = node as RelationNode;

	// `LinearSchoolLevel` excludes 'primaire' (linear algebra not in primary
	// curriculum). Bump primaire→college so a CM2 question with a misplaced
	// linear-equation declaration still produces something useful.
	const linearLevel: LinearSchoolLevel = schoolLevel === 'primaire' ? 'college' : schoolLevel;
	const values = withRemarkableValues(typedRelation, isRelation, {
		schoolLevel: linearLevel,
		verbosity
	});
	const relationNode = values.node;

	const steps = generateLinearEquationSteps(relationNode, { level: linearLevel });
	const renderer = new LinearEquationRenderer();
	const renderOptions: PedagogicalRenderOptions = {
		schoolLevel: linearLevel,
		verbosity
	};
	// Les étapes écrites comme la réponse : décimaux tapés gardés (lot 5f-4)
	return values.before(renderer.renderAll(stepsAsShown(steps, relationNode), renderOptions));
}

interface QuadraticEquationDispatch {
	readonly equation: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderQuadraticEquation({
	equation,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: QuadraticEquationDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(equation, instance, cleanCoefficients);
	if (node === null) return null;

	if (node.type !== 'relation') return null;
	const typedRelation = node as RelationNode;

	// `QuadraticSchoolLevel` excludes 'primaire' AND 'college' (the second-degree
	// formula is not in the syllabus before 1ère). Bump those levels to 'lycee'
	// so a misplaced quadratic-equation declaration on a sub-1ère question
	// still produces something useful.
	const quadraticLevel: QuadraticSchoolLevel =
		schoolLevel === 'primaire' || schoolLevel === 'college' ? 'lycee' : schoolLevel;
	const values = withRemarkableValues(typedRelation, isRelation, {
		schoolLevel: quadraticLevel,
		verbosity
	});
	const relationNode = values.node;

	let steps;
	try {
		steps = generateQuadraticEquationSteps(relationNode, { level: quadraticLevel });
	} catch (err) {
		// V1 scope refusal (parametric coefficients, etc.) → silent fallback to
		// Mode A. Any other Error type re-throws upstream (caught by the parent
		// try/catch in `generateCorrection`).
		if (err instanceof PedagogicalQuadraticNotImplemented) return null;
		throw err;
	}

	const renderer = new QuadraticEquationRenderer();
	const renderOptions: PedagogicalRenderOptions = {
		schoolLevel: quadraticLevel,
		verbosity
	};
	// Les étapes écrites comme la réponse : `S = {−√2/2 ; √2/2}` (lot 5f-4)
	return values.before(renderer.renderAll(stepsAsShown(steps, relationNode), renderOptions));
}

interface LinearInequalityDispatch {
	readonly inequality: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderLinearInequality({
	inequality,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: LinearInequalityDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(inequality, instance, cleanCoefficients);
	if (node === null) return null;

	// Linear inequalities require a relation; reject anything else silently.
	if (node.type !== 'relation') return null;
	const typedRelation = node as RelationNode;

	// `LinearSchoolLevel` excludes 'primaire' (algebra not in primary curriculum).
	// Bump primaire→college so a misplaced declaration still produces output.
	const linearLevel: LinearSchoolLevel = schoolLevel === 'primaire' ? 'college' : schoolLevel;
	const values = withRemarkableValues(typedRelation, isRelation, {
		schoolLevel: linearLevel,
		verbosity
	});
	const relationNode = values.node;

	let steps;
	try {
		steps = generateLinearInequalitySteps(relationNode, { level: linearLevel });
	} catch (err) {
		// V1 scope refusals (degree ≥ 2, parametric coefficients, equality) →
		// silent fallback to Mode A. Anything else re-throws upstream.
		if (
			err instanceof UnsupportedInequalityDegree ||
			err instanceof InequalityNotSolvable ||
			err instanceof PedagogicalInequalityError
		) {
			return null;
		}
		throw err;
	}

	const renderer = new LinearEquationRenderer();
	const renderOptions: PedagogicalRenderOptions = {
		schoolLevel: linearLevel,
		verbosity
	};
	return values.before(renderer.renderAll(steps, renderOptions));
}

interface QuadraticInequalityDispatch {
	readonly inequality: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderQuadraticInequality({
	inequality,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: QuadraticInequalityDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(inequality, instance, cleanCoefficients);
	if (node === null) return null;

	if (node.type !== 'relation') return null;
	const typedRelation = node as RelationNode;

	// `QuadraticSchoolLevel` excludes 'primaire' AND 'college'. Bump those levels
	// to 'lycee' so a misplaced declaration still produces output.
	const quadraticLevel: QuadraticSchoolLevel =
		schoolLevel === 'primaire' || schoolLevel === 'college' ? 'lycee' : schoolLevel;
	const values = withRemarkableValues(typedRelation, isRelation, {
		schoolLevel: quadraticLevel,
		verbosity
	});
	const relationNode = values.node;

	let steps;
	try {
		steps = generateQuadraticInequalitySteps(relationNode, { level: quadraticLevel });
	} catch (err) {
		// V1 scope refusals (degree ≥ 3, parametric coefficients, equality,
		// quadratic-not-implemented) → silent fallback to Mode A.
		if (
			err instanceof UnsupportedInequalityDegree ||
			err instanceof InequalityNotSolvable ||
			err instanceof PedagogicalInequalityError ||
			err instanceof PedagogicalQuadraticNotImplemented
		) {
			return null;
		}
		throw err;
	}

	const renderer = new QuadraticEquationRenderer();
	const renderOptions: PedagogicalRenderOptions = {
		schoolLevel: quadraticLevel,
		verbosity
	};
	// Les étapes écrites comme la conclusion : décimaux tapés gardés (Q50)
	return values.before(renderer.renderAll(stepsAsShown(steps, relationNode), renderOptions));
}

interface RationalInequalityDispatch {
	readonly inequality: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderRationalInequality({
	inequality,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: RationalInequalityDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(inequality, instance, cleanCoefficients);
	if (node === null) return null;

	if (node.type !== 'relation') return null;
	const typedRelation = node as RelationNode;

	// Rational fractions are taught at lycée + ; bump lower levels.
	const rationalLevel: QuadraticSchoolLevel =
		schoolLevel === 'primaire' || schoolLevel === 'college' ? 'lycee' : schoolLevel;
	const values = withRemarkableValues(typedRelation, isRelation, {
		schoolLevel: rationalLevel,
		verbosity
	});
	const relationNode = values.node;

	let steps;
	try {
		steps = generateRationalInequalitySteps(relationNode, { level: rationalLevel });
	} catch (err) {
		// V1 scope refusals → silent fallback to Mode A.
		if (
			err instanceof UnsupportedInequalityDegree ||
			err instanceof InequalityNotSolvable ||
			err instanceof PedagogicalInequalityError
		) {
			return null;
		}
		throw err;
	}

	// Reuses `QuadraticEquationRenderer` (now polyvalent — handles rational
	// kinds since palier 3).
	const renderer = new QuadraticEquationRenderer();
	const renderOptions: PedagogicalRenderOptions = {
		schoolLevel: rationalLevel,
		verbosity
	};
	// Les étapes écrites comme la conclusion : décimaux tapés gardés (Q50)
	return values.before(renderer.renderAll(stepsAsShown(steps, relationNode), renderOptions));
}

/** Les étapes d'une dérivée ou d'une primitive, et la réponse sur laquelle elles finissent. */
interface CalculusCorrection {
	readonly steps: readonly RenderedStep[];
	/**
	 * f′, ou F sans « + C » ; la valeur pour une intégrale à bornes, `null` quand
	 * f n'y est pas définie (V28 : les étapes disent le refus)
	 */
	readonly final: MathNode | null;
}

type CalculusDeclaration = Extract<GeneratedSteps, { kind: 'differentiate' | 'integrate' }>;

function calculusCorrection(
	generatedSteps: CalculusDeclaration,
	instance: QuestionInstance,
	cleanCoefficients: boolean,
	schoolLevel: SchoolLevel,
	verbosity: 'summarized' | 'detailed'
): CalculusCorrection | null {
	if (generatedSteps.kind === 'differentiate') {
		return renderDifferentiate({
			expression: generatedSteps.expression,
			variable: generatedSteps.variable ?? 'x',
			finalForm: generatedSteps.finalForm,
			instance,
			cleanCoefficients,
			schoolLevel,
			verbosity
		});
	}
	return renderIntegrate({
		expression: generatedSteps.expression,
		variable: generatedSteps.variable,
		definite: generatedSteps.definite,
		finalForm: generatedSteps.finalForm,
		instance,
		cleanCoefficients,
		schoolLevel,
		verbosity
	});
}

/**
 * La réponse sur laquelle finit la correction automatique d'une dérivée ou
 * d'une primitive (sans « + C »), en LaTeX ; `null` pour une autre correction
 * ou si rien n'est généré. Pour la garde E1 de la vérification du modèle (Q37) :
 * la correction doit passer le juge de la forme exigée de l'élève.
 */
export function calculusFinalAnswerLatex(
	instance: QuestionInstance,
	options: { cleanCoefficients?: boolean } = {}
): string | null {
	const generatedSteps = instance.correction?.generatedSteps;
	if (generatedSteps?.kind !== 'differentiate' && generatedSteps?.kind !== 'integrate') {
		return null;
	}
	try {
		const opts: GeneratedStepsOptions = generatedSteps.options ?? {};
		const correction = calculusCorrection(
			generatedSteps,
			instance,
			options.cleanCoefficients === true,
			resolveSchoolLevel(opts.schoolLevel, instance.grades),
			opts.verbosity ?? 'detailed'
		);
		return correction?.final ? toLatex(correction.final) : null;
	} catch {
		return null;
	}
}

interface DifferentiateDispatch {
	readonly expression: string;
	readonly variable: string;
	/** Forme de la réponse finale demandée par l'énoncé (D4) */
	readonly finalForm?: FinalForm;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderDifferentiate({
	expression,
	variable,
	finalForm,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: DifferentiateDispatch): CalculusCorrection | null {
	const node = parseExpression(expression, instance, cleanCoefficients);
	if (node === null) return null;

	// Differentiation expects an expression — refuse a relation silently.
	if (node.type === 'relation') return null;

	const result = generatePedagogicalDifferentiationSteps(node, {
		variable,
		schoolLevel,
		verbosity
	});

	const renderer = new PedagogicalDifferentiationRenderer();
	const renderOptions: PedagogicalRenderOptions = { schoolLevel, verbosity };
	// La dernière ligne est la dérivée RANGÉE : sans cette étape, la correction
	// finissait sur `e^{3x} 3` ou `\cos x + (-\sin x)` (2026-10-06)
	const tidied = withTidyStep(
		renderer.renderAll(result.steps, renderOptions),
		result.derivative,
		node
	);
	const done = finalForm === undefined ? tidied : withRequestedFormStep(tidied, finalForm, node);
	return { steps: done.steps, final: done.derivative };
}

interface IntegrateDispatch {
	readonly expression: string;
	readonly variable?: string;
	readonly definite?: { readonly lower: string; readonly upper: string };
	/** Forme de la primitive demandée par l'énoncé (D4) ; ignorée avec des bornes (Q36) */
	readonly finalForm?: FinalForm;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderIntegrate({
	expression,
	variable,
	definite,
	finalForm,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: IntegrateDispatch): CalculusCorrection | null {
	const node = parseExpression(expression, instance, cleanCoefficients);
	if (node === null) return null;

	// Integration expects an expression — refuse a relation silently.
	if (node.type === 'relation') return null;

	// `IntegrationSchoolLevel` excludes `primaire` and `college` (integration
	// is not on the syllabus before Terminale). Bump those levels to `lycee`
	// so a misplaced declaration still produces something useful.
	const integrationLevel: IntegrationSchoolLevel =
		schoolLevel === 'primaire' || schoolLevel === 'college' ? 'lycee' : schoolLevel;

	let definiteParsed: { lower: MathNode; upper: MathNode } | undefined;
	if (definite) {
		const lowerNode = parseExpression(definite.lower, instance, cleanCoefficients);
		const upperNode = parseExpression(definite.upper, instance, cleanCoefficients);
		if (lowerNode === null || upperNode === null) return null;
		definiteParsed = { lower: lowerNode, upper: upperNode };
	}

	let result;
	try {
		result = generatePedagogicalIntegrationSteps(node, {
			level: integrationLevel,
			variable,
			verbosity,
			definite: definiteParsed,
			finalForm
		});
	} catch (err) {
		// V1 scope refusals (partial fractions, cyclic IPP, parametric…) →
		// silent fallback to Mode A. Anything else re-throws upstream.
		if (err instanceof PedagogicalIntegrationNotImplemented) return null;
		throw err;
	}

	const renderer = new PedagogicalIntegrationRenderer();
	const renderOptions: PedagogicalRenderOptions = {
		schoolLevel: integrationLevel,
		verbosity
	};
	return {
		steps: renderer.renderAll(result.steps, renderOptions),
		final: result.value ?? result.antiderivative ?? null
	};
}

interface SimplifyDispatch {
	readonly expression: string;
	readonly toward: RewriteToward;
	readonly variable?: string;
	readonly enableTrig?: boolean;
	readonly enableLogExp?: boolean;
	readonly enableAbs?: boolean;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

function renderSimplify({
	expression,
	toward,
	variable,
	enableTrig,
	enableLogExp,
	enableAbs,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: SimplifyDispatch): readonly RenderedStep[] | null {
	const node = parseExpression(expression, instance, cleanCoefficients);
	if (node === null) return null;

	// `expanded` : la rédaction partagée avec l'atelier, jamais la trace du pipeline
	if (toward === 'expanded') {
		return renderExpansion(node, {
			schoolLevel,
			verbosity,
			pipeline: { variable, enableTrig, enableLogExp, enableAbs }
		});
	}

	let result;
	try {
		result = rewrite(node, {
			toward,
			schoolLevel,
			variable,
			enableTrig,
			enableLogExp,
			enableAbs,
			verbosity
		});
	} catch (err) {
		// V1 scope refusals (matrices, inequations, piecewise…) → silent
		// fallback to Mode A. Anything else re-throws upstream.
		if (err instanceof PedagogicalSimplifyNotImplemented) return null;
		throw err;
	}

	const renderer = new PedagogicalSimplifyRenderer();
	const renderOptions: PedagogicalRenderOptions = { schoolLevel, verbosity };
	return renderer.renderAll(result.steps, renderOptions);
}

/**
 * ⚠️ Ni `variable` ni les `enable*` du modèle : la rédaction range toujours les
 * termes selon x (`MAIN_VARIABLE` d'`expand-order.ts`) — `(2t-1)(t+3)` donne
 * le même résultat avec ou sans `variable: 't'`.
 */
interface ExpansionDispatch {
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
	readonly pipeline: ExplainExpansionOptions['pipeline'];
}

/**
 * `kind: 'simplify'`, `intent: 'expanded'` : les étapes rédigées comme au
 * tableau par `explainExpansion` — exactement le « Comment ? » de `.développer`
 * dans l'atelier (décision de David du 2026-10-14, option B : une intention,
 * une seule rédaction). `summarized` montre la version résumée (chaque ligne
 * à × fondue dans le calcul qui la suit). Les décimaux suivent l'expression de
 * l'énoncé : un décimal écrit donne des décimaux, sinon des fractions.
 *
 * ⚠️ Repli silencieux au Mode A — comme pour `PedagogicalSimplifyNotImplemented`
 * — quand il n'y a rien à rédiger : une équation (on développe une
 * expression), rien à développer, une réponse que le pipeline n'a pas su finir,
 * ou une rédaction qui renonce (`writeExpandSteps` rend `null` : une somme sous
 * une fonction, une racine, dans un exposant ou une fraction). JAMAIS de repli
 * sur la trace du pipeline : produits collés (« 2x1 »), la même ligne jusqu'à
 * 13 fois, distribution cachée (mesuré le 2026-10-14). La correction écrite
 * par l'auteur, ou le seul feedback, valent mieux que des étapes illisibles.
 */
function renderExpansion(
	node: MathNode,
	{ schoolLevel, verbosity, pipeline }: ExpansionDispatch
): readonly RenderedStep[] | null {
	if (node.type === 'relation') return null;

	let explained;
	try {
		explained = explainExpansion(node, { schoolLevel, pipeline });
	} catch (err) {
		// Hors du périmètre du module (matrices, inéquations…) : retour silencieux au Mode A
		if (err instanceof PedagogicalSimplifyNotImplemented) return null;
		throw err;
	}

	if (explained.kind !== 'expanded' || explained.steps === null) return null;
	return verbosity === 'summarized' ? explained.steps.summarized : explained.steps.detailed;
}

interface LimitDispatch {
	readonly expression: string;
	readonly variable?: string;
	readonly approach: string;
	readonly direction?: 'left' | 'right' | 'both';
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

/**
 * Render the pedagogical step trace for `kind: 'limit'`.
 *
 * `dispatchPedagogicalLimit` accepts the LaTeX-like custom-syntax strings
 * directly (handled by `parseCustomSafe` internally), so we do NOT pre-parse
 * here — we DO resolve the `{{vars}}` template tokens against the instance's
 * resolved variables, mirroring the convention of the other `kind`s.
 *
 * Silent fallback to Mode A on:
 *   - `PedagogicalLimitNotImplemented` (primaire/college, L'Hôpital required
 *     at lycée, V1 strategy refusal, parse error in expression/approach).
 * Anything else re-throws to the outer `console.warn` catch.
 */
function renderLimit({
	expression,
	variable,
	approach,
	direction,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: LimitDispatch): readonly RenderedStep[] | null {
	// Limits are not on the syllabus before Tle ; bump primaire/college so
	// a misplaced declaration still produces something useful at the lycée
	// vocabulary level.
	const limitLevel: SchoolLevel =
		schoolLevel === 'primaire' || schoolLevel === 'college' ? 'lycee' : schoolLevel;

	const resolvedExpression = resolveForSteps(expression, instance, cleanCoefficients);
	const resolvedApproach = resolveExpression(approach, instance.resolvedVariables ?? []).trim();

	let result;
	try {
		result = dispatchPedagogicalLimit({
			expression: resolvedExpression,
			variable: variable ?? 'x',
			approach: resolvedApproach,
			direction,
			schoolLevel: limitLevel,
			verbosity
		});
	} catch (err) {
		// V1 scope refusals (L'Hôpital at lycée, parse error, no strategy
		// applied, …) → silent fallback to Mode A. Anything else re-throws.
		if (err instanceof PedagogicalLimitNotImplemented) return null;
		throw err;
	}

	const renderer = new PedagogicalLimitRenderer();
	const renderOptions: PedagogicalRenderOptions = { schoolLevel: limitLevel, verbosity };
	return renderer.renderAll(result.steps, renderOptions);
}

interface DomainDispatch {
	readonly expression: string;
	readonly variable?: string;
	readonly instance: QuestionInstance;
	/** Option du modèle : la formule de départ est nettoyée comme dans l'énoncé */
	readonly cleanCoefficients: boolean;
	readonly schoolLevel: SchoolLevel;
	readonly verbosity: 'summarized' | 'detailed';
}

/**
 * Render the pedagogical step trace for `kind: 'domain'`.
 *
 * Resolves `{{vars}}` template tokens against the instance's resolved
 * variables (same convention as the other kinds), then dispatches to the
 * pedagogical pipeline.
 *
 * Silent fallback to Mode A on:
 *   - `PedagogicalDomainNotImplemented` (primaire/college bumped, V1 MVP
 *     scope refusal, out-of-MVP rule emitted, parse error).
 * Anything else re-throws to the outer `console.warn` catch.
 */
function renderDomain({
	expression,
	variable,
	instance,
	cleanCoefficients,
	schoolLevel,
	verbosity
}: DomainDispatch): readonly RenderedStep[] | null {
	// Domain of definition is on the syllabus from 2nde onwards; bump
	// primaire/college so a misplaced declaration still produces something
	// useful at the lycée vocabulary level.
	const domainLevel: PedagogicalDomainSchoolLevel =
		schoolLevel === 'primaire' || schoolLevel === 'college' ? 'lycee' : schoolLevel;

	const renderOptions: PedagogicalRenderOptions = { schoolLevel: domainLevel, verbosity };

	const parsed = parseLatexSafe(resolveForSteps(expression, instance, cleanCoefficients));
	if (parsed.errors.length > 0 || !parsed.ast) return null;
	const typed = parsed.ast;
	const values = withRemarkableValues(
		typed,
		(node): node is MathNode => node !== undefined,
		renderOptions
	);
	const domainSteps = (node: MathNode) => {
		try {
			return generatePedagogicalDomainSteps(node, {
				variable: variable ?? 'x',
				schoolLevel: domainLevel,
				verbosity
			}).steps;
		} catch (err) {
			// V1 MVP scope refusals → silent fallback to Mode A.
			if (err instanceof PedagogicalDomainNotImplemented) return null;
			throw err;
		}
	};

	const renderer = new PedagogicalDomainRenderer();
	const steps = domainSteps(values.node);
	if (steps !== null) return values.before(renderer.renderAll(steps, renderOptions));
	// Une valeur nulle au dénominateur (`1/cos(π/2)`) : l'expression telle quelle
	const typedSteps = values.node === typed ? null : domainSteps(typed);
	return typedSteps && renderer.renderAll(typedSteps, renderOptions);
}

// =============================================================================
// Internal — helpers
// =============================================================================

/**
 * Les valeurs remarquables calculées d'abord, avec leur étape, comme dans
 * l'Atelier (D31 et D32, David, 2026-11-24) : `cos(π/3)x = 1` se corrige comme
 * `½x = 1`. Sans valeur remarquable, ou avant le lycée, rien ne change.
 */
function withRemarkableValues<T extends MathNode>(
	node: T,
	isExpected: (result: MathNode) => result is T,
	{ schoolLevel, verbosity }: PedagogicalRenderOptions
): { readonly node: T; readonly before: (steps: readonly RenderedStep[]) => RenderedStep[] } {
	const { result, steps } = generateRemarkableValueSteps(node, { schoolLevel });
	if (steps.length === 0 || !isExpected(result)) return { node, before: (rest) => [...rest] };
	const values = new PedagogicalSimplifyRenderer().renderAll(steps, { schoolLevel, verbosity });
	return {
		node: result,
		before: (rest) => [...values, ...rest].map((step, index) => ({ ...step, id: index + 1 }))
	};
}

/**
 * Resolve `{{vars}}` in a template string against the instance's resolved
 * variables, then parse the result as a mathAST node. Returns `null` on parse
 * failure (caller falls back silently). Fonctions déclarées par le modèle lues
 * comme fonctions (`P(x)`), défauts du parseur sinon.
 */
function parseExpression(
	template: string,
	instance: QuestionInstance,
	cleanCoefficients: boolean
): MathNode | null {
	// Une formule à lire : une durée reste UNE grandeur (2026-11-03)
	const resolved = resolveExpression(template, instance.resolvedVariables ?? [], undefined, {
		durations: 'single'
	});
	const ast = parseWithDecimalComma(resolved.trim(), instance);
	if (!ast) return null;
	return cleanCoefficients ? cleanCoefficientsAst(ast) : ast;
}

/**
 * Lit la formule ; si le parseur la refuse et qu'aucune virgule n'y est séparatrice,
 * relit ses virgules nues entre deux chiffres comme décimales (`0,6x^2-0,6`, écrit par
 * l'auteur à la française). Une formule déjà lisible n'est jamais relue.
 */
function parseWithDecimalComma(formula: string, instance: QuestionInstance): MathNode | null {
	const reading = readingOf(instance);
	const parsed = parseCustomSafe(formula, reading).ast;
	if (parsed || !formula.includes(',') || expectsSeparatorComma(formula)) return parsed ?? null;
	return parseCustomSafe(bareDecimalCommaToPoint(formula), reading).ast ?? null;
}

/**
 * Formule de départ d'un pipeline qui lit une chaîne (limite, ensemble de définition) :
 * variables résolues, puis nettoyée si le modèle le demande.
 */
function resolveForSteps(
	template: string,
	instance: QuestionInstance,
	cleanCoefficients: boolean
): string {
	const resolved = resolveExpression(template, instance.resolvedVariables ?? [], undefined, {
		durations: 'single'
	}).trim();
	return cleanCoefficients
		? cleanCoefficientsCustom(
				resolved,
				templateGenericFunctions(instance.genericFunctions),
				instance.capitalPairs
			)
		: resolved;
}

/**
 * Resolve the effective school level for the rendering pipelines.
 *
 * - `'auto'` (default) ⇒ map the instance's `grades` via `gradeLevelToSchoolLevel`.
 * - explicit `SchoolLevel` ⇒ used as-is.
 */
function resolveSchoolLevel(
	option: GeneratedStepsOptions['schoolLevel'],
	grades: QuestionInstance['grades']
): SchoolLevel {
	if (!option || option === 'auto') {
		return gradeLevelToSchoolLevel(grades);
	}
	return option;
}
