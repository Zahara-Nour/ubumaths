/**
 * Function Analysis for Grapheur
 *
 * Provides numerical algorithms for detecting:
 * - Roots (zeros) where f(x) = 0
 * - Local extrema (minima and maxima)
 * - Vertical asymptotes
 * - Horizontal asymptotes
 * - Oblique (slant) asymptotes
 *
 * @module grapheur/analysis
 */

import type {
	Viewport,
	Root,
	Extremum,
	VerticalAsymptote,
	HorizontalAsymptote,
	ObliqueAsymptote,
	PolynomialAsymptote,
	FunctionAnalysis
} from './types';
import type { Plottable } from './types';
import type { SampledCurve } from '#lib/geometry-core/viewport/index.ts';
import { sampleFunction } from '#lib/geometry-core/viewport/index.ts';
import { isExplicitFunction } from './types';
import type { ExplicitFunction } from './types';
import { createEvaluator } from './evaluator';
import type { VariableBindings } from './evaluator';
import type { MathNode } from '#lib/mathAST/types.ts';
import type { CompiledFn } from '#lib/mathAST/eval/compile.ts';
import { compile } from '#lib/mathAST/eval/compile.ts';
import { differentiate } from '#lib/mathAST/differentiation/index.ts';
import { visitAST } from '#lib/mathAST/visitor.ts';
import { getAllDiscontinuities } from '#lib/mathAST/analysis/index.ts';
import {
	askRegistryAnswer,
	extremaPoints,
	integralLine,
	solvedPoints,
	tangentLine,
	type RegistryAnswer
} from './registry-questions';
import { evaluateNodeToApproximatedNumber } from '#lib/mathAST/eval/evaluate.ts';
import { isInfinity } from '#lib/mathAST/guards.ts';
import { exactAsymptotes } from './asymptotes-exactes';
import { touchesZero } from '#lib/mathAST/analysis/near-zero.ts';
import { restrictAnalysis, type Restriction } from './restriction';
import { substitute } from '#lib/mathAST/eval/substitute.ts';
import { infinity } from '#lib/mathAST/factory.ts';
import { evaluateLimit } from '#lib/mathAST/limits/index.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import type {
	DifferentiableCurve,
	OsculatingCircleData
} from '#lib/geometry-core/graph/parametric-calculus.ts';
import {
	computeArcLength,
	computeCurvature,
	computeOsculatingCircle
} from '#lib/geometry-core/graph/parametric-calculus.ts';

// =============================================================================
// Constants
// =============================================================================

/** Maximum iterations for bisection refinement */
const MAX_ITERATIONS = 50;

/** Tolerance for bisection convergence */
const TOLERANCE = 1e-10;

/** Default number of samples for initial sweep */
const DEFAULT_SAMPLES = 200;

/** Step size for numerical derivative */
const DERIVATIVE_H = 1e-8;

/** Threshold for detecting large jumps (asymptotes) */
const JUMP_THRESHOLD = 100;

/** Large x values for limit estimation */
// Volontairement NON décimales : une grille en puissances de 10 tombe pile sur
// la période de cos(πx/50), qui y rend exactement 1 — tous les écarts sont nuls
// et l'oscillation passe pour une asymptote y = 1.
const LARGE_X_VALUES = [137, 1373, 13729, 137299] as const;

/**
 * Sondes de secours pour une convergence logarithmiquement lente : (ln x)²/√x
 * vaut encore 0,38 en 137 299. On n'y recourt que si les sondes ordinaires ne
 * concluent pas, et on les espace géométriquement (x² d'une sonde à l'autre),
 * pour que la fonction ait le temps de se stabiliser, ou de montrer qu'elle ne
 * le fait pas (ln x garde des écarts qui ne rétrécissent jamais).
 */
const HUGE_X_VALUES = [1e3, 1e6, 1e12, 1e24, 1e48, 1e96] as const;

/** Convergence tolerance for limit estimation */
const LIMIT_TOLERANCE = 0.001;

// =============================================================================
// Root Detection
// =============================================================================

/**
 * Find roots (zeros) of a function within the viewport.
 *
 * Algorithm:
 * 1. Sample f(x) across the viewport
 * 2. Detect sign changes (potential roots)
 * 3. Refine each using bisection method
 * 4. Filter out false positives (asymptotes mistaken as roots)
 *
 * @param evaluator - Function that takes x and returns y (or null for undefined)
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @param numSamples - Number of samples for initial sweep
 * @returns Array of detected roots
 */
export function findRoots(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	numSamples: number = DEFAULT_SAMPLES
): Root[] {
	const roots: Root[] = [];
	const step = (viewport.xMax - viewport.xMin) / numSamples;

	let prevX = viewport.xMin;
	let prevY = evaluator(prevX);

	for (let i = 1; i <= numSamples; i++) {
		const x = viewport.xMin + i * step;
		const y = evaluator(x);

		// Sign change indicates potential root
		if (prevY !== null && y !== null && prevY * y < 0) {
			const root = bisectRoot(evaluator, prevX, x, functionId);
			if (root && isValidRoot(evaluator, root.x)) {
				roots.push(root);
			}
		}

		// Échantillon où la courbe touche l'axe (racine double comprise)
		if (touchesZero((t) => evaluator(t) ?? NaN, x, step, TOLERANCE)) {
			if (!roots.some((r) => Math.abs(r.x - x) < step)) {
				roots.push({
					x,
					functionId,
					confidence: 1.0
				});
			}
		}

		prevX = x;
		prevY = y;
	}

	return roots;
}

/**
 * Refine a root using bisection method.
 */
function bisectRoot(
	evaluator: (x: number) => number | null,
	xLow: number,
	xHigh: number,
	functionId: string
): Root | null {
	for (let i = 0; i < MAX_ITERATIONS; i++) {
		const xMid = (xLow + xHigh) / 2;

		// Check convergence
		if (xHigh - xLow < TOLERANCE) {
			return {
				x: xMid,
				functionId,
				confidence: 1.0
			};
		}

		const yLow = evaluator(xLow);
		const yMid = evaluator(xMid);

		// Handle undefined values
		if (yLow === null || yMid === null) {
			return null;
		}

		// Standard bisection
		if (yLow * yMid < 0) {
			xHigh = xMid;
		} else {
			xLow = xMid;
		}
	}

	// Return best approximation
	const xFinal = (xLow + xHigh) / 2;
	return {
		x: xFinal,
		functionId,
		confidence: 0.9
	};
}

/**
 * Validate that a root is real (not an asymptote false positive).
 */
function isValidRoot(evaluator: (x: number) => number | null, x: number): boolean {
	const y = evaluator(x);
	if (y === null) return false;

	// Check that the function is well-behaved near the root
	const delta = 1e-6;
	const yLeft = evaluator(x - delta);
	const yRight = evaluator(x + delta);

	if (yLeft === null || yRight === null) return false;

	// If the jump is too large, it's likely an asymptote, not a root
	if (Math.abs(yLeft - yRight) > JUMP_THRESHOLD) return false;

	// If |f(x)| is too large, not a real root
	if (Math.abs(y) > 1) return false;

	return true;
}

/**
 * Asymptotes **courbes** : le polynôme de degré ≥ 2 dont la courbe se rapproche.
 *
 * `(x³ + 1)/x` suit `y = x²`, `(x³ + 2x² - x + 1)/(x - 1)` suit
 * `y = x² + 3x + 2`. Les degrés 0 et 1 relèvent des asymptotes horizontales et
 * obliques, déjà traitées ailleurs ; on ne les rend pas deux fois.
 *
 * @param evaluator - Function that takes x and returns y
 * @param functionId - ID of the function being analyzed
 * @returns Array of detected polynomial (curved) asymptotes
 */
export function findPolynomialAsymptotes(
	evaluator: (x: number) => number | null,
	functionId: string
): PolynomialAsymptote[] {
	const asymptotes: PolynomialAsymptote[] = [];

	const branch = (sign: 1 | -1): number[] | null => {
		const coefficients = fitAsymptoteBranch(evaluator, sign);
		if (coefficients === null || coefficients.length < 3) return null;
		if (!differsFromPolynomial(evaluator, coefficients, sign)) return null;
		return coefficients;
	};

	const right = branch(1);
	const left = branch(-1);

	const same =
		right !== null &&
		left !== null &&
		right.length === left.length &&
		right.every((c, k) => Math.abs(c - left[k]) < COEFFICIENT_TOLERANCE * Math.max(Math.abs(c), 1));

	if (same && right !== null) {
		asymptotes.push({ coefficients: right, functionId, direction: 'both' });
	} else {
		if (right !== null) asymptotes.push({ coefficients: right, functionId, direction: 'right' });
		if (left !== null) asymptotes.push({ coefficients: left, functionId, direction: 'left' });
	}

	return asymptotes;
}

// =============================================================================
// Extrema Detection
// =============================================================================

/**
 * Find local extrema (minima and maxima) within the viewport.
 *
 * Algorithm:
 * 1. Approximate the derivative f'(x) numerically
 * 2. Detect sign changes in f'(x) (where f'(x) = 0)
 * 3. Refine each using bisection
 * 4. Classify as min or max using second derivative
 *
 * @param evaluator - Function that takes x and returns y
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @param numSamples - Number of samples for initial sweep
 * @returns Array of detected extrema
 */
