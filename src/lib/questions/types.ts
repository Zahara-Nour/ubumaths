/**
 * Question Bank System - Type Definitions
 * ========================================
 *
 * This file defines the complete type system for the mathematical question bank,
 * including templates, instances, random number generation, and validation.
 *
 * Key Features:
 * - Support for variables in random expressions: {{random:{{min}}..{{max}}}}
 * - Multiple question types (numerical, algebraic, QCM, fill-in-blanks)
 * - Complex exclusion patterns (values, ranges, variables)
 * - Precision types for numerical answers
 *
 * Uses shared parameterization library for variable resolution and random generation.
 *
 * @module questions/types
 */

// ============================================================================
// SHARED PARAMETERIZATION TYPES
// ============================================================================

import { COURSE_INTENTS, readIntent, type TemplateIntent } from './template-intent';
import type {
	Variable as SharedVariable,
	ResolvedVariable as SharedResolvedVariable,
	RandomSpec as SharedRandomSpec,
	NumberOrVariable as SharedNumberOrVariable,
	Exclusion as SharedExclusion,
	DisplayOptions,
	TemplateMarkdown,
	ResolvedMarkdown
} from '#lib/ubumark/index.ts';
import type { AnswerAssumptions } from '#lib/math/index.ts';

// Re-export shared types for convenience
export type NumberOrVariable = SharedNumberOrVariable;
export type Exclusion = SharedExclusion;
export type { DisplayOptions } from '#lib/ubumark/index.ts';

// ============================================================================
// GRADE LEVELS (re-exported from unified system)
// ============================================================================

// Import from unified grade system - single source of truth
import { type GradeCode } from '#lib/types/grades.ts';
export { GRADE_CODES, GRADES, type GradeCode } from '#lib/types/grades.ts';

// Import from mathAST pedagogical layer (used by Mode B `generatedSteps`)
import type { RenderedStep, SchoolLevel } from '#lib/mathAST/common/step-renderer-base.ts';
import type { CapitalPairs } from '#lib/mathAST/parser/types.ts';
import type { SuperfluRuleId } from '#lib/mathAST/superflu/rules.ts';
import type { CalculatorOption } from '#lib/calculator/question.ts';
import type { ConstructionCheck } from '#lib/ubumark/types/construction.ts';
import type { HiddenCellKind } from '#lib/ubumark/types/variation-table.ts';

/**
 * French educational grade levels
 *
 * Backward compatibility alias - prefer GradeCode in new code.
 *
 * NOTE: The old type included 'SPE_1', 'SPE_T', 'STMG' which are now
 * '1_SPE', 'T_SPE', '1_TECHNO', 'T_TECHNO' in the unified system.
 * See mapLegacyGradeCode() in utils/grades.ts for migration.
 */
export type GradeLevel = GradeCode;

// ============================================================================
// QUESTION TYPES
// ============================================================================

/**
 * Question type.
 *
 * - `fill_in_blanks`: question à cases (un QCM est une question réduite à une
 *   case choix, bloc ```choix — ADR 0033)
 * - `course_card`: carte de cours (recto = énoncé, verso = correction), sans
 *   case. Jamais inférée : marqueur explicite `options.courseCard`.
 *
 * Use `getQuestionType()` to derive from a template or instance.
 */
export type QuestionType = 'fill_in_blanks' | 'course_card';

/** Libellés français des types (badges, filtres, sélecteurs). */
export const QUESTION_TYPE_LABELS: Record<QuestionType, string> = {
	fill_in_blanks: 'À trous',
	course_card: 'Carte de cours'
};

/**
 * Carte de cours ? Le marqueur est le booléen `options.courseCard === true`.
 *
 * `options` vient d'une colonne jsonb (ou d'une instance générée côté client) :
 * la fonction la sonde elle-même.
 */
export function isCourseCard(q: { options?: unknown }): boolean {
	const options = q.options;
	return (
		typeof options === 'object' &&
		options !== null &&
		'courseCard' in options &&
		(options as { courseCard?: unknown }).courseCard === true
	);
}

/**
 * Question de cours ? Intention Cours ou Méthode (ADR 0057, `readIntent`) : la
 * question vérifie une connaissance ou la compréhension du cours (définition,
 * propriété, méthode). Une carte de cours est TOUJOURS une question de cours.
 *
 * Fonctionne sur un modèle comme sur une instance (qui recopie `options`).
 */
export function isCourseQuestion(q: { options?: unknown }): boolean {
	const intent = readIntent(q);
	return intent !== null && COURSE_INTENTS.includes(intent);
}

/**
 * Type d'une question : carte de cours (marqueur explicite), sinon à cases.
 *
 * Works on templates, instances, or any object with optional `options`.
 */
export function getQuestionType(q: { options?: unknown }): QuestionType {
	return isCourseCard(q) ? 'course_card' : 'fill_in_blanks';
}

// ============================================================================
// PRECISION TYPES
// ============================================================================

/**
 * Precision configuration for numerical answers
 *
 * @example Exact value
 * { type: 'none' }
 *
 * @example 2 decimal places
 * { type: 'decimal', digits: 2 }
 *
 * @example 3 significant figures
 * { type: 'significant', digits: 3 }
 *
 * @example Absolute tolerance ±0.01
 * { type: 'tolerance', tolerance: 0.01, mode: 'absolute' }
 *
 * @example Relative tolerance ±1%
 * { type: 'tolerance', tolerance: 0.01, mode: 'relative' }
 */
export type PrecisionType =
	| { type: 'none' } // Exact value required
	| { type: 'decimal'; digits: number } // Decimal places
	| { type: 'significant'; digits: number } // Significant figures
	| { type: 'magnitude'; digits: number } // Order of magnitude (10^digits)
	| {
			type: 'tolerance';
			tolerance: number; // Tolerance value
			mode: 'absolute' | 'relative'; // Tolerance mode
	  };

// ============================================================================
// VARIABLES
// ============================================================================

/**
 * Variable definition in a question template
 *
 * Uses shared Variable type from parameterization library.
 * Variables are resolved in declaration order and can reference
 * previously defined variables.
 *
 * Expression syntax:
 * - {{otherVar}} - Reference to another variable
 * - {{random:1..10}} - Random integer from 1 to 10
 * - {{random:{{min}}..{{max}}}} - Random with variable bounds
 * - {{random:2.3}} - Random decimal (2 digits before, 3 after)
 * - {{random:1..10!5,7}} - Random excluding 5 and 7
 * - {{random:1..100!{{excluded}}}} - Random excluding variable value
 * - {{eval:expression}} - Evaluate mathematical expression
 *
 * @example Simple random
 * { name: 'a', expression: '{{random:1..10}}' }
 *
 * @example Variable bounds
 * { name: 'max', expression: '20' }
 * { name: 'value', expression: '{{random:1..{{max}}}}' }
 *
 * @example Exclusion
 * { name: 'a', expression: '{{random:1..10}}' }
 * { name: 'b', expression: '{{random:1..10!{{a}}}}' }
 */
export type QuestionVariable = SharedVariable;

// ============================================================================
// QUESTION VARIATIONS
// ============================================================================

/** Nature d'une réponse qui n'est pas une expression (voir `TemplateBlank.answerKind`) */
export type AnswerKind =
	| 'intervalles'
	| 'equation'
	| 'vecteur'
	| 'matrice'
	| 'primitive'
	| 'solution-ed'
	| 'resolution'
	| 'droite-parametrique';

/** Valeurs de `AnswerKind` (schémas Zod, éditeur) */
export const ANSWER_KINDS = [
	'intervalles',
	'equation',
	'vecteur',
	'matrice',
	'primitive',
	'solution-ed',
	'resolution',
	'droite-parametrique'
] as const satisfies readonly AnswerKind[];

/**
 * Jugement d'une case « solution-ed » (voir `TemplateBlank.solutionMode`) :
 * `'une'` (défaut) = une solution quelconque ; `'generale'` = la solution
 * générale, qui dépend d'une constante libre.
 */
export type SolutionMode = 'generale' | 'une';

/** Valeurs de `SolutionMode` (schémas Zod, éditeur) */
export const SOLUTION_MODES = ['generale', 'une'] as const satisfies readonly SolutionMode[];

/**
 * Réglages d'une case « primitive » ou « solution-ed » (voir `TemplateBlank`),
 * communs au modèle, à `blankDefaults` et à l'instance.
 */
export interface CalculusBlankFields {
	/** Case `primitive` : fonction dont on cherche une primitive (`3x^2`) */
	integrand?: string;
	/** Cases `primitive`, `solution-ed` et `resolution` : variable (défaut `x`) */
	variable?: string;
	/** Case `primitive` : intervalle d'étude facultatif (`]0;+\infty[`) */
	interval?: string;
	/**
	 * Case `solution-ed` : équation différentielle du 1er ordre (`y'=2y-6`) ;
	 * case `resolution` : équation de l'énoncé (`{{a}}x+{{b}}={{c}}`)
	 */
	equation?: string;
	/** Case `solution-ed` : voir `SolutionMode` */
	solutionMode?: SolutionMode;
	/** Case `solution-ed` : nom de la fonction inconnue (défaut `y`) */
	function?: string;
	/** Case `solution-ed`, mode `une` : condition initiale facultative (`y(0)=4`) */
	initial?: string;
	/**
	 * Case `resolution` : nombre de lignes exigé (défaut 1 : `x = 4` seul est juste ;
	 * 2 = au moins une étape avant la conclusion)
	 */
	minLines?: number;
}

