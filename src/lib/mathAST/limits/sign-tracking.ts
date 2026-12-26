/**
 * Sign Tracking for Limit Values
 *
 * Tracks the sign of values approaching 0 or infinity,
 * which is critical for composition limits.
 *
 * Uses exact arithmetic via normalizeExtended when possible, with fallback
 * to numeric heuristics for transcendental functions.
 *
 * Examples:
 * - 0+ means approaching 0 from above (positive side)
 * - 0- means approaching 0 from below (negative side)
 *
 * @module mathAST/limits/sign-tracking
 */

import type { MathNode } from '../types';
import type { LimitDirection } from './types';
import {
	isDelimiter,
	isDivision,
	isFunction,
	isInfinity,
	isMultiplication,
	isOpposite,
	isSignedZero as isSignedZeroNode,
	isSuperscript
} from '../guards';
import { containsVariable } from '../common/contains-variable';
import { findNodes } from '../transforms';
import { number, positiveInfinity, negativeInfinity, zeroPlus, zeroMinus } from '../factory';
import { evaluateNumeric, literalNumberValue, numericNode } from '../common';
import {
	addExtended,
	subtractExtended,
	multiplyExtended,
	divideExtended,
	lnExtended,
	expExtended,
	sqrtExtended,
	type ExtendedResult,
	type IndeterminateForm
} from '../eval/extended-arithmetic';
import { tryEvaluateLimitExact, resultToNumber } from './exact-evaluation';
import { computeNumericValue } from '../eval/numeric-value';

// =============================================================================
// Types
// =============================================================================

/**
 * Extended limit value with sign tracking.
 * Used to track whether a value approaches 0 from above/below.
 */
export type SignedLimitValue =
	| { readonly type: 'zero-plus' } // Approaching 0 from above (0+)
	| { readonly type: 'zero-minus' } // Approaching 0 from below (0-)
	| { readonly type: 'zero' } // Approaching 0 (sign unknown)
	| { readonly type: 'pos-infinity' } // +infinity
	| { readonly type: 'neg-infinity' } // -infinity
	| { readonly type: 'finite'; readonly value: number } // Finite non-zero value
	| { readonly type: 'unknown' }; // Cannot determine

// =============================================================================
// Sign Classification
// =============================================================================

/**
 * Classify the limit value with sign tracking.
 * This is critical for composition limits where sign matters.
 *
 * Uses exact arithmetic via normalizeExtended when possible, with fallback
 * to numeric heuristics for cases involving transcendental functions.
 *
 * @param expr - Expression to evaluate
 * @param varName - Variable approaching the limit
 * @param approach - Point being approached
 * @param direction - Direction of approach
 */
export function classifyWithSign(
	expr: MathNode,
	varName: string,
	approach: MathNode,
	direction: LimitDirection
): SignedLimitValue {
	const value = classifyOneWay(expr, varName, approach, direction);
	if (direction !== 'both' || isInfinity(approach)) return value;

	// Zéro sans signe en bilatéral (cos²x en π/2, zéro exact) : les deux côtés
	// du même signe le précisent, 1/cos²x → +∞.
	if (value.type === 'zero') {
		const left = classifyOneWay(expr, varName, approach, 'left');
		const right = classifyOneWay(expr, varName, approach, 'right');
		return left.type === right.type && (left.type === 'zero-plus' || left.type === 'zero-minus')
			? left
			: value;
	}
	if (!isSignedInfinity(value)) return value;

	// Infini bilatéral en un point : 1/x « vaut » +∞ par substitution, alors
	// que 0⁻ donne −∞. Les deux côtés connus et différents → pas de limite
	// (1/x·(x+1) en 0 était rendu +∞). Un côté hors domaine (inconnu) ne
	// contredit rien : ln x en 0 reste −∞.
	const left = classifyOneWay(expr, varName, approach, 'left');
	const right = classifyOneWay(expr, varName, approach, 'right');
	// Un seul côté connu suffit à contredire : x·exp(1/x) tend vers 0 à gauche
	if ([left, right].some((side) => side.type !== 'unknown' && side.type !== value.type)) {
		return left.type === right.type ? left : { type: 'unknown' };
	}
	return value;
}

function classifyOneWay(
	expr: MathNode,
	varName: string,
	approach: MathNode,
	direction: LimitDirection
): SignedLimitValue {
	// Une composée ne conclut jamais d'une sous-limite non établie : g sans
	// limite → ln g, eᵍ, √g, c/g, c·g, −g sans limite (bijections monotones
	// de la droite achevée). ln(eˣ(1 + sin x)) était classé +∞ : le
	// logarithme écrase le creux de eˣ(1 + sin x), que l'échantillonnage ne
	// voit plus — alors que la fonction tend vers −∞ à chaque zéro.
	if (isInfinity(approach)) {
		const inner = monotoneArgument(expr, varName);
		if (inner !== null && showsNoLimitAtInfinity(inner, varName, approach.sign === 'positive')) {
			return { type: 'unknown' };
		}
	}

	// Try exact evaluation first
	const exactResult = classifyWithSignExact(expr, varName, approach, direction);
	if (exactResult !== null) {
		return exactResult;
	}

	// Fallback to numeric classification
	return classifyWithSignNumeric(expr, varName, approach, direction);
}

/** Fonctions strictement monotones et continues sur leur domaine. */
const MONOTONE_FUNCTIONS = new Set(['ln', 'log', 'exp', 'sqrt']);