export function findExtrema(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	numSamples: number = DEFAULT_SAMPLES
): Extremum[] {
	const extrema: Extremum[] = [];
	const step = (viewport.xMax - viewport.xMin) / numSamples;

	let prevX = viewport.xMin;
	let prevDeriv = approximateDerivative(evaluator, prevX);

	for (let i = 1; i <= numSamples; i++) {
		const x = viewport.xMin + i * step;
		const deriv = approximateDerivative(evaluator, x);

		// Sign change in derivative indicates extremum
		if (prevDeriv !== null && deriv !== null && prevDeriv * deriv < 0) {
			const extremum = bisectExtremum(evaluator, prevX, x, functionId);
			if (extremum) {
				// Only include if y is within viewport
				if (extremum.y >= viewport.yMin && extremum.y <= viewport.yMax) {
					extrema.push(extremum);
				}
			}
		}

		prevX = x;
		prevDeriv = deriv;
	}

	return extrema;
}

/**
 * Approximate the derivative using central differences.
 * f'(x) = (f(x+h) - f(x-h)) / (2h)
 */
function approximateDerivative(
	evaluator: (x: number) => number | null,
	x: number,
	h: number = DERIVATIVE_H
): number | null {
	const yPlus = evaluator(x + h);
	const yMinus = evaluator(x - h);

	if (yPlus === null || yMinus === null) return null;

	return (yPlus - yMinus) / (2 * h);
}

/**
 * Refine an extremum using bisection on the derivative.
 */
function bisectExtremum(
	evaluator: (x: number) => number | null,
	xLow: number,
	xHigh: number,
	functionId: string
): Extremum | null {
	for (let i = 0; i < MAX_ITERATIONS; i++) {
		const xMid = (xLow + xHigh) / 2;

		// Check convergence
		if (xHigh - xLow < TOLERANCE) {
			const y = evaluator(xMid);
			if (y === null) return null;

			// Classify as min or max using second derivative
			const type = classifyExtremum(evaluator, xMid);

			return {
				x: xMid,
				y,
				type,
				functionId,
				confidence: 1.0
			};
		}

		const derivLow = approximateDerivative(evaluator, xLow);
		const derivMid = approximateDerivative(evaluator, xMid);

		// Handle undefined values
		if (derivLow === null || derivMid === null) {
			return null;
		}

		// Standard bisection on derivative
		if (derivLow * derivMid < 0) {
			xHigh = xMid;
		} else {
			xLow = xMid;
		}
	}

	// Return best approximation
	const xFinal = (xLow + xHigh) / 2;
	const y = evaluator(xFinal);
	if (y === null) return null;

	return {
		x: xFinal,
		y,
		type: classifyExtremum(evaluator, xFinal),
		functionId,
		confidence: 0.9
	};
}

/**
 * Classify an extremum as min or max using second derivative.
 * f''(x) > 0 => minimum, f''(x) < 0 => maximum
 */
function classifyExtremum(evaluator: (x: number) => number | null, x: number): 'min' | 'max' {
	const h = DERIVATIVE_H * 100; // Larger step for second derivative

	const yMinus = evaluator(x - h);
	const y = evaluator(x);
	const yPlus = evaluator(x + h);

	if (yMinus === null || y === null || yPlus === null) {
		// Fall back: if we can't determine, default to max
		// This is a rare edge case where numerical derivative failed
		return 'max';
	}

	// f''(x) ≈ (f(x+h) - 2f(x) + f(x-h)) / h²
	const secondDeriv = (yPlus - 2 * y + yMinus) / (h * h);

	return secondDeriv > 0 ? 'min' : 'max';
}

// =============================================================================
// Vertical Asymptote Detection
// =============================================================================

/**
 * Écarts relatifs successifs utilisés pour sonder le comportement au pôle.
 * Relatifs, parce que `x + 1e-15` vaut `x` dès que |x| dépasse quelques unités.
 */
const POLE_PROBE_RATIOS = [1e-2, 1e-4, 1e-7, 1e-11, 1e-15] as const;

/**
 * Croissance minimale de |f| d'une sonde fine à la suivante (1e-7 → 1e-11 →
 * 1e-15). Un pôle croît encore là (ln : ×1,36 au pire, à l'échelle 1). Une
 * exponentielle non, ni un point simplement VOISIN d'un pôle : tan en
 * 10 004,4, à 0,0017 du pôle, vaut 553 et ne bouge plus à 1e-11 près.
 */
const POLE_STEP_GROWTH_FACTOR = 1.2;

/** Indice, dans `POLE_PROBE_RATIOS`, de la sonde à 1e-7. */
const POLE_NEAR_PROBE_INDEX = 2;

/** Nombre maximal d'intervalles candidats examinés par fenêtre. */
const MAX_ASYMPTOTE_CANDIDATES = 64;

/**
 * La fonction explose-t-elle au voisinage de `x` ?
 *
 * On sonde de plus en plus près, des deux côtés. Une vraie asymptote fait
 * croître |f| SANS BORNE : il ne suffit pas que |f| soit grande (une
 * exponentielle l'est aussi) ni qu'elle croisse (√x croît). On exige donc que
 * |f| croisse encore à CHAQUE sonde fine, de 1e-7 à 1e-15 : eˣ en x = 164
 * croît d'un facteur 5 sur la première sonde, puis plus du tout.
 *
 * Les sondes lointaines (1 % et 0,01 % de |x|) doivent seulement exister :
 * elles ne jugent PAS la monotonie. Loin de l'origine, elles enjambent le pôle
 * voisin de tan, ou tombent sur ln(1) = 0 pour ln(x − 100).
 *
 * ⚠️ L'évaluateur du grapheur rend `null` pour ±∞ : un pôle qui dépasse les
 * flottants avant la sonde fine (e^(1/x) en 0) est indécidable ici. C'est
 * l'analyse symbolique qui le tranche (`singularities`).
 *
 * ⚠️ Pas de seuil « |f| dépasse la fenêtre » : la sonde la plus fine est à
 * 1e-15 du pôle, donc |ln| n'y vaut que ~34. Un tel seuil faisait disparaître
 * l'asymptote de ln(x) dès qu'on dézoomait au-delà de 69 unités de hauteur.
 */
function divergesAt(evaluator: (x: number) => number | null, x: number): boolean {
	const scale = Math.max(Math.abs(x), 1);

	for (const side of [-1, 1]) {
		let previous = 0;
		let increasing = true;

		for (const [index, ratio] of POLE_PROBE_RATIOS.entries()) {
			const y = evaluator(x + side * ratio * scale);
			if (y === null || !Number.isFinite(y)) {
				increasing = false;
				break;
			}

			const magnitude = Math.abs(y);
			if (index < POLE_NEAR_PROBE_INDEX) continue;
			if (index > POLE_NEAR_PROBE_INDEX && magnitude < previous * POLE_STEP_GROWTH_FACTOR) {
				increasing = false;
				break;
			}
			previous = magnitude;
		}

		if (increasing && previous > 0) return true;
	}

	return false;
}

/**
 * Localiser précisément la singularité entre deux échantillons voisins.
 *
 * Trois régimes, parce qu'aucune méthode unique ne les couvre :
 * - **bord de domaine** : dichotomie sur « la valeur existe-t-elle ? » ;
 * - **pôle qui change de signe** : 1/f est continue et s'annule au pôle →
 *   dichotomie ordinaire sur son signe, précise à l'ulp près ;
 * - **pôle de signe constant** (1/x²) : 1/f ne change pas de signe, on cherche
 *   son minimum par section ternaire.
 *
 * ⚠️ Une montée de colline ne convient pas : une fois passée de l'autre côté
 * du pôle, elle ne peut plus le retrouver. Elle plaçait l'asymptote de
 * 1/(x − e) en 2,71875, et `AsymptoteLines` l'étiquetait « x = 2,719 ».
 */
function locatePole(evaluator: (x: number) => number | null, xLow: number, xHigh: number): number {
	const valueAt = (x: number): number | null => {
		const y = evaluator(x);
		return y !== null && Number.isFinite(y) ? y : null;
	};

	const yLow = valueAt(xLow);
	const yHigh = valueAt(xHigh);

	// Bord de domaine : on cherche la frontière de l'existence.
	if ((yLow === null) !== (yHigh === null)) {
		let inside = yLow !== null ? xLow : xHigh;
		let outside = yLow !== null ? xHigh : xLow;

		for (let i = 0; i < MAX_ITERATIONS; i++) {
			const mid = (inside + outside) / 2;
			if (mid === inside || mid === outside) break;
			if (valueAt(mid) !== null) inside = mid;
			else outside = mid;
		}
		return (inside + outside) / 2;
	}

	if (yLow === null || yHigh === null) return (xLow + xHigh) / 2;

	// Pôle intérieur : zéro de 1/f.
	const inverseLow = 1 / yLow;
	if (inverseLow * (1 / yHigh) < 0) {
		let low = xLow;
		let high = xHigh;
		const lowSign = Math.sign(inverseLow);

		for (let i = 0; i < MAX_ITERATIONS; i++) {
			const mid = (low + high) / 2;
			if (mid === low || mid === high) break;

			const y = valueAt(mid);
			if (y === null) return mid;
			if (Math.sign(1 / y) === lowSign) low = mid;
			else high = mid;
		}
		return (low + high) / 2;
	}

	// Signe constant : minimum de |1/f|.
	const inverseMagnitude = (x: number): number => {
		const y = valueAt(x);
		return y === null ? 0 : Math.abs(1 / y);
	};

	let low = xLow;
	let high = xHigh;
	for (let i = 0; i < MAX_ITERATIONS; i++) {
		const third = (high - low) / 3;
		const left = low + third;
		const right = high - third;
		if (left >= right) break;

		if (inverseMagnitude(left) <= inverseMagnitude(right)) high = right;
		else low = left;
	}
	return (low + high) / 2;
}