/**
 * Jugement d'une case « vecteur » (voir `TemplateBlank.vectorMode`) :
 * `'exact'` = mêmes coordonnées ; `'colineaire'` = tout vecteur colinéaire non nul.
 */
export type VectorMode = 'exact' | 'colineaire';

/** Valeurs de `VectorMode` (schémas Zod, éditeur) */
export const VECTOR_MODES = ['exact', 'colineaire'] as const satisfies readonly VectorMode[];

/**
 * Default validation settings applied to all blanks in a question.
 * Per-blank fields override these when defined.
 */
export interface BlankDefaults extends CalculusBlankFields {
	precision?: PrecisionType;
	requiredForm?: RequiredForm;
	/** Prevent French digit grouping in prefilled values (insert {} between digits) */
	removeSpaces?: boolean;
	/** Voir `TemplateBlank.rulesSuffice` */
	rulesSuffice?: boolean;
	/** Voir `TemplateBlank.acceptDecimal` */
	acceptDecimal?: boolean;
	/** Voir `TemplateBlank.acceptCombinatorialNotation` */
	acceptCombinatorialNotation?: boolean;
	/** Voir `TemplateBlank.acceptPercent` */
	acceptPercent?: boolean;
	/** Voir `TemplateBlank.answerKind` */
	answerKind?: AnswerKind;
	/** Voir `TemplateBlank.impossibleLabel` */
	impossibleLabel?: string;
	/** Voir `TemplateBlank.vectorMode` */
	vectorMode?: VectorMode;
	/** Voir `TemplateBlank.openableBounds` */
	openableBounds?: boolean;
	/** Voir `TemplateBlank.angleModulo` */
	angleModulo?: AngleModulo;
	unit?: {
		/** true = the student must provide the unit */
		expected: boolean;
		/** Imposed unit (e.g., "m"). If absent → any compatible unit */
		required?: string;
	};
}

/**
 * Erreur prévue d'une case, écrite par l'auteur (chantier `idees-format`, idée 3).
 *
 * L'élève dont la réponse a la MÊME VALEUR que `answer` (quelle que soit son
 * écriture : `8/6` pour `4/3`) lit `message` à la correction, à la place du type
 * d'erreur deviné. La note ne change pas : faux reste faux.
 */
export interface ExpectedError {
	/**
	 * Réponse fausse, écrite comme une réponse attendue (variables permises :
	 * `{{eval:a-b}}`) ; case choix : l'indice d'UNE mauvaise option (0 = la première)
	 */
	answer: string;
	/** Message à l'élève (variables et `$…$` permis) */
	message: string;
	/** Nom court pour le prof (panneaux d'erreurs) ; absent → le message */
	label?: string;
}

/** Erreur prévue d'un tirage : réponse et message résolus */
export interface InstanceExpectedError {
	/** Réponse fausse résolue, même écriture que `InstanceBlank.expectedAnswer` */
	answer: string;
	/** Son LaTeX (affichage, rejeu de publication) */
	answerLatex: string;
	message: string;
	label?: string;
}

/**
 * Template-side blank definition (positional, index = position in blanks[])
 */
export interface TemplateBlank extends CalculusBlankFields {
	/** Expected answer as template expression (e.g., "{{eval:{{a}}+{{b}}}}", "entier") */
	expectedAnswer: string;
	/** Pre-filled value (template expression) */
	prefilled?: string;
	/**
	 * Case texte tapée seulement : mots proposés pendant la frappe (`word-pool.ts`). Ne
	 * restreint pas la correction ; la bonne réponse y est ajoutée au tirage.
	 */
	pool?: string[];
	/**
	 * Case texte seulement (outil 101) : autres réponses justes, jugées comme l'attendu
	 * (« pavé » pour « pavé droit »). La correction montre `expectedAnswer`.
	 */
	alsoAccepted?: string[];

	// --- Per-blank overrides (override blankDefaults if defined) ---
	precision?: PrecisionType;
	requiredForm?: RequiredForm;
	/** Prevent French digit grouping in prefilled value (insert {} between digits) */
	removeSpaces?: boolean;
	validationRules?: ValidationRule[];
	/**
	 * Question à plusieurs bonnes réponses (« Trouve un diviseur de 12 ») : la
	 * réponse est juste si et seulement si elle respecte TOUTES les règles de
	 * validation. `expectedAnswer` n'est plus qu'un exemple (affiché comme « une
	 * réponse possible ») et le modèle de forme. Exige au moins une règle.
	 */
	rulesSuffice?: boolean;
	/**
	 * Accepter le décimal exact : attendu `\frac{1}{2}`, l'élève peut répondre
	 * `0{,}5` (écriture décimale finie de MÊME valeur). Un décimal arrondi
	 * (0,33 pour 1/3) reste faux ; toute autre écriture est jugée comme avant.
	 */
	acceptDecimal?: boolean;
	/**
	 * Accepter le pourcentage : attendu `\frac{1}{8}` ou `0{,}125`, l'élève peut répondre
	 * `12{,}5\,\%` (pourcentage d'un nombre décimal, de MÊME valeur) : un pourcentage est
	 * une écriture d'une proportion (décision de David du 2026-11-30). Un calcul non
	 * effectué (`10\%+2{,}5\%`) reste refusé ; toute autre écriture est jugée comme avant.
	 */
	acceptPercent?: boolean;
	/**
	 * Accepter la notation combinatoire non calculée : attendu `201376`, l'élève
	 * peut répondre `\binom{32}{5}`, `6!` ou `\frac{10!}{7!}` (de MÊME valeur,
	 * nombres seulement, au moins une factorielle ou un coefficient binomial) — au
	 * bac, en dénombrement, c'est une réponse acceptée. Sans l'option, ces écritures
	 * sont jugées comme `10\times9\times8` (calcul non effectué : `bad_form`).
	 */
	acceptCombinatorialNotation?: boolean;
	/**
	 * Nature de la réponse, quand ce n'est pas une expression :
	 * `'intervalles'` = un ensemble de réels en notation intervalle (ensemble de
	 * solutions d'une inéquation). Réponse attendue écrite par l'auteur, bornes en
	 * syntaxe maison : `]-\infty;{{x1}}[\cup]{{x2}};+\infty[`. Jugée par
	 * `questions/intervals/interval-answer.ts` ; écriture réglée par la contrainte
	 * `intervalForm`.
	 * `'equation'` = une équation de droite ou de cercle en x et y, jugée sur
	 * l'ensemble de points qu'elle décrit : juste si (gauche − droite) est
	 * proportionnel à celui de l'attendue (coefficient 1 exigé dès le degré 2,
	 * sinon ½). Formes exigeables : `requiredForm` `reduite`, `cartesienne`,
	 * `centre-rayon`. Jugée par `questions/equations/equation-answer.ts`.
	 * `'vecteur'` = un vecteur dans UNE case, coordonnées `(a;b)` ou colonne
	 * `\begin{pmatrix}a\\b\end{pmatrix}` (dimension 2 ou 3), comparées exactement ;
	 * voir `vectorMode`. Jugée par `questions/vectors/vector-answer.ts`.
	 * `'matrice'` = une matrice dans UNE case (`\begin{pmatrix}a&b\\c&d\end{pmatrix}`,
	 * aussi `bmatrix`), dimensions vérifiées, coefficients comparés par valeur puis
	 * leur écriture jugée comme une case ordinaire. Jugée par
	 * `questions/matrices/matrix-answer.ts`.
	 * `'primitive'` = une primitive de `integrand` (à une constante près, lettre
	 * libre ≠ variable comprise), vérifiée en dérivant la réponse ; `interval`
	 * facultatif. `'solution-ed'` = une solution de `equation` (1er ordre),
	 * vérifiée par substitution ; voir `solutionMode`. Jugées par
	 * `questions/calculus/`.
	 * `'resolution'` = une équation résolue ligne par ligne (case posée seule dans
	 * `$$\placeholder[N]{}$$`) : chaque ligne a les mêmes solutions que la
	 * précédente (la première que `equation`), la dernière est « x = valeur », sa
	 * valeur jugée comme une case ordinaire ; voir `minLines`. Jugée par
	 * `questions/resolution/resolution-answer.ts`.
	 * `'droite-parametrique'` = une représentation paramétrique d'une droite de
	 * l'espace (case posée seule dans `$$\placeholder[N]{}$$`, trois lignes
	 * `x =`, `y =`, `z =`), attendue `x=1+2t\\y=2\\z=-1+3t` : juste pour toute
	 * représentation de la même droite (point sur la droite, vecteur colinéaire),
	 * quelle que soit la lettre du paramètre. Jugée par
	 * `questions/parametric/parametric-line-answer.ts`.
	 */
	answerKind?: AnswerKind;
	/**
	 * Case ordinaire (sans `answerKind`) seulement : texte d'un bouton posé à côté de la case
	 * (« pas factorisable », « pas de solution » ; « impossible » par défaut dans le formulaire),
	 * que l'élève clique quand la réponse n'existe pas. Présent = bouton affiché sur TOUS les
	 * tirages (sinon il donnerait la réponse). La réponse attendue vaut alors `impossible`
	 * (`IMPOSSIBLE_EXPECTED`) sur les tirages sans réponse, souvent par `{{if:…}}`. Voir
	 * `questions/impossible-answer.ts` (chantier `reponse-impossible`, outil n° 51).
	 */
	impossibleLabel?: string;
	/**
	 * Case `answerKind: 'vecteur'` seulement (ignoré sinon) : `'exact'` (défaut) =
	 * mêmes coordonnées que l'attendue ; `'colineaire'` = tout vecteur colinéaire
	 * NON NUL à l'attendue est juste (vecteur normal, directeur), le vecteur nul est faux.
	 */
	vectorMode?: VectorMode;
	/**
	 * Case `answerKind: 'intervalles'` seulement (ignoré sinon) : `true` = l'élève
	 * peut OUVRIR une borne finie que l'attendue ferme (`]2;+\infty[` juste pour
	 * `[2;+\infty[` : intervalle de croissance, de convexité), jamais FERMER une
	 * borne que l'attendue ouvre. Bornes appariées une à une, sur les composantes
	 * de l'ensemble attendu. Jamais pour un ensemble de solutions d'inéquation.
	 */
	openableBounds?: boolean;
	/**
	 * Case ordinaire (sans `answerKind`) : `'2pi'` = une réponse qui diffère de l'attendue
	 * d'un multiple entier de 2π est juste (« donne UN argument de z » :
	 * `-\frac{7\pi}{4}` pour `\frac{\pi}{4}`). Son écriture est jugée seule (fraction à
	 * simplifier perfectible, calcul non fait `\frac{\pi}{4}+2\pi` de mauvaise forme).
	 */
	angleModulo?: AngleModulo;
	/**
	 * Erreurs prévues (chantier `idees-format`, idée 3) : « si l'élève répond
	 * `{{eval:a-b}}`, lui écrire : “Tu as soustrait au lieu d'additionner.” ».
	 * Case à écriture mathématique ordinaire, case texte tapée, ou case choix
	 * (outil 124 : `answer` = indice d'origine d'une mauvaise option). Voir `ExpectedError`.
	 */
	expectedErrors?: ExpectedError[];
	/**
	 * Veto de l'auteur (chantier `idees-format`, idée 4) : cette case ne se répond
	 * jamais en QCM, même si le prof coche « en QCM » sur la ligne de série.
	 */
	neverChoice?: boolean;

