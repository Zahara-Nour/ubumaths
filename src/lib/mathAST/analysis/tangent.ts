/**
 * La tangente à une courbe en un point (PR C10b-3 du chantier
 * `registre-reference`) : le calcul que la commande `.tangent` (`.tangente`) lit.
 *
 * - **Exacte** quand la dérivée se calcule : y = f'(a)(x − a) + f(a) réduite,
 *   pente et ordonnée à l'origine exactes (`sin(x²)` en 2 : 4cos(4)) ; |u| et
 *   ⌊u⌋ compris hors de leurs points anguleux ou de saut, par leur formule
 *   près de a (`derivativeAt`, V208 : |x| en −3 → y = −x).
 * - **Approchée** quand elle ne se calcule pas (`x|x|` en 0) : pentes
 *   à gauche et à droite mesurées (différences finies d'ordre 2, pas décroissant) ;
 *   égales → tangente approchée, différentes → un angle (Q-C10b3-1 (a)).
 * - **Verticale** quand la pente tend vers ±∞ (√x, ∛x en 0, Q-C10b3-2 (a)).
 * - Refus : f non définie en a, f discontinue en a.
 *
 * Une dérivée exacte finie en a répond, même près d'un bord (√x en 10⁻⁷) ;
 * seul un angle net (pentes mesurées à gauche et à droite différentes) la
 * récuse : une formule de dérivée finie en un point anguleux ne fait pas une
 * tangente. Les pas de mesure sont relatifs à max(1, |a|).
 *
 * @module mathAST/analysis/tangent
 */

import type { MathNode } from '../types';
import { add, divide, multiply, subtract, variable as variableNode } from '../factory';
import { differentiate } from '../differentiation/differentiate';
import { derivativeAt, hasLocalFunctions } from '../differentiation/local-formula';
import { compile } from '../eval/compile';
import { evaluate } from '../eval/evaluate';
import { substitute } from '../eval/substitute';
import { exactValueToShow } from '../eval/exact-value';
import { computeNumericValue } from '../eval/numeric-value';
import { tidy } from '../tidy';
import { flattenSumShallow } from '../flatten';

// =============================================================================
// Types
// =============================================================================

/** Une valeur : son flottant, et son écriture exacte quand elle est connue. */
export interface TangentValue {
	readonly value: number;
	/** L'écriture exacte à afficher (`exactValueToShow`) ; absente : approchée seulement. */
	readonly exact?: MathNode;
}

/** Ce que rend `tangentAt`. */
export type TangentStudy =
	| {
			/** Une tangente y = m x + p. */
			readonly kind: 'line';
			/** `true` : pente et ordonnée à l'origine exactes ; `false` : mesurées. */
			readonly exact: boolean;
			readonly x: TangentValue;
			readonly y: TangentValue;
			readonly slope: TangentValue;
			readonly intercept: TangentValue;
	  }
	| {
			/** Une tangente verticale x = a. */
			readonly kind: 'vertical';
			readonly x: TangentValue;
			readonly y: TangentValue;
	  }
	| { readonly kind: 'undefined' }
	| { readonly kind: 'discontinuous' }
	| {
			/** Un angle : deux demi-tangentes de pentes différentes. */
			readonly kind: 'corner';
			readonly left: number;
			readonly right: number;
	  }
	| { readonly kind: 'unknown' };

/** Ce qu'un côté de a dit de la courbe. */
type Side =
	| { readonly status: 'missing' }
	| { readonly status: 'jump' }
	| { readonly status: 'infinite' }
	| { readonly status: 'slope'; readonly value: number }
	| { readonly status: 'unknown' };

// =============================================================================
// Constantes
// =============================================================================

/**
 * Les pas des pentes mesurées : 10⁻² à 10⁻⁹, multipliés par max(1, |a|) — un
 * pas absolu se perd dans l'arrondi de a + h quand a est grand (|x| en 10⁸) ;
 * les plus petits servent quand a est près d'un angle (|x| en 10⁻⁷).
 */
const SLOPE_STEPS = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9] as const;

/**
 * Les pas du contrôle de continuité : 10⁻⁶, 10⁻¹⁰ et 10⁻¹⁴ (× max(1, |a|)) ;
 * le troisième sépare un saut (écart constant) d'une continuité lente
 * (x^(1/20) en 0 : écart qui fond, mais lentement).
 */
const CONTINUITY_STEPS = { far: 1e-6, near: 1e-10, nearest: 1e-14 } as const;

/** Une pente mesurée est stable quand deux pas successifs s'accordent à ce près (relatif). */
const SLOPE_STABILITY = 1e-6;

/** Deux pentes (mesurée et exacte, ou gauche et droite) égales à ce près (relatif). */
const SLOPE_AGREEMENT = 1e-4;

/**
 * Une pente qui croît à chaque pas et dépasse ce seuil au plus petit tend vers
 * l'infini (∛(x²) en 0 : 260 au pas 10⁻⁷, ×2,15 à chaque pas).
 */
const INFINITE_SLOPE = 10;

