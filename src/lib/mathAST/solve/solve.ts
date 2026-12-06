/**
 * Equation Solver - Main Entry Point
 *
 * Provides the main solve() function for solving equations.
 *
 * ## Supported equation types and completeness guarantees
 *
 * | Type                        | Solver              | Completeness              |
 * |-----------------------------|---------------------|---------------------------|
 * | Linear (ax+b=0)             | linearSolver        | Complete                  |
 * | Quadratic (ax²+bx+c=0)     | quadraticSolver     | Complete                  |
 * | Cubic (ax³+bx²+cx+d=0)     | polynomialSolver    | Complete (Cardano)        |
 * | Pure power (x^n=k)          | polynomialSolver    | Complete                  |
 * | Quartic (ax⁴+bx³+cx²+dx+e=0)| quarticSolver       | Complete (Ferrari)        |
 * | General polynomial deg > 4  | —                   | NOT supported             |
 * | Exponential (e^x=c)         | transcendentalSolver| Simple cases only         |
 * | Logarithmic (ln(x)=c)       | transcendentalSolver| Simple cases only         |
 * | Trigonometric (sin(ax+b)=c) | transcendentalSolver| Periodic family           |
 * | Trig non-linear (sin(f(x))=c)| tryTrigRecursive   | First-period u-values     |
 * | Exp non-linear (e^(f(x))=c)  | tryExpLogRecursive | Recursive decomposition   |
 * | Log non-linear (ln(f(x))=c)  | tryExpLogRecursive | Recursive decomposition   |
 * | Mixed products (x·sin(x)=0) | tryProductDecomp    | Zero-product property     |
 * | Mixed (x·e^x=1, etc.)      | —                   | NOT supported             |
 *
 * ## Critical role in sign analysis
 *
 * The sign module (and the variations module above it) depends on solve finding
 * **all** zeros of an expression. If solve misses a zero, the sign analysis may
 * silently produce incorrect results (see sign/index.ts for details).
 *
 * ## Known gaps (affecting sign/variation correctness)
 *
 * 1. **Polynomials degree >= 5**: no general formula exists (Abel-Ruffini theorem).
 *    Needs numeric methods (Newton) + Sturm sequences for root counting.
 * 2. **Trigonometric solutions**: only the principal value is returned, not the
 *    full periodic family (x = arcsin(c) + 2kπ). For sign analysis on R, all
 *    zeros in the domain must be enumerated. The periodicity module
 *    (analysis/periodicity.ts) can detect periods and could be used to generate
 *    all zeros within a given interval.
 * 3. **Mixed transcendental equations** (e^x=x): most not handled.
 *    Product-form equations (x·sin(x)=0) are decomposed via zero-product property.
 *    Non-product mixed equations still require numeric methods.
 *
 * For the Chiphre pedagogical scope (high school level), the most impactful
 * gap is trigonometric periodic solutions: derivatives like cos(x) have infinitely
 * many zeros and the current solver only returns one.
 *
 * @module mathAST/solve/solve
 */

import type { MathNode, RelationNode, SegmentLengthNode } from '../types';
import type {
	SolveResult,
	SolveOptions,
	SolvingVerbosity,
	ClassificationResult,
	SolvingStrategy,
	EquationSolver
} from './types';
import { DEFAULT_SOLVE_OPTIONS, SolveError, hasPeriodicFamily, isSolverFailure } from './types';
import { trySubstitution } from './substitution';
import { tryLiteralParameter } from './literal-parameter';
import { trySinCosRatio } from './sin-cos-ratio';
import { tryTrigEquality } from './trig-equality';
import { mergePeriodicFamilies } from './periodic';
import {
	type FamilyOnDomain,
	combineCuts,
	cutsOfExpression,
	familyOnCuts,
	firstMembers
} from './family-domain';
import { isDelimiter, isDivision, isMultiplication, isOpposite, isRelation } from '../guards';
import {
	classifyEquation,
	toStandardForm,
	detectVariable,
	unwrapGrouping,
	unwrapGroupingMembers
} from './classify';
import { createStepRecorder } from './step-recorder';
import { linearSolver } from './solvers/linear';
import { quadraticSolver } from './solvers/quadratic';
import { polynomialSolver } from './solvers/polynomial';
import { quarticSolver } from './solvers/quartic';
import {
	transcendentalSolver,
	extractTranscendentalEquation,
	computeUSolutions
} from './solvers/transcendental';
import { extractLinearForm } from '../analysis/coefficient-utils';
import { expandOddRootPowers } from '../common/odd-root-power';
import { solveByPowerSubstitution } from './power-substitution';
import { containsDecimal, solveConstantBaseExponential } from './constant-base-exponential';
import { evaluateNodeToApproximatedNumber } from '../eval/evaluate';
import { computeNumericValue } from '../eval/numeric-value';
import { compile } from '../eval/compile';
import { hasIndexedVariables, indexVariables } from '../eval/index-variables';
import { findFirst, findNodes } from '../transforms';
import {
	normalize,
	normalFormsEquivalent,
	ZERO_NORMAL_FORM,
	canonicalForm,
	polynomialCoefficients
} from '../normal';
import {
	number,
	equals,
	func,
	superscript,
	euler,
	divide,
	add,
	multiply,
	opposite,
	parentheses,
	subtract
} from '../factory';
import { numericNode } from '../common/numeric';
import {
	flattenSumShallow,
	flattenProductShallow,
	unflattenSum,
	unflattenProduct
} from '../flatten';
import { getVariables } from '../eval/substitute';
import { isZeroNode } from './solvers/polynomial';
import type { Solution, PeriodicSolutionFamily } from './types';
import { getRuleDescription } from './descriptions-fr';
import { computeDomain } from '../domain/compute';
import { tryRationalDecomposition, createRationalDepthState } from './rational';
import type { Domain } from '../domain/types';
import {
	containsNode,
	containsValue,
	isUniversal,
	isEmpty as isDomainEmpty,
	intersect as intersectDomains
} from '../domain/algebra';
import { formatInterval } from '../domain/format';
import { reservedVariableRefusal } from '../common/reserved-letters';
import { tryAbsoluteValue } from './absolute-value';
import { applyRules, RuleIterationLimitError } from '../pattern/rule';
import { P } from '../pattern/builder';
import { tryMatch } from '../pattern/match';
import { toPolynomial } from '../factor';
import { getBindingNode } from '../pattern/types';
import {
	canonicalNameAmong,
	segmentName,
	isDegenerateSegment,
	segmentsAsVariables,
	variablesAsSegments
} from '../common/segment-names';
import { greaterThanInterval, intervalDomain } from '../domain/factory';
import { isNegativeType, isZeroType } from '../numtype';
import { toLatex } from '../latex-generator';
import { segmentLengthOracle } from '../assumptions';
// Import direct, pas le baril `rule-sets/index.ts` (cycle de chunk documenté
// dans `common-factor.ts`).
import { commonFactorRules } from '../pattern/rule-sets/common-factor';
import { nodesEqual } from '../normal/hash';
import { denormalizeMonomial, denormalizeTerm } from '../normal/denormalize';
import { divMonomials, gcdMonomials } from '../normal/monomial';

// =============================================================================
// Strategy Selection
// =============================================================================

/**
 * Select the best solving strategy based on equation classification.
 *
 * Note: 'algebraic' means an exact closed-form solution exists.
 * 'numeric' means we'd need iterative methods (Newton, bisection, …).
 * Currently, 'numeric' strategy is declared but not fully implemented —
 * equations classified as numeric will typically fail to solve.
 */
function selectStrategy(classification: ClassificationResult): SolvingStrategy {
	switch (classification.type) {
		case 'linear':
		case 'quadratic':
			return 'algebraic';

		case 'polynomial':
			// Degree 3 (Cardano) and 4 (Ferrari) are algebraic.
			// Degree >= 5 needs numeric methods (Abel-Ruffini theorem).
			return classification.degree && classification.degree <= 4 ? 'algebraic' : 'numeric';

		case 'exponential':
		case 'logarithmic':
			// Simple cases can be algebraic
			return 'algebraic';

		case 'trigonometric':
		case 'mixed':
			// Usually need numeric methods
			return 'numeric';

		default:
			return 'numeric';
	}
}

/**
 * Select the appropriate solver based on classification.
 */
function selectSolver(classification: ClassificationResult): EquationSolver | null {
	switch (classification.type) {
		case 'linear':
			return linearSolver;

		case 'quadratic':
			return quadraticSolver;

		case 'polynomial':
			if (classification.degree === 4) return quarticSolver;
			return polynomialSolver;

		case 'exponential':
		case 'logarithmic':
		case 'trigonometric':
			return transcendentalSolver;

		default:
			return null;
	}
}

// =============================================================================
// Constant Equation Handler
// =============================================================================

/**
 * Handle constant equations (no variable).
 * - If expr = 0, the equation is always true (infinite solutions)
 * - If expr ≠ 0, the equation is always false (no solution)
 */