/**
 * L'argument g dont `expr` est une image monotone (ln g, exp g, √g, a^g,
 * c/g, c·g, g·c, −g, (g)), ou null. c : constante non nulle ; a : constante
 * positive différente de 1. |g| n'en est PAS une (non injective).
 */
function monotoneArgument(expr: MathNode, varName: string): MathNode | null {
	const isConstant = (node: MathNode) => !containsVariable(node, varName);
	const isNonZeroConstant = (node: MathNode) => {
		if (!isConstant(node)) return false;
		const value = computeNumericValue(node);
		return value !== null && value !== 0;
	};
	if (isDelimiter(expr) && (expr.semantic ?? 'grouping') === 'grouping') return expr.content;
	if (isOpposite(expr)) return expr.operand;
	if (isFunction(expr) && expr.args.length === 1 && MONOTONE_FUNCTIONS.has(expr.name)) {
		return expr.args[0];
	}
	if (isSuperscript(expr) && isConstant(expr.base) && containsVariable(expr.superscript, varName)) {
		const base = computeNumericValue(expr.base);
		return base !== null && base > 0 && base !== 1 ? expr.superscript : null;
	}
	if (isDivision(expr) && isNonZeroConstant(expr.numerator)) return expr.denominator;
	if (isMultiplication(expr)) {
		if (isNonZeroConstant(expr.left)) return expr.right;
		if (isNonZeroConstant(expr.right)) return expr.left;
	}
	return null;
}

/**
 * Des valeurs de signes opposés parmi les échantillons, sans tendre vers 0
 * (x·sin(1/x) en 0 change de signe mais tend vers 0 : ce n'est pas une
 * oscillation qui empêche la limite).
 */
function changesSign(values: readonly number[]): boolean {
	if (values.every((v) => Math.abs(v) < 1e-3)) return false;
	return values.some((v) => v > 0) && values.some((v) => v < 0);
}

/**
 * Trois valeurs successives d'un même côté se stabilisent-elles ? Une valeur
 * « finie » qui ne se stabilise pas (sin x en +∞, sin(1/x) en 0) n'est pas une
 * limite : x·sin x était rendu −∞ parce que sin(1e10) < 0.
 */
function isSettled(values: readonly number[]): boolean {
	if (values.length < 2) return true;
	const last = values[values.length - 1];
	const previous = values[values.length - 2];
	return Math.abs(last - previous) <= 1e-3 * Math.max(1, Math.abs(last));
}

/**
 * Classify using exact arithmetic via normalizeExtended.
 * Returns null if exact evaluation fails.
 */
function classifyWithSignExact(
	expr: MathNode,
	varName: string,
	approach: MathNode,
	direction: LimitDirection
): SignedLimitValue | null {
	const result = tryEvaluateLimitExact(expr, varName, approach, direction);
	if (!result) {
		return null;
	}

	switch (result.type) {
		case 'infinity':
			return result.sign === 'positive' ? { type: 'pos-infinity' } : { type: 'neg-infinity' };

		case 'signed-zero':
			return result.sign === 'positive' ? { type: 'zero-plus' } : { type: 'zero-minus' };

		case 'normal': {
			const numValue = resultToNumber(result);
			if (numValue === null) {
				// Result contains variables or complex radicals - can't classify
				return null;
			}
			if (numValue === 0) {
				if (direction === 'both') {
					return { type: 'zero' };
				}
				// For directional limits, fall back to numeric to determine sign
				// (e.g., ln(x) → 0⁺ as x → 1⁺)
				return null;
			}
			return { type: 'finite', value: numValue };
		}

		case 'indeterminate':
			// Indeterminate form - cannot classify
			return { type: 'unknown' };
	}
}

/**
 * Classify using numeric heuristics.
 * This is the fallback method when exact evaluation fails.
 */
function classifyWithSignNumeric(
	expr: MathNode,
	varName: string,
	approach: MathNode,
	direction: LimitDirection
): SignedLimitValue {
	// Handle infinity approach
	if (isInfinity(approach)) {
		return classifyAtInfinity(expr, varName, approach.sign === 'positive');
	}

	// Handle finite approach (π/2 : pas un littéral, valeur approchée)
	const approachValue = literalNumberValue(approach) ?? computeNumericValue(approach);
	if (approachValue === null) {
		return { type: 'unknown' };
	}

	return classifyAtFinitePoint(expr, varName, approachValue, direction);
}

/**
 * Classify at a finite point with sign tracking.
 */