	/** Unit config (overrides blankDefaults.unit) */
	unit?: {
		expected: boolean;
		required?: string;
	};
}

export interface QuestionVariation {
	/** Question statement as markdown template (can contain {{var}}, {{random:}}, etc.).
	 *  Optional when a shared statement is defined at template level. */
	statement?: TemplateMarkdown;

	/** Variables in declaration order (resolved sequentially) */
	variables?: QuestionVariable[];

	/** Detailed correction/explanation with full structure (optional) */
	correction?: QuestionCorrection;

	// ---- Fill-in-blanks Fields ----

	/** Blank definitions (positional, index = position of the blank) */
	blanks?: TemplateBlank[];

	/**
	 * Default validation settings for all blanks in this variation.
	 * Per-blank fields override these.
	 */
	blankDefaults?: BlankDefaults;

	/**
	 * Answer format per expression (key = expression variable name).
	 * The value contains `?` markers replaced by \placeholder[N]{} at generation.
	 * Default for an expression without entry: "?" (free field after =).
	 *
	 * @example { "expression1": "10^?" }
	 */
	answerFormats?: Record<string, string>;

	/**
	 * Generation conditions (guards). After variable generation, all conditions
	 * are evaluated. If any is false, variables are regenerated (max 100 retries).
	 * Conditions use variable names directly: 'a*b!=0', 'abs(a) != abs(b)'
	 */
	conditions?: string[];

	/**
	 * Custom validation rules for testAnswers-style validation
	 *
	 * Used when the correct answer depends on generated variables
	 * (e.g., "find a divisor of {{n}} other than 1")
	 *
	 * @see validation-rule-evaluator.ts for rule evaluation
	 */
	validationRules?: ValidationRule[];

	/**
	 * Required structural form for the answer.
	 *
	 * If set, validates that the answer is in this specific form.
	 * If value is correct but form is wrong -> bad_form (0 points)
	 *
	 * @example { requiredForm: 'product' } // Answer must be a*b
	 * @example { requiredForm: 'fraction' } // Answer must be a/b
	 */
	requiredForm?: RequiredForm;

	/**
	 * Coup de pouce (idée 5) : indice que l'élève ouvre s'il est bloqué, jamais en
	 * évaluation. Gabarit comme une étape de correction, sans `{{solution}}` (cf. `hint.ts`).
	 */
	hint?: TemplateMarkdown;

	/** Coup de pouce = première étape de la correction (exclusif de `hint`) */
	hintFromFirstStep?: boolean;
}

/**
 * Shared defaults that apply to all variations.
 * Per-variation fields override these when defined.
 */
export interface SharedVariationDefaults {
	/** Shared question statement template */
	statement?: TemplateMarkdown;

	/** Shared variable definitions (resolved before per-variation variables) */
	variables?: QuestionVariable[];

	/** Shared correction with full structure (feedback + steps) */
	correction?: QuestionCorrection;

	/**
	 * Shared generation conditions (guards). After variable generation, all conditions
	 * are evaluated. If any is false, variables are regenerated (max 100 retries).
	 * Conditions use variable names directly: 'a*b!=0', 'abs(a) != abs(b)'
	 */
	conditions?: string[];

	/** Shared validation rules */
	validationRules?: ValidationRule[];

	/**
	 * Shared required form for answer validation.
	 *
	 * @see QuestionVariation.requiredForm
	 */
	requiredForm?: RequiredForm;

	/**
	 * Default validation settings for all blanks.
	 * Per-blank fields override these.
	 */
	blankDefaults?: BlankDefaults;

	/**
	 * Answer format per expression (key = expression variable name).
	 * @see QuestionVariation.answerFormats
	 */
	answerFormats?: Record<string, string>;

	/**
	 * Fonctions génériques déclarées par le modèle (`["P", "C"]`) : `P(x)` est une
	 * fonction, `P'(2)` sa dérivée en 2. COMPLÈTENT la liste par défaut (f, g, h, u,
	 * v, w, F, G, H). Une lettre par nom, ni `e` ni `i`. Pas de surcharge par
	 * variation : la notation vaut pour tout le modèle.
	 * @see templateGenericFunctions (generic-functions.ts)
	 */
	genericFunctions?: string[];

	/**
	 * Nettoie les coefficients des formules après le tirage : `1x-1y+0=0` → `x-y=0`
	 * (énoncé, correction, choix, réponses attendues). Absente ou `false` : rien ne
	 * change. Pas de surcharge par variation.
	 * @see cleanCoefficientsAst (clean-coefficients.ts)
	 */
	cleanCoefficients?: boolean;

	/**
	 * Sens de deux majuscules collées (`AB`) dans tout le modèle : `'length'`, longueur
	 * du segment ; `'product'`, produit A × B (matrices). Absente : le contexte décide
	 * (thème `Graphes et matrices`, physique → produit), sinon longueur. Pas de
	 * surcharge par variation.
	 * @see resolveCapitalPairs (capital-pairs.ts)
	 */
	capitalPairs?: CapitalPairs;
}

// ============================================================================
// QUESTION TEMPLATE (stored in database)
// ============================================================================

/**
 * Question template stored in database
 *
 * Templates are parsed to generate question instances with
 * randomized values and resolved variables.
 *
 * Templates support multiple variations - one is randomly selected
 * during instance generation.
 */
export interface QuestionTemplate {
	/** Unique identifier (UUID) */
	id: string;

	// ---- Title & Description ----

	/** Template title (supports LaTeX) - used for organization and display */
	title: string;

	/** Optional rich text description for internal documentation and student context */
	description?: string;

	// ---- Variations ----

	/**
	 * Shared defaults for all variations (optional).
	 *
	 * When defined, variations inherit these values unless they override them.
	 * For `variables`, shared and per-variation are MERGED (shared resolved first).
	 */
	shared?: SharedVariationDefaults;

	/**
	 * Default display options for all variables in this template
	 *
	 * Controls transformations applied to expressions before rendering.
	 * Individual variables can override these with their own displayOptions.
	 *
	 * Cascade priority: GLOBAL < TEMPLATE (this) < VARIABLE
	 *
	 * @see DisplayOptions for all available options
	 *
	 * @example Enable shuffle for entire template
	 * { defaultDisplayOptions: { shuffleTerms: true, removeNullTerms: true } }
	 */
	defaultDisplayOptions?: DisplayOptions;

	/**
	 * Array of question variations (minimum 1 required)
	 *
	 * During instance generation, one variation is randomly selected.
	 * Each variation has its own statement, variables, answer, and correction.
	 */
	variations: QuestionVariation[];

	// ---- Exercise Instruction (shared across all variations) ----

	/**
	 * Optional shared exercise instruction for all variations (e.g., "Calculer", "Résoudre")
	 *
	 * This instruction serves two purposes:
	 * - In normal display (flashcards, preview): shown before the statement
	 * - In worksheet generation: used as the exercise title (not repeated in each question)
	 */
	exerciseInstruction?: string;