/**
 * Find vertical asymptotes within the viewport.
 *
 * Algorithm:
 * 1. Repérer les intervalles suspects : passage domaine ↔ hors-domaine, ou
 *    saut supérieur à la hauteur de la fenêtre.
 * 2. Localiser le pôle en se rapprochant des deux côtés.
 * 3. Ne retenir que ce qui diverge réellement.
 *
 * ⚠️ Une valeur absente n'est PAS une asymptote. Deux échantillons hors
 * domaine consécutifs ne sont même pas un candidat : sans ce garde, ln(x)
 * faisait dessiner une asymptote par échantillon sur tout x < 0, et un bord
 * de domaine à limite finie (√x en 0) en dessinait une aussi.
 *
 * @param evaluator - Function that takes x and returns y
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @param numSamples - Number of samples for initial sweep
 * @param known - Singularités lues dans l'expression, examinées avant le
 *   balayage. Un point est retenu si une limite unilatérale y est infinie
 *   (symboliquement), ou à défaut si la sonde numérique le voit diverger. Une
 *   famille périodique est énumérée sur toute la fenêtre — ou pas du tout,
 *   si ses pôles sont trop serrés pour être lus.
 * @returns Array of detected vertical asymptotes
 */
export function findVerticalAsymptotes(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	numSamples: number = DEFAULT_SAMPLES,
	known: Singularities = NO_SINGULARITIES
): VerticalAsymptote[] {
	const asymptotes: VerticalAsymptote[] = [];
	const step = (viewport.xMax - viewport.xMin) / numSamples;
	const viewportHeight = Math.max(viewport.yMax - viewport.yMin, 1);
	const push = (x: number): void => {
		asymptotes.push({ x, functionId, behavior: determineBehavior(evaluator, x) });
	};

	// D'abord les candidats de l'expression : leur abscisse est exacte, et ils
	// ne dépendent pas de l'échantillonnage. Dézoomé, le balayage tombe à ±3 du
	// pôle de 1/x, où la courbe vaut ±0,3 : aucun saut, rien à examiner.
	for (const { x, infiniteLimit } of known.points) {
		if (x < viewport.xMin || x > viewport.xMax) continue;
		if (!infiniteLimit && !divergesAt(evaluator, x)) continue;
		if (asymptotes.some((a) => Math.abs(a.x - x) < step * 2)) continue;
		push(x);
	}

	// Familles périodiques : tous les pôles de la fenêtre, ou aucun. Trop
	// serrés, ils font un mur de traits ; et en garder un seul (le balayage
	// gardait 45,5π pour tan sur [−580 ; 600]) laisse croire qu'il est seul.
	const unreadable: PoleFamily[] = [];
	for (const family of known.families) {
		const first = Math.ceil((viewport.xMin - family.base) / family.period);
		const last = Math.floor((viewport.xMax - family.base) / family.period);
		if (last - first + 1 > numSamples * MAX_PERIODIC_POLES_PER_SAMPLE) {
			unreadable.push(family);
			continue;
		}
		for (let k = first; k <= last; k++) push(family.base + k * family.period);
	}
	const onUnreadableFamily = (x: number): boolean =>
		unreadable.some((family) => {
			const k = Math.round((x - family.base) / family.period);
			return Math.abs(x - (family.base + k * family.period)) < step * 2;
		});

	let prevX = viewport.xMin;
	let prevY = evaluator(prevX);
	let examined = 0;

	for (let i = 1; i <= numSamples; i++) {
		const x = viewport.xMin + i * step;
		const y = evaluator(x);

		const leftDefined = prevY !== null && Number.isFinite(prevY);
		const rightDefined = y !== null && Number.isFinite(y);

		// Candidat : une seule des deux extrémités est définie (bord de
		// domaine), ou le saut dépasse la fenêtre entière.
		const crossesDomain = leftDefined !== rightDefined;
		const jumps =
			leftDefined && rightDefined && Math.abs((prevY as number) - (y as number)) > viewportHeight;

		if ((crossesDomain || jumps) && examined < MAX_ASYMPTOTE_CANDIDATES) {
			examined++;
			const poleX = locatePole(evaluator, prevX, x);

			if (
				divergesAt(evaluator, poleX) &&
				!onUnreadableFamily(poleX) &&
				!asymptotes.some((a) => Math.abs(a.x - poleX) < step * 2)
			) {
				push(poleX);
			}
		}

		prevX = x;
		prevY = y;
	}

	return asymptotes;
}

/** Un point où l'expression n'est pas définie ou pas continue. */
export interface SingularPoint {
	readonly x: number;
	/** Une limite unilatérale y est ±∞, établie symboliquement. */
	readonly infiniteLimit: boolean;
}

/** Des pôles réguliers : `base + k · period`, pour tout entier k. */
export interface PoleFamily {
	readonly base: number;
	readonly period: number;
}

/** Ce que l'expression dit de ses singularités. */
export interface Singularities {
	readonly points: readonly SingularPoint[];
	readonly families: readonly PoleFamily[];
}

const NO_SINGULARITIES: Singularities = { points: [], families: [] };

/**
 * Au-delà d'un pôle périodique pour deux échantillons (100 dans une fenêtre
 * ordinaire), les traits ne se lisent plus : on n'en dessine aucun.
 */
const MAX_PERIODIC_POLES_PER_SAMPLE = 0.5;

/** Singularités par expression : l'analyse de continuité est coûteuse. */
const singularitiesCache = new WeakMap<MathNode, Singularities>();

/**
 * Les singularités de l'expression : points isolés (zéros de dénominateurs,
 * bords de domaine de ln) et familles périodiques (tan, 1/cos).
 *
 * Une famille n'est retenue que si tous ses représentants sont des pôles
 * ('infinite') : l'analyse ne les énumère que sur [−2π ; 2π], et c'est leur
 * base et leur période qui permettent de les placer partout.
 *
 * Tous les types de points sont rendus, trous compris : sans limite infinie
 * établie, c'est `divergesAt` qui tranche, et sin(x)/x en 0 ne diverge pas.
 * Une analyse en échec ne rend rien — le balayage numérique reste alors
 * seul, comme avant.
 */
function singularities(expression: MathNode): Singularities {
	const cached = singularitiesCache.get(expression);
	if (cached) return cached;

	const points: SingularPoint[] = [];
	const families = new Map<string, PoleFamily & { allPoles: boolean }>();
	for (const discontinuity of getAllDiscontinuities(expression, 'x') ?? []) {
		try {
			if (discontinuity.periodic) {
				const base = evaluateNodeToApproximatedNumber(discontinuity.periodic.basePoint);
				const period = Math.abs(evaluateNodeToApproximatedNumber(discontinuity.periodic.period));
				if (!Number.isFinite(base) || !Number.isFinite(period) || period === 0) continue;
				const key = `${base}|${period}`;
				const allPoles = discontinuity.type === 'infinite' && (families.get(key)?.allPoles ?? true);
				families.set(key, { base, period, allPoles });
				continue;
			}
			const x = evaluateNodeToApproximatedNumber(discontinuity.point);
			if (!Number.isFinite(x)) continue;
			const { leftLimit, rightLimit } = discontinuity;
			const infiniteLimit =
				(leftLimit !== null && isInfinity(leftLimit)) ||
				(rightLimit !== null && isInfinity(rightLimit));
			points.push({ x, infiniteLimit });
		} catch {
			// Point symbolique non évaluable : le balayage s'en charge.
		}
	}

	const result: Singularities = {
		points,
		families: [...families.values()]
			.filter((family) => family.allPoles)
			.map(({ base, period }) => ({ base, period }))
	};
	singularitiesCache.set(expression, result);
	return result;
}

/**
 * Determine the behavior of a vertical asymptote.
 */
function determineBehavior(
	evaluator: (x: number) => number | null,
	x: number
): 'positive' | 'negative' | 'both' {
	const delta = 1e-4;

	const leftY = evaluator(x - delta);
	const rightY = evaluator(x + delta);

	const leftPositive = leftY !== null && leftY > 0;
	const leftNegative = leftY !== null && leftY < 0;
	const rightPositive = rightY !== null && rightY > 0;
	const rightNegative = rightY !== null && rightY < 0;

	if (
		(leftPositive && rightPositive) ||
		(leftY === null && rightPositive) ||
		(leftPositive && rightY === null)
	) {
		return 'positive';
	}
	if (
		(leftNegative && rightNegative) ||
		(leftY === null && rightNegative) ||
		(leftNegative && rightY === null)
	) {
		return 'negative';
	}
	return 'both';
}

// =============================================================================
// Asymptotes polynomiales (horizontale, oblique, courbe)
// =============================================================================