function classifyAtFinitePoint(
	expr: MathNode,
	varName: string,
	approachValue: number,
	direction: LimitDirection
): SignedLimitValue {
	// First, check if the expression evaluates at the approach point
	const atApproach = evaluateNumeric(expr, varName, approachValue);

	// If infinity at the approach point AND we're looking at 'both' direction,
	// we can return early. For one-sided limits, we need to evaluate with epsilon
	// to determine the correct sign.
	if (direction === 'both') {
		if (atApproach === Infinity) return { type: 'pos-infinity' };
		if (atApproach === -Infinity) return { type: 'neg-infinity' };
	}

	const isZeroAtApproach =
		atApproach !== null && Number.isFinite(atApproach) && Math.abs(atApproach) < 1e-12;

	// Use multiple epsilon values to detect trend toward 0 or infinity
	const epsilons = [1e-4, 1e-6, 1e-8];

	// Determine test points based on direction
	const testResults: { value: number; epsilon: number; side: 'left' | 'right' }[] = [];

	for (const eps of epsilons) {
		if (direction === 'right' || direction === 'both') {
			const result = evaluateNumeric(expr, varName, approachValue + eps);
			if (result !== null) {
				if (Math.abs(result) === Infinity) {
					return overflowOf(result, expr, varName, approachValue, direction);
				}
				if (Number.isFinite(result))
					testResults.push({ value: result, epsilon: eps, side: 'right' });
			}
		}
		if (direction === 'left' || direction === 'both') {
			const result = evaluateNumeric(expr, varName, approachValue - eps);
			if (result !== null) {
				if (Math.abs(result) === Infinity) {
					return overflowOf(result, expr, varName, approachValue, direction);
				}
				if (Number.isFinite(result))
					testResults.push({ value: result, epsilon: eps, side: 'left' });
			}
		}
	}

	if (testResults.length === 0) {
		return { type: 'unknown' };
	}

	// sin(1/x)/x : |f| grandit mais le signe alterne d'un même côté
	const sideValuesOf = (side: 'left' | 'right') =>
		testResults.filter((r) => r.side === side).map((r) => r.value);
	if (changesSign(sideValuesOf('left')) || changesSign(sideValuesOf('right'))) {
		if (!isZeroAtApproach) return { type: 'unknown' };
	}

	// Check if values are growing toward infinity (values increase as epsilon decreases)
	if (testResults.length >= 2) {
		const firstAbs = Math.abs(testResults[0].value);
		const lastAbs = Math.abs(testResults[testResults.length - 1].value);
		// If the last value is at least 100x larger than the first, it's growing to infinity
		if (lastAbs > firstAbs * 100 && lastAbs > 1e6) {
			const lastValue = testResults[testResults.length - 1].value;
			return lastValue > 0 ? { type: 'pos-infinity' } : { type: 'neg-infinity' };
		}
	}

	// Also check absolute magnitude
	const lastValue = testResults[testResults.length - 1].value;
	if (Math.abs(lastValue) > 1e10) {
		return lastValue > 0 ? { type: 'pos-infinity' } : { type: 'neg-infinity' };
	}

	// Une oscillation n'est ni une limite finie ni une limite nulle : chaque
	// côté doit se stabiliser.
	const settled = isSettled(sideValuesOf('right')) && isSettled(sideValuesOf('left'));
	if (!settled && !isZeroAtApproach) {
		return { type: 'unknown' };
	}

	// Check if values are converging toward 0
	const valuesDecreasingToZero =
		isZeroAtApproach ||
		testResults.every((r) => Math.abs(r.value) < 1e-3) ||
		(testResults.length >= 2 &&
			Math.abs(testResults[testResults.length - 1].value) < Math.abs(testResults[0].value) * 0.1);

	if (valuesDecreasingToZero || Math.abs(lastValue) < 1e-6) {
		// x·sin(1/x) : trois points du même côté de 0 par hasard, alors que le
		// signe change à chaque zéro de sin — 1/(x sin(1/x)) en 0 rendait −∞
		// (V71). Le zéro reste sans signe : son inverse ne conclut pas.
		if (oscillatesUnboundedNear(expr, varName, approachValue, direction)) {
			return { type: 'zero' };
		}
		// Nulle en flottants d'un côté demandé (e^{−1/x}(x − 1) en 0⁺) : le signe se
		// lit au plus près du point où f ne l'est plus
		if (direction !== 'both' && testResults.every((r) => r.value === 0)) {
			const sign = nearestReadableSign(
				expr,
				varName,
				approachValue,
				direction === 'right' ? 1 : -1
			);
			if (sign !== null) return sign > 0 ? { type: 'zero-plus' } : { type: 'zero-minus' };
		}
		// Determine sign based on the sign of values near the approach point
		if (direction === 'right') {
			const rightValues = testResults.filter((r) => r.epsilon > 0).map((r) => r.value);
			if (rightValues.length > 0) {
				return rightValues.every((v) => v >= 0) ? { type: 'zero-plus' } : { type: 'zero-minus' };
			}
		}
		if (direction === 'left') {
			const leftValues = testResults.map((r) => r.value);
			if (leftValues.length > 0) {
				return leftValues.every((v) => v >= 0) ? { type: 'zero-plus' } : { type: 'zero-minus' };
			}
		}
		// For 'both', check if both sides have same sign
		const allPositive = testResults.every((r) => r.value >= 0);
		const allNegative = testResults.every((r) => r.value < 0);
		if (allPositive) return { type: 'zero-plus' };
		if (allNegative) return { type: 'zero-minus' };
		return { type: 'zero' };
	}

	return { type: 'finite', value: lastValue };
}

/**
 * L'argument d'un sin / cos / tan est tenu pour non borné au point quand |u|
 * grandit de plus d'une demi-période entre 10⁻⁶ et 10⁻⁸ du point : 1/x, 1/√x,
 * ln x. sin(10¹⁵x), grand mais borné, décroît en s'approchant.
 */
const UNBOUNDED_GROWTH = Math.PI;
/** Échantillonnage dense, en progression géométrique, sur deux décades. */
const DENSE_SIGN_POINTS = 400;
/**
 * Départs (puissances de 10) des échantillonnages : de 10⁻⁵ à 10⁻³ du point,
 * puis de 10⁻³ à 10⁻¹ et de 10⁻² à 1 quand le premier sort des flottants — e^{−1/x} y vaut 0,
 * et le signe de e^{−1/x} sin(1/x) ne s'y voyait pas (V274).
 */
const DENSE_SIGN_STARTS = [-5, -3, -2];

