/**
 * Variation Study - Main Entry Point
 *
 * Computes the complete variation study of a mathematical expression.
 *
 * Algorithm:
 * 1. Compute the domain of f(x)
 * 2. Compute the derivative f'(x) using differentiate()
 * 3. Find critical points: solve f'(x) = 0
 * 4. Analyze sign of f'(x) using analyzeSign()
 * 5. Convert sign intervals to monotonic intervals
 * 6. Find and classify extrema (local and global)
 * 7. Compute boundary limits (optional)
 * 8. Return complete VariationResult
 *
 * @module mathAST/variations/compute
 */

import { reservedVariableRefusal } from '../common/reserved-letters';
import type { MathNode } from '../types';
import type { Domain, PeriodicExclusion } from '../domain/types';
import type {
	VariationResult,
	VariationStep,
	VariationOptions,
	VariationPhase,
	MonotonicInterval,
	ExtremumInfo,
	BoundaryLimit
} from './types';
import {
	DEFAULT_VARIATION_OPTIONS,
	DerivativeFailureError,
	VariationError,
	VariationUnsupportedError
} from './types';
import { differentiate } from '../differentiation';
import { expandOddRootPowers } from '../common/odd-root-power';
import { tidyTerms } from '../tidy/terms';
import { computeDomain, normalizeExcludedPoints } from '../domain/compute';
import { formatCondition } from '../domain/format';
import { singlePeriodicFamily } from '../domain/periodic-families';
import { containsValue, excludePoints, intersect, isEmpty } from '../domain/algebra';
import { assertDomainResolved, DomainUnresolvedError } from '../domain/errors';
import { analyzeSign } from '../sign';
import { absoluteValueStudy } from './absolute-value';
import { displayedDerivatives } from './display';
import { isDivision, isMultiplication, isOpposite } from '../guards';
import { findCriticalPointsWithStatus, sortCriticalPoints } from './critical-points';
import {
	buildMonotonicIntervals,
	type PeriodicCuts,
	cutAtPeriodicExclusions,
	mergeMonotonicIntervals
} from './monotonicity';
import { findExtrema, classifyGlobalExtrema } from './extrema';
import { computeBoundaryLimits } from './boundary-limits';
import { compile } from '../eval/compile';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import type { Interval } from '#lib/math/intervals/types.ts';
import { interval, openEndpoint } from '#lib/math/intervals/factory.ts';
import { toCustom } from '../custom-generator';
import { shouldIncludeStep } from '../common/verbosity';
import type { Verbosity } from '../common/verbosity';

// =============================================================================
// Types
// =============================================================================

/**
 * Merged options with defaults applied.
 */
interface ResolvedOptions {
	readonly variable: string;
	readonly domain: Domain | undefined;
	readonly verbosity: Verbosity;
	readonly includeBoundaryLimits: boolean;
	readonly numericFallback: boolean;
	readonly tolerance: number;
	readonly strictMode: boolean;
}

// =============================================================================
// Main Entry Point
// =============================================================================

/**
 * Compute the complete variation study of an expression.
 *
 * This is the main entry point for variation analysis. It orchestrates
 * all the steps needed to produce a complete VariationResult.
 *
 * @param expr - The mathematical expression f(x) to analyze
 * @param options - Optional configuration for the analysis
 * @returns Complete variation result with derivative, critical points,
 *          monotonic intervals, extrema, and optionally boundary limits
 * @throws {VariationError} If the analysis cannot be completed
 *
 * @example
 * // Analyze f(x) = x^2
 * const expr = parseLatex('x^2');
 * const result = computeVariations(expr);
 * // result.derivative = 2x
 * // result.criticalPoints = [{ x: 0, y: 0, nature: 'derivative_zero' }]
 * // result.monotonicIntervals = [
 * //   { interval: ]-inf ; 0[, monotonicity: 'decreasing' },
 * //   { interval: ]0 ; +inf[, monotonicity: 'increasing' }
 * // ]
 * // result.extrema = [{ x: 0, y: 0, type: 'global_minimum' }]
 *
 * @example
 * // Analyze with respect to a different variable
 * const result = computeVariations(parseLatex('t^3 - 3t'), { variable: 't' });
 */