function handleConstantEquation(
	expr: MathNode,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult {
	const recorder = createStepRecorder();
	const zeroNorm = normalize(number('0'));
	const exprNorm = normalize(expr);

	if (normalFormsEquivalent(exprNorm, zeroNorm)) {
		// 0 = 0: infinite solutions
		recorder.recordStep(
			'infinite-solutions',
			"L'equation 0 = 0 est toujours vraie",
			expr,
			expr,
			'summarized'
		);
		return {
			variable: '',
			status: 'infinite',
			solutions: [],
			equationType: 'constant',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	// c = 0 where c ≠ 0: no solution
	recorder.recordStep(
		'no-solution',
		"L'equation est une contradiction (constante non nulle = 0)",
		expr,
		expr,
		'summarized'
	);
	return {
		variable: '',
		status: 'no-solution',
		solutions: [],
		equationType: 'constant',
		strategy: 'algebraic',
		steps: recorder.getStepsFiltered(opts.verbosity)
	};
}

// =============================================================================
// Product Decomposition (Zero-Product Property)
// =============================================================================

/**
 * Extract product factors from a standard-form expression (lhs - rhs).
 *
 * toStandardForm returns `lhs - rhs`. If rhs was 0, this is `lhs - 0`,
 * a subtraction node. We flatten the sum to find the non-zero term,
 * then check if it's a multiplication.
 *
 * @returns Array of factors if expr is a product, null otherwise
 */
function extractProductFactors(expr: MathNode): MathNode[] | null {
	const terms = flattenSumShallow(expr);

	// Filter out zero terms
	const nonZeroTerms = terms.filter(({ term }) => !isZeroNode(term));

	// Must have exactly 1 non-zero term, and it must be positive
	if (nonZeroTerms.length !== 1) return null;
	const { sign, term } = nonZeroTerms[0];

	// A negative term means the expression is `-product`, which is fine:
	// -A·B = 0 iff A·B = 0. But we need the inner product node.
	const productNode = sign === '-' && term.type === 'opposite' ? term.operand : term;

	// Check if it's a multiplication
	if (productNode.type !== 'multiplication') return null;

	const factors = flattenProductShallow(productNode);
	if (factors.length < 2) return null;

	return factors.map(({ factor }) => factor);
}

/**
 * Try to compute an approximate numeric value for a solution missing one.
 * Handles the case where the linear solver doesn't set approximate for zero.
 */
function ensureApproximate(sol: Solution): Solution {
	if (sol.approximate !== undefined) return sol;
	const norm = normalize(sol.value);
	if (norm.numerator.length === 0 || normalFormsEquivalent(norm, ZERO_NORMAL_FORM)) {
		return { ...sol, approximate: 0 };
	}
	return sol;
}

/**
 * Deduplicate solutions by approximate numeric value or normalized form.
 */
function deduplicateSolutions(solutions: Solution[], tolerance = 1e-10): Solution[] {
	const result: Solution[] = [];
	for (const sol of solutions) {
		const duplicateIndex = result.findIndex((existing) => {
			// Deux conditions différentes sont deux cas : « 0 si a = 0 » ne dit pas
			// « 0 si c = 0 » ((x² − a²b)(x² − c²d) = 0), les deux restent écrits
			if (
				existing.condition !== undefined &&
				sol.condition !== undefined &&
				!nodesEqual(existing.condition, sol.condition)
			) {
				return false;
			}
			// Compare by approximate value if both are defined
			if (existing.approximate !== undefined && sol.approximate !== undefined) {
				return Math.abs(existing.approximate - sol.approximate) < tolerance;
			}
			// Compare by normalized form as fallback
			return normalFormsEquivalent(normalize(existing.value), normalize(sol.value));
		});
		if (duplicateIndex === -1) {
			result.push(sol);
		} else if (result[duplicateIndex].condition !== undefined && sol.condition === undefined) {
			// La même valeur sans condition l'emporte : « 0 si a = 0 » ne doit pas
			// faire perdre le 0 toujours solution (V124, x⁴ − a²bx² = 0)
			result[duplicateIndex] = sol;
		}
	}
	return result;
}

/**
 * Recursion guard for product decomposition.
 * flattenProductShallow fully decomposes products so recursion is unlikely,
 * but this prevents stack overflow on pathological inputs.
 */
let productDecompositionDepth = 0;
const MAX_PRODUCT_DECOMPOSITION_DEPTH = 5;

/**
 * Try to solve an equation by product decomposition (zero-product property).
 *
 * If the standard-form expression is a product A·B·...= 0, solve each
 * variable-dependent factor independently and merge solutions.
 *
 * Plusieurs familles périodiques (sin(x)·cos(x) = 0) sont réunies sur une
 * période commune ; sans période commune, on rend `null` (pas de famille
 * partielle). Les solutions isolées restent dans `solutions`, à côté de la
 * famille.
 *
 * @returns SolveResult if decomposition applies, null otherwise
 */
/**
 * La famille périodique d'une décomposition qui a résolu des sous-équations
 * (`e^{sin²x} = 1` → `sin²x = 0`), ou `'incomplete'`.
 *
 * ⚠️ Recopier les SEULES solutions de base sans leur famille rendait
 * `e^{sin²x} = 1` → « x = 0 », complet en apparence, au lieu de x = kπ.
 * Les solutions d'une sous-équation sans famille, à côté d'une autre qui en a
 * une, sont les points isolés de la famille réunie (ADR 0047) ; si la réunion
 * ne s'écrit pas : `'incomplete'`, l'appelant rend la main.
 */
function familyOfSubResults(
	subResults: readonly SolveResult[]
): PeriodicSolutionFamily | null | 'incomplete' {
	const withSolutions = subResults.filter((r) => r.solutions.length > 0);
	// Une famille écartée ne se recopie pas en points isolés
	if (withSolutions.some((r) => r.periodicSolutions === undefined && hasPeriodicFamily(r))) {
		return 'incomplete';
	}
	const families = withSolutions.flatMap((r) => (r.periodicSolutions ? [r.periodicSolutions] : []));
	if (families.length === 0) return null;
	const isolated = withSolutions.flatMap((r) => (r.periodicSolutions ? [] : r.solutions));
	const [first, ...others] = families;
	const withIsolated =
		isolated.length === 0
			? families
			: [
					{ ...first, isolatedSolutions: [...(first.isolatedSolutions ?? []), ...isolated] },
					...others
				];
	return mergePeriodicFamilies(withIsolated) ?? 'incomplete';
}

/**
 * La famille d'un produit nul : la réunion des familles des facteurs, avec
 * pour points isolés les solutions des facteurs sans famille ; un point déjà
 * dans la famille ne se redit pas (`x sin x = 0` → kπ). `null` sans famille,
 * ou si la réunion des familles ne s'écrit pas.
 */
function productFamily(
	families: readonly PeriodicSolutionFamily[],
	isolated: readonly Solution[]
): PeriodicSolutionFamily | null {
	const [first] = families;
	if (first === undefined) return null;
	const merged = families.length === 1 ? first : mergePeriodicFamilies(families);
	if (merged === null || isolated.length === 0) return merged;
	const withIsolated: PeriodicSolutionFamily = {
		...merged,
		isolatedSolutions: [...(merged.isolatedSolutions ?? []), ...isolated]
	};
	// Points indécidables : la famille seule, comme avant les points isolés
	return mergePeriodicFamilies([withIsolated]) ?? merged;
}

function tryProductDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (productDecompositionDepth >= MAX_PRODUCT_DECOMPOSITION_DEPTH) return null;

	const factors = extractProductFactors(expr);
	if (!factors) return null;

	// Partition into variable-dependent and constant factors
	const variableFactors = factors.filter((f) => getVariables(f).has(variable));

	// Need at least 2 variable-dependent factors for decomposition to be useful
	if (variableFactors.length < 2) return null;

	const recorder = createStepRecorder();
	recorder.recordStep(
		'zero-product-property',
		getRuleDescription('zero-product-property'),
		expr,
		expr,
		'summarized'
	);

	const allSolutions: Solution[] = [];
	const periodicFamilies: PeriodicSolutionFamily[] = [];
	// Solutions des facteurs sans famille (`x − 1` dans `(x − 1) cos x`) : les
	// points isolés de la famille réunie (V143, ADR 0047)
	const isolatedSolutions: Solution[] = [];

	productDecompositionDepth++;
	try {
		for (const factor of variableFactors) {
			const unwrapped = unwrapGrouping(factor);
			const factorEq = equals(unwrapped, number('0'));
			const factorResult = solve(factorEq, { variable, verbosity: opts.verbosity });

			// Un facteur NON RÉSOLU n'est pas un facteur sans solution : le
			// sauter rendait `x(sin²x − 1/4) = 0` → « x = 0 », complet en
			// apparence. On rend la main ; l'échec reste un échec.
			if (isSolverFailure(factorResult)) return null;

			if (factorResult.status === 'no-solution' || factorResult.status === 'no-real-solution') {
				continue;
			}

			allSolutions.push(...factorResult.solutions.map(ensureApproximate));

			// Une famille écartée par le facteur (`sin x / x`) est recoupée plus
			// bas par le domaine de chaque facteur : la prendre pour une liste
			// finie perdait ses autres membres.
			const factorFamily = factorResult.periodicSolutions ?? factorResult.droppedPeriodicSolutions;
			if (factorFamily) {
				periodicFamilies.push(factorFamily);
			} else {
				isolatedSolutions.push(...factorResult.solutions.map(ensureApproximate));
			}
		}
	} finally {
		productDecompositionDepth--;
	}

	if (allSolutions.length === 0) {
		return {
			variable,
			status: 'no-solution',
			solutions: [],
			equationType: 'mixed',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	// Plusieurs familles (sin x · cos x) : on les RÉUNIT — n'attacher que la
	// première faisait perdre des zéros au module de signe. Sans période
	// commune, on rend la main : jamais de famille partielle.
	const merged = productFamily(periodicFamilies, isolatedSolutions);
	if (periodicFamilies.length > 0 && merged === null) return null;

	const deduplicated = deduplicateSolutions(allSolutions);
	deduplicated.sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0));

	const onDomain =
		merged === null ? null : productFamilyOnDomain(merged, variableFactors, variable);
	const family = onDomain?.kind === 'whole' ? onDomain.family : null;
	const restricted = onDomain?.kind === 'restricted' ? onDomain.family : undefined;

	return {
		variable,
		// Une famille périodique, c'est une infinité de solutions.
		status: deduplicated.length === 1 && merged === null ? 'unique' : 'multiple',
		solutions: restricted === undefined ? deduplicated : firstMembers(restricted),
		equationType: 'mixed',
		strategy: 'algebraic',
		steps: recorder.getStepsFiltered(opts.verbosity),
		...(family ? { periodicSolutions: family } : {}),
		...(merged !== null && family === null && { droppedPeriodicSolutions: merged }),
		...(restricted !== undefined && { restrictedSolutions: restricted })
	};
}

/**
 * La famille d'un produit nul sur le domaine de ses facteurs : un membre où un
 * facteur n'est pas défini n'est pas solution. `√(x − 2) cos x = 0` →
 * π/2 + kπ, k ∈ ℕ* (V147) ; `tan(x − 1) sin(2x − 2) = 0` → 1 + kπ (V148).
 * `null` quand un domaine ne se lit pas ou que la famille coupée ne s'écrit
 * pas : la famille est alors écartée (`droppedPeriodicSolutions`), jamais
 * rendue entière par défaut.
 */
function productFamilyOnDomain(
	family: PeriodicSolutionFamily,
	factors: readonly MathNode[],
	variable: string
): FamilyOnDomain | null {
	const cuts = factors.map((factor) => cutsOfExpression(unwrapGrouping(factor), variable));
	if (cuts.some((cut) => cut === null)) return null;
	return familyOnCuts(family, combineCuts(cuts.filter((cut) => cut !== null)));
}

// =============================================================================
// Common Factor Decomposition (mise en facteur, puis produit nul)
// =============================================================================

/** Garde de récursion : chaque facteur est résolu par un nouvel appel à `solve`. */
let commonFactorDepth = 0;
const MAX_COMMON_FACTOR_DEPTH = 3;

/**
 * L'opposé d'un terme, écrit comme un PRODUIT dont le premier facteur porte le
 * signe : `6x·e^{2x}` devient `(−6x)·e^{2x}`, et un terme nu `eˣ` devient
 * `(−1)·eˣ`.
 *
 * ⚠️ Les règles de `commonFactorRules` ne connaissent que l'addition
 * (`a·c + b·c`, `c + b·c`) : sans cette réécriture, `3e^{2x} − 6x·e^{2x}` ne
 * se factorisait pas. On ne réécrit pas les règles — on leur présente la
 * somme sous la forme qu'elles savent lire.
 */
function negatedTermAsProduct(term: MathNode): MathNode {
	if (isMultiplication(term)) {
		return multiply(opposite(term.left), term.right, term.displayStyle);
	}
	return multiply(opposite(number('1')), term, 'star');
}

/**
 * La somme `lhs − rhs` réécrite en additions seules, ou `null` si ce n'est pas
 * une somme d'au moins deux termes non nuls.
 */
function sumOfSignedTerms(expr: MathNode): MathNode | null {
	const terms = flattenSumShallow(expr).filter(({ term }) => !isZeroNode(term));
	if (terms.length < 2) return null;
	const addends = terms.map(({ sign, term }) => (sign === '+' ? term : negatedTermAsProduct(term)));
	return addends.reduce((sum, term) => add(sum, term));
}

/**
 * Remettre au propre les facteurs-sommes d'un produit factorisé : `(3 + −6x)`
 * se lit `(3 − 6x)`. Seule l'écriture change — la forme normale est la même.
 */
function normalizeSumFactors(product: MathNode): MathNode {
	if (!isMultiplication(product)) return product;
	const normalizeFactor = (factor: MathNode): MathNode => {
		const content = isDelimiter(factor) ? factor.content : null;
		if (content && (content.type === 'addition' || content.type === 'subtraction')) {
			return parentheses(canonicalForm(content));
		}
		return normalizeSumFactors(factor);
	};
	return multiply(
		normalizeFactor(product.left),
		normalizeFactor(product.right),
		product.displayStyle
	);
}

/**
 * Résoudre `somme = 0` en mettant en évidence un facteur commun NON constant,
 * puis par la propriété du produit nul.
 *
 * `eˣ + x·eˣ = 0` devient `(x + 1)·eˣ = 0` : x = −1, et `eˣ = 0` n'a pas de
 * solution. C'est la forme sous laquelle arrive la dérivée de `x·eˣ` — sans
 * cette étape, `.variations` n'y trouvait aucun point critique.
 *
 * ⚠️ **La factorisation n'est pas réécrite ici** : ce sont les règles de
 * `pattern/rule-sets/common-factor` (`commonFactorRules`, celles de
 * l'intention « factoriser »), appliquées jusqu'au point fixe pour qu'une
 * somme de trois termes se factorise aussi. Les règles du CONTENU
 * (`commonContentFactorRules`, facteur numérique et monôme) ne sont pas
 * utilisées : les polynômes ont leurs propres solveurs.
 *
 * Appelée seulement quand les autres chemins ont échoué : une équation que
 * le solveur savait déjà résoudre garde sa résolution et ses étapes. Le
 * domaine est filtré ensuite par `solve` (x ln x + x = 0 : x = 0 sort).
 *
 * @returns SolveResult si la mise en facteur aboutit à un produit nul, null sinon
 */
function tryCommonFactorDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (commonFactorDepth >= MAX_COMMON_FACTOR_DEPTH) return null;

	const sum = sumOfSignedTerms(expr);
	if (sum === null) return null;

	// 1. La somme telle qu'elle est écrite (comportement de #852, inchangé).
	const direct = factorCommon(sum);
	if (direct === null) return null;
	const fromWrittenSum = nodesEqual(direct, sum)
		? null
		: solveFactoredProduct(expr, normalizeSumFactors(direct), variable, opts);
	if (fromWrittenSum !== null) return fromWrittenSum;

	// 2. Le facteur commun enfoui dans un produit, un opposé ou une puissance :
	//    la somme est d'abord réécrite pour l'exposer, puis les MÊMES règles
	//    factorisent.
	const exposed = sumWithExposedCommonFactor(expr, variable);
	if (exposed === null) return null;
	const factored = factorCommon(exposed.sum);
	if (factored === null) return null;
	if (!isMultiplication(factored) || !nodesEqual(factored.right, exposed.factor)) return null;
	return solveFactoredProduct(expr, normalizeSumFactors(factored), variable, opts);
}

/**
 * a² − b², et k·a² − k·b² (même coefficient numérique k). Construits à
 * l'appel, pas au chargement du module : `solve` est dans un cycle d'imports
 * où `P` peut ne pas être encore défini.
 */
function differenceOfSquaresPatterns() {
	const square = (name: string) => P.pow(P._(name), P.num(2));
	return {
		bare: P.sub(square('a'), square('b')),
		scaled: P.sub(P.mul(P._('k', P.isType('number')), square('a')), P.mul(P._('k'), square('b')))
	};
}

/**
 * Différence de deux carrés, puis produit nul : `sin²x − cos²x = 0` devient
 * `(sin x + cos x)(sin x − cos x) = 0`, et chaque facteur est résolu par
 * `solve` (V20, chantier K21). Mesuré avant : « Type d'equation
 * transcendante non supporte ». Repli, comme la mise en facteur commun : une
 * équation déjà résolue garde sa résolution (`x² − 4 = 0` ne passe pas ici).
 */
function tryDifferenceOfSquaresDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (commonFactorDepth >= MAX_COMMON_FACTOR_DEPTH) return null;
	// Un polynôme garde ses étapes (développer puis résoudre) : `(x − 1)² − x² = 0`
	// est une équation du premier degré, pas un produit nul.
	if (toPolynomial(expr, variable) !== null) return null;
	const patterns = differenceOfSquaresPatterns();
	const scaled = tryMatch(patterns.scaled, expr);
	const bindings = scaled ?? tryMatch(patterns.bare, expr);
	if (bindings === undefined) return null;
	const a = getBindingNode(bindings, 'a');
	const b = getBindingNode(bindings, 'b');
	if (!a || !b) return null;
	const factors = multiply(parentheses(add(a, b)), parentheses(subtract(a, b)), 'implicit');
	const k = scaled === undefined ? null : getBindingNode(scaled, 'k');
	const product = k ? multiply(k, factors, 'implicit') : factors;
	// Une base qui est une somme laisse `((a₁ + a₂) + b)` : on réduit alors
	// les facteurs, comme la mise en facteur commun. Sinon l'écriture reste
	// celle de l'identité, `(sin x + cos x)(sin x − cos x)`.
	const isSum = (n: MathNode) =>
		isDelimiter(n) || n.type === 'addition' || n.type === 'subtraction';
	const written = isSum(a) || isSum(b) ? normalizeSumFactors(product) : product;
	return solveFactoredProduct(expr, written, variable, opts, 'difference-of-squares');
}