/**
 * f contient-elle sin u, cos u ou tan u avec |u| → +∞ au point (sin(1/x),
 * sin(ln x) en 0) ET
 * change-t-elle de signe, d'un côté demandé, sur un échantillonnage dense ?
 * Alors son signe n'est pas établi. x(2 + sin(1/x)) garde le sien : 0⁺.
 */
function oscillatesUnboundedNear(
	expr: MathNode,
	varName: string,
	approachValue: number,
	direction: LimitDirection
): boolean {
	const sides = [...(direction === 'left' ? [] : [1]), ...(direction === 'right' ? [] : [-1])];
	const unboundedArgument = findNodes(
		expr,
		(node) =>
			isFunction(node) &&
			(node.name === 'sin' || node.name === 'cos' || node.name === 'tan') &&
			node.args.length === 1 &&
			containsVariable(node.args[0], varName)
	).some(
		(node) =>
			isFunction(node) &&
			sides.some((side) => {
				const near = evaluateNumeric(node.args[0], varName, approachValue + side * 1e-8);
				const far = evaluateNumeric(node.args[0], varName, approachValue + side * 1e-6);
				if (near === null || far === null) return false;
				return Math.abs(near) - Math.abs(far) > UNBOUNDED_GROWTH;
			})
	);
	if (!unboundedArgument) return false;
	return sides.some((side) => {
		for (const start of DENSE_SIGN_STARTS) {
			const values: number[] = [];
			for (let i = 0; i < DENSE_SIGN_POINTS; i++) {
				const offset = 10 ** (start + (2 * i) / (DENSE_SIGN_POINTS - 1));
				const value = evaluateNumeric(expr, varName, approachValue + side * offset);
				if (value !== null && Number.isFinite(value) && value !== 0) values.push(value);
			}
			if (values.some((v) => v > 0) && values.some((v) => v < 0)) return true;
			if (values.length === DENSE_SIGN_POINTS) return false;
		}
		return false;
	});
}

/** Le signe de f au plus près du point où elle n'est pas nulle en flottants, ou null. */
function nearestReadableSign(
	expr: MathNode,
	varName: string,
	approachValue: number,
	side: 1 | -1
): number | null {
	for (let exponent = -8; exponent <= 0; exponent += 0.05) {
		const value = evaluateNumeric(expr, varName, approachValue + side * 10 ** exponent);
		if (value !== null && Number.isFinite(value) && value !== 0) return Math.sign(value);
	}
	return null;
}

/**
 * Un débordement près du point : ±∞, sauf si f y change de signe sans fin —
 * e^{1/x} sin(1/x) déborde en 0⁺ avec le signe, quelconque, de l'échantillon.
 */
function overflowOf(
	value: number,
	expr: MathNode,
	varName: string,
	approachValue: number,
	direction: LimitDirection
): SignedLimitValue {
	if (oscillatesUnboundedNear(expr, varName, approachValue, direction)) return { type: 'unknown' };
	return value > 0 ? { type: 'pos-infinity' } : { type: 'neg-infinity' };
}

/** Pas et nombre de points de la fenêtre : 16 × 0,5 = 8 > 2π. */
const OSCILLATION_STEP = 0.5;
const OSCILLATION_POINTS = 16;

/**
 * Le signe de f change-t-il sur une fenêtre de longueur 8 (> 2π) après chaque
 * point d'échantillonnage ? Trois points isolés peuvent tomber, par hasard,
 * du même côté d'une oscillation (−eˣ·cos 2x) : une période complète, non.
 * Les débordements (±Infinity) comptent avec leur signe.
 */
function oscillatesNear(expr: MathNode, varName: string, testValues: readonly number[]): boolean {
	for (const start of testValues) {
		const direction = Math.sign(start);
		let positiveSeen = false;
		let negativeSeen = false;
		for (let i = 0; i < OSCILLATION_POINTS; i++) {
			const value = evaluateNumeric(expr, varName, start + direction * i * OSCILLATION_STEP);
			if (value === null || Number.isNaN(value)) continue;
			if (value > 0) positiveSeen = true;
			if (value < 0) negativeSeen = true;
			if (positiveSeen && negativeSeen) return true;
		}
	}
	return false;
}

/**
 * f contient-elle sin, cos ou tan de la variable, et change-t-elle de signe
 * sans fin en ±∞ ? Deux jeux de fenêtres : les échantillons ordinaires, et des
 * départs plus proches, là où e^{−x} sin x n'est pas encore nul en flottants
 * (V274 : 1/(e^{−x} sin x) était rendu +∞). Sans fonction trigonométrique, un
 * changement de signe n'est que du bruit d'arrondi.
 */
function trigonometricSignChanges(
	expr: MathNode,
	varName: string,
	testValues: readonly number[]
): boolean {
	const hasTrigonometric =
		findNodes(
			expr,
			(node) =>
				isFunction(node) &&
				(node.name === 'sin' || node.name === 'cos' || node.name === 'tan') &&
				node.args.some((argument) => containsVariable(argument, varName))
		).length > 0;
	if (!hasTrigonometric) return false;
	if (oscillatesNear(expr, varName, testValues)) return true;
	const nearStart = farthestReadableStart(expr, varName, Math.sign(testValues[0]));
	return nearStart !== null && oscillatesNear(expr, varName, [nearStart]);
}

/**
 * Le départ le plus lointain où f est lisible, ni nulle ni débordée, sur toute
 * la fenêtre : seul ce voisinage-là renseigne sur l'infini. x + 200 sin x
 * change de signe vers 100, plus après 200.
 */