export function computeVariations(rawExpr: MathNode, options?: VariationOptions): VariationResult {
	// x^{p/q}, q impair : analysée en radical ᵠ√(x^p), que dérivée, zéros et
	// signe savent traiter ; l'expression rendue reste celle de l'appelant.
	const expr = expandOddRootPowers(rawExpr);
	const opts = resolveOptions(options);
	const variable = opts.variable;
	const refusal = reservedVariableRefusal(variable, rawExpr);
	if (refusal !== null) {
		throw new VariationError(refusal, rawExpr);
	}
	const steps: VariationStep[] = [];
	const warnings: string[] = [];
	let stepId = 0;

	// Step 1: Compute domain
	let domain: Domain;
	// Les valeurs interdites périodiques de f (tan x : π/2 + kπ), où le sens de
	// variation se coupe (voir `cutAtPeriodicExclusions`)
	let periodicCuts: PeriodicExclusion | undefined;
	// Domaine de f non déterminé (`ln(sin x)`) : le domaine fourni est gardé tel
	// quel, et peut contenir des points où f n'est pas définie
	let naturalDomainUndetermined = false;
	if (opts.domain) {
		const restricted = restrictToNaturalDomain(opts.domain, expr, variable);
		domain = restricted.domain;
		periodicCuts = restricted.periodicCuts;
		naturalDomainUndetermined = restricted.undetermined === true;
		stepId = recordStep(
			steps,
			stepId,
			'derivative',
			'Utilisation du domaine fourni',
			undefined,
			'summarized',
			opts.verbosity
		);
	} else {
		try {
			const domainResult = computeDomain(expr, variable);
			// Contrainte non résolue : on refuse (pas de tableau sur un domaine faux)
			assertDomainResolved(domainResult);
			domain = domainResult.domain;
			if (domain.kind === 'periodic_exclusion') periodicCuts = domain;
			stepId = recordStep(
				steps,
				stepId,
				'derivative',
				`Domaine de definition: ${formatDomain(domain)}`,
				undefined,
				'summarized',
				opts.verbosity
			);
		} catch (err) {
			if (err instanceof DomainUnresolvedError) throw err;
			throw new VariationError(
				'Cannot compute domain',
				expr,
				'derivative',
				err instanceof Error ? err.message : 'Domain computation failed'
			);
		}
	}

	// Handle empty domain
	if (domain.kind === 'empty') {
		throw new VariationError(
			'Domain is empty',
			expr,
			'derivative',
			'Cannot study variations on empty domain'
		);
	}

	// Step 2: Compute derivative
	let derivative: MathNode;
	// f′ AFFICHÉE : dérivée de l'expression de l'élève, écrite comme `.dériver`
	// l'écrit ((4/3)x^{1/3}), jamais celle de la forme d'analyse ᵠ√(x^p)
	// ({4x³}/{3∛((x⁴)²)}), qui ne sert qu'aux zéros et au signe de f′.
	let shownDerivative: MathNode;
	try {
		derivative = differentiate(expr, { variable, simplify: true });
		shownDerivative =
			expr === rawExpr
				? derivative
				: tidyTerms(differentiate(rawExpr, { variable, simplify: true }), { domain: [rawExpr] });
		stepId = recordStep(
			steps,
			stepId,
			'derivative',
			`Derivee: f'(${variable}) = ${toCustom(shownDerivative)}`,
			`Calcul de la derivee de f(${variable}) = ${toCustom(rawExpr)}`,
			'summarized',
			opts.verbosity
		);
	} catch (err) {
		// |u| : la fonction s'étudie morceau par morceau, là où u garde un signe
		// (V194). Une étape qui ne se sait pas : le refus d'avant.
		if (periodicCuts === undefined && !naturalDomainUndetermined) {
			const study = absoluteValueStudy(rawExpr, variable, domain, opts, computeVariations);
			if (study !== null) return study;
		}
		throw new DerivativeFailureError(
			expr,
			err instanceof Error ? err.message : 'Differentiation failed'
		);
	}

	// Step 3: Find critical points
	// f évaluée sous sa forme d'analyse : ∛(0²) − 4 se calcule (−4), alors
	// que 0^{(2/3)} − 4 restait tel quel
	const { points: criticalPoints, derivativeZerosResolved } = findCriticalPointsWithStatus(
		derivative,
		variable,
		domain,
		expr
	);
	// ⚠️ Un échec de résolution n'est pas « aucun point critique ». En déduire
	// un signe constant de f' faisait annoncer « f croissante » sur ℝ pour
	// x·eˣ. Sans les zéros de f', on ne conclut ni sens ni extremum.
	// Les affichages le disent à partir de `derivativeZerosUnresolved`.
	const unresolved = !derivativeZerosResolved;
	const sortedCriticalPoints = sortCriticalPoints(criticalPoints);
	stepId = recordStep(
		steps,
		stepId,
		'zeros',
		`Points critiques trouves: ${sortedCriticalPoints.length}`,
		formatCriticalPoints(sortedCriticalPoints),
		'summarized',
		opts.verbosity
	);

	// Step 4: Analyze sign of derivative
	let derivativeSign;
	try {
		// f′ non définie en un point où f l'est (∛(x²) en 0) : le signe de f′
		// s'étudie de part et d'autre, pas sur ℝ d'un seul tenant
		const undefinedAt = sortedCriticalPoints
			.filter((p) => p.nature === 'derivative_undefined')
			.map((p) => p.x);
		const signDomain = naturalDomainUndetermined
			? withinDerivativeDomain(domain, derivative, variable)
			: domain;
		const signOptions = {
			variable,
			domain: undefinedAt.length > 0 ? excludePoints(signDomain, undefinedAt) : signDomain,
			numericFallback: opts.numericFallback,
			verbosity: opts.verbosity
		};
		derivativeSign = analyzeSign(derivative, signOptions);
		// f′ lue « nulle » sur tout un intervalle : une somme minuscule (V164) ;
		// la forme factorisée de l'affichage se lit facteur par facteur
		if (zeroOnAnInterval(derivativeSign.signedIntervals)) {
			const factored = factoredForSign(derivative, expr);
			if (factored !== derivative) derivativeSign = analyzeSign(factored, signOptions);
		}
		stepId = recordStep(
			steps,
			stepId,
			'sign',
			`Analyse du signe de f'(${variable})`,
			`Intervalles signes: ${derivativeSign.signedIntervals.length}`,
			'detailed',
			opts.verbosity
		);
	} catch (err) {
		if (opts.strictMode) {
			throw new VariationError(
				'Cannot analyze derivative sign',
				derivative,
				'sign',
				err instanceof Error ? err.message : 'Sign analysis failed'
			);
		}
		warnings.push(
			`Could not fully analyze derivative sign: ${err instanceof Error ? err.message : 'Unknown error'}`
		);
		// Create a minimal sign result with unknown sign
		derivativeSign = {
			expression: derivative,
			variable,
			domain,
			zeros: [],
			signedIntervals: [],
			steps: [],
			warnings: ['Sign analysis failed']
		};
	}

	// Step 5: Build monotonic intervals
	// f'(x) = 0 non résolue : aucun intervalle — un signe tiré d'un ensemble de
	// zéros incomplet serait une conclusion fausse.
	const merged = unresolved
		? []
		: mergeMonotonicIntervals(buildMonotonicIntervals(derivativeSign), (value) =>
				isExcludedFrom(domain, value)
			);
	const cut =
		periodicCuts === undefined
			? { intervals: merged, truncated: false }
			: cutAtPeriodicExclusions(merged, singleCuts(periodicCuts, expr));
	const monotonicIntervals = naturalDomainUndetermined
		? withoutClaimsWhereUndefined(cut.intervals, expr, variable)
		: cut.intervals;
	if (cut.truncated && periodicCuts !== undefined) {
		warnings.push(
			`Valeurs interdites (${formatCondition(periodicCuts, variable)}) : le sens de ` +
				'variation ne se conclut que sur chaque intervalle de définition, jamais sur leur réunion'
		);
	}
	stepId = recordStep(
		steps,
		stepId,
		'monotonicity',
		`Intervalles de monotonie: ${monotonicIntervals.length}`,
		formatMonotonicIntervals(monotonicIntervals, variable),
		'summarized',
		opts.verbosity
	);

	// Step 6: Find extrema
	const localExtrema = unresolved
		? []
		: findExtrema(expr, variable, sortedCriticalPoints, monotonicIntervals, domain);
	stepId = recordStep(
		steps,
		stepId,
		'extrema',
		`Extrema locaux trouves: ${localExtrema.length}`,
		undefined,
		'detailed',
		opts.verbosity
	);

	// Step 7: Compute boundary limits (optional)
	let boundaryLimits: BoundaryLimit[] | undefined = undefined;
	if (opts.includeBoundaryLimits) {
		try {
			boundaryLimits = computeBoundaryLimits(expr, variable, domain);
			stepId = recordStep(
				steps,
				stepId,
				'limits',
				`Limites aux bornes calculees: ${boundaryLimits.length}`,
				undefined,
				'detailed',
				opts.verbosity
			);
		} catch (err) {
			warnings.push('Could not compute all boundary limits');
			if (opts.strictMode) {
				throw new VariationError(
					'Cannot compute boundary limits',
					expr,
					'limits',
					err instanceof Error ? err.message : 'Limit computation failed'
				);
			}
		}
	}

	// Step 8: Classify global extrema
	// ⚠️ Un sens inconnu quelque part : les valeurs de f y sont inconnues, aucun
	// extremum n'est global. Mesuré avant : e^{−x}·sin x sur [0 ; +∞[ annonçait
	// f(0) = 0 « minimum global » ET « maximum global » (f(π/4) > 0 > f(5π/4)).
	const someUnknown = monotonicIntervals.some((mi) => mi.monotonicity === 'unknown');
	const extrema = unresolved
		? []
		: someUnknown
			? localExtrema
			: classifyGlobalExtrema(localExtrema, expr, variable, domain, boundaryLimits);
	recordStep(
		steps,
		stepId,
		'extrema',
		`Classification des extrema: ${extrema.length} extremum(s)`,
		formatExtrema(extrema),
		'summarized',
		opts.verbosity
	);

	return {
		expression: rawExpr,
		derivative: shownDerivative,
		variable,
		domain,
		derivativeSign,
		criticalPoints: sortedCriticalPoints,
		monotonicIntervals,
		extrema,
		boundaryLimits,
		steps: opts.verbosity !== 'result' ? steps : undefined,
		warnings: warnings.length > 0 ? warnings : undefined,
		...(unresolved && { derivativeZerosUnresolved: true })
	};
}