/**
 * Degré maximal cherché **par voie numérique**.
 *
 * ⚠️ 2, et non 4 comme annoncé au départ. Au degré 3, le coefficient constant
 * se reconstruit par annulation catastrophique : à x = 16 000, x³ vaut 4e12 et
 * lire une unité dessus demande 16 chiffres significatifs. Mesuré :
 * `(x⁴+1)/(x−1)` n'est pas détecté, et `x³ + a₀ + 1/x` ne l'est que pour
 * |a₀| ≳ 10. Plutôt que de promettre un périmètre non tenu, on s'arrête là où
 * la mesure suit — la voie symbolique (division euclidienne) le lèvera.
 */
const MAX_ASYMPTOTE_DEGREE = 2;

/** Abscisses de référence, normalisées pour rester bien conditionnées. */
const ASYMPTOTE_PROBE_SCALE = 1000;

/** Écart relatif toléré entre deux estimations d'un même coefficient. */
const COEFFICIENT_TOLERANCE = 1e-4;

/** Facteur minimal de resserrement entre deux écarts successifs. */
const CONVERGENCE_RATIO = 3;

/** En deçà, la fonction EST son polynôme : il n'y a pas d'asymptote à tracer. */
const POLYNOMIAL_IDENTITY_TOLERANCE = 1e-12;

/**
 * Le polynôme asymptote de `f` dans une direction, s'il existe.
 *
 * Méthode : interpolation de Lagrange sur `degree + 1` abscisses éloignées,
 * puis **vérification de stabilité** — on recommence deux fois plus loin, et
 * les coefficients doivent coïncider. C'est cette seconde passe qui distingue
 * une vraie asymptote d'un simple ajustement local.
 *
 * ⚠️ L'ancienne extraction de l'ordonnée à l'origine (`f(x) − m·x` avec un `m`
 * estimé) était condamnée : l'erreur sur la pente est multipliée par x, donc
 * par 100 000. Une erreur de 1e-5 sur `m` suffisait à faire diverger `b`, et
 * toute oblique dont l'ordonnée à l'origine n'est pas nulle était perdue.
 * Ici les abscisses sont normalisées (x / 1000) avant l'interpolation, ce qui
 * garde la matrice utilisable jusqu'au degré 4.
 *
 * @returns coefficients du plus petit degré au plus grand, ou `null`
 */
function fitPolynomialBranch(
	evaluator: (x: number) => number | null,
	degree: number,
	sign: 1 | -1
): number[] | null {
	const sample = (scale: number): number[] | null => {
		// degree + 1 abscisses régulièrement espacées, en unités de `scale`.
		const us: number[] = [];
		const ys: number[] = [];
		for (let k = 0; k <= degree; k++) {
			const u = 1 + k * 0.5;
			const y = evaluator(sign * u * scale);
			if (y === null || !Number.isFinite(y)) return null;
			us.push(u);
			ys.push(y);
		}

		const inU = solveVandermonde(us, ys);
		if (inU === null) return null;

		// Repasser en coefficients de x AVANT toute comparaison : deux
		// ajustements faits à des échelles différentes s'expriment sinon dans
		// des bases différentes et ne sont pas comparables.
		const factor = sign * scale;
		return inU.map((coefficient, k) => coefficient / factor ** k);
	};

	// Cinq échelles, chacune quatre fois plus loin que la précédente.
	const scales = [1, 4, 16, 64, 256].map((factor) => sample(ASYMPTOTE_PROBE_SCALE * factor));
	if (scales.some((s) => s === null)) return null;
	const measured = scales as number[][];

	// Extrapolation de Richardson, à DEUX niveaux.
	//
	// L'écart entre la courbe et son asymptote n'est pas seulement en 1/x : pour
	// (x²+3x)/(x−a) il vaut A/x + A·a/x² + …, et le terme en 1/x² survit au
	// premier niveau. Mesuré sur (x²+3x)/(x−20) : le premier niveau rend 22,995
	// puis 22,9997 — l'écart résiduel suffit à faire échouer le test de
	// stabilité, et l'asymptote y = x + 23 était perdue. Le second niveau,
	// (16·R2 − R1)/15, rend 23,0000071.
	const level = (order: number, a: number[], b: number[]): number[] => {
		const factor = 4 ** order;
		return b.map((coefficient, k) => (factor * coefficient - a[k]) / (factor - 1));
	};

	const first = [
		level(1, measured[0], measured[1]),
		level(1, measured[1], measured[2]),
		level(1, measured[2], measured[3]),
		level(1, measured[3], measured[4])
	];
	const second = [
		level(2, first[0], first[1]),
		level(2, first[1], first[2]),
		level(2, first[2], first[3])
	];

	// Critère : la suite CONVERGE, elle n'a pas à avoir convergé.
	//
	// Exiger que deux extrapolations coïncident rejetait √(x²−250000), dont
	// l'approche est lente : les valeurs successives de l'ordonnée à l'origine
	// valent -230, -52, -13, -3,3 — une convergence franche vers 0, mais deux
	// estimations voisines restent distantes. On demande donc que les écarts
	// successifs se resserrent d'un facteur net.
	//
	// ⚠️ DEUX resserrements consécutifs, et non un seul : un rapport unique
	// n'est pas une signature de convergence, une suite quasi aléatoire le
	// franchit souvent. Mesuré avec un seul rapport : 9 % des fonctions de la
	// forme `x^q + a·sin(ωx)` recevaient une asymptote, dont `x² + 3cos(x)`,
	// qui oscille pourtant de ±3 indéfiniment.
	const gaps = [first.slice(0, 2), first.slice(1, 3), first.slice(2, 4)].map(([a, b]) =>
		a.map((coefficient, k) => Math.abs(b[k] - coefficient))
	);

	for (let k = 0; k <= degree; k++) {
		const magnitude = Math.max(Math.abs(second[2][k]), 1);

		// Déjà stable au chiffre près : rien à exiger de plus.
		if (gaps[2][k] <= COEFFICIENT_TOLERANCE * magnitude) continue;
		if (gaps[1][k] > gaps[0][k] / CONVERGENCE_RATIO) return null;
		if (gaps[2][k] > gaps[1][k] / CONVERGENCE_RATIO) return null;
	}

	// Incertitude de chaque coefficient : la dispersion des trois dernières
	// extrapolations. x² + ln(x)/x recevait sinon un terme constant de 1,1·10⁻⁴,
	// qui oscillait de 2·10⁻⁴ à 4,7·10⁻⁵ d'une extrapolation à l'autre.
	return second[2].map((coefficient, k) => {
		const estimates = second.map((extrapolation) => extrapolation[k]);
		return snapToZero(coefficient, Math.max(...estimates) - Math.min(...estimates));
	});
}

/**
 * Résoudre le système de Vandermonde par élimination de Gauss.
 *
 * @returns coefficients du plus petit degré au plus grand
 */
function solveVandermonde(us: readonly number[], ys: readonly number[]): number[] | null {
	const n = us.length;
	const matrix: number[][] = us.map((u, row) => {
		const line: number[] = [];
		for (let k = 0; k < n; k++) line.push(u ** k);
		line.push(ys[row]);
		return line;
	});

	for (let col = 0; col < n; col++) {
		let pivot = col;
		for (let row = col + 1; row < n; row++) {
			if (Math.abs(matrix[row][col]) > Math.abs(matrix[pivot][col])) pivot = row;
		}
		if (Math.abs(matrix[pivot][col]) < 1e-12) return null;
		[matrix[col], matrix[pivot]] = [matrix[pivot], matrix[col]];

		for (let row = 0; row < n; row++) {
			if (row === col) continue;
			const factor = matrix[row][col] / matrix[col][col];
			for (let k = col; k <= n; k++) matrix[row][k] -= factor * matrix[col][k];
		}
	}

	return matrix.map((line, row) => line[n] / line[row]);
}

/**
 * Le plus petit degré pour lequel `f` admet un polynôme asymptote, s'il existe.
 *
 * On part du degré 0 : une horizontale est une asymptote polynomiale de degré
 * 0, une oblique de degré 1. Le premier degré qui donne un ajustement stable
 * gagne, ce qui évite qu'une horizontale soit rendue comme une parabole de
 * coefficient dominant nul.
 */
function fitAsymptoteBranch(
	evaluator: (x: number) => number | null,
	sign: 1 | -1
): number[] | null {
	for (let degree = 0; degree <= MAX_ASYMPTOTE_DEGREE; degree++) {
		const coefficients = fitPolynomialBranch(evaluator, degree, sign);
		if (coefficients === null) continue;

		// Un coefficient dominant négligeable DEVANT LES AUTRES signifie que le
		// vrai degré est plus bas ; il a donc déjà été trouvé, ou le sera au tour
		// suivant. Le seuil est relatif : une parabole plate (x²/50000) a bien
		// une asymptote courbe, qu'un seuil absolu écartait.
		if (degree > 0) {
			// On compare des CONTRIBUTIONS, pas des coefficients : ceux-ci n'ont
			// pas la même dimension, et 5e-5 devant x² pèse plus que 10 devant x
			// dès que x dépasse 200 000. Comparer les nombres entre eux perdait
			// la parabole de `5e-5·x² + 10x + 1/x` ; un plancher à 1 ramenait de
			// surcroît le seuil relatif à un seuil absolu.
			const reach = ASYMPTOTE_PROBE_SCALE * 256 * 1.5;
			const contribution = (k: number): number => Math.abs(coefficients[k]) * reach ** k;
			const others = Math.max(...coefficients.slice(0, degree).map((_, k) => contribution(k)));
			if (contribution(degree) < COEFFICIENT_TOLERANCE * Math.max(others, contribution(degree)))
				continue;
		}
		return coefficients;
	}
	return null;
}