function farthestReadableStart(expr: MathNode, varName: string, side: number): number | null {
	for (const start of READABLE_STARTS) {
		const magnitudes = windowMagnitudes(expr, varName, side * start, 0);
		if (magnitudes !== null && magnitudes.some((m) => m > 0)) return side * start;
	}
	return null;
}

/** Fenêtre fine pour les creux : 64 × 0,125 = 8 > 2π. */
const DIP_STEP = 0.125;
const DIP_POINTS = 64;
/** Un point sous 1 % du maximum de |f| de CHAQUE côté : f retombe. */
const DIP_RATIO = 0.01;
/**
 * Départs de la fenêtre quand |f| déborde en 1e6 (eˣ·(1 − sin x)) : le creux
 * ne se mesure pas sur ±Infinity, il se mesure là où f est encore finie.
 */
const OVERFLOW_DIP_STARTS = [100, 300, 600];
/** Les mêmes, du plus lointain au plus proche, et 20 pour e^{−x²}. */
const READABLE_STARTS = [600, 300, 100, 20];
/** Un point au-dessus de 100 × la médiane de |f − L| : f ne converge pas. */
const SPIKE_RATIO = 100;
/** Sous ce seuil (relatif à max(1, |L|)), un écart n'est que de l'arrondi. */
const SPIKE_FLOOR = 1e-12;

/**
 * |f| retombe-t-il près de 0 sur une fenêtre de longueur 8 (> 2π) après un
 * point de départ ? x(1 + sin x) garde son signe (`oscillatesNear` ne voit
 * rien) mais s'annule en −π/2 + 2kπ : trois grandes valeurs ne prouvent pas
 * +∞. Un creux est un point où |f| tombe sous 1 % du maximum atteint AVANT
 * lui ET du maximum atteint APRÈS lui dans la fenêtre : une croissance
 * monotone, même rapide (eˣ, ×3000 sur la fenêtre), n'en a pas. Pas de
 * 0,125 : au pire un zéro double est manqué de 0,0625, et 1 + sin y vaut
 * alors ~0,002 — bien sous le seuil. Les fenêtres où f n'est pas finie
 * partout ne prouvent rien et sont ignorées.
 */
function dipsNear(expr: MathNode, varName: string, starts: readonly number[]): boolean {
	for (const start of starts) {
		const magnitudes = windowMagnitudes(expr, varName, start, 0);
		if (magnitudes !== null && hasDip(magnitudes)) return true;
	}
	return false;
}

/**
 * |f − offset| sur la fenêtre de DIP_POINTS points au pas DIP_STEP partant de
 * `start` (vers l'infini visé), ou null si f n'y est pas finie partout : une
 * telle fenêtre ne prouve rien.
 */
function windowMagnitudes(
	expr: MathNode,
	varName: string,
	start: number,
	offset: number
): number[] | null {
	const direction = Math.sign(start);
	const magnitudes: number[] = [];
	for (let i = 0; i < DIP_POINTS; i++) {
		const value = evaluateNumeric(expr, varName, start + direction * i * DIP_STEP);
		if (value === null || !Number.isFinite(value)) return null;
		magnitudes.push(Math.abs(value - offset));
	}
	return magnitudes;
}

/**
 * |f − L| « pique-t-il » sur une fenêtre de longueur 8 (> 2π) ? Symétrique de
 * `dipsNear` : 1/(x(1 + sin x)) garde son signe et ses trois grands
 * échantillons sont petits, mais |f| explose aux zéros du dénominateur — elle
 * n'a pas de limite, et exp(1/(x(1 + sin x))) était rendu 1. Un pic est un
 * point où |f − L| dépasse SPIKE_RATIO × la médiane de la fenêtre : une
 * convergence monotone (1/x, ×1 sur la fenêtre) ou une oscillation amortie
 * (sin x / x, max/médiane ≈ 1,4) n'en a pas ; un zéro double manqué de
 * 0,0625 donne encore 1/(1 + sin y) ≈ 500 contre une médiane ≈ 1. Une
 * médiane nulle (convergence exacte en flottants) ne prouve rien, et un pic
 * sous SPIKE_FLOOR × max(1, |L|) n'est que du bruit d'arrondi.
 */
function spikesNear(
	expr: MathNode,
	varName: string,
	starts: readonly number[],
	limit: number
): boolean {
	const floor = SPIKE_FLOOR * Math.max(1, Math.abs(limit));
	for (const start of starts) {
		const magnitudes = windowMagnitudes(expr, varName, start, limit);
		if (magnitudes === null) continue;
		const sorted = [...magnitudes].sort((a, b) => a - b);
		const median = sorted[Math.floor(sorted.length / 2)];
		const peak = sorted[sorted.length - 1];
		if (median > 0 && peak > floor && peak > median * SPIKE_RATIO) return true;
	}
	return false;
}

/** Un point sous DIP_RATIO × le maximum de chaque côté. */
function hasDip(magnitudes: readonly number[]): boolean {
	const suffixMax: number[] = Array.from({ length: magnitudes.length }, () => 0);
	for (let i = magnitudes.length - 2; i >= 0; i--) {
		suffixMax[i] = Math.max(suffixMax[i + 1], magnitudes[i + 1]);
	}
	let prefixMax = 0;
	for (let i = 0; i < magnitudes.length; i++) {
		const neighbourMax = Math.min(prefixMax, suffixMax[i]);
		if (magnitudes[i] < neighbourMax * DIP_RATIO) return true;
		prefixMax = Math.max(prefixMax, magnitudes[i]);
	}
	return false;
}