// =============================================================================
// Summary Generation
// =============================================================================

/**
 * Generate a French summary string of the variation study.
 *
 * Produces a human-readable text summarizing the key findings:
 * - Derivative formula
 * - Critical points
 * - Monotonicity intervals
 * - Extrema (if any)
 *
 * @param result - The variation result to summarize
 * @returns A multi-line French summary string
 *
 * @example
 * const result = computeVariations(parseLatex('x^2'));
 * console.log(getVariationSummary(result));
 * // "Etude des variations de f(x) = x^2
 * //  Derivee: f'(x) = 2x
 * //  Point critique: x = 0
 * //  f est decroissante sur ]-infini ; 0[
 * //  f est croissante sur ]0 ; +infini[
 * //  Minimum global en x = 0, f(0) = 0"
 */
export function getVariationSummary(result: VariationResult): string {
	const v = result.variable;
	const lines: string[] = [];

	// Header
	lines.push(`Etude des variations de f(${v}) = ${toCustom(result.expression)}`);
	lines.push('');

	// Derivative
	lines.push(`Derivee: f'(${v}) = ${toCustom(result.derivative)}`);

	// Domain
	lines.push(`Domaine: ${formatDomain(result.domain)}`);
	lines.push('');

	// Critical points
	if (result.criticalPoints.length === 0) {
		lines.push('Aucun point critique');
	} else if (result.criticalPoints.length === 1) {
		const cp = result.criticalPoints[0];
		lines.push(`Point critique: ${v} = ${toCustom(cp.x)}`);
	} else {
		lines.push(
			`Points critiques: ${result.criticalPoints.map((cp) => `${v} = ${toCustom(cp.x)}`).join(', ')}`
		);
	}
	lines.push('');

	// Monotonicity
	lines.push('Monotonie:');
	for (const mi of result.monotonicIntervals) {
		const monotonicityFr = getMonotonicityFr(mi.monotonicity);
		lines.push(`  f est ${monotonicityFr} sur ${formatInterval(mi.interval)}`);
	}
	lines.push('');

	// Extrema
	if (result.extrema.length === 0) {
		lines.push('Aucun extremum');
	} else {
		lines.push('Extrema:');
		for (const ext of result.extrema) {
			const typeFr = getExtremumTypeFr(ext.type);
			const xStr = toCustom(ext.x);
			const yStr = toCustom(ext.y);
			lines.push(`  ${typeFr} en ${v} = ${xStr}, f(${xStr}) = ${yStr}`);
		}
	}

	// Boundary limits (if available)
	if (result.boundaryLimits && result.boundaryLimits.length > 0) {
		lines.push('');
		lines.push('Limites aux bornes:');
		for (const bl of result.boundaryLimits) {
			const pointStr = toCustom(bl.point);
			const limitStr = formatLimitValue(bl.limit);
			const dirStr = bl.direction === 'left' ? '^-' : bl.direction === 'right' ? '^+' : '';
			lines.push(`  lim_{${v} -> ${pointStr}${dirStr}} f(${v}) = ${limitStr}`);
		}
	}

	return lines.join('\n');
}