/**
 * La mise en facteur commun, ou `null` si les règles ne trouvent pas de point
 * fixe (`RuleIterationLimitError`) : la tentative est abandonnée et le solveur
 * passe aux autres stratégies, au lieu de faire échouer toute la résolution.
 */
function factorCommon(sum: MathNode): MathNode | null {
	try {
		return applyRules(commonFactorRules, sum);
	} catch (error) {
		if (error instanceof RuleIterationLimitError) return null;
		throw error;
	}
}

/**
 * Résoudre le produit issu de la mise en facteur (produit nul), en racontant
 * la mise en facteur en tête des étapes.
 */
function solveFactoredProduct(
	expr: MathNode,
	product: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	},
	rule: 'common-factor' | 'difference-of-squares' = 'common-factor'
): SolveResult | null {
	let productResult: SolveResult | null;
	commonFactorDepth++;
	try {
		productResult = tryProductDecomposition(product, variable, opts);
	} finally {
		commonFactorDepth--;
	}
	if (productResult === null) return null;

	const recorder = createStepRecorder();
	recorder.recordStep(rule, getRuleDescription(rule), expr, product, 'summarized');

	return {
		...productResult,
		steps: [...recorder.getStepsFiltered(opts.verbosity), ...productResult.steps]
	};
}

/**
 * La somme réécrite `r₁·c + r₂·c + …`, le facteur commun `c` en opérande
 * DIRECT de chaque terme, pour que `commonFactorRules` le voie.
 *
 * ⚠️ **Ce que les règles ne lisent pas** (mesuré sur des dérivées de
 * Terminale) : un facteur commun enfoui dans un produit imbriqué
 * (`x·(e^{2x}·2)`), sous un opposé (`x·(−e^{−x})`), ou caché dans une
 * puissance (`x²·1/x`, qui vaut `x`). On ne réécrit pas les règles : la forme
 * normale (`normalize`) aplatit déjà chaque terme en coefficient × liste de
 * facteurs `base^exposant` — signes et nombres sortis, `x²·1/x` simplifié,
 * `x²` vu comme `x` à l'exposant 2. Le facteur commun est leur PGCD
 * (`gcdMonomials`), le reste de chaque terme son quotient (`divMonomials`).
 *
 * Seuls comptent les facteurs qui dépendent de l'inconnue et d'exposant
 * positif : sortir un nombre ne mène à aucun produit nul utile.
 *
 * @returns la somme réécrite et le facteur commun, ou `null` s'il n'y en a pas
 */
function sumWithExposedCommonFactor(
	expr: MathNode,
	variable: string
): { readonly sum: MathNode; readonly factor: MathNode } | null {
	const form = normalize(expr);
	// Un dénominateur non constant demanderait de raisonner sur ses zéros :
	// hors de portée, on ne s'y aventure pas.
	if (form.denominator.length !== 1 || form.denominator[0].monomial.length !== 0) return null;

	const terms = form.numerator;
	if (terms.length < 2) return null;

	const common = terms
		.slice(1)
		.reduce((gcd, term) => gcdMonomials(gcd, term.monomial), [...terms[0].monomial])
		.filter((f) => f.exponent.n > 0n && getVariables(f.base).has(variable));
	const factor = denormalizeMonomial(common);
	if (factor === null) return null;

	const addends: MathNode[] = terms.map((term) =>
		multiply(
			denormalizeTerm({
				coefficient: term.coefficient,
				monomial: divMonomials(term.monomial, common)
			}),
			factor,
			'implicit'
		)
	);
	return { sum: addends.reduce((acc: MathNode, term) => add(acc, term)), factor };
}

// =============================================================================
// Power Decomposition
// =============================================================================

/** Recursion guard for nested powers such as `((x-1)^2)^3`. */
let powerDecompositionDepth = 0;
const MAX_POWER_DECOMPOSITION_DEPTH = 5;

/**
 * Read `u^n` when `n` is an integer ≥ 2 and `u` involves the variable.
 *
 * A bare variable base is left alone: `x^n = k` has its own solver, which knows
 * how to answer for a non-zero `k`.
 */
function extractZeroPowerBase(expr: MathNode, variable: string): MathNode | null {
	const node = unwrapGrouping(expr);
	if (node.type !== 'superscript') return null;

	const exponent = node.superscript;
	if (exponent.type !== 'number') return null;

	const n = Number(exponent.value);
	if (!Number.isInteger(n) || n < 2) return null;

	const base = unwrapGrouping(node.base);
	if (base.type === 'variable') return null;
	if (!getVariables(base).has(variable)) return null;

	return base;
}

/**
 * Try to solve `u^n = 0` as `u = 0`.
 *
 * A power vanishes exactly where its base does — the multiplicity changes the
 * shape of the curve, not the set of solutions. Without this, `(x²-2)² = 0`
 * reached the quartic solver, which refuses coefficients that still hold `x`,
 * and the equation came back as having no solution at all. `(x²-2)³ = 0` was
 * degree 6, which no solver covers.
 *
 * @returns SolveResult if the expression is such a power, null otherwise
 */
function tryPowerDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (powerDecompositionDepth >= MAX_POWER_DECOMPOSITION_DEPTH) return null;

	const base = extractZeroPowerBase(expr, variable);
	if (!base) return null;

	const recorder = createStepRecorder();
	recorder.recordStep(
		'zero-product-property',
		getRuleDescription('zero-product-property'),
		expr,
		equals(base, number('0')),
		'summarized'
	);

	let baseResult: SolveResult;
	powerDecompositionDepth++;
	try {
		baseResult = solve(equals(base, number('0')), { variable, verbosity: opts.verbosity });
	} finally {
		powerDecompositionDepth--;
	}

	// La base non résolue : un échec, pas une absence de solution.
	if (isSolverFailure(baseResult)) return null;

	if (baseResult.solutions.length === 0) {
		return {
			variable,
			status: baseResult.status,
			solutions: [],
			equationType: 'mixed',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	const solutions = baseResult.solutions.map(ensureApproximate);

	return {
		variable,
		status: solutions.length === 1 && !hasPeriodicFamily(baseResult) ? 'unique' : 'multiple',
		solutions,
		equationType: 'mixed',
		strategy: 'algebraic',
		steps: recorder.getStepsFiltered(opts.verbosity),
		...(baseResult.periodicSolutions ? { periodicSolutions: baseResult.periodicSolutions } : {}),
		// La famille écartée et sa forme coupée suivent : (√x sin x)² = 0
		...(baseResult.droppedPeriodicSolutions && {
			droppedPeriodicSolutions: baseResult.droppedPeriodicSolutions
		}),
		...(baseResult.restrictedSolutions && { restrictedSolutions: baseResult.restrictedSolutions })
	};
}

// =============================================================================
// Trig Recursive Decomposition
// =============================================================================

/**
 * Recursion guard for trig recursive decomposition.
 */
let trigRecursiveDepth = 0;
const MAX_TRIG_RECURSIVE_DEPTH = 3;

/**
 * Try to solve a trig equation with a non-linear argument by recursive decomposition.
 *
 * For sin(f(x)) = c, compute u-values (arcsin(c), π - arcsin(c)),
 * then solve f(x) = u recursively.
 *
 * Only activates when the trig argument is non-linear. Linear arguments
 * (sin(ax+b) = c) are left to the normal solver which produces PeriodicSolutionFamily.
 *
 * **Limitation**: Only base u-values are used (k=0); additional periods of the trig
 * function in u-space are not enumerated. For sin(x²) = 0 this gives
 * {0, ±√π} but not ±√(2π), ±√(3π), etc.
 *
 * @returns SolveResult if decomposition applies, null otherwise
 */
function tryTrigRecursiveDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (trigRecursiveDepth >= MAX_TRIG_RECURSIVE_DEPTH) return null;

	const extracted = extractTranscendentalEquation(expr, variable);
	if (!extracted || extracted.kind !== 'trig') return null;

	const { funcName, argument, constantNode, constantNumeric } = extracted;

	// c paramétré (`a\sin(x^2) = 1`) : existence et valeurs inconnues, refus (V41)
	if (constantNumeric === null) return null;

	// Check domain restrictions for sin/cos
	if ((funcName === 'sin' || funcName === 'cos') && Math.abs(constantNumeric) > 1) {
		const recorder = createStepRecorder();
		recorder.recordStep(
			'no-real-solution',
			`L'equation ${funcName}(f(x)) = ${constantNumeric} n'a pas de solution car ${constantNumeric} n'est pas dans [-1, 1]`,
			expr,
			expr,
			'summarized'
		);
		return {
			variable,
			status: 'no-real-solution',
			solutions: [],
			equationType: 'trigonometric',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	// If argument is linear, let the normal trig solver handle it (with PeriodicSolutionFamily)
	const linearForm = extractLinearForm(argument, variable);
	if (linearForm) return null;

	// Compute u-space solutions
	const basePeriod = funcName === 'tan' ? Math.PI : 2 * Math.PI;
	const uSolutions = computeUSolutions(funcName, constantNode, constantNumeric, basePeriod);

	const recorder = createStepRecorder();
	recorder.recordStep(
		'trig-recursive-decomposition',
		getRuleDescription('trig-recursive-decomposition'),
		expr,
		expr,
		'summarized'
	);

	const allSolutions: Solution[] = [];

	trigRecursiveDepth++;
	try {
		for (const uSol of uSolutions) {
			// Solve: argument = uSol.symbolic
			const subEquation = equals(argument, uSol.symbolic);
			const subResult = solve(subEquation, { variable, verbosity: opts.verbosity });

			// Sous-équation non résolue : un échec, jamais « pas de solution ».
			if (isSolverFailure(subResult)) return null;

			if (subResult.status === 'no-solution' || subResult.status === 'no-real-solution') {
				continue;
			}

			// Ensure approximate values and filter out non-real solutions
			for (const sol of subResult.solutions) {
				let approx = sol.approximate;
				if (approx === undefined) {
					try {
						approx = evaluateNodeToApproximatedNumber(sol.value);
					} catch {
						// If evaluation fails, skip this solution (likely imaginary)
						continue;
					}
				}
				if (!isFinite(approx)) continue;
				allSolutions.push({ ...sol, approximate: approx });
			}
		}
	} finally {
		trigRecursiveDepth--;
	}

	if (allSolutions.length === 0) {
		return {
			variable,
			status: 'no-real-solution',
			solutions: [],
			equationType: 'trigonometric',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	const deduplicated = deduplicateSolutions(allSolutions);
	deduplicated.sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0));

	return {
		variable,
		status: deduplicated.length === 1 ? 'unique' : 'multiple',
		solutions: deduplicated,
		equationType: 'trigonometric',
		strategy: 'algebraic',
		steps: recorder.getStepsFiltered(opts.verbosity)
	};
}

// =============================================================================
// Exp/Log Recursive Decomposition
// =============================================================================

/**
 * Recursion guard for exp/log recursive decomposition.
 */
let expLogRecursiveDepth = 0;
const MAX_EXP_LOG_RECURSIVE_DEPTH = 3;

/**
 * `e^A − e^B = 0`, les deux exposants dépendant de l'inconnue.
 *
 * Deux formes de l'exponentielle : base `euler()` (le `e` de `e^u` est promu
 * en amont) et fonction `exp(u)`.
 *
 * ⚠️ Construits à l'APPEL, pas au chargement du module : par l'atelier, `P`
 * est encore `undefined` quand `solve.ts` s'évalue (cycle d'import) —
 * mesuré, « Cannot read properties of undefined (reading 'sum') ».
 */
function equalExponentialsPatterns() {
	return [
		P.sum(P.pow(P.lit(euler()), P._('a')), P.neg(P.pow(P.lit(euler()), P._('b')))),
		P.sum(P.func('exp', [P._('a')]), P.neg(P.func('exp', [P._('b')])))
	] as const;
}

/**
 * `e^A = e^B` ⟺ `A = B` : l'exponentielle est injective sur ℝ.
 *
 * ⚠️ Sans cette règle, `e^x = e^{-x}` revenait « Type d'equation
 * transcendante non supporte » : l'extracteur exige UN seul terme
 * exponentiel dépendant de l'inconnue, le reste constant. On ne traite que
 * les deux exposants variables ; `e^{x+1} = e^3` reste au solveur linéaire
 * de `solveExponential`.
 *
 * La sous-équation `A = B` porte toute la réponse, y compris « aucune
 * solution » (`e^x = e^{x+1}`) ou « tout réel » (`e^x = e^x`). Si elle
 * échoue, on rend `null` : les autres chemins tentent leur chance.
 */
function tryEqualExponentials(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (expLogRecursiveDepth >= MAX_EXP_LOG_RECURSIVE_DEPTH) return null;

	for (const pattern of equalExponentialsPatterns()) {
		const bindings = tryMatch(pattern, expr);
		if (!bindings) continue;
		const a = getBindingNode(bindings, 'a');
		const b = getBindingNode(bindings, 'b');
		if (!a || !b) continue;
		if (!getVariables(a).has(variable) || !getVariables(b).has(variable)) continue;

		const subEquation = equals(a, b);
		expLogRecursiveDepth++;
		let subResult: SolveResult;
		try {
			subResult = solve(subEquation, { variable, verbosity: opts.verbosity });
		} finally {
			expLogRecursiveDepth--;
		}
		// Échec du sous-solveur (« non supporte », non concluant) : on rend la
		// main aux autres chemins au lieu de propager l'échec. Une absence de
		// solution DÉMONTRÉE (`e^x = e^{x+1}` → contradiction) reste rendue.
		if (subResult.error !== undefined && subResult.conclusive !== true) return null;

		const recorder = createStepRecorder();
		recorder.recordStep(
			'equal-exponentials',
			getRuleDescription('equal-exponentials'),
			expr,
			subEquation,
			'summarized'
		);
		return {
			...subResult,
			equationType: 'exponential',
			steps: [...recorder.getStepsFiltered(opts.verbosity), ...subResult.steps]
		};
	}
	return null;
}

/**
 * Try to solve an exp/log equation with a non-linear argument by recursive decomposition.
 *
 * For e^(f(x)) = c, compute u = ln(c), then solve f(x) = u recursively.
 * For ln(f(x)) = c, compute u = e^c, then solve f(x) = u recursively.
 *
 * Only activates when the argument is non-linear. Linear arguments
 * (e^(ax+b) = c) are left to the normal solver.
 *
 * @returns SolveResult if decomposition applies, null otherwise
 */
function tryExpLogRecursiveDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (expLogRecursiveDepth >= MAX_EXP_LOG_RECURSIVE_DEPTH) return null;

	const extracted = extractTranscendentalEquation(expr, variable);
	if (!extracted || (extracted.kind !== 'exp' && extracted.kind !== 'log')) return null;

	const { kind, funcName, argument, constantNode, constantNumeric } = extracted;

	// c paramétré (`a\ln(x^2) = 1`) : refus plutôt qu'une valeur fausse (V41)
	if (constantNumeric === null) return null;

	// If argument is linear, let the normal solver handle it
	const linearForm = extractLinearForm(argument, variable);
	if (linearForm) return null;

	// Compute u-values
	interface UValue {
		readonly symbolic: MathNode;
		readonly numeric: number;
	}
	const uValues: UValue[] = [];

	if (kind === 'exp') {
		// e^u = c → u = ln(c), requires c > 0
		if (constantNumeric <= 0) {
			const recorder = createStepRecorder();
			recorder.recordStep(
				'no-real-solution',
				`L'equation exponentielle n'a pas de solution reelle car la valeur cible est negative ou nulle`,
				expr,
				expr,
				'summarized'
			);
			return {
				variable,
				status: 'no-real-solution',
				solutions: [],
				equationType: 'exponential',
				strategy: 'algebraic',
				steps: recorder.getStepsFiltered(opts.verbosity)
			};
		}
		const lnC = func('ln', [constantNode]);
		const lnCSimplified = canonicalForm(lnC);
		uValues.push({ symbolic: lnCSimplified, numeric: Math.log(constantNumeric) });
	} else if (funcName === 'ln') {
		// ln(u) = c → u = e^c
		let inverseNode: MathNode;
		if (constantNumeric === 0) {
			inverseNode = number('1');
		} else if (constantNumeric === 1) {
			inverseNode = euler();
		} else {
			inverseNode = canonicalForm(superscript(euler(), constantNode));
		}
		uValues.push({ symbolic: inverseNode, numeric: Math.exp(constantNumeric) });
	} else {
		// log_b(u) = c → u = b^c (b = 10 sans base écrite)
		const base = extracted.logBase ?? number('10');
		const baseNumeric = evaluateNodeToApproximatedNumber(base);
		let inverseNode: MathNode;
		if (constantNumeric === 0) {
			inverseNode = number('1');
		} else {
			inverseNode = canonicalForm(superscript(base, constantNode));
		}
		uValues.push({ symbolic: inverseNode, numeric: Math.pow(baseNumeric, constantNumeric) });
	}

	const recorder = createStepRecorder();
	recorder.recordStep(
		'exp-log-recursive-decomposition',
		getRuleDescription('exp-log-recursive-decomposition'),
		expr,
		expr,
		'summarized'
	);

	const allSolutions: Solution[] = [];
	const subResults: SolveResult[] = [];

	expLogRecursiveDepth++;
	try {
		for (const uVal of uValues) {
			// Solve: argument = uVal.symbolic
			const subEquation = equals(argument, uVal.symbolic);
			const subResult = solve(subEquation, { variable, verbosity: opts.verbosity });

			// Sous-équation non résolue : un échec, jamais « pas de solution ».
			if (isSolverFailure(subResult)) return null;
			subResults.push(subResult);

			if (subResult.status === 'no-solution' || subResult.status === 'no-real-solution') {
				continue;
			}

			// Ensure approximate values and filter out non-real solutions
			for (const sol of subResult.solutions) {
				let approx = sol.approximate;
				if (approx === undefined) {
					try {
						approx = evaluateNodeToApproximatedNumber(sol.value);
					} catch {
						continue;
					}
				}
				if (!isFinite(approx)) continue;

				// For log equations, verify the solution doesn't make the argument negative
				if (kind === 'log') {
					try {
						// The argument of ln/log must be positive
						// We check by evaluating the argument at the solution
						// For now, just accept - domain checking is complex
					} catch {
						continue;
					}
				}

				allSolutions.push({ ...sol, approximate: approx });
			}
		}
	} finally {
		expLogRecursiveDepth--;
	}

	if (allSolutions.length === 0) {
		return {
			variable,
			status: 'no-real-solution',
			solutions: [],
			equationType: kind === 'exp' ? 'exponential' : 'logarithmic',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	const family = familyOfSubResults(subResults);
	if (family === 'incomplete') return null;

	const deduplicated = deduplicateSolutions(allSolutions);
	deduplicated.sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0));

	return {
		variable,
		status: deduplicated.length === 1 && !family ? 'unique' : 'multiple',
		solutions: deduplicated,
		equationType: kind === 'exp' ? 'exponential' : 'logarithmic',
		strategy: 'algebraic',
		steps: recorder.getStepsFiltered(opts.verbosity),
		...(family ? { periodicSolutions: family } : {})
	};
}

// =============================================================================
// Radical Decomposition (x^(p/q) = c)
// =============================================================================

/**
 * Result of extracting a radical equation structure from an expression.
 *
 * Represents `a·u^(p/q) + b = 0` → `u^(p/q) = -b/a = c`.
 */
interface RadicalEquationParts {
	/** The argument inside the radical (u in u^(p/q)) */
	readonly argument: MathNode;
	/** Numerator of the exponent (p in p/q) */
	readonly expNumerator: number;
	/** Denominator of the exponent (q in p/q) */
	readonly expDenominator: number;
	/** The constant RHS after isolation (c in u^(p/q) = c) */
	readonly constantNumeric: number;
	/** Symbolic constant node */
	readonly constantNode: MathNode;
}

/**
 * Try to extract a radical equation from expr = 0.
 *
 * Detects two patterns:
 * 1. FunctionNode: `a·sqrt(u) + b = 0` or `a·sqrt[n](u) + b = 0`
 *    (sqrt is a function with optional `base` for nth root)
 * 2. SuperscriptNode: `a·u^(p/q) + b = 0` where p/q is a non-integer fraction
 *
 * @returns RadicalEquationParts if pattern matches, null otherwise.
 */
function extractRadicalEquation(expr: MathNode, variable: string): RadicalEquationParts | null {
	const terms = flattenSumShallow(expr);

	for (let i = 0; i < terms.length; i++) {
		const { sign, term } = terms[i];

		// Try to match radical patterns
		const matched = tryRadicalPatterns(term, variable);
		if (!matched) continue;

		// Remaining terms must be free of the variable
		let hasVariableInRemaining = false;
		const remainingTerms: { readonly sign: '+' | '-'; readonly term: MathNode }[] = [];

		for (let j = 0; j < terms.length; j++) {
			if (j === i) continue;
			remainingTerms.push(terms[j]);
			if (getVariables(terms[j].term).has(variable)) {
				hasVariableInRemaining = true;
			}
		}

		if (hasVariableInRemaining) continue;

		// Compute coefficient a (from sign and coefficient factors)
		let aNumeric = matched.coeffNumeric;
		if (sign === '-') aNumeric = -aNumeric;

		// Compute b from remaining terms
		let bNumeric = 0;
		if (remainingTerms.length > 0) {
			const bNode = unflattenSum(remainingTerms);
			if (!bNode) continue;
			try {
				bNumeric = evaluateNodeToApproximatedNumber(bNode);
			} catch {
				continue;
			}
		}

		// c = -b/a
		const constantNumeric = -bNumeric / aNumeric;
		// c gardé EXACT quand il l'est : √x = √2 rendait x = 7999…/4·10²⁸ (le
		// flottant 1,41421… élevé au carré). La forme symbolique −b/a, réduite,
		// n'est retenue que si elle vaut bien c.
		const signedCoeff = sign === '-' ? opposite(matched.coeffNode) : matched.coeffNode;
		const minusB = remainingTerms.length > 0 ? unflattenSum(remainingTerms) : null;
		const exact =
			minusB === null
				? number('0')
				: exactConstant(divide(opposite(minusB), signedCoeff, 'fraction'), constantNumeric);
		const constantNode =
			exact ??
			(Math.abs(constantNumeric - Math.round(constantNumeric)) < 1e-12
				? numericNode(Math.round(constantNumeric))
				: numericNode(constantNumeric));

		return {
			argument: matched.argument,
			expNumerator: matched.expNumerator,
			expDenominator: matched.expDenominator,
			constantNumeric,
			constantNode
		};
	}

	return null;
}

/**
 * Pattern match result for radical terms.
 */
interface RadicalPatternMatch {
	readonly argument: MathNode;
	readonly expNumerator: number;
	readonly expDenominator: number;
	readonly coeffNumeric: number;
	/** Le coefficient a de a·√u, sous forme exacte (`1` sans facteur). */
	readonly coeffNode: MathNode;
}

/**
 * La forme réduite de `node`, si elle vaut bien `expected` — sinon `null`
 * (une réduction qui échoue ou s'écarte ne remplace jamais le nombre).
 */
function exactConstant(node: MathNode, expected: number): MathNode | null {
	try {
		const reduced = canonicalForm(node);
		const value = evaluateNodeToApproximatedNumber(reduced);
		const tolerance = 1e-9 * Math.max(1, Math.abs(expected));
		return Math.abs(value - expected) <= tolerance ? reduced : null;
	} catch {
		return null;
	}
}

/**
 * Try to match a term against radical patterns.
 *
 * Pattern 1: sqrt(u) — FunctionNode with name 'sqrt', optional base for nth root
 * Pattern 2: cbrt(u) — FunctionNode with name 'cbrt'
 * Pattern 3: u^(p/q) — SuperscriptNode where exponent is a fraction with non-integer value
 *
 * For products like 2·sqrt(x), we extract the coefficient.
 */
function tryRadicalPatterns(term: MathNode, variable: string): RadicalPatternMatch | null {
	// Try to extract radical + coefficient from a product
	const factors = term.type === 'multiplication' ? flattenProductShallow(term) : null;

	if (factors && factors.length >= 2) {
		// Find the radical factor and collect coefficients
		for (let i = 0; i < factors.length; i++) {
			const radical = matchSingleRadical(factors[i].factor, variable);
			if (!radical) continue;

			// Remaining factors must be free of variable
			let coeffNumeric = 1;
			let allConstant = true;
			for (let j = 0; j < factors.length; j++) {
				if (j === i) continue;
				if (getVariables(factors[j].factor).has(variable)) {
					allConstant = false;
					break;
				}
				try {
					coeffNumeric *= evaluateNodeToApproximatedNumber(factors[j].factor);
				} catch {
					allConstant = false;
					break;
				}
			}

			if (allConstant) {
				const others = factors.filter((_, j) => j !== i);
				return { ...radical, coeffNumeric, coeffNode: unflattenProduct(others) ?? number('1') };
			}
		}
		return null;
	}

	// Single term (no product)
	const radical = matchSingleRadical(term, variable);
	if (radical) return { ...radical, coeffNumeric: 1, coeffNode: number('1') };

	return null;
}

/**
 * Match a single node as a radical expression.
 */
function matchSingleRadical(
	node: MathNode,
	variable: string
): { argument: MathNode; expNumerator: number; expDenominator: number } | null {
	// Pattern 1b: root(u, n) — écriture que rend `denormalize` pour n ≥ 4
	// (1/⁵√x devient ⁵√(x⁴)/x : sans ce cas, 1/⁵√x = 0 restait « non supporté »)
	if (node.type === 'function' && node.name === 'root' && node.args.length === 2) {
		const [arg, index] = node.args;
		if (!getVariables(arg).has(variable) || index.type !== 'number') return null;
		const rootIndex = Number(index.value);
		if (!Number.isInteger(rootIndex) || rootIndex < 2) return null;
		return { argument: arg, expNumerator: 1, expDenominator: rootIndex };
	}

	// Pattern 1: sqrt(u) or sqrt[n](u)
	if (node.type === 'function' && (node.name === 'sqrt' || node.name === 'cbrt')) {
		if (node.args.length !== 1) return null;
		const arg = node.args[0];
		if (!getVariables(arg).has(variable)) return null;

		if (node.name === 'cbrt') {
			return { argument: arg, expNumerator: 1, expDenominator: 3 };
		}

		// sqrt with optional nth root index (base property)
		let rootIndex = 2;
		if (node.base) {
			try {
				rootIndex = evaluateNodeToApproximatedNumber(node.base);
				if (!Number.isInteger(rootIndex) || rootIndex < 2) return null;
			} catch {
				return null;
			}
		}

		return { argument: arg, expNumerator: 1, expDenominator: rootIndex };
	}

	// Pattern 2: u^(p/q) where exponent is a fraction (DivisionNode)
	if (node.type === 'superscript') {
		const exp = node.superscript;
		if (exp.type !== 'division') return null;

		// Evaluate numerator and denominator of exponent
		let p: number, q: number;
		try {
			p = evaluateNodeToApproximatedNumber(exp.numerator);
			q = evaluateNodeToApproximatedNumber(exp.denominator);
		} catch {
			return null;
		}

		// Must be a fractional exponent with integer parts
		if (!Number.isInteger(p) || !Number.isInteger(q) || q <= 0 || p <= 0) return null;
		// If p/q is an integer, it's not a radical (it's a polynomial)
		if (p % q === 0) return null;

		const base = node.base;
		if (!getVariables(base).has(variable)) return null;

		return { argument: base, expNumerator: p, expDenominator: q };
	}

	return null;
}

/**
 * Recursion guard for radical decomposition.
 */
let radicalDecompositionDepth = 0;
const MAX_RADICAL_DECOMPOSITION_DEPTH = 3;

/**
 * Try to solve an equation by radical decomposition.
 *
 * For `u^(p/q) = c`:
 * - If q is even and c < 0: no real solution
 * - If q is odd and c < 0: u = -(|c|^(q/p)) (odd root of negative)
 * - Otherwise: u = c^(q/p), then solve u = value recursively
 *
 * @returns SolveResult if decomposition applies, null otherwise
 */
function tryRadicalDecomposition(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (radicalDecompositionDepth >= MAX_RADICAL_DECOMPOSITION_DEPTH) return null;

	const extracted = extractRadicalEquation(expr, variable);
	if (!extracted) return null;

	const {
		argument,
		expNumerator: p,
		expDenominator: q,
		constantNumeric: c,
		constantNode
	} = extracted;

	const recorder = createStepRecorder();

	// Check domain: even root requires non-negative RHS
	if (q % 2 === 0 && c < 0) {
		recorder.recordStep(
			'no-real-solution',
			`L'equation n'a pas de solution reelle car une racine d'indice pair ne peut etre negative`,
			expr,
			expr,
			'summarized'
		);
		return {
			variable,
			status: 'no-solution',
			solutions: [],
			equationType: 'unknown',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	// Build symbolic u-value: u^(p/q) = c → u = c^(q/p)
	const inverseExp = q === 1 ? numericNode(p) : divide(numericNode(q), numericNode(p), 'fraction');
	const uSymbolic =
		p === 1 && q === 1 ? constantNode : canonicalForm(superscript(constantNode, inverseExp));

	recorder.recordStep(
		'radical-decomposition',
		`On eleve les deux membres a la puissance ${q}/${p}`,
		expr,
		expr,
		'summarized'
	);

	// Now solve: argument = uSymbolic
	const allSolutions: Solution[] = [];
	let family: PeriodicSolutionFamily | null | 'incomplete' = null;

	radicalDecompositionDepth++;
	try {
		const subEquation = equals(argument, uSymbolic);
		const subResult = solve(subEquation, { variable, verbosity: opts.verbosity });

		// Sous-équation non résolue : un échec, jamais « pas de solution ».
		if (isSolverFailure(subResult)) return null;
		family = familyOfSubResults([subResult]);
		if (family === 'incomplete') return null;

		if (subResult.status !== 'no-solution' && subResult.status !== 'no-real-solution') {
			for (const sol of subResult.solutions) {
				let approx = sol.approximate;
				if (approx === undefined) {
					try {
						approx = evaluateNodeToApproximatedNumber(sol.value);
					} catch {
						continue;
					}
				}
				if (!isFinite(approx)) continue;
				allSolutions.push({ ...sol, approximate: approx });
			}
		}
	} finally {
		radicalDecompositionDepth--;
	}

	if (allSolutions.length === 0) {
		return {
			variable,
			status: 'no-solution',
			solutions: [],
			equationType: 'unknown',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity)
		};
	}

	const deduplicated = deduplicateSolutions(allSolutions);
	deduplicated.sort((a, b) => (a.approximate ?? 0) - (b.approximate ?? 0));

	return {
		variable,
		status: deduplicated.length === 1 && !family ? 'unique' : 'multiple',
		solutions: deduplicated,
		equationType: 'unknown',
		strategy: 'algebraic',
		steps: recorder.getStepsFiltered(opts.verbosity),
		...(family ? { periodicSolutions: family } : {})
	};
}

/** Le nœud contient-il une racine (√, ∛, ᵑ√, puissance fractionnaire) de la variable ? */
function containsRadicalOf(node: MathNode, variable: string): boolean {
	return findFirst(node, (n) => matchSingleRadical(n, variable) !== null) !== undefined;
}

/** Garde de récursion du repli sur la forme réduite. */
let reducedFormDepth = 0;

/**
 * Résoudre `normalize(expr) = 0` quand la forme réduite DIFFÈRE de l'écriture
 * (des termes se sont annulés ou regroupés). `null` sinon, ou en cas d'échec.
 */
function tryReducedForm(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (reducedFormDepth > 0) return null;
	let reduced: MathNode;
	try {
		reduced = canonicalForm(expr);
	} catch {
		return null;
	}
	if (nodesEqual(reduced, expr)) return null;
	reducedFormDepth++;
	try {
		const result = solve(equals(reduced, number('0')), {
			variable,
			verbosity: opts.verbosity
		});
		return isSolverFailure(result) ? null : result;
	} finally {
		reducedFormDepth--;
	}
}

/**
 * `P/c = 0`, le dénominateur c sans AUCUNE lettre et non nul : on résout
 * `P = 0`.
 *
 * Écart V37 (mesuré le 2026-10-12) : `solveInequality` ramène `x < 2/π` à
 * `(πx − 2)/π < 0`, et `solve((πx − 2)/π = 0)` échouait — la décomposition
 * rationnelle ne regarde que les dénominateurs qui contiennent l'inconnue,
 * et le solveur affine ne lit pas une division par π (par 5, oui : le
 * coefficient reste un nombre). Zéros non résolus, signe inconnu partout :
 * l'ensemble rendu était ∅. Même cause pour e, √2/π, π + 1 et le
 * second degré (`x² < 1/π`).
 *
 * En repli seulement : une équation déjà résolue garde sa résolution (et ses
 * étapes). L'opposé est traversé (−A = 0 ⇔ A = 0). Un dénominateur qui
 * contient une autre lettre (paramètre) ou qui vaut 0 (`π − π`) n'est pas
 * traité : rien ne garantit alors qu'il est non nul.
 */
function tryConstantDenominator(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	const core = isOpposite(expr) ? expr.operand : expr;
	if (!isDivision(core)) return null;
	if (getVariables(core.denominator).size > 0) return null;
	const denominator = computeNumericValue(core.denominator);
	if (denominator === null || Math.abs(denominator) < 1e-12) return null;
	const result = solve(equals(core.numerator, number('0')), {
		variable,
		verbosity: opts.verbosity
	});
	return isSolverFailure(result) ? null : result;
}

/**
 * √u = v, v dépendant de x — la méthode du lycée : √u = v ⇔ v ≥ 0 et u = v².
 *
 * Mesuré le 2026-10-08 : `√x = x − 2` revenait « Type d'equation non
 * supporte » — `tryRadicalDecomposition` exige un membre constant. On isole
 * donc la racine (a·√u + R = 0 → √u = −R/a), on résout u = v², et on ne garde
 * que les solutions où v ≥ 0 (u = v² ≥ 0 suit). Une seule racine carrée : une
 * deuxième dans v (√x + √(x+1) = 1) n'est pas du lycée, et la mise au carré
 * ne l'éliminerait pas.
 */
function trySquareRootIsolation(
	expr: MathNode,
	variable: string,
	opts: Required<Omit<SolveOptions, 'variable' | 'initialGuesses' | 'domain'>> & {
		initialGuesses?: readonly number[];
		domain?: Domain;
	}
): SolveResult | null {
	if (radicalDecompositionDepth >= MAX_RADICAL_DECOMPOSITION_DEPTH) return null;
	const terms = flattenSumShallow(expr);
	for (let i = 0; i < terms.length; i++) {
		const { sign, term } = terms[i];
		const matched = tryRadicalPatterns(term, variable);
		if (!matched || matched.expNumerator !== 1 || matched.expDenominator !== 2) continue;

		const rest = unflattenSum(terms.filter((_, j) => j !== i));
		if (rest === null || !getVariables(rest).has(variable)) continue;
		if (containsRadicalOf(rest, variable)) continue;

		// a·√u + R = 0 → √u = v = −R/a
		const signedCoeff = sign === '-' ? opposite(matched.coeffNode) : matched.coeffNode;
		const v = canonicalForm(divide(opposite(rest), signedCoeff, 'fraction'));
		const u = matched.argument;

		const recorder = createStepRecorder();
		recorder.recordStep(
			'square-root-isolation',
			'On isole la racine, puis on élève au carré en gardant la condition v ≥ 0',
			expr,
			equals(u, superscript(parentheses(v), number('2'))),
			'summarized'
		);

		radicalDecompositionDepth++;
		let subResult: SolveResult;
		try {
			subResult = solve(equals(u, superscript(parentheses(v), number('2'))), {
				variable,
				verbosity: opts.verbosity
			});
		} finally {
			radicalDecompositionDepth--;
		}
		if (isSolverFailure(subResult) || hasPeriodicFamily(subResult)) return null;
		if (subResult.status === 'infinite') return null;

		let vAt: (x: number) => number;
		try {
			const compiled = compile(v);
			vAt = (x) => compiled({ [variable]: x });
		} catch {
			return null;
		}
		const kept: Solution[] = [];
		for (const sol of subResult.solutions) {
			let approx = sol.approximate;
			if (approx === undefined) {
				try {
					approx = evaluateNodeToApproximatedNumber(sol.value);
				} catch {
					return null;
				}
			}
			const vValue = vAt(approx);
			if (!Number.isFinite(vValue)) return null;
			if (vValue >= -1e-9 * Math.max(1, Math.abs(approx)))
				kept.push({ ...sol, approximate: approx });
		}

		const solutions = deduplicateSolutions(kept).sort(
			(a, b) => (a.approximate ?? 0) - (b.approximate ?? 0)
		);
		return {
			variable,
			status:
				solutions.length === 0 ? 'no-solution' : solutions.length === 1 ? 'unique' : 'multiple',
			solutions,
			equationType: 'unknown',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity),
			conclusive: true
		};
	}

	return null;
}

// =============================================================================
// Domain Filtering
// =============================================================================

/**
 * Filter solutions that fall outside the domain of definition.
 *
 * Evaluates each solution's symbolic value to a number and checks
 * domain membership. Falls back to `approximate` if symbolic evaluation
 * fails, and keeps the solution if neither is available.
 *
 * Records a step for each excluded solution.
 */
function filterSolutionsByDomain(
	result: SolveResult,
	domain: Domain,
	variable: string,
	recorder: import('./types').SolveStepRecorder
): SolveResult {
	if (isUniversal(domain)) return { ...result, domain };
	// ⚠️ Une identité (`x²/x = x` se ramène à 0 = 0) n'a pas de liste à
	// filtrer : ses solutions sont TOUT le domaine. Le statut recalculé
	// ci-dessous la changeait en « aucune solution » (2026-10-08).
	if (result.status === 'infinite') return { ...result, domain };

	const kept: Solution[] = [];
	for (const sol of result.solutions) {
		// Une solution qui porte un PARAMÈTRE (`a\ln x = 1` → e^{1/a}) ne se
		// compare pas aux bornes du domaine : elle est gardée, sans condition sur
		// le paramètre, comme 1/a pour `ax = 1` (V41 ; l'évaluation levait).
		const parametric = getVariables(sol.value).size > 0;
		if (!parametric && !containsNode(domain, sol.value)) {
			const numericValue = sol.approximate ?? evaluateNodeToApproximatedNumber(sol.value);
			recorder.recordStep(
				'domain-exclusion',
				`${variable} = ${(numericValue ?? 0).toPrecision(6)} est exclu du domaine`,
				sol.value,
				sol.value,
				'summarized'
			);
		} else {
			kept.push(sol);
		}
	}

	// Une famille, gardée ou écartée, c'est une infinité de solutions : la
	// liste d'une période réduite à un membre n'en fait pas une solution unique
	const newStatus: import('./types').SolutionStatus =
		kept.length === 0 && !hasPeriodicFamily(result)
			? 'no-solution'
			: kept.length === 1 && !hasPeriodicFamily(result)
				? 'unique'
				: result.status;

	return {
		...withoutExcludedIsolated(result, kept),
		solutions: kept,
		status: newStatus,
		domain
	};
}

/**
 * Les points isolés de la famille suivent le filtre des solutions : un point
 * écarté de `solutions` (hors du domaine, pôle) ne reste pas dans
 * `periodicSolutions.isolatedSolutions`, d'où l'affichage le relirait
 * (`(x − π/2) tan x = 0` affichait π/2 à côté des kπ, revue de la PR 3 du
 * chantier familles-periodiques).
 */
function withoutExcludedIsolated(result: SolveResult, kept: readonly Solution[]): SolveResult {
	const family = result.periodicSolutions;
	const isolated = family?.isolatedSolutions;
	if (family === undefined || isolated === undefined || isolated.length === 0) return result;
	const excluded = result.solutions.filter((s) => !kept.includes(s));
	if (excluded.length === 0) return result;

	const valueOf = (s: Solution): number | null => s.approximate ?? computeNumericValue(s.value);
	const sameValue = (a: Solution, b: Solution): boolean => {
		const [x, y] = [valueOf(a), valueOf(b)];
		if (x === null || y === null) return nodesEqual(a.value, b.value);
		return Math.abs(x - y) < 1e-9 * Math.max(1, Math.abs(x));
	};
	const remaining = isolated.filter((point) => !excluded.some((s) => sameValue(s, point)));
	if (remaining.length === isolated.length) return result;
	return { ...result, periodicSolutions: { ...family, isolatedSolutions: remaining } };
}

/**
 * Écarte les solutions où l'expression n'est pas définie, quand le domaine
 * calculé est TROP GRAND (contrainte non résolue : `x^5 − x + 1 > 0`). Le
 * filtrage par domaine ne les voit pas : x = −2 pour
 * `2√(x⁵−x+1)/√(x⁵−x+1) = x + 4` (V45).
 *
 * Chaque opération porteuse d'une contrainte (fonction, quotient, puissance)
 * est évaluée À PART, avec ses opérandes : opérandes finis et résultat NaN
 * (√ d'un négatif, ln d'un négatif, 0/0), ou ln/log de 0, c'est une valeur
 * interdite ; quotient par 0 ou 0 à une puissance négative, un pôle. Un
 * résultat infini d'opérandes finis (e^{900}, 100^{200}) est un DÉPASSEMENT
 * flottant : on ne conclut pas — évaluer toute l'équation donnait Inf − Inf =
 * NaN et écartait de vraies solutions (revue #2064). Interdite au point ET de
 * part et d'autre, la solution est écartée ; une borne (radicande nul arrondi
 * en −10⁻¹⁷) reste gardée. Un pôle au point est écarté. Solutions
 * paramétrées, équation à plusieurs lettres ou nœud non compilable : rien
 * n'est écarté.
 */
function filterSolutionsByDefinition(
	result: SolveResult,
	expr: MathNode,
	variable: string,
	recorder: import('./types').SolveStepRecorder
): SolveResult {
	if (result.status === 'infinite' || result.solutions.length === 0) return result;
	const letters = getVariables(expr);
	if (letters.size !== 1 || !letters.has(variable)) return result;

	const checks = definitionChecks(expr, variable);
	if (checks.length === 0) return result;
	const verdictAt = (x: number): 'defined' | 'forbidden' | 'pole' => {
		let forbidden = false;
		for (const check of checks) {
			const verdict = check(x);
			if (verdict === 'pole') return 'pole';
			if (verdict === 'forbidden') forbidden = true;
		}
		return forbidden ? 'forbidden' : 'defined';
	};

	const kept: Solution[] = [];
	for (const sol of result.solutions) {
		const x = sol.approximate;
		if (x === undefined || !Number.isFinite(x) || getVariables(sol.value).size > 0) {
			kept.push(sol);
			continue;
		}
		const delta = 1e-9 * Math.max(1, Math.abs(x));
		const atPoint = verdictAt(x);
		const pole = atPoint === 'pole';
		const outside =
			atPoint === 'forbidden' &&
			verdictAt(x - delta) !== 'defined' &&
			verdictAt(x + delta) !== 'defined';
		if (pole || outside) {
			recorder.recordStep(
				'domain-exclusion',
				`${variable} = ${x.toPrecision(6)} est exclu du domaine`,
				sol.value,
				sol.value,
				'summarized'
			);
		} else {
			kept.push(sol);
		}
	}
	if (kept.length === result.solutions.length) return result;

	const status: import('./types').SolutionStatus =
		kept.length === 0 ? 'no-solution' : kept.length === 1 ? 'unique' : result.status;
	return { ...withoutExcludedIsolated(result, kept), solutions: kept, status };
}

type DefinitionVerdict = 'defined' | 'forbidden' | 'pole' | 'unknown';

/**
 * Les vérifications de `filterSolutionsByDefinition` : une par fonction,
 * quotient ou puissance de l'expression qui contient l'inconnue. Chacune
 * évalue le nœud et ses opérandes en x ; un opérande non fini, une
 * évaluation qui lève ou un dépassement flottant rendent `unknown`.
 */
function definitionChecks(
	expr: MathNode,
	variable: string
): Array<(x: number) => DefinitionVerdict> {
	const checks: Array<(x: number) => DefinitionVerdict> = [];
	const nodes = findNodes(
		expr,
		(n) =>
			(n.type === 'function' || n.type === 'division' || n.type === 'superscript') &&
			getVariables(n).has(variable)
	);
	for (const node of nodes) {
		const operands: readonly MathNode[] =
			node.type === 'function'
				? node.args
				: node.type === 'division'
					? [node.numerator, node.denominator]
					: node.type === 'superscript'
						? [node.base, node.superscript]
						: [];
		let evaluators: Array<(scope: Record<string, number>) => number>;
		try {
			evaluators = [compile(node), ...operands.map((operand) => compile(operand))];
		} catch {
			continue;
		}
		checks.push((x) => {
			let values: number[];
			try {
				values = evaluators.map((evaluate) => evaluate({ [variable]: x }));
			} catch {
				return 'unknown';
			}
			const [value, ...operandValues] = values;
			if (!operandValues.every(Number.isFinite)) return 'unknown';
			if (Number.isNaN(value)) return 'forbidden';
			if (Number.isFinite(value)) return 'defined';
			// Infini d'opérandes finis : pôle, ln 0, ou simple dépassement
			if (node.type === 'division' && operandValues[1] === 0) return 'pole';
			if (node.type === 'superscript' && operandValues[0] === 0) return 'pole';
			if (node.type === 'function' && /^(ln|log)/.test(node.name) && operandValues[0] === 0) {
				return 'forbidden';
			}
			return 'unknown';
		});
	}
	return checks;
}

// =============================================================================
// Longueurs de segments
// =============================================================================

/**
 * Le résultat d'une résolution menée sur des inconnues indicées aplaties
 * (`indexVariables`) : chaque variable `x_1` redevient l'indice écrit, dans
 * les solutions, les conditions, les familles périodiques et les étapes. Le
 * nom de l'inconnue reste `x_1`, celui qu'un appelant passe en `variable`.
 */
function withIndexedRestored(
	result: SolveResult,
	restore: (node: MathNode) => MathNode
): SolveResult {
	const restoreSolution = (solution: Solution): Solution => ({
		...solution,
		value: restore(solution.value),
		...(solution.condition && { condition: restore(solution.condition) })
	});
	const restoreFamily = (family: PeriodicSolutionFamily): PeriodicSolutionFamily => ({
		...family,
		baseSolutions: family.baseSolutions.map(restoreSolution),
		period: restore(family.period)
	});
	return {
		...result,
		solutions: result.solutions.map(restoreSolution),
		steps: result.steps.map((step) => ({
			...step,
			before: restore(step.before),
			after: restore(step.after),
			...(step.operand && { operand: restore(step.operand) })
		})),
		...(result.periodicSolutions && {
			periodicSolutions: restoreFamily(result.periodicSolutions)
		}),
		...(result.droppedPeriodicSolutions && {
			droppedPeriodicSolutions: restoreFamily(result.droppedPeriodicSolutions)
		}),
		...(result.restrictedSolutions && {
			restrictedSolutions: {
				...result.restrictedSolutions,
				base: restoreSolution(result.restrictedSolutions.base),
				period: restore(result.restrictedSolutions.period),
				...(result.restrictedSolutions.isolatedSolutions && {
					isolatedSolutions: result.restrictedSolutions.isolatedSolutions.map(restoreSolution)
				})
			}
		}),
		...(result.displayFamilies && { displayFamilies: result.displayFamilies.map(restoreFamily) })
	};
}

/**
 * Le résultat d'une résolution menée sur des longueurs devenues variables
 * (`segmentsAsVariables`) : chaque variable `AB` redevient la longueur, écrite comme
 * l'élève (`BA` reste `BA`), dans les solutions et les étapes ; l'inconnue garde le nom
 * demandé (`requested`), sinon le nom de sa première écriture.
 */
function withSegmentsRestored(
	result: SolveResult,
	segments: ReadonlyMap<string, SegmentLengthNode>,
	requested: string | undefined
): SolveResult {
	const restore = (node: MathNode): MathNode => variablesAsSegments(node, segments);
	const unknown = segments.get(result.variable);
	return {
		...result,
		variable: requested ?? (unknown ? segmentName(unknown) : result.variable),
		solutions: result.solutions.map((solution) => ({
			...solution,
			value: restore(solution.value),
			...(solution.condition && { condition: restore(solution.condition) })
		})),
		steps: result.steps.map((step) => ({
			...step,
			before: restore(step.before),
			after: restore(step.after),
			...(step.operand && { operand: restore(step.operand) })
		}))
	};
}

/** Le domaine d'une longueur : ]0 ; +∞[ (strictement positive, Q-F). */
const POSITIVE_LENGTH_DOMAIN: Domain = intervalDomain([greaterThanInterval(number('0'))]);

/** Signe strict connu d'une expression où toute longueur entre points distincts est > 0. */
type LengthSign = 'positive' | 'negative' | 'zero' | 'unknown';

function flipSign(sign: LengthSign): LengthSign {
	return sign === 'positive' ? 'negative' : sign === 'negative' ? 'positive' : sign;
}

function productSign(a: LengthSign, b: LengthSign): LengthSign {
	if (a === 'zero' || b === 'zero') return 'zero';
	if (a === 'unknown' || b === 'unknown') return 'unknown';
	return a === b ? 'positive' : 'negative';
}

function sumSign(a: LengthSign, b: LengthSign): LengthSign {
	if (a === 'zero') return b;
	if (b === 'zero') return a;
	return a === b ? a : 'unknown';
}

/**
 * Le signe d'une expression écrite avec des longueurs, chacune strictement positive (Q-F) :
 * `−CD²` est négatif, `CD² + 5` positif, `AC² − BC²` inconnu. Lecture structurelle et
 * locale : `numtype` ne transmet pas le signe à travers une puissance d'une base réelle
 * (`AB²` y est de signe inconnu), et l'y ajouter changerait les verdicts sous hypothèses.
 */
function lengthSign(node: MathNode): LengthSign {
	switch (node.type) {
		case 'number': {
			const value = Number(node.value);
			if (!Number.isFinite(value)) return 'unknown';
			return value > 0 ? 'positive' : value < 0 ? 'negative' : 'zero';
		}
		case 'segmentLength':
			return isDegenerateSegment(node) ? 'unknown' : 'positive';
		case 'delimiter':
			return lengthSign(node.content);
		case 'opposite':
			return flipSign(lengthSign(node.operand));
		case 'addition':
			return sumSign(lengthSign(node.left), lengthSign(node.right));
		case 'subtraction':
			return sumSign(lengthSign(node.left), flipSign(lengthSign(node.right)));
		case 'multiplication':
			return productSign(lengthSign(node.left), lengthSign(node.right));
		case 'division': {
			const denominator = lengthSign(node.denominator);
			return denominator === 'zero'
				? 'unknown'
				: productSign(lengthSign(node.numerator), denominator);
		}
		case 'superscript': {
			const base = lengthSign(node.base);
			if (base === 'positive') return 'positive';
			const exponent = node.superscript;
			const isEvenInteger =
				exponent.type === 'number' &&
				Number.isInteger(Number(exponent.value)) &&
				Number(exponent.value) % 2 === 0 &&
				Number(exponent.value) > 0;
			return base === 'negative' && isEvenInteger ? 'positive' : 'unknown';
		}
		default:
			return 'unknown';
	}
}

/**
 * `a·L² + c = 0` en la longueur `L` (pas de terme en `L`) : le carré `−c/a` et sa racine
 * positive `√(−c/a)`, écrits avec les longueurs de l'élève (`AB² = AC² + BC²` →
 * `√(AC² + BC²)`, au lieu de la formule du discriminant `½√(4AC² + 4BC²)`). La racine est
 * normalisée avec l'oracle des longueurs : `AB² = 9AC²` → `3AC`, pas `3|AC|`. `null` si
 * l'équation n'a pas cette forme.
 */
function positiveSquareRoot(
	equation: RelationNode,
	variable: string,
	segments: ReadonlyMap<string, SegmentLengthNode>
): { readonly square: MathNode; readonly root: MathNode } | null {
	const coefficients = polynomialCoefficients(toStandardForm(equation), variable, 2);
	if (coefficients === null) return null;
	const [c, b, a] = coefficients;
	if (isZeroNode(a) || !isZeroNode(b)) return null;
	const square = variablesAsSegments(canonicalForm(divide(opposite(c), a, 'fraction')), segments);
	const radical = func('sqrt', [square]);
	const assumptions = segmentLengthOracle(undefined, [radical]);
	const root = canonicalForm(radical, assumptions && { assumptions });
	return { square, root };
}

/** La valeur approchée d'une solution, `NaN` si elle contient une lettre ou une longueur. */
function approximateOrNaN(value: MathNode): number {
	try {
		return evaluateNodeToApproximatedNumber(value);
	} catch {
		// Une longueur sans valeur lève (« On ne connaît pas la valeur de la longueur AC. »)
		return Number.NaN;
	}
}

/**
 * Ne garde que les valeurs positives d'une longueur inconnue (Q-F) : une solution
 * numérique hors de ]0 ; +∞[ (le domaine d'une longueur), ou de signe connu négatif ou
 * nul (`numtype`, où les autres longueurs sont positives), est exclue, avec une étape.
 * Une solution de signe inconnu (`10 − BC`) est gardée : rien ne permet de l'exclure.
 * Pour `a·L² + c = 0`, la racine positive est écrite `√(−c/a)`.
 */
function keepPositiveLength(
	result: SolveResult,
	equation: RelationNode,
	variable: string,
	segments: ReadonlyMap<string, SegmentLengthNode>,
	opts: { readonly verbosity: SolvingVerbosity }
): SolveResult {
	if (result.status === 'infinite') return result;
	const recorder = createStepRecorder();
	const recordExclusion = (value: MathNode): void => {
		recorder.recordStep(
			'domain-exclusion',
			`${result.variable} = ${toLatex(value)} est exclu : une longueur est positive`,
			value,
			value,
			'summarized'
		);
	};

	// a·L² + c = 0 : les deux solutions sont ±√(−c/a), seule la positive reste ; aucune
	// si −c/a est négatif ou nul (`AB² = −CD²`, `AB² + CD² = 0`)
	const pure =
		result.solutions.length === 2 ? positiveSquareRoot(equation, variable, segments) : null;
	if (pure !== null) {
		const squareSign = lengthSign(pure.square);
		if (squareSign === 'negative' || squareSign === 'zero') {
			for (const solution of result.solutions) recordExclusion(solution.value);
			return {
				...result,
				solutions: [],
				status: 'no-solution',
				steps: [...result.steps, ...recorder.getStepsFiltered(opts.verbosity)]
			};
		}
		recordExclusion(opposite(pure.root));
		const approximate = Math.max(...result.solutions.map((s) => s.approximate ?? Number.NaN));
		const solution: Solution = {
			value: pure.root,
			exact: true,
			...(Number.isFinite(approximate) && { approximate })
		};
		return {
			...result,
			solutions: [solution],
			status: 'unique',
			steps: [...result.steps, ...recorder.getStepsFiltered(opts.verbosity)]
		};
	}

	const isExcluded = (value: MathNode): boolean => {
		if (Number.isFinite(approximateOrNaN(value))) {
			return !containsNode(POSITIVE_LENGTH_DOMAIN, value);
		}
		return isNegativeType(value) || isZeroType(value);
	};
	const solutions = result.solutions.filter((solution) => {
		if (!isExcluded(solution.value)) return true;
		recordExclusion(solution.value);
		return false;
	});
	// Rien d'exclu : le résultat d'origine, tel quel (`AB² = −4` reste `no-real-solution`)
	if (solutions.length === result.solutions.length) return result;

	return {
		...result,
		solutions,
		status:
			solutions.length === 0 ? 'no-solution' : solutions.length === 1 ? 'unique' : result.status,
		steps: [...result.steps, ...recorder.getStepsFiltered(opts.verbosity)]
	};
}

// =============================================================================
// Main Solve Function
// =============================================================================

/**
 * Solve an equation for a specified variable.
 *
 * This is the main entry point for equation solving.
 *
 * @param equation - The equation to solve (RelationNode with '=' relation)
 * @param options - Solving options
 * @returns SolveResult with solutions and metadata
 *
 * @example
 * ```typescript
 * // Solve 2x + 4 = 0
 * const eq = equals(add(multiply(number('2'), variable('x')), number('4')), number('0'));
 * const result = solve(eq);
 * // result.solutions = [{ value: opposite(number('2')), exact: true }]
 * ```
 *
 * @example
 * ```typescript
 * // Solve with detailed steps
 * const result = solve(eq, { verbosity: 'detailed' });
 * result.steps.forEach(step => console.log(step.description));
 * ```
 */
export function solve(equation: RelationNode, options?: SolveOptions): SolveResult {
	// Merge options with defaults
	const opts = {
		...DEFAULT_SOLVE_OPTIONS,
		...options
	};

	// Validate input: must be a relation with '='
	if (!isRelation(equation)) {
		throw new SolveError("L'entrée doit être une équation", 'unknown', 'Expected RelationNode');
	}

	if (equation.relation !== '=') {
		throw new SolveError(
			'Seules les egalites peuvent etre resolues',
			'unknown',
			`Relation recue: ${equation.relation}`
		);
	}

	// Longueurs (`AB`, `BA`) : toutes deviennent des variables, nommées par leur paire
	// triée, puis on résout et on rend les longueurs écrites comme l'élève. L'inconnue
	// peut être une longueur (`AB^2 = 25` en AB) ou une autre lettre (`x + AB = 3` en x).
	const lengths = segmentsAsVariables(equation);
	if (lengths.segments.size > 0 && isRelation(lengths.node)) {
		const variable =
			opts.variable === undefined ? undefined : canonicalNameAmong(opts.variable, lengths.segments);
		const result = solve(lengths.node, { ...options, ...(variable !== undefined && { variable }) });
		const restored = withSegmentsRestored(result, lengths.segments, opts.variable);
		// Une longueur inconnue est strictement positive (Q-F, 2026-10-12), sauf si
		// l'appelant pose son propre domaine (priorité) ou si ses points sont identiques
		const unknown = lengths.segments.get(result.variable);
		if (unknown === undefined || isDegenerateSegment(unknown) || options?.domain !== undefined) {
			return restored;
		}
		return keepPositiveLength(restored, lengths.node, result.variable, lengths.segments, opts);
	}

	// Inconnues indicées (`x_1`, `u_n`) : chacune devient UNE variable, nommée
	// par son LaTeX (`x_1`), comme dans la console ; on résout, puis on rend
	// l'indice tel qu'écrit. Sans ça, le parseur lit `x_1` comme un indice de
	// base `x` : `x_1 + 1 = 3` répondait « non supporte » (V13). Une variable
	// demandée qui disparaîtrait à l'aplatissement (`x` pour `x_1 = 2`) garde
	// l'arbre d'origine.
	if (hasIndexedVariables(equation)) {
		const indexed = indexVariables(equation);
		const flatVariables = getVariables(indexed.node);
		if (
			isRelation(indexed.node) &&
			(opts.variable === undefined || flatVariables.has(opts.variable))
		) {
			return withIndexedRestored(solve(indexed.node, options), indexed.restore);
		}
	}

	const refusal = reservedVariableRefusal(opts.variable, equation);
	if (refusal !== null) {
		throw new SolveError(refusal, 'unknown', `variable: ${opts.variable}`);
	}

	// Un membre purement parenthésé est lu comme son contenu : `(2x-3) = 0`
	// est `2x-3 = 0`. Sinon `flattenSumShallow`, qui s'arrête aux délimiteurs,
	// voit un seul terme et chaque solveur se trompe à sa façon (linéaire :
	// x = 0 ; exponentiel, logarithmique, trigonométrique, quartique : aucune
	// solution). L'atelier envoie ces entrées : `f(x)` y devient `(expression)`.
	const unwrapped = unwrapGroupingMembers(equation);
	// x^{p/q}, q impair : définie pour x < 0 (décision du 2026-10-08), résolue
	// sous la forme ᵠ√(x^p) — x^{2/3} = 4 rendait {8}, ∛(x²) = 4 rend {±8}
	const promotedEq: RelationNode = {
		...unwrapped,
		left: expandOddRootPowers(unwrapped.left),
		right: expandOddRootPowers(unwrapped.right)
	};

	// Convert to standard form: f(x) = 0
	const expr = toStandardForm(promotedEq);

	// Detect variable if not specified
	const variable = opts.variable ?? detectVariable(promotedEq);

	// Handle constant equations (no variable)
	if (!variable) {
		// V65 : plusieurs lettres (`|x| = a`, `ax = 1`) ne font pas une équation
		// constante — la juger telle rendait « contradiction », un ∅ affirmé.
		// Seules se concluent sans inconnue une identité (`a + b = b + a`) et une
		// équation dont les lettres s'éliminent (`x + y = x + y + 1`).
		const letters = [...getVariables(expr)];
		const constant = handleConstantEquation(expr, opts);
		const reduced = getVariables(canonicalForm(expr));
		if (letters.length > 0 && reduced.size > 0 && constant.status !== 'infinite') {
			return {
				variable: '',
				status: 'no-solution',
				solutions: [],
				equationType: 'unknown',
				strategy: 'algebraic',
				steps: [],
				error: `Plusieurs lettres (${letters.sort().join(', ')}) : précise l'inconnue à chercher.`
			};
		}
		return constant;
	}

	// L'inconnue est imposée mais n'apparaît pas : `1 = 0` résolue en x. Sans
	// ce cas, l'équation tombait dans la classification (`unknown`) et
	// revenait en ERREUR « non supporte » — alors qu'elle n'a simplement pas
	// de solution. C'est le numérateur de 1/x = 0 (dérivée de ln x) : un
	// échec que `.variations` doit distinguer d'une vraie absence de zéro.
	// ⚠️ Seulement sans AUCUNE lettre : `a + 1 = 0` résolue en x dépend de a,
	// la déclarer contradictoire serait faux.
	if (getVariables(expr).size === 0) {
		return { ...handleConstantEquation(expr, opts), variable };
	}

	// Compute domain of definition, intersected with user-provided search domain
	const { domain: computedDomain, unresolved: domainUnresolved } = computeDomain(expr, variable);
	const domain = options?.domain
		? intersectDomains(computedDomain, options.domain)
		: computedDomain;

	// Short-circuit if domain is empty
	if (isDomainEmpty(domain)) {
		const recorder = createStepRecorder();
		recorder.recordStep(
			'domain-computation',
			"L'expression n'est définie nulle part",
			expr,
			expr,
			'summarized'
		);
		return {
			variable,
			status: 'no-solution',
			solutions: [],
			equationType: 'unknown',
			strategy: 'algebraic',
			steps: recorder.getStepsFiltered(opts.verbosity),
			domain,
			error: "L'expression n'est définie nulle part",
			conclusive: true
		};
	}

	// x seulement en puissances rationnelles de x (x^{2/3} = x, x^{0.5} = 2) :
	// changement de variable x = u^L (voir `power-substitution.ts`), solutions
	// gardées dans le domaine (de définition et de recherche)
	const bySubstitution = solveByPowerSubstitution(expr, variable, solve);
	if (bySubstitution !== null) {
		const kept = bySubstitution.solutions.filter(
			(sol) => sol.approximate === undefined || containsValue(domain, sol.approximate)
		);
		return {
			...bySubstitution,
			solutions: kept,
			status: kept.length === 0 ? 'no-solution' : kept.length === 1 ? 'unique' : 'multiple',
			domain,
			...(domainUnresolved !== undefined && { domainUnresolved })
		};
	}

	// Record domain steps
	const domainRecorder = createStepRecorder();
	if (options?.domain) {
		domainRecorder.recordStep(
			'search-domain',
			`Recherche des solutions sur ${formatInterval(domain)}`,
			expr,
			expr,
			'summarized'
		);
	} else if (!isUniversal(domain)) {
		domainRecorder.recordStep(
			'domain-computation',
			`Ensemble de définition : ${formatInterval(domain)}`,
			expr,
			expr,
			'summarized'
		);
	}

	// --- Solve (all existing paths) ---

	let result: SolveResult | null = null;

	// Try product decomposition (zero-product property) before classification
	result = tryProductDecomposition(expr, variable, opts);

	// A power vanishes where its base does: (x²-2)² = 0 reduces to x²-2 = 0
	if (!result) {
		result = tryPowerDecomposition(expr, variable, opts);
	}

	// Try trig recursive decomposition for non-linear trig arguments
	if (!result) {
		result = tryTrigRecursiveDecomposition(expr, variable, opts);
	}

	// aⁿ = b, base constante autre que e (suites géométriques : 2^n = 1024)
	if (!result) {
		// Base e aussi quand l'élève a tapé un décimal : e^x = 0.5 → ln(0,5)
		result = solveConstantBaseExponential(expr, variable, solve, opts, containsDecimal(expr));
	}

	// Try exp/log recursive decomposition for non-linear exp/log arguments
	// e^A = e^B → A = B, avant la décomposition (qui exige UN terme exponentiel)
	if (!result) {
		result = tryEqualExponentials(expr, variable, opts);
	}

	if (!result) {
		result = tryExpLogRecursiveDecomposition(expr, variable, opts);
	}

	// Try radical decomposition (√x, ∛x, x^(p/q))
	if (!result) {
		result = tryRadicalDecomposition(expr, variable, opts);
	}

	// √u = v, v dépendant de x : v ≥ 0 et u = v²
	if (!result) {
		result = trySquareRootIsolation(expr, variable, opts);
	}

	// Try rational decomposition (P(x)/Q(x) = 0). Runs after the polynomial-
	// shaped paths above (product, trig, exp/log, radical) so that
	// already-polynomial expressions take their proper specialized route ;
	// rational acts as the catch-all for anything `normalize` reduces to a
	// fraction with the variable in the denominator.
	//
	// A fresh depth-state box is created per top-level invocation — the box
	// is passed into `tryRationalDecomposition` (rather than using a module-
	// level counter) so that re-entrancy from sign/range modules and
	// parallel test workers cannot observe stale state.
	if (!result) {
		const rationalRecorder = createStepRecorder();
		result = tryRationalDecomposition(
			expr,
			variable,
			opts,
			rationalRecorder,
			solve,
			createRationalDepthState()
		);
	}

	// Try transcendental solver directly before classification.
	// This catches e^u (SuperscriptNode) which getTranscendentalType() doesn't detect
	// as 'exponential' (it only recognizes exp() FunctionNode).
	if (!result && extractTranscendentalEquation(expr, variable)) {
		const recorder = createStepRecorder();
		const transcResult = transcendentalSolver.solve(expr, variable, opts, recorder);
		if (transcResult.status !== 'no-solution' || !transcResult.error) {
			result = {
				...transcResult,
				steps: recorder.getStepsFiltered(opts.verbosity)
			};
		}
	}

	// Dernier recours avant la classification : e^u = c, u affine, que le
	// solveur transcendant ne sait pas faire (`e^(-x) = 0.5`, revue 2026-10-09)
	if (!result) {
		result = solveConstantBaseExponential(expr, variable, solve, opts, true);
	}

	// Classification-based solver path
	if (!result) {
		const classification = classifyEquation(equation, variable);
		const strategy = selectStrategy(classification);
		const recorder = createStepRecorder();
		const solver = selectSolver(classification);

		if (!solver) {
			result = {
				variable,
				status: 'no-solution',
				solutions: [],
				equationType: classification.type,
				strategy,
				steps: recorder.getStepsFiltered(opts.verbosity),
				error: `Type d'equation non supporte: ${classification.type}`
			};
		} else {
			const solverResult = solver.solve(expr, variable, opts, recorder);
			result = {
				...solverResult,
				equationType: classification.type,
				strategy,
				steps: recorder.getStepsFiltered(opts.verbosity)
			};
		}
	}

	// Une somme dont les termes partagent un facteur non constant : on le met
	// en évidence, puis produit nul. En DERNIER recours seulement — voir
	// `tryCommonFactorDecomposition`.
	//
	// Avant elle, le changement de variable (u = sin x, cos x, tan x, ln x,
	// eˣ) : `sin²x = 1/4` revenait « non supporte ». Lui aussi en repli : une
	// équation déjà résolue garde sa résolution.
	// |u| = c et |u| = |v|, u et v affines : premier repli (écart V40 :
	// `|x| = π` revenait « non supporte ») — voir `absolute-value.ts`
	if (isSolverFailure(result)) {
		const absolute = tryAbsoluteValue(expr, variable, opts, solve);
		if (absolute) result = absolute;
	}
	// P/c = 0, c constante non nulle (π, e, π + 1) : P = 0. Deuxième
	// repli : écart V37, `x < 2/π` mis sous la forme (πx − 2)/π < 0.
	if (isSolverFailure(result)) {
		const numeratorOnly = tryConstantDenominator(expr, variable, opts);
		if (numeratorOnly) result = numeratorOnly;
	}
	// Second membre littéral (`y = e^{2x+1}`) : on ôte une couche (exp, ln,
	// racine), avec la condition sur le paramètre — voir `literal-parameter.ts`.
	// Avant le changement de variable, qui lit la VALEUR de ses racines.
	if (isSolverFailure(result)) {
		const peeled = tryLiteralParameter(promotedEq, variable, opts, solve);
		if (peeled) result = peeled;
	}
	if (isSolverFailure(result)) {
		const substituted = trySubstitution(expr, variable, opts, solve);
		if (substituted) result = substituted;
	}
	// a·sin(u) + b·cos(u) = 0 → tan(u) = −b/a (`sin x = cos x`, revue 2026-10-09)
	if (isSolverFailure(result)) {
		const ratio = trySinCosRatio(expr, variable, opts, solve);
		if (ratio) result = ratio;
	}
	// cos a = cos b, sin a = sin b, tan a = tan b (`cos 2x = cos x`, revue 2026-10-09)
	if (isSolverFailure(result)) {
		const equality = tryTrigEquality(expr, variable, opts, solve);
		if (equality) result = equality;
	}
	if (isSolverFailure(result)) {
		const factored = tryCommonFactorDecomposition(expr, variable, opts);
		if (factored) result = factored;
	}
	if (isSolverFailure(result)) {
		const squares = tryDifferenceOfSquaresDecomposition(expr, variable, opts);
		if (squares) result = squares;
	}
	// Une équation qui ne devient affine (ou d'un degré moindre) qu'une fois
	// développée et réduite : `x² + 5 = (x + 1)²`, `x² − x² + 2x = 4`. Le
	// classement lit l'écriture (« quadratique ») et le solveur du second degré
	// échoue, a = 0 — mesuré le 2026-10-08 : `√(x² + 5) = x + 1` (u = v² en
	// arrive là) revenait « non supporte ». En repli : on résout la forme réduite.
	if (isSolverFailure(result)) {
		const reduced = tryReducedForm(expr, variable, opts);
		if (reduced) result = reduced;
	}

	// --- Apply domain filtering (single exit point) ---

	// Prepend domain steps to result steps
	const domainSteps = domainRecorder.getStepsFiltered(opts.verbosity);
	if (domainSteps.length > 0) {
		result = { ...result, steps: [...domainSteps, ...result.steps] };
	}

	result = filterSolutionsByDomain(result, domain, variable, domainRecorder);
	// Domaine incomplet : le dire, jamais le présenter comme exact, et vérifier
	// chaque solution sur l'équation elle-même (V45)
	if (domainUnresolved !== undefined) {
		result = filterSolutionsByDefinition(result, expr, variable, domainRecorder);
		result = { ...result, domainUnresolved };
	}

	// Append any exclusion steps
	const exclusionSteps = domainRecorder
		.getStepsFiltered(opts.verbosity)
		.filter((s) => s.rule === 'domain-exclusion');
	if (exclusionSteps.length > 0) {
		result = { ...result, steps: [...result.steps, ...exclusionSteps] };
	}

	return result;
}

/**
 * Solve an equation from a MathNode (must be a RelationNode).
 * Convenience function that validates the input type.
 */
export function solveEquation(node: MathNode, options?: SolveOptions): SolveResult {
	if (!isRelation(node)) {
		throw new SolveError(
			"L'entrée doit être une équation (ex: 2x + 3 = 0)",
			'unknown',
			`Type recu: ${node.type}`
		);
	}

	return solve(node, options);
}