/**
 * Classement en ±∞, avec la RAISON d'un `unknown` : `noLimit` dit que f n'a
 * pas de limite (signe qui alterne, oscillation, creux, pic) — pas seulement
 * que l'échantillonnage ne conclut pas (ln x : 13,8 ; 18,4 ; 23 ne se
 * stabilisent pas, mais rien ne prouve l'absence de limite).
 */
interface InfinityClassification {
	readonly value: SignedLimitValue;
	readonly noLimit: boolean;
}

const UNDECIDED: InfinityClassification = { value: { type: 'unknown' }, noLimit: false };
const NO_LIMIT: InfinityClassification = { value: { type: 'unknown' }, noLimit: true };

function concluded(value: SignedLimitValue): InfinityClassification {
	return { value, noLimit: false };
}

/**
 * Classify at infinity.
 */
function classifyAtInfinity(expr: MathNode, varName: string, positive: boolean): SignedLimitValue {
	return classifyAtInfinityWithEvidence(expr, varName, positive).value;
}

function classifyAtInfinityWithEvidence(
	expr: MathNode,
	varName: string,
	positive: boolean
): InfinityClassification {
	const testValues = positive ? [1e6, 1e8, 1e10] : [-1e6, -1e8, -1e10];
	const results: number[] = [];
	const overflows: number[] = [];

	for (const testVal of testValues) {
		const result = evaluateNumeric(expr, varName, testVal);
		if (result === Infinity || result === -Infinity) {
			overflows.push(result);
		} else if (result !== null && Number.isFinite(result)) {
			results.push(result);
		}
	}

	// Un débordement (e^(1e6) = Infinity) ne prouve qu'une chose : |f| est
	// immense. Son signe peut venir d'un facteur qui oscille — eˣ·sin x était
	// rendu −∞ parce que sin(1e6) < 0. On ne conclut ±∞ que si tous les
	// échantillons ET une fenêtre plus longue qu'une période gardent le signe.
	if (overflows.length > 0) {
		const samples = [...results, ...overflows];
		const sign = Math.sign(overflows[0]);
		if (samples.some((v) => Math.sign(v) !== sign)) return NO_LIMIT;
		if (oscillatesNear(expr, varName, testValues)) return NO_LIMIT;
		if (trigonometricSignChanges(expr, varName, testValues)) return NO_LIMIT;
		const dipStarts = OVERFLOW_DIP_STARTS.map((start) => (positive ? start : -start));
		if (dipsNear(expr, varName, dipStarts)) return NO_LIMIT;
		return concluded(sign > 0 ? { type: 'pos-infinity' } : { type: 'neg-infinity' });
	}

	if (results.length === 0) {
		return UNDECIDED;
	}

	const lastResult = results[results.length - 1];

	// x·sin x : |f| grandit mais le signe alterne — ni +∞ ni −∞
	if (changesSign(results)) {
		return NO_LIMIT;
	}

	// Check if values are growing unboundedly (tending to infinity)
	// If |last| >> |first| and |last| is very large, it's tending to infinity
	if (results.length >= 2) {
		const firstAbs = Math.abs(results[0]);
		const lastAbs = Math.abs(lastResult);

		// If values are growing proportionally with test values, it's tending to infinity
		// e.g., for f(x) = x, results would be [1e6, 1e8, 1e10] - growing by 100x each time
		if (lastAbs > 1e8 && lastAbs > firstAbs * 10) {
			if (oscillatesNear(expr, varName, testValues)) return NO_LIMIT;
			if (dipsNear(expr, varName, testValues)) return NO_LIMIT;
			return concluded(lastResult > 0 ? { type: 'pos-infinity' } : { type: 'neg-infinity' });
		}
	}

	// 1/(x(1 + sin x)) : petite aux trois échantillons, mais |f| explose aux
	// zéros du dénominateur — ni 0, ni limite finie.
	const settledValue = Math.abs(lastResult) < 1e-6 ? 0 : lastResult;
	if (spikesNear(expr, varName, testValues, settledValue)) return NO_LIMIT;

	// Check if approaching zero
	if (Math.abs(lastResult) < 1e-6) {
		// Zéro sans signe : son inverse ne conclut pas
		if (trigonometricSignChanges(expr, varName, testValues)) return concluded({ type: 'zero' });
		// Nulle en flottants (e^{−x}(1 − x)) : le signe se lit là où f ne l'est pas
		if (lastResult === 0) {
			const start = farthestReadableStart(expr, varName, positive ? 1 : -1);
			const readable = start === null ? null : evaluateNumeric(expr, varName, start);
			if (readable !== null && readable < 0) return concluded({ type: 'zero-minus' });
		}
		return concluded(lastResult >= 0 ? { type: 'zero-plus' } : { type: 'zero-minus' });
	}

	// sin x en +∞ : des valeurs bornées qui ne se stabilisent pas. Seule une
	// oscillation prouve l'absence de limite ; ln x non plus ne se stabilise
	// pas, mais tend vers +∞.
	if (!isSettled(results)) {
		return oscillatesNear(expr, varName, testValues) ? NO_LIMIT : UNDECIDED;
	}

	// Otherwise it's a finite limit
	return concluded({ type: 'finite', value: lastResult });
}

/**
 * f n'a-t-elle visiblement PAS de limite en ±∞ ? Preuve positive (signe qui
 * alterne, oscillation, creux, pic), sur f ou sur l'argument dont elle est
 * une image monotone : ln(eˣ(1 + sin x)) ne creuse plus (le logarithme écrase
 * le creux), mais eˣ(1 + sin x), si. Un simple « pas su » (forme
 * indéterminée, croissance lente) n'en est pas une.
 */