// =============================================================================
// Helper Functions
// =============================================================================

/**
 * Resolve options by merging with defaults.
 */
function resolveOptions(options?: VariationOptions): ResolvedOptions {
	return {
		variable: options?.variable ?? 'x',
		domain: options?.domain,
		verbosity: options?.verbosity ?? DEFAULT_VARIATION_OPTIONS.verbosity,
		includeBoundaryLimits:
			options?.includeBoundaryLimits ?? DEFAULT_VARIATION_OPTIONS.includeBoundaryLimits,
		numericFallback: options?.numericFallback ?? DEFAULT_VARIATION_OPTIONS.numericFallback,
		tolerance: options?.tolerance ?? DEFAULT_VARIATION_OPTIONS.tolerance,
		strictMode: options?.strictMode ?? DEFAULT_VARIATION_OPTIONS.strictMode
	};
}

/**
 * Le domaine fourni, restreint au domaine de définition de f.
 *
 * ⚠️ Un domaine fourni n'est pas forcément contenu dans celui de f : tan x sur
 * [0 ; π] (π/2 interdit), 1/x sur [−2 ; 3]. Étudié tel quel, le tableau
 * affirmait « croissante sur [0 ; π] » et des extrema globaux d'une fonction
 * non bornée. `studyDomain` faisait cette restriction pour l'atelier ; le
 * moteur la fait lui-même, pour tous ses appelants. Domaine de f non résolu
 * ou conditionnel : le domaine fourni est gardé, comme avant.
 */