// =============================================================================
// Fonctions
// =============================================================================

/** f compilée, qui rend NaN au lieu de lever. */
function numericFunction(expression: MathNode, variable: string): (x: number) => number {
	try {
		const compiled = compile(expression);
		return (x) => {
			try {
				return compiled({ [variable]: x });
			} catch {
				return Number.NaN;
			}
		};
	} catch {
		return () => Number.NaN;
	}
}

/** La valeur exacte de `expression` en `at`, à afficher ; `null` sans valeur réelle finie. */
function exactAt(expression: MathNode, variable: string, at: MathNode): MathNode | null {
	return exactValue(substitute(expression, { [variable]: at }));
}

/** La valeur exacte d'une expression sans inconnue, à afficher, ou `null`. */
function exactValue(node: MathNode): MathNode | null {
	try {
		const result = evaluate(node, { mode: 'exact' });
		if (result.status !== 'value') return null;
		const shown = exactValueToShow(result.node, { source: node });
		const value = computeNumericValue(shown);
		return value !== null && Number.isFinite(value) ? shown : null;
	} catch {
		return null;
	}
}

/** Le plus grand écart relatif admis entre deux pentes. */
function agree(a: number, b: number, tolerance: number): boolean {
	return Math.abs(a - b) <= tolerance * Math.max(1, Math.abs(a), Math.abs(b));
}

/**
 * Ce que fait la courbe d'un côté de a (`direction` : −1 à gauche, 1 à droite) :
 * absente, en saut, de pente infinie, de pente mesurée, ou indécise.
 */
function sideOf(f: (x: number) => number, a: number, fa: number, direction: -1 | 1): Side {
	// Les pas, relatifs à a : max(1, |a|)
	const scale = Math.max(1, Math.abs(a));
	// Continuité : l'écart à f(a) doit fondre quand on s'approche de a
	const far = f(a + direction * scale * CONTINUITY_STEPS.far);
	const near = f(a + direction * scale * CONTINUITY_STEPS.near);
	if (!Number.isFinite(far) || !Number.isFinite(near)) return { status: 'missing' };
	const gapFar = Math.abs(far - fa);
	const gapNear = Math.abs(near - fa);
	const tolerance = 1e-3 * Math.max(1, Math.abs(fa));
	if (gapNear > tolerance && gapNear > 0.5 * gapFar) {
		// Un écart qui fond encore plus près : continue, mais trop lentement pour
		// conclure (x^(1/20) en 0) — indécis, jamais « pas continue »
		const nearest = f(a + direction * scale * CONTINUITY_STEPS.nearest);
		const gapNearest = Math.abs(nearest - fa);
		const melting =
			Number.isFinite(nearest) && gapNearest < 0.9 * gapNear && gapNear < 0.9 * gapFar;
		return melting ? { status: 'unknown' } : { status: 'jump' };
	}

	// Pentes d'ordre 2 du côté choisi : (−3 f(a) + 4 f(a + sh) − f(a + 2sh)) / (2sh)
	const estimates: number[] = [];
	for (const h of SLOPE_STEPS) {
		const step = direction * scale * h;
		const estimate = (-3 * fa + 4 * f(a + step) - f(a + 2 * step)) / (2 * step);
		if (!Number.isFinite(estimate)) return { status: 'unknown' };
		estimates.push(estimate);
	}
	const [earlier, before, last] = estimates.slice(-3).map(Math.abs);
	if (last > INFINITE_SLOPE && last > before && before > earlier && last > 3 * earlier) {
		return { status: 'infinite' };
	}
	// L'estimation la plus stable : deux pas successifs qui s'accordent le mieux
	let best = -1;
	let bestGap = Number.POSITIVE_INFINITY;
	for (let index = 0; index < estimates.length - 1; index++) {
		const gap = Math.abs(estimates[index] - estimates[index + 1]);
		if (gap < bestGap) {
			bestGap = gap;
			best = index;
		}
	}
	const value = estimates[best + 1];
	if (bestGap > SLOPE_STABILITY * Math.max(1, Math.abs(value))) return { status: 'unknown' };
	return { status: 'slope', value };
}

/**
 * Un terme écrit avec un moins devant, sans ce moins (`-3` → `3`,
 * `-5cos(5)` → `5cos(5)`, `-x/2` → `x/2`), ou `null` s'il n'en a pas.
 */
function withoutLeadingMinus(node: MathNode): MathNode | null {
	if (node.type === 'opposite') return node.operand;
	if (node.type === 'multiplication') {
		const left = withoutLeadingMinus(node.left);
		return left === null ? null : multiply(left, node.right, node.displayStyle);
	}
	if (node.type === 'division') {
		const numerator = withoutLeadingMinus(node.numerator);
		return numerator === null ? null : divide(numerator, node.denominator, node.displayStyle);
	}
	return null;
}