	// ---- Validation Options (shared across all variations) ----

	/** Validation options for multiple acceptable answers */
	options?: {
		/** Constraint validation options for form checking */
		constraints?: ConstraintOptions;

		/** When true, multi-answer blanks are matched order-independently:
		 *  each student answer is matched against any unused blank
		 *  (instead of positional matching). */
		orderIndependent?: boolean;

		/** Carte de cours : recto = énoncé, verso = correction, ni case ni choix.
		 *  Marqueur explicite, lu par `getQuestionType()` → `'course_card'`. */
		courseCard?: boolean;

		/** Intention du modèle (ADR 0057) : Cours, Méthode, Démonstration,
		 *  Algorithme ; absente = application. Lue par `readIntent()`. */
		intent?: TemplateIntent;

		/** Hypothèses de l'énoncé (ADR 0012) sur les variables libres de la
		 *  réponse : `{ x: 'positive', n: 'natural' }`. Transmises à
		 *  `areEquivalent` par la correction ; jamais sur une variable tirée. */
		answerAssumptions?: AnswerAssumptions;

		/** Calculatrice (chantier calculatrice, K3) : préréglage et applications
		 *  choisis par le prof. Lue côté élève par `readCalculatorOption`. */
		calculator?: CalculatorOption;
	};

	// ---- Metadata (shared across all variations) ----

	/** Applicable grade levels */
	grades: GradeLevel[];

	// ---- Categorization ----

	/** Difficulty level as positive integer (no max) - independent from grades */
	level: number;

	/**
	 * Nœud de l'arbre des notions (notion ou sous-notion, ADR 0019). Nom de
	 * colonne brut : la liste publique (`/api/questions/templates/all`) ne passe
	 * pas par `mapDbTemplateToForm`.
	 */
	classification_node_id?: string | null;

	/** Template status: 'draft' (work-in-progress) or 'published' (active) */
	status: 'draft' | 'published';

	/** Time limit in seconds (optional) */
	delay?: number;

	/** Deterministic test specifications for regression testing */
	testSpecs?: TestSpec[];

	// ---- Audit Fields ----

	created_at?: string;
	updated_at?: string;
	created_by?: string; // UUID of creator
}

/**
 * Modèle de la liste publique `/api/questions/templates/all`
 * (`questionTemplatesCache` : catalogue Automaths, panier, test).
 *
 * La liste n'envoie pas les cas de test (colonnes listées dans son
 * `+server.ts` : c'est là qu'est la vraie protection) ; seul l'éditeur les lit,
 * et il charge le modèle complet par son id. Le type refuse de les lire sous
 * leurs deux noms : `testSpecs` (retiré ici) et `test_specs` (jamais déclaré).
 *
 * Le cache passe chaque ligne par `mapDbTemplateToForm` : les noms de
 * l'éditeur (`exerciseInstruction`, `defaultDisplayOptions`) s'ajoutent à
 * ceux de la base, que le catalogue lit encore (`classification_node_id`).
 */
export type CatalogueTemplate = Omit<QuestionTemplate, 'testSpecs'>;

/**
 * Map a raw Supabase question_templates row (snake_case) to QuestionTemplate (camelCase).
 *
 * Supabase returns column names as-is (snake_case), but our TypeScript
 * QuestionTemplate interface uses camelCase for multi-word fields.
 *
 * Fields mapped:
 * - exercise_instruction → exerciseInstruction
 * - default_display_options → defaultDisplayOptions
 */
export function mapDbTemplateToForm(dbTemplate: Record<string, unknown>): QuestionTemplate {
	return {
		...dbTemplate,
		exerciseInstruction: dbTemplate.exercise_instruction as string | undefined,
		defaultDisplayOptions: dbTemplate.default_display_options as DisplayOptions | undefined,
		testSpecs: (dbTemplate.test_specs as TestSpec[] | null) ?? undefined
	} as QuestionTemplate;
}

// ============================================================================
// QUESTION INSTANCE (generated from template)
// ============================================================================

/**
 * Resolved variable with final value
 *
 * Uses shared ResolvedVariable type from parameterization library.
 */
export type ResolvedVariable = SharedResolvedVariable;

/**
 * Generated question instance
 *
 * Created from a template with all variables resolved,
 * random values generated, and expressions evaluated.
 */
/**
 * Instance-side blank (resolved, with inferred type and merged validation)
 */
/**
 * Genre d'un bloc qui porte sa case et dont la réponse est sa valeur : à construire
 * (```collection, ```monnaie, `construire:`) ou à placer (```line, ```horloge,
 * ```barres, ```boite-a-moustaches, `placer:`), des étiquettes à ranger (```ranger), des
 * éléments à associer (```associer), un texte à trous (```trous), ou une figure à colorier
 * (```partage, `colorier:`), ou un assemblage de cubes à geste (```cubes, `dessiner:` / `retrouver:`),
 * ou un patron à geste (```patron, `designer:` / `completer:`), ou des points à placer
 * dans un repère (```courbe, `placer:`) ou sur le cercle trigonométrique (```trig, `placer:`),
 * ou un vecteur à tracer sur un solide (```solide, `tracer:`), ou les nombres cachés d'un
 * schéma en barres (```schema-barres, `?12`)
 */
export type BuildKind =
	| 'collection'
	| 'monnaie'
	| 'line'
	| 'horloge'
	| 'barres'
	| 'boite-a-moustaches'
	| 'ranger'
	| 'associer'
	| 'trous'
	| 'partage'
	| 'cubes'
	| 'patron'
	| 'courbe'
	| 'trig'
	| 'solide'
	| 'tortue'
	| 'calcul'
	| 'robot'
	| 'labyrinthe'
	| 'rayer'
	| 'traverser'
	| 'yohaku'
	| 'tableur'
	| 'echiquier'
	| 'motif'
	| 'python'
	| 'schema-barres';

/** Nom du bloc pour les messages au prof : « bloc collection », « droite graduée », « horloge » */
export function buildKindName(kind: BuildKind): string {
	if (kind === 'line') return 'droite graduée';
	if (kind === 'barres') return 'diagramme en barres';
	if (kind === 'boite-a-moustaches') return 'boîte à moustaches';
	if (kind === 'ranger') return 'étiquettes à ranger';
	if (kind === 'associer') return 'éléments à associer';
	if (kind === 'trous') return 'texte à trous';
	if (kind === 'partage') return 'figure à colorier';
	if (kind === 'cubes') return 'assemblage de cubes';
	if (kind === 'patron') return 'patron à geste';
	if (kind === 'solide') return 'solide à geste';
	if (kind === 'courbe') return 'repère';
	if (kind === 'trig') return 'cercle trigonométrique';
	if (kind === 'tortue') return 'programme tortue';
	if (kind === 'calcul') return 'programme de calcul';
	if (kind === 'robot') return 'robot à produire ou à exécuter';
	if (kind === 'labyrinthe') return 'labyrinthe à parcourir';
	if (kind === 'rayer') return 'grille à rayer';
	if (kind === 'traverser') return 'grille à traverser';
	if (kind === 'yohaku') return 'grille à remplir';
	if (kind === 'tableur') return 'formule de tableur';
	if (kind === 'echiquier') return 'échiquier à construire';
	if (kind === 'motif') return 'motif à continuer';
	if (kind === 'python') return 'programme Python';
	if (kind === 'schema-barres') return 'schéma en barres à compléter';
	return kind === 'horloge' ? 'horloge' : `bloc ${kind}`;
}

/**
 * Le bloc se joue en plaçant un objet (point, aiguilles) plutôt qu'en construisant ;
 * un diagramme en barres (`placer:`) se construit
 */
export function isPlaceKind(kind: BuildKind): kind is 'line' | 'horloge' | 'courbe' | 'trig' {
	return kind === 'line' || kind === 'horloge' || kind === 'courbe' || kind === 'trig';
}