function restrictToNaturalDomain(
	given: Domain,
	expr: MathNode,
	variable: string
): {
	readonly domain: Domain;
	readonly periodicCuts?: PeriodicExclusion;
	readonly undetermined?: boolean;
} {
	let natural: Domain;
	try {
		const result = computeDomain(expr, variable);
		if (result.unresolved !== undefined) return { domain: given, undetermined: true };
		natural = result.domain;
	} catch {
		return { domain: given, undetermined: true };
	}
	if (natural.kind === 'condition_domain') return { domain: given, undetermined: true };
	if (natural.kind === 'universal') return { domain: given };
	const domain = normalizeExcludedPoints(intersect(given, natural));
	// Intersection vide (ln x sur [−3 ; −1]) : f n'est définie nulle part sur
	// l'intervalle, aucune étude ne s'y fait
	if (isEmpty(domain) && !isEmpty(given)) {
		throw new VariationError(
			"f n'est pas définie sur l'intervalle d'étude",
			expr,
			'derivative',
			"L'intervalle fourni ne rencontre pas le domaine de définition"
		);
	}
	return natural.kind === 'periodic_exclusion' ? { domain, periodicCuts: natural } : { domain };
}

/**
 * Domaine de f non déterminé : le signe de f′ s'étudie au moins sur le domaine
 * de f′, quand lui est déterminé. `ln(sin x)` sur [−3 ; 3] : f′ = cos x/sin x
 * n'est pas définie en 0, et ]−π/2 ; π/2[ d'un seul tenant restait de signe
 * inconnu (« croissante sur ]0 ; π/2[ » perdu).
 */