/**
 * `f` est-elle DISTINCTE de son polynôme asymptote ?
 *
 * Une parabole n'est pas asymptote d'elle-même : l'ajustement y est parfait,
 * mais il n'y a rien à tracer. On mesure donc l'écart à une échelle modérée,
 * où il est encore franc.
 *
 * ⚠️ Ne pas vérifier ici que l'écart DÉCROÎT : à x = 100 000, c'est l'erreur
 * résiduelle sur le coefficient dominant (1e-8 × x) qui domine l'écart réel,
 * lequel remonte alors. Le test se sabotait lui-même et rejetait `x + 1/x`.
 * La décroissance est déjà garantie par la stabilité de l'extrapolation.
 */
function differsFromPolynomial(
	evaluator: (x: number) => number | null,
	coefficients: readonly number[],
	sign: 1 | -1
): boolean {
	const valueAt = (x: number): number => coefficients.reduce((sum, c, k) => sum + c * x ** k, 0);
	let measured = false;

	// Des sondes PROCHES autant que lointaines.
	//
	// Proches, parce que « f vaut la limite au loin » ne dit pas « f est
	// constante » : tanh(17) vaut 1 à 3,4e-15 près, et un garde qui ne
	// regardait que le lointain supprimait l'asymptote de tanh et de exp(-x²) —
	// la famille même que ce chantier voulait servir. tanh(1) = 0,76 tranche.
	//
	// Lointaines, parce qu'une branche d'hyperbole n'est pas définie près de
	// l'origine et qu'une approche exponentielle est déjà sous l'ulp à x = 100.
	// Dans ces cas les sondes proches ne mesurent RIEN — ce qu'il ne faut pas
	// confondre avec « la fonction EST le polynôme ».
	//
	// ⚠️ 1373 doit rester DANS la plage d'ajustement : c'est ce qui garantit
	// qu'au moins une sonde est mesurable dès que l'ajustement a réussi.
	for (const scale of [1, 3, 17, 53, 137, 1373]) {
		const x = sign * scale;
		const y = evaluator(x);
		if (y === null || !Number.isFinite(y)) continue;

		measured = true;
		const magnitude = Math.max(Math.abs(y), 1);
		if (Math.abs(y - valueAt(x)) > POLYNOMIAL_IDENTITY_TOLERANCE * magnitude) return true;
	}

	// Rien de mesurable : on ne peut pas affirmer que la fonction EST le
	// polynôme, donc on laisse passer l'asymptote trouvée par l'ajustement.
	return !measured;
}

// =============================================================================
// Horizontal Asymptote Detection
// =============================================================================

/**
 * Find horizontal asymptotes by estimating limits at ±∞.
 *
 * Algorithm:
 * 1. Sample at large x values
 * 2. Check if values converge
 * 3. If converged, report y = limit value
 *
 * @param evaluator - Function that takes x and returns y
 * @param functionId - ID of the function being analyzed
 * @returns Array of detected horizontal asymptotes
 */
export function findHorizontalAsymptotes(
	evaluator: (x: number) => number | null,
	functionId: string,
	expression?: MathNode
): HorizontalAsymptote[] {
	const asymptotes: HorizontalAsymptote[] = [];

	// Le numérique d'abord, le symbolique en renfort : il ne fait qu'AJOUTER
	// une limite que les sondes voient converger trop lentement (ln(x)/√x vaut
	// encore 0,032 en x = 137 299), ou CONFIRMER celle qu'elles trouvent, avec
	// son écriture exacte. En désaccord, le numérique garde la main.
	const resolve = (sign: 1 | -1): { y: number; exactLatex?: string } | null => {
		const numeric =
			estimateLimit(
				evaluator,
				LARGE_X_VALUES.map((x) => sign * x)
			) ??
			estimateLimit(
				evaluator,
				HUGE_X_VALUES.map((x) => sign * x)
			);
		const exact = expression ? symbolicLimit(expression, sign) : null;
		if (exact === null) return numeric === null ? null : { y: numeric };
		if (numeric === null) return exact;
		const agree = Math.abs(numeric - exact.y) <= LIMIT_TOLERANCE * Math.max(1, Math.abs(exact.y));
		return agree ? exact : { y: numeric };
	};
	const right = resolve(1);
	const left = resolve(-1);
	const limitRight = right?.y ?? null;
	const limitLeft = left?.y ?? null;
	const latexOf = (y: number): { exactLatex?: string } => {
		const latex = [right, left].find((limit) => limit?.y === y)?.exactLatex;
		return latex === undefined ? {} : { exactLatex: latex };
	};

	// Une fonction constante n'est pas sa propre asymptote : le pointillé se
	// poserait exactement sur la courbe. Les obliques et les courbes refusent
	// déjà ce cas.
	//
	// Chaque direction est jugée séparément : exiger que les DEUX limites
	// existent laissait passer la demi-constante `x < 0 ? null : 3`.
	const differsRight = limitRight !== null && differsFromPolynomial(evaluator, [limitRight], 1);
	const differsLeft = limitLeft !== null && differsFromPolynomial(evaluator, [limitLeft], -1);
	const usableRight = limitRight !== null && differsRight ? limitRight : null;
	const usableLeft = limitLeft !== null && differsLeft ? limitLeft : null;
	if (usableRight === null && usableLeft === null) return [];

	if (usableRight !== null && usableLeft !== null) {
		// Both limits exist
		if (Math.abs(usableRight - usableLeft) < LIMIT_TOLERANCE) {
			const exact = right?.exactLatex !== undefined ? right : left;
			const exactOfEither = exact?.exactLatex !== undefined ? { exactLatex: exact.exactLatex } : {};
			// Same limit in both directions
			asymptotes.push({
				y: exact?.exactLatex !== undefined ? exact.y : (usableRight + usableLeft) / 2,
				functionId,
				direction: 'both',
				// Même limite des deux côtés, à la tolérance près : l'écriture exacte
				// d'un côté vaut pour l'autre ((1 + 1/x)^x : e, que le moteur ne
				// trouve qu'en +∞).
				...exactOfEither
			});
		} else {
			// Different limits
			asymptotes.push({
				y: usableRight,
				functionId,
				direction: 'right',
				...latexOf(usableRight)
			});
			asymptotes.push({
				y: usableLeft,
				functionId,
				direction: 'left',
				...latexOf(usableLeft)
			});
		}
	} else if (usableRight !== null) {
		asymptotes.push({
			y: usableRight,
			functionId,
			direction: 'right',
			...latexOf(usableRight)
		});
	} else if (usableLeft !== null) {
		asymptotes.push({
			y: usableLeft,
			functionId,
			direction: 'left',
			...latexOf(usableLeft)
		});
	}

	return asymptotes;
}

/** Limites symboliques par expression et par sens : `evaluateLimit` coûte. */
const symbolicLimitCache = new WeakMap<MathNode, Map<1 | -1, SymbolicLimit | null>>();

interface SymbolicLimit {
	readonly y: number;
	readonly exactLatex: string;
}

/**
 * La limite FINIE de l'expression en ±∞, établie symboliquement, ou `null`
 * (infinie, inexistante, hors de portée, ou analyse en échec).
 */
function symbolicLimit(expression: MathNode, sign: 1 | -1): SymbolicLimit | null {
	let bySign = symbolicLimitCache.get(expression);
	if (!bySign) {
		bySign = new Map();
		symbolicLimitCache.set(expression, bySign);
	}
	if (bySign.has(sign)) return bySign.get(sign) ?? null;

	let found: SymbolicLimit | null = null;
	try {
		const result = evaluateLimit(expression, 'x', infinity(sign === 1 ? 'positive' : 'negative'));
		if (result.status === 'exact' && result.value !== null) {
			const y = evaluateNodeToApproximatedNumber(result.value);
			if (Number.isFinite(y)) found = { y, exactLatex: `y = ${toLatex(result.value)}` };
		}
	} catch {
		// Hors de portée du moteur : le numérique reste seul.
	}
	bySign.set(sign, found);
	return found;
}

/**
 * Estimate the limit of a function at a sequence of x values.
 * Returns null if the values don't converge.
 */
function estimateLimit(
	evaluator: (x: number) => number | null,
	xValues: readonly number[] | number[]
): number | null {
	const values: number[] = [];

	for (const x of xValues) {
		const y = evaluator(x);
		if (y === null || !isFinite(y)) return null;
		values.push(y);
	}

	// Les écarts doivent rétrécir — ou être DÉJÀ nuls.
	//
	// ⚠️ `diff >= prevDiff * 0.9` rejetait `0 >= 0`, donc une limite atteinte
	// exactement au flottant près : exp(-x) vaut 0 dès x = -750, la sigmoïde
	// vaut 1 dès x = 40. Ces deux fonctions n'avaient aucune asymptote.
	for (let i = 2; i < values.length; i++) {
		const diff = Math.abs(values[i] - values[i - 1]);
		const prevDiff = Math.abs(values[i - 1] - values[i - 2]);

		if (diff === 0) continue;
		if (diff >= prevDiff * 0.9) return null;
	}

	// Check that the final values are close enough
	const lastTwo = values.slice(-2);
	if (Math.abs(lastTwo[0] - lastTwo[1]) > LIMIT_TOLERANCE) {
		return null;
	}

	// La dernière valeur, sauf si elle est plus petite que l'incertitude de
	// l'estimation : ln(x)/x vaut encore 8,6·10⁻⁵ à la dernière sonde.
	return snapToZero(values[values.length - 1], Math.abs(lastTwo[0] - lastTwo[1]));
}