/**
 * La droite y = m x + p, réduite et dans cet ordre (`-2x`, `x - 2`,
 * `-x/4 + 1`, `4cos(4)x + sin(4) - 8cos(4)`) : `tidy` mettrait le terme
 * positif devant (`1 - x/4`), chaque terme est donc mis au propre seul. Les
 * termes de p suivent m x avec leur signe écrit : `x/2 + ln(2) - 1`,
 * `2x - 1 - ln(2)`, jamais `x/2 - (-(ln(2) - 1))` (revue de la PR).
 */
export function tangentLine(slope: MathNode, intercept: MathNode, variable: string): MathNode {
	const slopeValue = computeNumericValue(slope);
	const interceptValue = computeNumericValue(intercept);
	const term = tidy(multiply(slope, variableNode(variable), 'implicit'));
	if (slopeValue === 0) return tidy(intercept);
	if (interceptValue === 0) return term;
	let line = term;
	for (const { sign, term: written } of flattenSumShallow(tidy(intercept))) {
		const positive = withoutLeadingMinus(written);
		const minus = (sign === '-') !== (positive !== null);
		const magnitude = positive ?? written;
		line = minus ? subtract(line, magnitude) : add(line, magnitude);
	}
	return line;
}

/**
 * La tangente à la courbe de `expression` (en `variable`) au point d'abscisse
 * `at` (un nombre exact : `1`, `1/3`, `-1`).
 */
export function tangentAt(expression: MathNode, variable: string, at: MathNode): TangentStudy {
	const a = computeNumericValue(at);
	if (a === null || !Number.isFinite(a)) return { kind: 'unknown' };
	const f = numericFunction(expression, variable);
	const fa = f(a);
	if (!Number.isFinite(fa)) return { kind: 'undefined' };

	const left = sideOf(f, a, fa, -1);
	const right = sideOf(f, a, fa, 1);
	const sides = [left, right].filter((side) => side.status !== 'missing');
	if (sides.length === 0) return { kind: 'undefined' };
	if (sides.some((side) => side.status === 'jump')) return { kind: 'discontinuous' };

	const xExact = exactValueToShow(at);
	const yExact = exactAt(expression, variable, at);
	const x: TangentValue = { value: a, exact: xExact };
	const y: TangentValue = yExact === null ? { value: fa } : { value: fa, exact: yExact };

	// La pente exacte, si la dérivée se calcule et est finie en a : c'est elle qui
	// répond (√x en 10⁻⁷ : 1581, jamais « verticale » sur la foi des mesures).
	// Seul un angle net la récuse : pentes mesurées à gauche et à droite qui
	// diffèrent (une formule de dérivée finie en un point anguleux). Sauf si
	// `derivativeAt` a comparé les deux côtés (|u|, ⌊u⌋) : sa pente fait foi
	// (|x − 10⁻¹⁰| en 0 : −1, les mesures y voyaient un angle)
	const exact = exactSlope(expression, variable, at);
	if (exact !== null && yExact !== null) {
		const corner =
			!exact.sidesCompared &&
			left.status === 'slope' &&
			right.status === 'slope' &&
			!agree(left.value, right.value, SLOPE_AGREEMENT);
		// p = f(a) − f'(a)·a, exacte
		const intercept = !corner
			? exactValue(subtract(yExact, multiply(exact.node, xExact, 'implicit')))
			: null;
		if (intercept !== null) {
			return {
				kind: 'line',
				exact: true,
				x,
				y,
				slope: { value: exact.value, exact: exact.node },
				intercept: {
					value: computeNumericValue(intercept) ?? fa - exact.value * a,
					exact: intercept
				}
			};
		}
	}

	// Les pentes mesurées décident
	if (sides.every((side) => side.status === 'infinite')) return { kind: 'vertical', x, y };
	const slopes = sides.flatMap((side) => (side.status === 'slope' ? [side.value] : []));
	if (slopes.length !== sides.length) return { kind: 'unknown' };
	if (slopes.length === 2 && !agree(slopes[0], slopes[1], SLOPE_AGREEMENT)) {
		return { kind: 'corner', left: slopes[0], right: slopes[1] };
	}
	const slope = slopes.reduce((sum, value) => sum + value, 0) / slopes.length;
	return {
		kind: 'line',
		exact: false,
		x,
		y,
		slope: { value: slope },
		intercept: { value: fa - slope * a }
	};
}

/** f'(a) exacte (écriture à afficher) et sa valeur, ou `null` (dérivée non calculable). */
function exactSlope(
	expression: MathNode,
	variable: string,
	at: MathNode
): { node: MathNode; value: number; sidesCompared: boolean } | null {
	let derivative: MathNode;
	try {
		// |u| et ⌊u⌋ près de a : u ou −u, une constante (V208) — la pente est
		// exacte hors du point anguleux ; en ce point, le repli mesuré répond
		derivative = derivativeAt(expression, variable, at, (formula) =>
			differentiate(formula, { variable, simplify: true })
		);
	} catch {
		return null;
	}
	const node = exactAt(derivative, variable, at);
	if (node === null) return null;
	const value = computeNumericValue(node);
	return value === null || !Number.isFinite(value)
		? null
		: { node, value, sidesCompared: hasLocalFunctions(expression) };
}