function withinDerivativeDomain(domain: Domain, derivative: MathNode, variable: string): Domain {
	try {
		const result = computeDomain(derivative, variable);
		if (result.unresolved !== undefined || result.domain.kind === 'condition_domain') return domain;
		const restricted = normalizeExcludedPoints(intersect(domain, result.domain));
		return isEmpty(restricted) ? domain : restricted;
	} catch {
		return domain;
	}
}

/** Points de contrôle de la définition de f par intervalle (bornes infinies : ±200 autour). */
const DEFINITION_SAMPLES = 400;

/**
 * Domaine de f non déterminé : un sens n'est affirmé que là où f est
 * définie. `ln(sin x)` sur [0 ; 2π] : f′ = cos x/sin x est définie sur
 * ]π ; 2π[, et le tableau y affirmait « décroissante » alors que f n'y existe
 * pas. Un intervalle où f n'est pas finie en un point de contrôle devient
 * inconnu ; un point stationnaire où elle n'est pas définie disparaît.
 *
 * Un contrôle numérique : il retire des affirmations, n'en ajoute jamais.
 */
function withoutClaimsWhereUndefined(
	intervals: readonly MonotonicInterval[],
	expr: MathNode,
	variable: string
): MonotonicInterval[] {
	let f: (scope: Record<string, number>) => number;
	try {
		f = compile(expr);
	} catch {
		return intervals.map((mi) => ({ ...mi, monotonicity: 'unknown' }));
	}
	const definedAt = (x: number) => Number.isFinite(f({ [variable]: x }));
	const result: MonotonicInterval[] = [];
	for (const mi of intervals) {
		let lo = endpointToNumber(mi.interval.lower.value);
		let hi = endpointToNumber(mi.interval.upper.value);
		if (lo === hi) {
			if (definedAt(lo)) result.push(mi);
			continue;
		}
		if (mi.monotonicity !== 'increasing' && mi.monotonicity !== 'decreasing') {
			result.push(mi);
			continue;
		}
		// Une borne fermée où f n'est pas définie (0 pour ln(sin x)) s'ouvre
		const { lower, upper } = mi.interval;
		const opened = interval(
			lower.type === 'closed' && !definedAt(lo) ? openEndpoint(lower.value) : lower,
			upper.type === 'closed' && !definedAt(hi) ? openEndpoint(upper.value) : upper
		);
		if (lo === -Infinity) lo = (Number.isFinite(hi) ? hi : 0) - 200;
		if (hi === Infinity) hi = (Number.isFinite(lo) ? lo : 0) + 200;
		const points: number[] = [];
		for (let i = 1; i < DEFINITION_SAMPLES; i++) {
			points.push(lo + ((hi - lo) * i) / DEFINITION_SAMPLES);
		}
		result.push(
			points.every(definedAt)
				? { ...mi, interval: opened }
				: { ...mi, interval: opened, monotonicity: 'unknown' }
		);
	}
	return result;
}