export function showsNoLimitAtInfinity(
	expr: MathNode,
	varName: string,
	positive: boolean
): boolean {
	const inner = monotoneArgument(expr, varName);
	if (inner !== null && showsNoLimitAtInfinity(inner, varName, positive)) return true;
	return classifyAtInfinityWithEvidence(expr, varName, positive).noLimit;
}

// =============================================================================
// Sign Propagation Rules
// =============================================================================

/**
 * Get the sign of 1/x when x approaches the given signed value.
 *
 * 1/0+ = +infinity
 * 1/0- = -infinity
 * 1/+infinity = 0+
 * 1/-infinity = 0-
 */
export function reciprocalSign(value: SignedLimitValue): SignedLimitValue {
	switch (value.type) {
		case 'zero-plus':
			return { type: 'pos-infinity' };
		case 'zero-minus':
			return { type: 'neg-infinity' };
		case 'zero':
			return { type: 'unknown' }; // Need one-sided analysis
		case 'pos-infinity':
			return { type: 'zero-plus' };
		case 'neg-infinity':
			return { type: 'zero-minus' };
		case 'finite':
			return { type: 'finite', value: 1 / value.value };
		default:
			return { type: 'unknown' };
	}
}

/**
 * Get the sign of -x when x approaches the given signed value.
 *
 * -0+ = 0-
 * -0- = 0+
 * -(+infinity) = -infinity
 * -(-infinity) = +infinity
 */
export function negateSign(value: SignedLimitValue): SignedLimitValue {
	switch (value.type) {
		case 'zero-plus':
			return { type: 'zero-minus' };
		case 'zero-minus':
			return { type: 'zero-plus' };
		case 'zero':
			return { type: 'zero' };
		case 'pos-infinity':
			return { type: 'neg-infinity' };
		case 'neg-infinity':
			return { type: 'pos-infinity' };
		case 'finite':
			return { type: 'finite', value: -value.value };
		default:
			return { type: 'unknown' };
	}
}

/**
 * Get the sign of x^n when x approaches the given signed value.
 *
 * For even powers: result is always positive (0+ or +infinity)
 * For odd powers: sign is preserved
 * Exposant négatif : xⁿ = 1/x^{|n|} — 0± donne ±∞, ±∞ donne 0± ; en 0 de
 * signe inconnu, un exposant impair n'a pas de limite (côtés opposés).
 */
export function powerSign(value: SignedLimitValue, exponent: number): SignedLimitValue {
	if (exponent < 0) return reciprocalSign(powerSign(value, -exponent));

	const isEven = exponent % 2 === 0;

	if (isEven) {
		// Even powers always produce positive results
		switch (value.type) {
			case 'zero-plus':
			case 'zero-minus':
			case 'zero':
				return { type: 'zero-plus' };
			case 'pos-infinity':
			case 'neg-infinity':
				return { type: 'pos-infinity' };
			case 'finite':
				return { type: 'finite', value: Math.pow(value.value, exponent) };
			default:
				return { type: 'unknown' };
		}
	} else {
		// Odd powers preserve sign
		switch (value.type) {
			case 'zero-plus':
				return { type: 'zero-plus' };
			case 'zero-minus':
				return { type: 'zero-minus' };
			case 'zero':
				return { type: 'zero' };
			case 'pos-infinity':
				return { type: 'pos-infinity' };
			case 'neg-infinity':
				return { type: 'neg-infinity' };
			case 'finite':
				return { type: 'finite', value: Math.pow(value.value, exponent) };
			default:
				return { type: 'unknown' };
		}
	}
}

/**
 * Get the sign of ln(x) when x approaches the given signed value.
 * Delegates to extended-arithmetic module.
 */
export function lnSign(value: SignedLimitValue): SignedLimitValue {
	if (value.type === 'unknown') return { type: 'unknown' };

	const node = signedValueToMathNode(value);
	if (!node) return { type: 'unknown' };

	const result = lnExtended(node);
	if (result.type === 'indeterminate') return { type: 'unknown' };
	return mathNodeToSignedValue(result.value);
}

/**
 * Get the sign of exp(x) when x approaches the given signed value.
 * Delegates to extended-arithmetic module.
 */
export function expSign(value: SignedLimitValue): SignedLimitValue {
	if (value.type === 'unknown') return { type: 'unknown' };

	const node = signedValueToMathNode(value);
	if (!node) return { type: 'unknown' };

	const result = expExtended(node);
	if (result.type === 'indeterminate') return { type: 'unknown' };
	return mathNodeToSignedValue(result.value);
}

/**
 * Get the sign of sqrt(x) when x approaches the given signed value.
 * Delegates to extended-arithmetic module.
 */
export function sqrtSign(value: SignedLimitValue): SignedLimitValue {
	if (value.type === 'unknown') return { type: 'unknown' };

	const node = signedValueToMathNode(value);
	if (!node) return { type: 'unknown' };

	const result = sqrtExtended(node);
	if (result.type === 'indeterminate') return { type: 'unknown' };
	return mathNodeToSignedValue(result.value);
}

// =============================================================================
// Binary Operations (Infinity Algebra)
// =============================================================================

/**
 * Result of a binary operation that may be indeterminate.
 */
export type BinaryOpResult =
	| SignedLimitValue
	| { readonly type: 'indeterminate'; readonly form: '∞-∞' | '0·∞' | '∞/∞' | '0/0' };

/**
 * Check if a binary operation result is indeterminate.
 */