export interface InstanceBlank extends CalculusBlankFields {
	/** Resolved expected answer (math: "10^5", text: "entier") */
	expectedAnswer: string;
	/** Voir `TemplateBlank.alsoAccepted` : résolues pour ce tirage, entrées vides retirées */
	alsoAccepted?: string[];
	/** LaTeX for flash back (math blanks only) */
	expectedAnswerLatex?: string;
	/**
	 * Case à arrondir dont `expectedAnswerLatex` montre l'arrondi : la valeur exacte de
	 * l'auteur (`\sqrt{2}`), pour reconnaître une erreur faite sur elle (`error-kinds.ts`)
	 */
	exactAnswerLatex?: string;
	/**
	 * Inferred from context by the generator ('math' if in $...$, 'text' otherwise) ;
	 * 'choice' : case portée par un bloc ```choix (voir `choice`)
	 */
	type: 'math' | 'text' | 'graphical' | 'choice';
	/** Resolved pre-filled value */
	prefilled?: string;
	/**
	 * Case portée par un bloc ```operation (cases du résultat, lues comme un
	 * nombre) : réponse calculée par le bloc, juge ordinaire, saisie dans la grille.
	 */
	operation?: true;
	/**
	 * Case portée par un bloc ```collection ou ```monnaie à construire : réponse =
	 * la valeur du bloc (`construire:`), juge ordinaire, l'élève pose barres et
	 * cubes, ou pièces et billets. Droite à placer (```line, `placer:`) : réponse =
	 * la graduation (`placerAnswer`), l'élève y pose son point. Horloge à placer
	 * (```horloge, `placer:`) : réponse = l'heure sur le cadran de 12 (`9 h 25`),
	 * l'élève pose les deux aiguilles, juge à part (`isPlacedTimeCorrect`). Diagramme
	 * en barres à construire (```barres, `placer:`) : une case par barre, réponse =
	 * son effectif, l'élève monte la barre. Étiquettes à ranger (```ranger) : une
	 * case par place, réponse = la position AFFICHÉE de l'étiquette qui y va (`2`),
	 * l'élève y pose une étiquette, juge à part (l'étiquette, jamais sa valeur). Figure
	 * à colorier (```partage, `colorier: 3/8`) : réponse attendue = parts à colorier /
	 * parts de la figure (`3/8`), l'élève colorie des parts (`1, 4, 6`, ses rangs),
	 * juge à part (`isColoringCorrect`) : le nombre de parts, quelles qu'elles soient.
	 * Assemblage de cubes à geste (```cubes, `dessiner: face`, `retrouver: face, droite`) :
	 * réponse attendue = la vue (`100/111`) ou `face, droite : 2 1 / 1 2`, l'élève colorie
	 * un quadrillage ou écrit des hauteurs, juge à part (`isCubesAnswerCorrect`) : la vue à
	 * une translation près, ou les mêmes vues. Patron à geste (```patron, `designer: opposee`,
	 * `completer: 4`) : réponse attendue = les faces à toucher (`2,4`) ou le quadrillage du
	 * patron du prof (`0010/0112/0010`), juge à part (`isPatronAnswerCorrect`) : mêmes faces,
	 * ou toute pose qui se plie en cube. Points à placer dans un repère (```courbe,
	 * `placer: A=(2 ; 3) ; B=(-1 ; 2)`) : une case par point, réponse = ses coordonnées en
	 * point décimal (`2;3`, `1.5;-0.5`, `pointAnswer`), l'élève pose le point sur un nœud de
	 * la grille, juge à part (`isPlacedPointCorrect`) : les nombres exacts. Points à placer
	 * sur le cercle trigonométrique (```trig, `placer: M = 2*pi/3`) : une case par point,
	 * réponse = sa mesure principale en LaTeX (`\frac{2\pi}{3}`), l'élève pose le point
	 * sur un cran de π/12 (sa case porte le cran, `8`), juge à part
	 * (`isPlacedAngleCorrect`) : le même cran, modulo 2π. Vecteur à tracer sur un
	 * solide (```solide, `tracer: vecteur AB + AD depuis A`) : réponse attendue = les
	 * couples justes (`A/C`, ou `A/C|E/G` quand l'origine est libre), l'élève touche
	 * deux points (`A/C`), juge à part (`isSolideAnswerCorrect`) : l'un des couples.
	 * Programme Python (```python-a-ecrire) : réponse attendue = fonction, solution, essais et
	 * exigences (`expectedPythonAnswer`) ; la valeur porte le code ET le verdict calculé dans
	 * le navigateur avant la validation (`pythonAnswerVerdict`), jamais cru par le serveur.
	 */
	construire?: BuildKind;
	/**
	 * Case d'un tableau de signes à compléter (```variation à `?`) : la nature de la
	 * cellule cachée. Réponse attendue tirée du bloc : valeur de x (`valeur`, case
	 * `math`, juge ordinaire), signe `+`/`-` (`signe`) ou marque `z`/`||`/`rien`
	 * (`marque`), cases `text` jugées à l'égalité exacte (`isSignCellCorrect`).
	 */
	cellule?: HiddenCellKind;
	/**
	 * Case « figure » portée par un bloc ```figure-a-completer ou ```figure-de-travail (`type: 'graphical'`) :
	 * texte du bloc (variables résolues, sans `case:`) et vérifications. Le juge
	 * lit les positions des points dans ce texte (questions/construction).
	 */
	construction?: {
		source: string;
		checks: ConstructionCheck[];
		/**
		 * Bloc ```figure-de-travail : l'élève trace pour vérifier ; case JAMAIS notée
		 * (`checks` vide, `expectedAnswer` vide), retirée avant toute notation
		 * (`questions/graded-part.ts`), son tracé gardé dans la réponse
		 */
		work?: true;
		/** Épure (`gestes:`, chantier `epures-achras`) : un défi, écarté des jeux de classe */
		epure?: true;
	};
	/**
	 * Case « choix » portée par un bloc ```choix (`type: 'choice'`). `expectedAnswer`
	 * = indice(s) d'ORIGINE des bons choix, triés, séparés par `;` (« 1 », « 0;2 ») ;
	 * la réponse de l'élève a la même forme (cf. `questions/choice-case.ts`).
	 */
	choice?: {
		/** Choix résolus (markdown), dans l'ordre d'ORIGINE (celui de l'auteur) */
		choices: string[];
		/** Ordre affiché : `order[position]` = indice d'origine (identité sans mélange) */
		order: number[];
		/** `plusieurs: oui` : plusieurs bonnes réponses */
		multiple: boolean;
	};

	/**
	 * Name of the `<<expr:NAME>>` expression this blank originates from, when
	 * applicable. Populated by `instance-generator.ts` from
	 * `AssignBlankIndicesResult.expressionNameByIndex`. Lets pedagogical
	 * pipelines (`extractPedagogicalTarget`) look up the linked `answerFormat`
	 * via `instance.expressions[]` without the caller having to know the
	 * mapping — complements the legacy 3rd-arg pattern (caller-without-blank
	 * pattern still requires the explicit arg).
	 *
	 * Undefined for blanks unrelated to a `<<expr:NAME>>` marker.
	 */
	expressionName?: string;

	// --- Math blank validation (merged from blankDefaults + per-blank override) ---
	precision?: PrecisionType;
	requiredForm?: RequiredForm;
	validationRules?: ValidationRule[];
	/** Voir `TemplateBlank.rulesSuffice` (fusionné avec blankDefaults) */
	rulesSuffice?: boolean;
	/** Voir `TemplateBlank.acceptDecimal` (fusionné avec blankDefaults) */
	acceptDecimal?: boolean;
	/** Voir `TemplateBlank.acceptCombinatorialNotation` (fusionné avec blankDefaults) */
	acceptCombinatorialNotation?: boolean;
	/** Voir `TemplateBlank.acceptPercent` (fusionné avec blankDefaults) */
	acceptPercent?: boolean;
	/** Voir `TemplateBlank.answerKind` (fusionné avec blankDefaults) */
	answerKind?: AnswerKind;
	/** Voir `TemplateBlank.impossibleLabel` (fusionné avec blankDefaults, case ordinaire seulement) */
	impossibleLabel?: string;
	/** Voir `TemplateBlank.vectorMode` (fusionné avec blankDefaults) */
	vectorMode?: VectorMode;
	/** Voir `TemplateBlank.openableBounds` (fusionné avec blankDefaults, case intervalles seulement) */
	openableBounds?: boolean;
	/** Voir `TemplateBlank.angleModulo` (fusionné avec blankDefaults, case ordinaire seulement) */
	angleModulo?: AngleModulo;
	/**
	 * Erreurs prévues résolues pour ce tirage (`TemplateBlank.expectedErrors`).
	 * Retirées de l'énoncé envoyé à l'élève en évaluation notée, comme l'attendu.
	 */
	expectedErrors?: InstanceExpectedError[];
	/** Voir `TemplateBlank.neverChoice` (posé seulement quand vrai) */
	neverChoice?: true;
	/**
	 * Case choix venue des erreurs prévues (idée 4) : la question est répondue en
	 * QCM (`isAnsweredAsChoice`). Posé seulement par `asChoiceInstance`.
	 */
	fromExpectedErrors?: true;

	/** Unit config (merged) */
	unit?: {
		expected: boolean;
		required?: string;
	};

	/**
	 * Mots proposés pendant la frappe, résolus pour ce tirage : bonne réponse comprise, par
	 * ordre alphabétique. Ne restreint pas la correction.
	 */
	pool?: string[];

	// --- Graphical input configuration ---
	/** Configuration for graphical input tools (number line, etc.) */
	graphicalConfig?: {
		/** Tool type — extensible for future graphical tools */
		tool: 'number-line';
		numberLine?: {
			/** Number line config (start, end, step, etc.) — serialized for the component */
			configBlock: string;
			/** Fixed points to display (not interactive) */
			fixedPoints?: string;
			/** Fixed segments to display (not interactive) */
			fixedSegments?: string;
			/** Interaction mode */
			task: 'read-value' | 'place-point';
			/** Whether to snap to graduations (always true for place-point) */
			snap: boolean;
		};
	};
}

export interface QuestionInstance {
	/** Reference to template ID */
	templateId: string;

	// ---- Resolved Content ----

	/**
	 * Statement as resolved markdown (all placeholders resolved to values)
	 * This is the preferred format for rendering via MarkdownRenderer.
	 * Contains: text, $inline math$, $$block math$$, images, {{blank:N}}, etc.
	 */
	statement: ResolvedMarkdown;

	/** Resolved variables with final values */
	resolvedVariables?: ResolvedVariable[];

	// ---- Metadata (copied from template) ----

	/** Template title (copied from template) */
	title?: string;

	/** Template description (copied from template) */
	description?: string;