/**
 * La valeur est-elle INTERDITE (hors du domaine de f) ?
 *
 * Un domaine conditionnel ne se teste pas en un point (`containsValue` y
 * répond `false` par prudence) : on ne coupe alors rien, comme avant.
 */
function isExcludedFrom(domain: Domain, value: number): boolean {
	if (!Number.isFinite(value) || domain.kind === 'condition_domain') return false;
	return !containsValue(domain, value);
}

/**
 * Record a step if verbosity allows.
 * Returns the next step ID.
 */
function recordStep(
	steps: VariationStep[],
	id: number,
	phase: VariationPhase,
	description: string,
	detail: string | undefined,
	stepVerbosity: Verbosity,
	requestedVerbosity: Verbosity
): number {
	if (shouldIncludeStep(stepVerbosity, requestedVerbosity)) {
		steps.push({
			id,
			phase,
			description,
			detail,
			verbosityLevel: stepVerbosity
		});
	}
	return id + 1;
}

/**
 * Les coupures d'UNE famille de valeurs interdites. Plusieurs bases ou des
 * points isolés : refus explicite (ADR 0047), plutôt qu'un tableau qui ne
 * couperait qu'à la première famille.
 */
function singleCuts(periodic: PeriodicExclusion, expr: MathNode): PeriodicCuts {
	const family = singlePeriodicFamily(periodic);
	if (family === null) {
		throw new VariationUnsupportedError(
			'Je ne sais pas encore étudier les variations de cette fonction : ses valeurs interdites ne se réduisent pas à une seule famille périodique.',
			expr,
			'derivative'
		);
	}
	return family;
}

/**
 * Format a domain for display.
 */
function formatDomain(domain: Domain): string {
	switch (domain.kind) {
		case 'empty':
			return 'ensemble vide';
		case 'universal':
			return 'R (tous les reels)';
		case 'interval_set': {
			if (domain.intervals.length === 0) {
				return 'ensemble vide';
			}
			const intervalStrs = domain.intervals.map((i) => formatInterval(i));
			let result = intervalStrs.join(' U ');
			if (domain.excludedPoints.length > 0) {
				const excluded = domain.excludedPoints.map((ep) => toCustom(ep.value)).join(', ');
				result += ` \\ {${excluded}}`;
			}
			return result;
		}
		case 'condition_domain':
			return 'domaine conditionnel';
		case 'periodic_exclusion': {
			// Une écriture par point de base, puis les points isolés (ADR 0047)
			const period = toCustom(domain.period);
			const members = [
				...domain.basePoints.map((basePoint) => `${toCustom(basePoint)} + k*${period}`),
				...domain.isolatedPoints.map((point) => toCustom(point))
			];
			return `R \\ {${members.join(', ')}, k entier}`;
		}
	}
}

/**
 * Format an interval for display.
 */
function formatInterval(interval: {
	lower: { type: string; value: MathNode };
	upper: { type: string; value: MathNode };
}): string {
	const lowerBracket = interval.lower.type === 'closed' ? '[' : ']';
	const upperBracket = interval.upper.type === 'closed' ? ']' : '[';
	const lowerStr = formatEndpointValue(interval.lower.value);
	const upperStr = formatEndpointValue(interval.upper.value);
	return `${lowerBracket}${lowerStr} ; ${upperStr}${upperBracket}`;
}

/**
 * Format an endpoint value.
 */
function formatEndpointValue(value: MathNode): string {
	if (value.type === 'infinity') {
		return value.sign === 'positive' ? '+infini' : '-infini';
	}
	return toCustom(value);
}