/**
 * Une estimation plus petite que sa propre incertitude ne se distingue pas de
 * 0 : on rend 0. Sinon, l'élève lit `y = 0.00008616` au lieu de `y = 0`.
 */
function snapToZero(value: number, uncertainty: number): number {
	return Math.abs(value) <= uncertainty ? 0 : value;
}

// =============================================================================
// Oblique Asymptote Detection
// =============================================================================

/**
 * Find oblique (slant) asymptotes y = mx + b as x → ±∞.
 *
 * Algorithm:
 * 1. Estimate m = lim f(x)/x at large |x|
 * 2. If m exists and is non-zero, estimate b = lim (f(x) - mx)
 * 3. Validate both converge
 *
 * @param evaluator - Function that takes x and returns y
 * @param functionId - ID of the function being analyzed
 * @returns Array of detected oblique asymptotes
 */
export function findObliqueAsymptotes(
	evaluator: (x: number) => number | null,
	functionId: string
): ObliqueAsymptote[] {
	const asymptotes: ObliqueAsymptote[] = [];

	const obliqueRight = estimateObliqueAsymptote(evaluator, 1);
	const obliqueLeft = estimateObliqueAsymptote(evaluator, -1);

	if (obliqueRight !== null && obliqueLeft !== null) {
		// Check if same asymptote in both directions
		if (
			Math.abs(obliqueRight.m - obliqueLeft.m) < LIMIT_TOLERANCE &&
			Math.abs(obliqueRight.b - obliqueLeft.b) < LIMIT_TOLERANCE
		) {
			asymptotes.push({
				m: (obliqueRight.m + obliqueLeft.m) / 2,
				b: (obliqueRight.b + obliqueLeft.b) / 2,
				functionId,
				direction: 'both'
			});
		} else {
			asymptotes.push({
				...obliqueRight,
				functionId,
				direction: 'right'
			});
			asymptotes.push({
				...obliqueLeft,
				functionId,
				direction: 'left'
			});
		}
	} else if (obliqueRight !== null) {
		asymptotes.push({
			...obliqueRight,
			functionId,
			direction: 'right'
		});
	} else if (obliqueLeft !== null) {
		asymptotes.push({
			...obliqueLeft,
			functionId,
			direction: 'left'
		});
	}

	return asymptotes;
}

/**
 * Estimate oblique asymptote parameters m and b.
 */
function estimateObliqueAsymptote(
	evaluator: (x: number) => number | null,
	sign: 1 | -1
): { m: number; b: number } | null {
	const coefficients = fitPolynomialBranch(evaluator, 1, sign);
	if (coefficients === null) return null;

	const [b, m] = coefficients;
	// Une pente nulle décrit une horizontale : ce n'est pas notre affaire.
	if (Math.abs(m) < LIMIT_TOLERANCE) return null;
	if (!differsFromPolynomial(evaluator, coefficients, sign)) return null;

	return { m, b };
}

// =============================================================================
// Main Analysis Function
// =============================================================================

/**
 * Perform complete analysis of a function.
 *
 * @param evaluator - Function that takes x and returns y
 * @param viewport - The mathematical viewport bounds
 * @param functionId - ID of the function being analyzed
 * @returns Complete analysis results
 */
/**
 * Au-delà, l'arithmétique exacte de mathAST explose : `0.3333333333333333`
 * coûtait 7 s aux singularités d'une fraction rationnelle, 0,4 s à ses zéros,
 * et l'analyse tourne dans l'interface. Jusqu'à 10 chiffres : moins de 15 ms.
 */
const MAX_EXACT_SIGNIFICANT_DIGITS = 10;

/** L'expression contient-elle un nombre trop long pour le calcul exact ? */
function hasUnwieldyNumber(expression: MathNode): boolean {
	let unwieldy = false;
	visitAST(expression, {
		enterNumber: (node) => {
			const digits = node.value.replace(/^[-+]?0*\.?0*/, '').replace(/[^0-9]/g, '');
			if (digits.length > MAX_EXACT_SIGNIFICANT_DIGITS) unwieldy = true;
		}
	});
	return unwieldy;
}

/** Optional AST info for hybrid exact+numeric analysis. */
export interface AnalysisASTInfo {
	expression: MathNode;
	derivative?: MathNode;
	compiledFn: CompiledFn;
	compiledDerivative?: CompiledFn;
}

export function analyzeFunction(
	evaluator: (x: number) => number | null,
	viewport: Viewport,
	functionId: string,
	analysisAst?: AnalysisASTInfo
): FunctionAnalysis {
	// Un nombre à rallonge rend le chemin exact hors de prix : on reste numérique.
	const ast = analysisAst && !hasUnwieldyNumber(analysisAst.expression) ? analysisAst : undefined;
	// Use hybrid exact+numeric analysis when AST is available
	let roots: Root[];
	let extrema: Extremum[];

	if (ast) {
		// Les zéros, demandés au registre (PR C10b-1) : la même réponse que
		// `.résoudre f(x) = 0 dans ]xMin ; xMax[` tapée par un élève
		roots = solvedPoints(ast.expression, null, viewport).map((point) => ({
			x: point.x,
			functionId,
			confidence: point.exactX ? 1.0 : 0.9,
			...(point.exactX ? { exactX: point.exactX } : {})
		}));

		// Les extremums aussi (PR C10b-2) : `.variations f dans ]xMin ; xMax[`,
		// l'étude contrôlée par le balayage, repliée quand la dérivée manque
		extrema = extremaPoints(ast.expression, viewport).flatMap((point) => {
			const type = point.extremum;
			if (type === undefined || point.y < viewport.yMin || point.y > viewport.yMax) return [];
			return [
				{
					x: point.x,
					y: point.y,
					type,
					functionId,
					confidence: point.exactX ? 1.0 : 0.9,
					...(point.exactX ? { exactX: point.exactX } : {}),
					...(point.exactY ? { exactY: point.exactY } : {})
				}
			];
		});
	} else {
		roots = findRoots(evaluator, viewport, functionId);
		extrema = findExtrema(evaluator, viewport, functionId);
	}

	// Symbolique d'abord : sur une fraction rationnelle, la division euclidienne
	// donne les trois familles d'un coup, exactement et sans sondage. Partout
	// ailleurs elle rend `null` et le numérique reprend la main, en silence.
	const exact = ast ? exactAsymptotes(ast.expression, functionId) : null;

	return {
		functionId,
		roots,
		extrema,
		verticalAsymptotes: findVerticalAsymptotes(
			evaluator,
			viewport,
			functionId,
			DEFAULT_SAMPLES,
			ast ? singularities(ast.expression) : NO_SINGULARITIES
		),
		horizontalAsymptotes:
			exact?.horizontal ?? findHorizontalAsymptotes(evaluator, functionId, ast?.expression),
		obliqueAsymptotes: exact?.oblique ?? findObliqueAsymptotes(evaluator, functionId),
		polynomialAsymptotes: exact?.polynomial ?? findPolynomialAsymptotes(evaluator, functionId)
	};
}

/**
 * Analyze multiple functions.
 *
 * @param functions - Array of functions with their IDs and evaluators
 * @param viewport - The mathematical viewport bounds
 * @returns Array of analysis results for each function
 */
export function analyzeAllFunctions(
	functions: readonly AnalysisInput[],
	viewport: Viewport
): FunctionAnalysis[] {
	// La restriction filtre APRÈS le cache : celui-ci ne dépend que de l'expression.
	return functions.map((f) => restrictAnalysis(analyzeCached(f, viewport), f.restriction));
}

/**
 * Analysis results, keyed by expression then by function and viewport.
 *
 * Zeros, extrema and asymptotes depend on the expression and on the window —
 * on nothing else. Yet the four components that display them re-read the whole
 * function list, which changes at every move of the tangent slider: without
 * this cache, dragging it re-ran symbolic solving and two numeric sweeps per
 * function, four times per frame.
 *
 * Parameter values need no key of their own: `bindParameters` already returns
 * a distinct node per set of values, so the expression identity carries them.
 */
const analysisCache = new WeakMap<MathNode, Map<string, FunctionAnalysis>>();

/** Viewports kept per expression before the cache is emptied. */
const MAX_ANALYSES_PER_EXPRESSION = 200;

function analyzeCached(input: AnalysisInput, viewport: Viewport): FunctionAnalysis {
	const expression = input.ast?.expression;
	if (!expression) return analyzeFunction(input.evaluator, viewport, input.id, input.ast);

	const key = `${input.id}|${viewport.xMin},${viewport.xMax},${viewport.yMin},${viewport.yMax}`;
	const perExpression = analysisCache.get(expression) ?? new Map<string, FunctionAnalysis>();

	const cached = perExpression.get(key);
	if (cached) return cached;

	// Un panoramique crée une clé par fenêtre traversée : on repart à zéro
	// plutôt que de laisser la carte enfler sans fin.
	if (perExpression.size >= MAX_ANALYSES_PER_EXPRESSION) perExpression.clear();

	const analysis = analyzeFunction(input.evaluator, viewport, input.id, input.ast);
	perExpression.set(key, analysis);
	analysisCache.set(expression, perExpression);
	return analysis;
}