	/** Optional exercise instruction (copied from template) */
	exerciseInstruction?: string;

	options?: QuestionTemplate['options'];

	/**
	 * Fonctions déclarées par le modèle (`shared.genericFunctions`), absentes sans
	 * déclaration. Portées par l'instance jusqu'à la validation, l'affichage et le PDF
	 * (via `templateGenericFunctions`).
	 */
	genericFunctions?: string[];

	/**
	 * Sens de deux majuscules collées, résolu UNE fois à la génération (déclaration →
	 * contexte → longueur) et porté jusqu'au parseur (validation, forme). Absent sur une
	 * instance servie avant le chantier : défaut du parseur, le produit d'avant (Q-L).
	 * @see resolveCapitalPairs (capital-pairs.ts)
	 */
	capitalPairs?: CapitalPairs;

	grades: GradeLevel[];
	level: number;
	delay?: number;

	/**
	 * Resolved correction with feedback and/or step-by-step explanation.
	 * All placeholders are resolved to final values.
	 */
	correction?: ResolvedCorrection;

	/** Coup de pouce résolu (valeurs du tirage) ; absent si la variation n'en a pas */
	hint?: ResolvedMarkdown;

	// ---- Fill-in-blanks (resolved) ----

	/** Resolved blanks with inferred type and merged validation config */
	blanks?: InstanceBlank[];

	/**
	 * Expression metadata for the convention "expression*" variables.
	 * Used by the component to augment expression nodes with `= answerFormat`.
	 */
	expressions?: {
		/** Variable name (e.g., "expression1") */
		name: string;
		/** Resolved LaTeX of the expression */
		latex: string;
		/** Display LaTeX with display transforms applied (e.g., removeSpaces inserts {} between digits) */
		displayLatex?: string;
		/** Answer format in LaTeX with \placeholder[N]{} (absent if expression has inline ?) */
		answerFormat?: string;
		/**
		 * Custom-format expression value (post variable resolution), parsable by
		 * `parseCustomSafe`. Consumed by Mode B `kind: 'arithmetic-from-blank'`
		 * to reuse the named expression without duplicating it on the correction.
		 *
		 * Optional because mock/test fixtures can construct `expressions[]`
		 * directly without going through `instance-generator.ts` (e.g.
		 * `target-extractor.test.ts`). Absence triggers a silent Mode A fallback
		 * in the `arithmetic-from-blank` dispatcher.
		 */
		value?: string;
	}[];

	/**
	 * Custom validation rules (copied from variation)
	 * Evaluated at validation time with resolved variables
	 */
	validationRules?: ValidationRule[];

	// ---- Generation Metadata ----

	/** ISO timestamp of generation */
	generatedAt: string;

	/** Random seed for reproducibility (optional) */
	seed?: number;

	/** Index of selected variation from template (for debugging) */
	selectedVariationIndex?: number;

	/**
	 * Resolved colors used in this instance
	 * Maps color reference (e.g., "color1") to hex code (e.g., "#FF5722")
	 *
	 * NOTE: Reserved for future use. Currently colors are resolved inline during
	 * content generation and not tracked separately. This field can be populated
	 * when we need to:
	 * - Display a color legend with the question
	 * - Allow instructors to see which colors were used
	 * - Enable color consistency verification in tests
	 */
	resolvedColors?: Record<string, string>;

	/**
	 * Required form for the answer (copied from variation/shared).
	 *
	 * If set, validates that the answer is in this specific structural form.
	 * If value is correct but form is wrong -> bad_form (0 points)
	 */
	requiredForm?: RequiredForm;
}

// ============================================================================
// GENERATION RESULT
// ============================================================================

/**
 * Result of instance generation
 *
 * Can be either successful (with instance) or failed (with errors)
 */
export type GenerationResult =
	| {
			success: true;
			instance: QuestionInstance;
	  }
	| {
			success: false;
			errors: string[]; // List of error messages
			/** Bug du générateur, pas une erreur de l'auteur : message fixe, détail au journal */
			internal?: true;
	  };

// ============================================================================
// RANDOM NUMBER SPECIFICATIONS
// ============================================================================

/**
 * Random number specification
 *
 * Uses shared RandomSpec from parameterization library.
 * Parsed from {{random:...}} expressions with full support for variables
 * in bounds, digits, and exclusions.
 *
 * @example Integer range
 * {{random:1..10}} → { type: 'integer', min: {type:'number',value:1}, max: {...,value:10} }
 *
 * @example Variable bounds
 * {{random:{{min}}..{{max}}}} → { type: 'integer', min: {type:'variable',name:'min'}, max: {...} }
 *
 * @example Decimal by digits
 * {{random:2.3}} → { type: 'decimal-by-digits', digitsBefore: {type:'number',value:2}, digitsAfter: {...,value:3} }
 *
 * @example Decimal range with step
 * {{random:0.5..9.99:0.01}} → { type: 'decimal-range', min: {...,value:0.5}, max: {...,value:9.99}, step: 0.01 }
 *
 * @example With exclusions
 * {{random:1..20!5,7..9,{{a}}}} → { ..., exclusions: [...] }
 */
export type RandomSpec = SharedRandomSpec;

// ============================================================================
// CONSTRAINT VALIDATION TYPES
// ============================================================================

/**
 * Validation status levels for answer checking
 *
 * These status levels support partial credit:
 * - correct: Full points
 * - unoptimal_form: Partial points (answer correct, form suboptimal)
 * - bad_form: No points (answer correct but required form violated)
 * - incorrect: No points (wrong answer)
 * - empty: No answer provided
 */
export type ValidationStatus = 'correct' | 'unoptimal_form' | 'bad_form' | 'incorrect' | 'empty';

/**
 * Constraint types that can be checked on answers
 *
 * `rounding` : arrondi demandé (`precision`) non fait, alors que la réponse
 * arrondie redonne l'attendu (cf. questions/rounding). Toujours `bad_form` :
 * il n'a pas de réglage par modèle (absent de `ConstraintOptions`).
 */
export type ConstraintId = ConfigurableConstraintId | 'rounding';

/** Contraintes réglables par modèle (`options.constraints`) */
export type ConfigurableConstraintId =
	// Règles de superflu (`mathAST/superflu/rules.ts`)
	SuperfluRuleId | 'form' | 'percent' | 'unit' | 'intervalForm';

/**
 * How to handle constraint violations (ordered by decreasing severity)
 *
 * - 'strict': Violation results in bad_form (0 points) - form is required
 * - 'warn': Violation results in unoptimal_form (partial credit) - just a warning
 * - 'off': Skip this check entirely - constraint disabled
 *
 * **Default: 'warn'** — sauf `form`, `strict` par défaut (`DEFAULT_FORM_CONSTRAINT_MODE`, ADR 0013).
 * When a constraint is not set in a template (undefined),
 * it defaults to 'warn'. This matches the old TinyMath behavior where checks
 * always run by default and violations cause STATUS_UNOPTIMAL_FORM (partial credit).
 * Use 'off' to explicitly disable a check, or 'strict' to make it a hard requirement.
 */
export type ConstraintMode = 'strict' | 'warn' | 'off';

/** Default constraint mode when not explicitly set in a template */
export const DEFAULT_CONSTRAINT_MODE: ConstraintMode = 'warn';

/**
 * Défaut PROPRE à la contrainte `form` : la comparaison de fin de pipeline
 * (réponse retouchée ≠ attendue retouchée). `strict`, comme l'étape 6 de
 * TinyMath : avec `warn`, `400+80` serait compté juste pour `480`. `warn` ou
 * `off` se posent question par question, quand l'élève doit TROUVER une
 * expression et non transformer celle qu'on lui donne (ADR 0013).
 */
export const DEFAULT_FORM_CONSTRAINT_MODE: ConstraintMode = 'strict';

/**
 * Constraint configuration for question validation.
 *
 * All fields are optional. When omitted, the constraint defaults to 'warn'
 * (partial credit penalty). Use 'off' to disable a check, 'strict' to require it.
 *
 * Une clé par règle de superflu (`mathAST/superflu/rules.ts`), plus les suivantes.
 */
export interface ConstraintOptions extends Partial<Record<SuperfluRuleId, ConstraintMode>> {
	form?: ConstraintMode;
	/** Allow brackets around first negative term: (-5)+3 */
	allowBracketsInFirstNegativeTerm?: boolean;
	/**
	 * Espaces de groupement exigées dès 4 chiffres (règle de l'école, numération)
	 * au lieu de 5 (BIPM) ; l'affichage de la question suit le même seuil.
	 */
	spacesFromFourDigits?: boolean;
	/** Pourcentage attendu, réponse de même valeur sans le symbole (`0,2` pour `20 %`) */
	percent?: ConstraintMode;
	// Unit matching (numerical_with_unit questions)
	unit?: ConstraintMode;
	/**
	 * Réponse « intervalles » juste mais à réécrire (intervalles contigus non
	 * réunis, `[3;3]` pour `{3}`, borne non simplifiée) : `warn` (défaut) = ½,
	 * `strict` = mauvaise forme, `off` = juste.
	 */
	intervalForm?: ConstraintMode;
}

// ============================================================================
// REQUIRED FORM CONSTRAINT
// ============================================================================