/**
 * Format critical points for step detail.
 */
function formatCriticalPoints(
	points: readonly { x: MathNode; nature: string }[]
): string | undefined {
	if (points.length === 0) return undefined;
	return points
		.map((p) => {
			const nature = p.nature === 'derivative_zero' ? "f'=0" : "f' non defini";
			return `x = ${toCustom(p.x)} (${nature})`;
		})
		.join(', ');
}

/**
 * Format monotonic intervals for step detail.
 */
function formatMonotonicIntervals(
	intervals: readonly MonotonicInterval[],
	_variable: string
): string | undefined {
	if (intervals.length === 0) return undefined;
	return intervals
		.map((mi) => {
			const monotonicity = getMonotonicityFr(mi.monotonicity);
			return `${monotonicity} sur ${formatInterval(mi.interval)}`;
		})
		.join('; ');
}

/**
 * Format extrema for step detail.
 */
function formatExtrema(extrema: readonly ExtremumInfo[]): string | undefined {
	if (extrema.length === 0) return undefined;
	return extrema
		.map((e) => {
			const typeFr = getExtremumTypeFr(e.type);
			return `${typeFr} en x = ${toCustom(e.x)}`;
		})
		.join('; ');
}

/**
 * Get French monotonicity description.
 */
function getMonotonicityFr(monotonicity: string): string {
	switch (monotonicity) {
		case 'increasing':
			return 'strictement croissante';
		case 'decreasing':
			return 'strictement decroissante';
		case 'constant':
			return 'constante';
		default:
			return 'monotonie indéterminée';
	}
}

/**
 * Get French extremum type description.
 */
function getExtremumTypeFr(type: string): string {
	switch (type) {
		case 'local_minimum':
			return 'Minimum local';
		case 'local_maximum':
			return 'Maximum local';
		case 'global_minimum':
			return 'Minimum global';
		case 'global_maximum':
			return 'Maximum global';
		default:
			return 'Extremum';
	}
}

/**
 * Format a limit value for display.
 */
function formatLimitValue(
	value: MathNode | 'infinity' | 'negative_infinity' | 'indeterminate'
): string {
	if (value === 'infinity') return '+infini';
	if (value === 'negative_infinity') return '-infini';
	if (value === 'indeterminate') return 'indéterminé';
	return toCustom(value);
}

/** Un signe « nul » sur un intervalle qui n'est pas réduit à un point. */
function zeroOnAnInterval(
	signed: readonly { readonly sign: string; readonly interval: Interval }[]
): boolean {
	return signed.some((si) => {
		if (si.sign !== 'zero') return false;
		const lower = endpointToNumber(si.interval.lower.value);
		const upper = endpointToNumber(si.interval.upper.value);
		return lower === null || upper === null || lower !== upper;
	});
}

/**
 * f′ sous la forme où se lit son signe : la forme FACTORISÉE de l'affichage
 * quand c'en est un produit ou un quotient, f′ calculée sinon. Seulement quand
 * f′ calculée est lue « nulle » sur un intervalle : partout ailleurs, la forme
 * factorisée changeait le tableau des fonctions périodiques (cos(x°), ln(sin x)).
 *
 * ⚠️ f′ calculée est développée : pour (x − 60)·e^{−x}, e^{−x} + (x − 60)·(−e^{−x}),
 * une somme de termes de signes contraires, sans règle ; échantillonnée sur
 * ]61 ; +∞[ (≈ 10⁻²⁵), elle était lue « nulle » — f « constante », aucun
 * maximum (V164, 2026-12-06). Factorisée, (61 − x)e^{−x} se lit facteur par
 * facteur, comme dans le tableau.
 */
function factoredForSign(derivative: MathNode, f: MathNode): MathNode {
	const { factored } = displayedDerivatives(derivative, f);
	return isMultiplication(factored) || isDivision(factored) || isOpposite(factored)
		? factored
		: derivative;
}