// =============================================================================
// Analysis Inputs
// =============================================================================

/** One curve to analyse: its evaluator, plus the AST that unlocks exact results. */
export interface AnalysisInput {
	readonly id: string;
	readonly evaluator: (x: number) => number | null;
	readonly ast?: AnalysisASTInfo;
	/** L'ensemble où la courbe est tracée : les points hors de lui sont écartés. */
	readonly restriction?: Restriction;
}

/**
 * Derivative and compiled closures are cached per AST node. A pan or a zoom
 * re-runs the analysis with the very same AST object, which is only replaced
 * when the user edits the expression.
 */
const analysisASTCache = new WeakMap<MathNode, AnalysisASTInfo>();

/**
 * Build the AST information `analyzeFunction()` needs to take its exact path.
 *
 * Returns `undefined` when the expression cannot be compiled at all; a missing
 * derivative alone is not fatal, extrema simply fall back to the numeric sweep.
 */
export function buildAnalysisAST(ast: MathNode): AnalysisASTInfo | undefined {
	const cached = analysisASTCache.get(ast);
	if (cached) return cached;

	let compiledFn: CompiledFn;
	try {
		compiledFn = compile(ast);
	} catch {
		return undefined;
	}

	let info: AnalysisASTInfo = { expression: ast, compiledFn };
	try {
		const derivative = differentiate(ast, { variable: 'x', simplify: true });
		info = { ...info, derivative, compiledDerivative: compile(derivative) };
	} catch {
		// Keep the zeros exact even when the derivative is out of reach.
	}

	analysisASTCache.set(ast, info);
	return info;
}

/**
 * Turn the graph's plottables into analysis inputs.
 *
 * Single entry point for the components that display roots, extrema and
 * asymptotes: they used to assemble `{ id, evaluator }` by hand and all three
 * forgot the AST, which silently disabled the exact analysis.
 *
 * @param plottables - Everything the graph holds, sequences included
 * @returns One input per visible explicit function with a parsable expression
 */
export function toAnalysisInputs(
	plottables: readonly Plottable[],
	bindings: VariableBindings = {}
): AnalysisInput[] {
	const inputs: AnalysisInput[] = [];

	for (const plottable of plottables) {
		if (!isExplicitFunction(plottable) || !plottable.visible) continue;

		const ast = plottable.ast;
		if (!ast) continue;

		// Parameters are substituted before anything symbolic runs: `solve` would
		// treat a free `a` as a second unknown, and the derivative would carry it.
		const bound = bindParameters(ast, bindings);
		if (!bound) continue;

		inputs.push({
			id: plottable.id,
			evaluator: cachedEvaluator(bound),
			ast: buildAnalysisAST(bound),
			...(plottable.restriction && { restriction: plottable.restriction })
		});
	}

	return inputs;
}

/**
 * Replace the parameters an expression uses by their current values.
 *
 * The substituted AST is cached per (expression, bindings) so a slider drag
 * does not rebuild it — and so `buildAnalysisAST`, keyed on the node identity,
 * keeps hitting its own cache between frames at a constant slider value.
 *
 * @returns The bound expression, or undefined when substitution fails
 */
export function bindParameters(ast: MathNode, bindings: VariableBindings): MathNode | undefined {
	const names = Object.keys(bindings);
	if (names.length === 0) return ast;

	const perAst = boundASTCache.get(ast) ?? new Map<string, MathNode>();
	const key = names
		.sort()
		.map((n) => `${n}=${bindings[n]}`)
		.join(',');

	const cached = perAst.get(key);
	if (cached) return cached;

	let bound: MathNode;
	try {
		bound = substitute(ast, bindings);
	} catch {
		return undefined;
	}

	perAst.set(key, bound);
	boundASTCache.set(ast, perAst);
	return bound;
}

/**
 * Build the curve of `f'`, drawn alongside `f`.
 *
 * Returned as a plottable of its own so the renderer needs no special case,
 * but derived from the function each frame rather than stored: editing `f`
 * redraws `f'`, which is the whole point of showing them together.
 *
 * Parameters are bound before differentiating, so `a·x²` with `a = 3` gives
 * `6x` and not an expression still carrying `a`.
 *
 * @returns The derivative curve, or undefined when it cannot be built
 */
export function derivativeCurve(
	func: ExplicitFunction,
	bindings: VariableBindings = {}
): ExplicitFunction | undefined {
	if (!func.ast) return undefined;

	const bound = bindParameters(func.ast, bindings);
	if (!bound) return undefined;

	const derivative = buildAnalysisAST(bound)?.derivative;
	if (!derivative) return undefined;

	// Rendre le même objet pour les mêmes entrées : le composant de tracé
	// n'échantillonne à nouveau que si sa prop a réellement changé.
	// La restriction en fait partie : la dérivée tracée hérite de l'ensemble de f.
	const key = `${func.id}|${func.color}|${func.lineWidth}|${func.visible}|${JSON.stringify(func.restriction ?? null)}`;
	const cached = derivativeCache.get(derivative);
	if (cached?.key === key) return cached.curve;

	const curve: ExplicitFunction = {
		...func,
		id: `${func.id}:derivative`,
		ast: derivative,
		parseError: undefined,
		// Pointillé fin : ni plein ni `dashed`, les deux styles des places
		// (CURVE_SLOTS). En `dashed`, la dérivée de la 1ʳᵉ courbe imitait la 5ᵉ.
		lineStyle: 'dotted',
		lineWidth: Math.max(func.lineWidth - 1, 1),
		showDerivative: false
	};

	derivativeCache.set(derivative, { key, curve });
	return curve;
}

/** Derivative curves, keyed by the derivative expression. */
const derivativeCache = new WeakMap<MathNode, { key: string; curve: ExplicitFunction }>();

/** A tangent: where it touches, how steep it is, and the line itself. */
export interface TangentResult {
	/** Abscissa of the point of tangency. */
	readonly x: number;
	/** Ordinate of the point of tangency. */
	readonly y: number;
	/** `f'(x₀)` — the slope, which is the number the tangent makes visible. */
	readonly slope: number;
	/** La pente exacte en LaTeX (`4 \cos\left( 4 \right)`), absente quand elle est mesurée. */
	readonly slopeLatex?: string;
	/** L'équation dite par le registre, en LaTeX : `y = -2 x`, `y \approx x - 2`. */
	readonly equationLatex: string;
	/** La pente est mesurée : le registre ne sait pas dériver f (Q-C10b3-1 (a)). */
	readonly approached: boolean;
	/** The tangent as a plottable line, ready for the same renderer as a curve. */
	readonly line: ExplicitFunction;
}

/**
 * Ce que le registre répond pour la tangente en x₀ (PR C10b-3) : une droite, une
 * tangente verticale (dite, pas tracée : Q-C10b3-2 (a)), ou un refus avec sa
 * phrase (`null` : rien à dire, f non lue).
 */
export type TangentAnswer =
	| { readonly kind: 'line'; readonly tangent: TangentResult }
	| { readonly kind: 'vertical'; readonly equationLatex: string }
	| { readonly kind: 'refused'; readonly message: string | null };

/** Aucune tangente, rien à dire (f non lue, abscisse non finie). */
const NO_TANGENT: TangentAnswer = { kind: 'refused', message: null };

/**
 * La tangente à `f` en `x₀`, demandée au registre (`.tangent <f> en x₀`, PR
 * C10b-3) : la même réponse que la commande tapée par un élève — pente exacte
 * quand elle se calcule, mesurée sinon, refus d'un angle ou d'un point hors de
 * l'ensemble de f, tangente verticale.
 *
 * La droite est rendue comme une courbe à part entière : le tracé n'a pas de
 * cas particulier — une tangente est une courbe comme une autre, droite.
 */
export function tangentQuestion(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): TangentAnswer {
	if (!func.ast || !Number.isFinite(x0)) return NO_TANGENT;
	const bound = bindParameters(func.ast, bindings);
	if (!bound) return NO_TANGENT;
	const line = tangentLine(bound, x0);
	if (line === null) return NO_TANGENT;

	const answer = askRegistryAnswer(line);
	if (!answer.ok) return { kind: 'refused', message: answer.message };
	const { result } = answer;
	if (result.verticalTangent === true) {
		return { kind: 'vertical', equationLatex: result.answer ?? `x = ${x0}` };
	}
	const contact = result.points?.[0];
	if (contact?.slope === undefined || result.ast === undefined) return NO_TANGENT;
	const y = contact.y.value;
	const slope = contact.slope.value;
	if (!Number.isFinite(y) || !Number.isFinite(slope)) return NO_TANGENT;

	return {
		kind: 'line',
		tangent: {
			x: x0,
			y,
			slope,
			...(contact.slope.exact && { slopeLatex: contact.slope.latex }),
			equationLatex: result.answer ?? '',
			approached: result.approached === true,
			line: {
				...func,
				id: `${func.id}:tangent`,
				// Le membre de droite de y = …, tel que l'a écrit le registre
				ast: result.ast,
				parseError: undefined,
				lineWidth: 1,
				// Tirets, de la couleur de f : à part de f et de sa dérivée (pointillé fin).
				lineStyle: 'dashed',
				showDerivative: false,
				tangentAt: null,
				// La tangente est une droite entière : elle ne garde pas l'ensemble de f.
				restriction: undefined
			}
		}
	};
}