/**
 * Required structural form for an answer.
 *
 * Validates that the student's answer is written in a specific form,
 * independent of its mathematical value. If the value is correct but
 * the form is wrong, the answer is marked as 'bad_form' (0 points).
 *
 * Predefined forms:
 * - 'product': Must be a multiplication (e.g., 2×3, a×b), but 1×n is rejected
 * - 'sum': Must be an addition (e.g., 2+3, a+b)
 * - 'additionOnly': somme dont aucun terme n'est soustrait (2+(-9), -7+3) ;
 *   refuse 2-9, 2-12+3, 5+(-3)-2. Pour « réécris la soustraction en addition ».
 * - 'fraction': Must be a fraction (e.g., 1/2, a/b)
 * - 'reducedFraction': fraction irréductible d'entiers, signe devant ou au numérateur, ou entier
 *   seul ; décimal refusé (outils-manquants n° 113, `questions/reduced-fraction-form.ts`)
 * - 'power': Must be a power/exponent (e.g., x², 2³)
 *
 * Formes d'une ÉQUATION (`EquationForm`, case `answerKind: 'equation'` surtout) :
 * - 'reduite': y = mx + p (ou x = c pour une verticale) ; `x+1=y` refusée
 * - 'cartesienne': ax + by + c = 0 (membre droit 0, membre gauche réduit)
 * - 'centre-rayon': (x − a)² + (y − b)² = r²
 *
 * Produit de facteurs premiers (`PrimeFactorForm`, outils-manquants n° 76) :
 * - 'primeFactors': 2² × 3 × 7, 2 × 2 × 3 × 7, dans tout ordre ; nomme le facteur non premier
 * - 'primeFactorsPowers': idem, facteurs égaux regroupés en puissance (sinon perfectible)
 *
 * Écriture exacte (`'exactReduced'`, outils-manquants n° 62, `questions/exact-reduced-form.ts`) :
 * toute écriture de même valeur où il ne reste rien à calculer ((π − 1)/2 comme π/2 − 1/2) ;
 * l'attendue n'est pas un modèle de forme ; `'exactNoRadicalDenominator'` (n° 77) : idem, sans
 * racine sous une barre de fraction (3√2/2 ou 3/2 × √2, pas 3/√2)
 *
 * Custom pattern: Use a pattern string with placeholders
 * - { pattern: 'a:integer * b:integer' }
 *
 * @example Predefined form
 * { requiredForm: 'product' }
 *
 * @example Custom pattern
 * { requiredForm: { pattern: 'a:integer * b:integer' } }
 */
export type RequiredForm =
	| 'product'
	| 'sum'
	| 'additionOnly'
	| 'fraction'
	| 'reducedFraction'
	| 'power'
	| EquationForm
	| ComplexForm
	| PrimeFactorForm
	| ExactForm
	| {
			pattern: string;
			/** Forme juste mais pas celle demandée : perfectible (`(z-7)(z-7)` pour un carré) */
			acceptable?: string;
			/**
			 * Message de l'auteur quand le motif n'est pas respecté (outils-manquants n° 75),
			 * à la place de la phrase générale ; variables résolues au tirage
			 */
			message?: string;
	  };

/** Réponse d'angle « à … près » (cf. `TemplateBlank.angleModulo`) */
export type AngleModulo = '2pi';

/** Valeurs de `AngleModulo` (schémas Zod) */
export const ANGLE_MODULOS = ['2pi'] as const satisfies readonly AngleModulo[];

/**
 * Produit de facteurs premiers (cf. `RequiredForm`, `questions/prime-factors-form.ts`) :
 * puissances permises, ou exigées (facteurs égaux non regroupés = perfectible)
 */
export type PrimeFactorForm = 'primeFactors' | 'primeFactorsPowers';

/** Valeurs de `PrimeFactorForm` (schémas Zod, éditeur) */
export const PRIME_FACTOR_FORMS = [
	'primeFactors',
	'primeFactorsPowers'
] as const satisfies readonly PrimeFactorForm[];

/** Écriture exacte (cf. `RequiredForm`, `questions/exact-reduced-form.ts`) */
export type ExactForm = 'exactReduced' | 'exactNoRadicalDenominator';

/** Valeurs de `ExactForm` (schémas Zod, éditeur) */
export const EXACT_FORMS = [
	'exactReduced',
	'exactNoRadicalDenominator'
] as const satisfies readonly ExactForm[];

/** Forme exigeable d'une équation (cf. `RequiredForm`) */
export type EquationForm = 'reduite' | 'cartesienne' | 'centre-rayon';

/** Valeurs de `EquationForm` (schémas Zod, éditeur) */
export const EQUATION_FORMS = [
	'reduite',
	'cartesienne',
	'centre-rayon'
] as const satisfies readonly EquationForm[];

/**
 * Forme exigeable d'un nombre complexe (cf. `RequiredForm`, `questions/complex-forms.ts`) :
 * `exponentielle` = re^{iθ} avec r > 0 ; `algebrique` = a + ib.
 */
export type ComplexForm = 'exponentielle' | 'algebrique';

/** Valeurs de `ComplexForm` (schémas Zod, éditeur) */
export const COMPLEX_FORMS = [
	'exponentielle',
	'algebrique'
] as const satisfies readonly ComplexForm[];

// ============================================================================
// TEST SPECS
// ============================================================================

/**
 * Expected outcome of a test spec.
 */
export interface TestSpecExpected {
	status: ValidationStatus;
	constraintViolations?: ConstraintId[];
	/**
	 * Message d'une erreur prévue que la réponse doit déclencher (tel que résolu
	 * pour les variables de la spec) ; une case au moins doit le porter
	 */
	expectedErrorMessage?: string;
}

/**
 * Deterministic test specification for a question template.
 *
 * Variables are fixed (no randomness), so the generated instance and
 * validation result are fully reproducible.
 */
export interface TestSpec {
	description: string;
	variationIndex?: number;
	variables: Record<string, string>;
	answers?: string[];
	expected: TestSpecExpected;
}

// ============================================================================
// UNIFIED CORRECTION SYSTEM
// ============================================================================

/**
 * Unified correction system for questions
 *
 * Replaces the old correctionFormats + correctionDetailss pattern.
 * Uses TemplateMarkdown for all content (handles text, LaTeX, images).
 *
 * @example Simple feedback
 * { feedback: { correct: 'Bravo!' } }
 *
 * @example With explanation steps
 * { steps: ['Étape 1: {{expression}}', 'Étape 2: Résultat = {{solution}}'] }
 *
 * @example Complete correction
 * {
 *   feedback: {
 *     correct: 'Excellent!',
 *     incorrect: 'La réponse était {{solution}}'
 *   },
 *   steps: ['On pose...', 'On calcule...', 'Donc {{solution}}']
 * }
 */
export interface QuestionCorrection {
	feedback?: {
		correct?: TemplateMarkdown;
		incorrect?: TemplateMarkdown;
		partial?: TemplateMarkdown;
	};
	/** Mode A — author-written explanation steps (markdown templates) */
	steps?: TemplateMarkdown[];
	/**
	 * Mode B — declarative generated steps. When present, the pedagogical
	 * pipeline is invoked at instance-generation time and pre-renders
	 * `RenderedStep[]` into `ResolvedCorrection._renderedSteps`.
	 *
	 * Mode A and Mode B can coexist. Mode A wins at display time when both
	 * are populated (the author has explicitly authored steps).
	 */
	generatedSteps?: GeneratedSteps;
}

/**
 * Resolved correction with all placeholders resolved to final values.
 *
 * Used in QuestionInstance after template resolution.
 */
export interface ResolvedCorrection {
	feedback?: {
		correct?: ResolvedMarkdown;
		incorrect?: ResolvedMarkdown;
		partial?: ResolvedMarkdown;
	};
	steps?: ResolvedMarkdown[];
	/**
	 * Mode B — copied as-is from the template's `QuestionCorrection.generatedSteps`.
	 * The `expression` / `equation` strings still contain `{{vars}}` —
	 * resolution happens inside `generateCorrection()` using the instance's
	 * `resolvedVariables`.
	 */
	generatedSteps?: GeneratedSteps;
	/**
	 * Mode B — pre-rendered steps populated by `generateCorrection()`.
	 * Prefixed `_` to signify "computed, not authored". Absent when
	 * `generatedSteps` is not declared OR when generation failed silently.
	 */
	_renderedSteps?: readonly RenderedStep[];
}

// ============================================================================
// MODE B — GENERATED STEPS (declarative correction)
// ============================================================================

/**
 * Forme de la réponse finale d'une dérivée ou d'une primitive, demandée par
 * l'énoncé (D4, chantier simplify-carte, § 20 et § 67-68) : la correction
 * finit par une étape « On développe » ou « On factorise ».
 */
export type FinalForm = 'developpee' | 'factorisee';

/** Valeurs de `FinalForm` (schémas Zod) */
export const FINAL_FORMS = ['developpee', 'factorisee'] as const satisfies readonly FinalForm[];

/**
 * Declarative description of a pedagogical correction to be generated by the
 * mathAST pipelines. The author writes a `kind` + an expression / equation
 * (with template variables); `generateCorrection()` resolves variables, picks
 * the matching pipeline, and stores `RenderedStep[]` on the instance.
 *
 * V1 supports two domains :
 *  - `arithmetic` — calls `pedagogical-arithmetic` (cf. {@link ./mathAST/pedagogical-arithmetic}).
 *  - `linear-equation` — calls `pedagogical-solve/linear` (cf. {@link ./mathAST/pedagogical-solve}).
 *
 * Future kinds (`solve`, `arithmetic-from-blank`, `differentiate`, …) plug in
 * by adding a discriminator and a corresponding case in the generator.
 */