export function isIndeterminate(
	result: BinaryOpResult
): result is { readonly type: 'indeterminate'; readonly form: '∞-∞' | '0·∞' | '∞/∞' | '0/0' } {
	return result.type === 'indeterminate';
}

/**
 * Add two signed limit values.
 * Delegates to extended-arithmetic module.
 */
export function addSigns(a: SignedLimitValue, b: SignedLimitValue): BinaryOpResult {
	if (a.type === 'unknown' || b.type === 'unknown') {
		return { type: 'unknown' };
	}

	const aNode = signedValueToMathNode(a);
	const bNode = signedValueToMathNode(b);
	if (!aNode || !bNode) return { type: 'unknown' };

	return extendedResultToBinaryOp(addExtended(aNode, bNode));
}

/**
 * Subtract two signed limit values (a - b).
 * Delegates to extended-arithmetic module.
 */
export function subtractSigns(a: SignedLimitValue, b: SignedLimitValue): BinaryOpResult {
	if (a.type === 'unknown' || b.type === 'unknown') {
		return { type: 'unknown' };
	}

	const aNode = signedValueToMathNode(a);
	const bNode = signedValueToMathNode(b);
	if (!aNode || !bNode) return { type: 'unknown' };

	return extendedResultToBinaryOp(subtractExtended(aNode, bNode));
}

/**
 * Multiply two signed limit values.
 * Delegates to extended-arithmetic module.
 */
export function multiplySigns(a: SignedLimitValue, b: SignedLimitValue): BinaryOpResult {
	if (a.type === 'unknown' || b.type === 'unknown') {
		return { type: 'unknown' };
	}

	const aNode = signedValueToMathNode(a);
	const bNode = signedValueToMathNode(b);
	if (!aNode || !bNode) return { type: 'unknown' };

	return extendedResultToBinaryOp(multiplyExtended(aNode, bNode));
}

/**
 * Divide two signed limit values (a / b).
 * Delegates to extended-arithmetic module.
 */
export function divideSigns(a: SignedLimitValue, b: SignedLimitValue): BinaryOpResult {
	if (a.type === 'unknown' || b.type === 'unknown') {
		return { type: 'unknown' };
	}

	const aNode = signedValueToMathNode(a);
	const bNode = signedValueToMathNode(b);
	if (!aNode || !bNode) return { type: 'unknown' };

	return extendedResultToBinaryOp(divideExtended(aNode, bNode));
}

/**
 * Convert a SignedLimitValue to a MathNode.
 * Uses SignedZeroNode for signed zeros, preserving sign information.
 */
export function signedValueToMathNode(value: SignedLimitValue): MathNode | null {
	switch (value.type) {
		case 'pos-infinity':
			return positiveInfinity();
		case 'neg-infinity':
			return negativeInfinity();
		case 'finite':
			// numericNode wraps negative values in opposite(...) (canonical form).
			return numericNode(value.value);
		case 'zero-plus':
			return zeroPlus();
		case 'zero-minus':
			return zeroMinus();
		case 'zero':
			return number('0');
		default:
			return null;
	}
}

/**
 * Convert a MathNode to a SignedLimitValue.
 */
export function mathNodeToSignedValue(node: MathNode): SignedLimitValue {
	// literalNumberValue accepts both number('N') and opposite(number('N')) (canonical for negatives).
	const val = literalNumberValue(node);
	if (val !== null) {
		if (val === 0) return { type: 'zero' };
		if (Number.isFinite(val)) return { type: 'finite', value: val };
		return { type: 'unknown' };
	}
	if (isInfinity(node)) {
		return node.sign === 'positive' ? { type: 'pos-infinity' } : { type: 'neg-infinity' };
	}
	if (isSignedZeroNode(node)) {
		return node.sign === 'positive' ? { type: 'zero-plus' } : { type: 'zero-minus' };
	}
	return { type: 'unknown' };
}

/**
 * Convert ExtendedResult to BinaryOpResult.
 */
function extendedResultToBinaryOp(result: ExtendedResult): BinaryOpResult {
	if (result.type === 'indeterminate') {
		// Map indeterminate forms
		const form = result.form as IndeterminateForm;
		if (form === '0/0' || form === '∞/∞' || form === '0·∞' || form === '∞-∞') {
			return { type: 'indeterminate', form };
		}
		// For power-related forms, return unknown
		return { type: 'unknown' };
	}
	return mathNodeToSignedValue(result.value);
}

/**
 * Convert a SignedLimitValue to a MathNode for final output.
 * Unlike signedValueToMathNode, this converts signed zeros to regular numbers
 * since the final limit result should be a NumberNode, not a SignedZeroNode.
 */
export function signedValueToInfinity(value: SignedLimitValue): MathNode | null {
	switch (value.type) {
		case 'pos-infinity':
			return positiveInfinity();
		case 'neg-infinity':
			return negativeInfinity();
		case 'finite':
			// numericNode wraps negative values in opposite(...) (canonical form).
			return numericNode(value.value);
		case 'zero':
		case 'zero-plus':
		case 'zero-minus':
			return number('0'); // Convert to regular number for final output
		default:
			return null;
	}
}

/**
 * Check if a signed value represents infinity (positive or negative).
 */
export function isSignedInfinity(value: SignedLimitValue): boolean {
	return value.type === 'pos-infinity' || value.type === 'neg-infinity';
}

/**
 * Check if a signed value represents zero (any sign).
 */
export function isSignedZero(value: SignedLimitValue): boolean {
	return value.type === 'zero' || value.type === 'zero-plus' || value.type === 'zero-minus';
}