/**
 * Build the tangent to `f` at `x₀` — the drawable case of `tangentQuestion`.
 *
 * @returns The tangent, or undefined where the registry draws none (refusal,
 *   vertical tangent)
 */
export function tangentAt(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): TangentResult | undefined {
	const answer = tangentQuestion(func, x0, bindings);
	return answer.kind === 'line' ? answer.tangent : undefined;
}

/** The area between a curve and the axis, ready to shade and to read. */
export interface IntegralResult {
	readonly from: number;
	readonly to: number;
	/** Signed value: a region below the axis counts negative. */
	readonly value: number;
	/** Exact value, when the registry found an antiderivative. */
	readonly exact: MathNode | undefined;
	/** La valeur exacte en LaTeX (`e - 2`), absente quand elle n'est qu'approchée. */
	readonly exactLatex?: string;
	/** Boundary of the region, in math coordinates, from `from` to `to`. */
	readonly points: readonly { readonly x: number; readonly y: number }[];
}

/** Samples used to draw the shaded boundary. */
const INTEGRAL_SAMPLES = 200;

/** La réponse du registre à `.integrate <f> de a à b` (PR C10b-3), ou `null` (f non lue). */
function integralAnswer(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings
): RegistryAnswer | null {
	if (!func.ast) return null;
	const bound = bindParameters(func.ast, bindings);
	if (!bound) return null;
	const line = integralLine(bound, from, to);
	return line === null ? null : askRegistryAnswer(line);
}

/**
 * Pourquoi `integralUnder` n'a pas d'aire sur `[from ; to]` : le refus du
 * registre (un pôle entre les bornes, une intégrale qui diverge), mot pour mot
 * celui de `.intégrer` (C10b-E1), ou `null` s'il n'en donne pas. E2
 * (2026-11-23) : la carte n'affichait que « aire = — ».
 */
export function integralRefusal(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings = {}
): string | null {
	const answer = integralAnswer(func, from, to, bindings);
	if (answer === null || answer.ok || answer.message === null) return null;
	return /[.!?]$/.test(answer.message) ? answer.message : `${answer.message}.`;
}

/**
 * Compute the signed area between `f` and the axis, over `[from ; to]`.
 *
 * The value is the registry's (`.integrate <f> de a à b`, PR C10b-3) — exact
 * when an antiderivative exists, approximated otherwise, the same as the
 * command a student types. What this adds is the outline to shade, which the
 * integral itself has no reason to know about.
 *
 * @returns The area and its outline, or undefined when it cannot be computed
 */
export function integralUnder(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings = {}
): IntegralResult | undefined {
	if (!func.ast || !Number.isFinite(from) || !Number.isFinite(to) || from === to) return undefined;

	const [lower, upper] = from < to ? [from, to] : [to, from];
	const bound = bindParameters(func.ast, bindings);
	if (!bound) return undefined;

	// L'aire ne dépend que de l'expression et des bornes. Elle est demandée deux
	// fois par rendu — le remplissage et la valeur affichée.
	const cacheKey = `${lower},${upper}`;
	const perExpression = integralCache.get(bound) ?? new Map<string, IntegralResult>();
	const cachedIntegral = perExpression.get(cacheKey);
	if (cachedIntegral) return cachedIntegral;

	const info = buildAnalysisAST(bound);
	if (!info) return undefined;

	const answer = integralAnswer(func, lower, upper, bindings);
	const integral = answer?.ok ? answer.result.integral : undefined;
	if (integral === undefined || !Number.isFinite(integral.value)) return undefined;

	// Outline of the region, sampled left to right. A rank where `f` is not
	// defined breaks the region rather than joining across the gap.
	const points: { x: number; y: number }[] = [];
	const step = (upper - lower) / INTEGRAL_SAMPLES;

	for (let i = 0; i <= INTEGRAL_SAMPLES; i++) {
		const x = lower + i * step;
		const y = info.compiledFn({ x });
		if (Number.isFinite(y)) points.push({ x, y });
	}

	if (points.length < 2) return undefined;

	const area: IntegralResult = {
		from: lower,
		to: upper,
		value: integral.value,
		exact: integral.exact ? integral.node : undefined,
		...(integral.exact && { exactLatex: integral.latex }),
		points
	};

	if (perExpression.size >= MAX_SAMPLES_PER_EXPRESSION) perExpression.clear();
	perExpression.set(cacheKey, area);
	integralCache.set(bound, perExpression);
	return area;
}

/** Areas, keyed by expression then by bounds. */
const integralCache = new WeakMap<MathNode, Map<string, IntegralResult>>();

/**
 * See `y = f(x)` as the parametrised curve `t ↦ (t, f(t))`.
 *
 * That is all it takes to reuse the arc length, curvature and osculating
 * circle of `geometry-core`, which are stated for a parametrised curve and do
 * not care where its closures come from. Nothing of those formulas is rewritten
 * here.
 *
 * @returns The curve seen parametrically, or undefined without a second derivative
 */
export function asParametricCurve(
	func: ExplicitFunction,
	bindings: VariableBindings = {}
): DifferentiableCurve | undefined {
	if (!func.ast) return undefined;

	const bound = bindParameters(func.ast, bindings);
	if (!bound) return undefined;

	const info = buildAnalysisAST(bound);
	if (!info?.derivative || !info.compiledDerivative) return undefined;

	let compiledSecond: CompiledFn;
	try {
		compiledSecond = compile(differentiate(info.derivative, { variable: 'x', simplify: true }));
	} catch {
		return undefined;
	}

	return {
		parameter: 'x',
		compiledX: (vars) => vars.x,
		compiledY: info.compiledFn,
		// x = t, donc x' = 1 et x'' = 0.
		compiledXPrime: () => 1,
		compiledYPrime: info.compiledDerivative,
		compiledXSecond: () => 0,
		compiledYSecond: compiledSecond
	};
}

/**
 * Length of the curve between two abscissas.
 *
 * `computeArcLength` of geometry-core does the integrating; all this adds is
 * seeing `f` as a parametrised curve.
 *
 * @returns The length, or undefined when it cannot be computed
 */
export function arcLengthBetween(
	func: ExplicitFunction,
	from: number,
	to: number,
	bindings: VariableBindings = {}
): number | undefined {
	if (from === to) return undefined;

	const curve = asParametricCurve(func, bindings);
	if (!curve) return undefined;

	const [lower, upper] = from < to ? [from, to] : [to, from];
	const length = computeArcLength(curve, {}, lower, upper);
	return Number.isFinite(length) ? length : undefined;
}

/** Signed curvature of the curve at an abscissa. */
export function curvatureAt(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): number | undefined {
	const curve = asParametricCurve(func, bindings);
	if (!curve) return undefined;

	return computeCurvature(curve, {}, x0) ?? undefined;
}

/**
 * Osculating circle at an abscissa — the circle that best hugs the curve there.
 *
 * Undefined where the curve is straight: a zero curvature has no finite circle,
 * only the tangent.
 */
export function osculatingCircleAt(
	func: ExplicitFunction,
	x0: number,
	bindings: VariableBindings = {}
): OsculatingCircleData | undefined {
	const curve = asParametricCurve(func, bindings);
	if (!curve) return undefined;

	return computeOsculatingCircle(curve, {}, x0) ?? undefined;
}

/**
 * Evaluators, keyed by expression.
 *
 * `createEvaluator` compiles the AST each time it is called, and the four
 * display components call it on every render. The expression rarely changes;
 * the compilation should not be redone because a slider moved.
 */
const evaluatorCache = new WeakMap<MathNode, (x: number) => number | null>();

export function cachedEvaluator(ast: MathNode): (x: number) => number | null {
	const cached = evaluatorCache.get(ast);
	if (cached) return cached;

	const evaluator = createEvaluator(ast);
	evaluatorCache.set(ast, evaluator);
	return evaluator;
}

/**
 * Sampled curves, keyed by expression then by viewport and point count.
 *
 * Moving the tangent's abscissa changes neither the curve of `f`, nor that of
 * `f'`, nor the shaded area — yet each of them was re-sampled, because every
 * render hands the components a fresh object. Returning the same result for
 * the same inputs lets that work be skipped.
 */
const sampledCurveCache = new WeakMap<MathNode, Map<string, SampledCurve>>();

/** Viewports kept per expression before the cache is emptied. */
const MAX_SAMPLES_PER_EXPRESSION = 200;

/**
 * Sample a curve over a viewport, reusing the previous result when nothing
 * that matters has changed.
 *
 * @param ast - Expression, already bound to its parameter values
 * @param viewport - Current bounds
 * @param numPoints - Sample count, which the interaction state may lower
 */
export function sampleCached(ast: MathNode, viewport: Viewport, numPoints: number): SampledCurve {
	const key = `${viewport.xMin},${viewport.xMax},${viewport.yMin},${viewport.yMax}|${numPoints}`;
	const perExpression = sampledCurveCache.get(ast) ?? new Map<string, SampledCurve>();

	const cached = perExpression.get(key);
	if (cached) return cached;

	if (perExpression.size >= MAX_SAMPLES_PER_EXPRESSION) perExpression.clear();

	const sampled = sampleFunction(cachedEvaluator(ast), viewport, numPoints);
	perExpression.set(key, sampled);
	sampledCurveCache.set(ast, perExpression);
	return sampled;
}

/** Substituted expressions, keyed by source AST then by binding values. */
const boundASTCache = new WeakMap<MathNode, Map<string, MathNode>>();