export type GeneratedSteps =
	| {
			readonly kind: 'arithmetic';
			/** Template expression — supports `{{a}}`, `{{eval:...}}`, etc. */
			readonly expression: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'linear-equation';
			/** Template equation — supports `{{a}}`, `{{eval:...}}`, etc. */
			readonly equation: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'quadratic-equation';
			/** Template quadratic equation — supports `{{a}}`, `{{eval:...}}`, etc. */
			readonly equation: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'linear-inequality';
			/**
			 * Template linear inequality — supports `{{a}}`, `{{eval:...}}`, etc.
			 * The relation operator must be one of `<`, `>`, `<=`, `>=`, `!=`.
			 * Calls `pedagogical-solve/linear-inequality`.
			 */
			readonly inequality: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'quadratic-inequality';
			/**
			 * Template quadratic inequality — supports `{{a}}`, `{{eval:...}}`, etc.
			 * Calls `pedagogical-solve/quadratic-inequality`.
			 */
			readonly inequality: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'rational-inequality';
			/**
			 * Template rational inequality `P(x)/Q(x) ⊻ 0` — supports `{{a}}`,
			 * `{{eval:...}}`, etc. Calls `pedagogical-solve/rational-inequality`.
			 */
			readonly inequality: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'differentiate';
			/** Template expression of the function `f(x)` to differentiate. */
			readonly expression: string;
			/** Differentiation variable. Defaults to `'x'` when omitted. */
			readonly variable?: string;
			/** Forme de la réponse finale demandée par l'énoncé (D4) ; absente : forme par défaut */
			readonly finalForm?: FinalForm;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'integrate';
			/** Template expression of the integrand `f(x)` to integrate. */
			readonly expression: string;
			/** Integration variable. Auto-detected when omitted. */
			readonly variable?: string;
			/**
			 * Definite-integral bounds. When provided, the renderer emits the
			 * fundamental-theorem trio (apply-fundamental-theorem,
			 * substitute-bounds, simplify-bounds-result) on top of the indefinite
			 * pipeline. Both bounds are LaTeX template strings.
			 */
			readonly definite?: { readonly lower: string; readonly upper: string };
			/**
			 * Forme de la primitive demandée par l'énoncé (D4) ; absente : forme par
			 * défaut. Refusée sur une intégrale à bornes (Q36, `validateTemplate`).
			 */
			readonly finalForm?: FinalForm;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'simplify';
			/** Template expression to simplify. */
			readonly expression: string;
			/**
			 * Required form the expression is rewritten toward — drives rule
			 * selection (`RewriteToward`, ADR 0007).
			 * - `'factored'` : push toward factored form
			 * - `'expanded'` : push toward expanded form
			 * - `'reduced'`  : tidy up (like terms, fractions, radicals,
			 *                  identities) — no factoring/expansion
			 * - `'cleanest'` : `reduced` + polynomial fractions simplified
			 *                  (factoring shown, never kept) + expansion only
			 *                  if shorter (chantier simplify-carte § 33)
			 */
			readonly intent: 'factored' | 'expanded' | 'reduced' | 'cleanest';
			/** Variable hint for descriptions (e.g. `'x'`, `'t'`). */
			readonly variable?: string;
			/** Override school-level default for trig identities. */
			readonly enableTrig?: boolean;
			/** Override school-level default for log/exp identities. */
			readonly enableLogExp?: boolean;
			/** Override default for absolute-value identities. Default true. */
			readonly enableAbs?: boolean;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'arithmetic-from-blank';
			/**
			 * Name of the expression variable to consume (e.g. `'expression1'`).
			 * The expression is looked up in `instance.expressions[]` (built from
			 * variables matching the convention `expression*`). Removes the need
			 * to duplicate the arithmetic expression on the correction.
			 *
			 * Calls `pedagogical-arithmetic` on the resolved `value`.
			 */
			readonly expressionName: string;
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'limit';
			/** Custom-syntax expression of `f(x)` (e.g. `'(x^2-4)/(x-2)'`). */
			readonly expression: string;
			/** Variable approaching the limit. Default: `'x'`. */
			readonly variable?: string;
			/**
			 * Approach point as a custom-syntax string. Recognised infinity
			 * spellings: `'\\infty'`, `'+\\infty'`, `'-\\infty'`, `'oo'`, `'+oo'`,
			 * `'-oo'`. Otherwise parsed via `parseCustomSafe`.
			 */
			readonly approach: string;
			/** Direction of approach. Default: `'both'`. */
			readonly direction?: 'left' | 'right' | 'both';
			readonly options?: GeneratedStepsOptions;
	  }
	| {
			readonly kind: 'domain';
			/** LaTeX expression of `f(x)` to compute the domain of (e.g. `'\\sqrt{x - 2}'`). */
			readonly expression: string;
			/** Variable. Default: `'x'`. */
			readonly variable?: string;
			readonly options?: GeneratedStepsOptions;
	  };

/**
 * Knobs influencing the rendered steps. All optional with sensible defaults.
 */
export interface GeneratedStepsOptions {
	/**
	 * Target school level. `'auto'` (default) maps the template's `grades` to
	 * a `SchoolLevel` via `gradeLevelToSchoolLevel()`. Explicit values
	 * override the auto-derivation.
	 */
	readonly schoolLevel?: 'auto' | SchoolLevel;
	/**
	 * Verbosity passed to the renderer. `'detailed'` (default) emits
	 * explanation strings ; `'summarized'` keeps only titles + LaTeX.
	 */
	readonly verbosity?: 'summarized' | 'detailed';
}

// ============================================================================
// DYNAMIC VALIDATION RULES
// ============================================================================

/**
 * Validation rules for dynamic answer checking (testAnswerss replacement)
 *
 * These rules validate answers that can't be hardcoded because they depend
 * on randomly generated values (e.g., "is answer a divisor of {{n}}?").
 */
export type ValidationRule =
	| DivisorRule
	| MultipleRule
	| RangeRule
	| EquationRootRule
	| EquivalenceRule
	| PredicateRule
	| CustomExpressionRule
	| EnsembleRule;

/**
 * Rule: answer must be a divisor of the dividend
 *
 * @example { type: 'divisor', dividend: '{{n}}' }
 */
export interface DivisorRule {
	type: 'divisor';
	/** Expression for the dividend, e.g., '{{n}}' or '60' */
	dividend: string;
}

/**
 * Rule: answer must be a multiple of the base
 *
 * @example { type: 'multiple', base: '{{a}}' }
 */
export interface MultipleRule {
	type: 'multiple';
	/** Expression for the base, e.g., '{{a}}' */
	base: string;
}

/**
 * Rule: answer must be within a range
 *
 * @example { type: 'range', min: '1', max: '{{max}}', inclusive: true }
 */
export interface RangeRule {
	type: 'range';
	/** Minimum value expression */
	min: string;
	/** Maximum value expression */
	max: string;
	/** Whether bounds are inclusive (default: true) */
	inclusive?: boolean;
}

/**
 * Rule: answer must be a root of the equation
 *
 * @example { type: 'equation_root', equation: 'x^2 - {{sum}}*x + {{product}} = 0' }
 */
export interface EquationRootRule {
	type: 'equation_root';
	/** Equation expression, e.g., 'x^2 - {{sum}}*x + {{product}} = 0' */
	equation: string;
	/** Variable name in the equation (default: 'x') */
	variable?: string;
}

/**
 * Rule: answer must be equivalent to an expression
 *
 * @example { type: 'equivalent', expression: '{{a}}/{{b}}' }
 */
export interface EquivalenceRule {
	type: 'equivalent';
	/** Expression the answer must be equivalent to */
	expression: string;
}

/**
 * Rule: answer must satisfy a predicate
 *
 * @example { type: 'predicate', predicate: 'isPrime' }
 */
export interface PredicateRule {
	type: 'predicate';
	/** Predicate function to apply */
	predicate:
		'isPrime' | 'isComposite' | 'isEven' | 'isOdd' | 'isPositive' | 'isNegative' | 'isInteger';
}

/**
 * Rule: custom expression for legacy or complex patterns
 *
 * This is a fallback for validation logic that doesn't fit other rule types.
 *
 * @example { type: 'custom', expression: 'gcd(answer, {{n}}) > 1', description: 'Answer shares a factor with n' }
 */
export interface CustomExpressionRule {
	type: 'custom';
	/** Raw expression to evaluate (legacy fallback) */
	expression: string;
	/** Human-readable description for debugging */
	description?: string;
}

/**
 * Rule: answer must belong to a set written in class notation (outil 90)
 *
 * @example { type: 'ensemble', ensemble: ']{{m}};{{M}}[ \\setminus \\{{{a}}\\}' }
 */
export interface EnsembleRule {
	type: 'ensemble';
	/** Ensemble en notation de classe : intervalles, `\cup`, `\setminus`, `\{…\}` */
	ensemble: string;
	/** Message montré à l'élève quand sa valeur n'est pas dans l'ensemble */
	description?: string;
}
