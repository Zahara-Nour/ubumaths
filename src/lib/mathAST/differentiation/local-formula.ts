/**
 * La formule d'une expression là où le signe de ce qu'elle contient est connu
 * (écarts V151, V204, V208, décisions de David du 2026-12-07).
 *
 * Le moteur refuse de dériver |u| et ⌊u⌋ (`differentiate`) : ils ne sont pas
 * dérivables partout. Mais près d'un point où u a un signe strict, |u| vaut u
 * ou −u ; près d'un point où u n'est pas entier, ⌊u⌋ vaut un entier fixe. La
 * formule locale se dérive alors comme les autres :
 *
 * - **en un point** (`derivativeAt`) : le nombre dérivé `g'(3)` de
 *   g(x) = |x − 2|, la pente de `.tangente abs(x) en -3` ;
 * - **sur un ensemble** (`formulaUnderSigns`) : `avec x > 0`, l'hypothèse de
 *   `.simplifier` et `.dériver` — √(u²) vaut |u|, puis |u| vaut u ou −u si le
 *   signe de u est le même sur tout l'ensemble.
 *
 * Au point où u s'annule (|u|) ou devient entier (⌊u⌋), les deux côtés
 * décident : `x|x|` en 0 a pour nombre dérivé 0 ; |x| en 0 n'en a pas, et
 * `derivativeAt` lève `NotDifferentiableAt`, dont le message dit la raison.
 *
 * @module mathAST/differentiation/local-formula
 */

import type { FunctionNode, MathNode } from '../types';
import type { Domain } from '../domain/types';
import { delimiter, opposite, subtract } from '../factory';
import { isNumber, isSuperscript } from '../guards';
import { numericNode } from '../common/numeric';
import { computeNumericValue } from '../eval/numeric-value';
import { evaluate, exactRationalOrNull } from '../eval/evaluate';
import { getVariables, substitute } from '../eval/substitute';
import { transformAST } from '../visitor';
import { toCustom } from '../custom-generator';
import { analyzeSign } from '../sign';
import { computeDomain } from '../domain/compute';
import { intersect, isEmpty } from '../domain/algebra';
import { DifferentiationError } from './types';
import { differentiate } from './differentiate';

// =============================================================================
// Types
// =============================================================================

/** Le signe de u sur tout l'ensemble regardé, ou `null` s'il change ou ne se sait pas. */
type KnownSign = 'nonnegative' | 'nonpositive';

/** Le point d'un nombre dérivé, et son écriture pour l'élève. */
interface Point {
	readonly variable: string;
	readonly at: MathNode;
	readonly shown: string;
}

/**
 * Le point demandé est un point où la fonction n'est pas dérivable : |u| là où
 * u s'annule, ⌊u⌋ là où u est entier. `studentMessage` : la raison, en français.
 */
export class NotDifferentiableAt extends DifferentiationError {
	constructor(studentMessage: string) {
		super('Not differentiable at this point', 'function', undefined, studentMessage);
		this.name = 'NotDifferentiableAt';
	}
}

// =============================================================================
// Constantes
// =============================================================================

/** Les fonctions que la formule locale remplace. */
const LOCAL_FUNCTIONS: ReadonlySet<string> = new Set(['abs', 'floor', 'ceil']);

/**
 * Une valeur qui n'est pas rationnelle (π, √2) se lit en flottant : à ce près
 * d'un entier (ou de 0), on ne décide pas.
 */
const FLOAT_GUARD = 1e-9;

/** Les dérivées de u essayées pour son signe d'un côté d'un zéro. */
const MAX_ORDER = 6;

// =============================================================================
// Fonctions
// =============================================================================

/** L'expression contient-elle |u|, ⌊u⌋ ou ⌈u⌉ ? */
export function hasLocalFunctions(node: MathNode): boolean {
	let found = false;
	transformAST(node, {
		enterFunction(current) {
			if (isLocalFunction(current)) found = true;
		}
	});
	return found;
}

/**
 * Le nombre dérivé de `expression` en `variable = at` (un nombre exact : `3`,
 * `1/2`) quand elle contient |u|, ⌊u⌋ ou ⌈u⌉ : `derive` (la dérivation de
 * l'appelant, à l'ordre `order`) appliquée à sa formule près de `at`.
 *
 * - u(a) ≠ 0 : |u| → u ou −u, ⌊u⌋ → sa valeur ; une seule formule, rendue
 *   dérivée (à évaluer en `at` par l'appelant).
 * - u(a) = 0 : la formule à gauche et la formule à droite (le signe de u de
 *   chaque côté : sa première dérivée non nulle en a), dérivées et évaluées
 *   en a. Égales et finies : leur valeur ; différentes : vrai point anguleux.
 * - ⌊u⌋ en un u(a) entier : constant des deux côtés (u ≥ n autour de a), ou
 *   saut — le refus.
 *
 * Tout se décide sur des valeurs EXACTES (rationnels) ; un flottant ne sert
 * que loin d'un entier. Sans le savoir sûrement : `DifferentiationError` sans
 * phrase pour l'élève (le refus neutre de l'appelant), jamais une affirmation
 * fausse.
 *
 * @throws NotDifferentiableAt au vrai point anguleux (ordre 1) ou au saut
 */
export function derivativeAt(
	expression: MathNode,
	variable: string,
	at: MathNode,
	derive: (formula: MathNode) => MathNode,
	order = 1
): MathNode {
	if (!hasLocalFunctions(expression)) return derive(expression);
	const point: Point = { variable, at, shown: pointShown(at) };
	const left = formulaOnSide(expression, point, -1);
	const right = formulaOnSide(expression, point, 1);
	if (toCustom(left) === toCustom(right)) return derive(left);
	const leftValue = valueAt(derive(left), point);
	const rightValue = valueAt(derive(right), point);
	if (leftValue === null || rightValue === null) throw unknown();
	if (sameValue(leftValue.value, rightValue.value)) return leftValue.node;
	if (order !== 1) throw unknown();
	throw new NotDifferentiableAt(
		`la valeur absolue n'est pas dérivable en ${point.shown} : |u| y vaut u d'un côté, −u de l'autre.`
	);
}

/** La formule de l'expression juste à gauche (−1) ou à droite (1) du point. */
function formulaOnSide(expression: MathNode, point: Point, side: -1 | 1): MathNode {
	return transformAST(expression, {
		leaveFunction(node) {
			if (!isLocalFunction(node)) return undefined;
			const [u] = node.args;
			if (node.name === 'abs') {
				const sign = signAt(u, point) ?? sideSign(u, point, side);
				return sign > 0 ? u : negated(u);
			}
			return stepValue(node.name === 'floor' ? 'floor' : 'ceil', u, point);
		}
	});
}

/** ⌊u⌋ ou ⌈u⌉ près du point : sa valeur, constante, ou le refus du saut. */
function stepValue(name: 'floor' | 'ceil', u: MathNode, point: Point): MathNode {
	const exact = exactRationalOrNull(atPoint(u, point));
	if (exact === null) {
		const value = computeNumericValue(atPoint(u, point));
		if (value === null || Math.abs(value - Math.round(value)) <= FLOAT_GUARD) throw unknown();
		return numericNode(name === 'floor' ? Math.floor(value) : Math.ceil(value));
	}
	const { n, d } = exact;
	if (n % d !== 0n) {
		const below = n / d - (n % d < 0n ? 1n : 0n);
		return numericNode((name === 'floor' ? below : below + 1n).toString());
	}
	// u(a) = k entier : ⌊u⌋ vaut k autour de a si u ≥ k des deux côtés (⌈u⌉ : u ≤ k)
	const shifted = subtract(u, numericNode((n / d).toString()));
	const above = name === 'floor' ? 1 : -1;
	if (sideSign(shifted, point, -1) === above && sideSign(shifted, point, 1) === above) {
		return numericNode((n / d).toString());
	}
	const what = name === 'floor' ? 'la partie entière' : 'la partie entière supérieure';
	throw new NotDifferentiableAt(`${what} n'est pas dérivable en ${point.shown} : elle y saute.`);
}

/** Le signe de u au point, exact ; `null` s'il y est nul ; levée si on ne sait pas. */
function signAt(u: MathNode, point: Point): 1 | -1 | null {
	const sign = exactSign(atPoint(u, point));
	if (sign === undefined) throw unknown();
	return sign === 0 ? null : sign;
}

/**
 * Le signe de u juste d'un côté du point, u nul au point : celui de sa
 * première dérivée non nulle en a (k-ième), changé à gauche si k est impair.
 */
function sideSign(u: MathNode, point: Point, side: -1 | 1): 1 | -1 {
	let current = u;
	for (let k = 1; k <= MAX_ORDER; k++) {
		current = differentiate(current, { variable: point.variable, simplify: true });
		const sign = exactSign(atPoint(current, point));
		if (sign === undefined) break;
		if (sign !== 0) return side === -1 && k % 2 === 1 ? (-sign as 1 | -1) : sign;
	}
	throw unknown();
}

/** Le signe d'une valeur sans inconnue : exact si rationnelle ; `undefined` si incertain. */
function exactSign(node: MathNode): 1 | -1 | 0 | undefined {
	const exact = exactRationalOrNull(node);
	if (exact !== null) return exact.n === 0n ? 0 : exact.n > 0n === exact.d > 0n ? 1 : -1;
	const value = computeNumericValue(node);
	if (value === null || Math.abs(value) <= FLOAT_GUARD) return undefined;
	return value > 0 ? 1 : -1;
}

/** La valeur exacte d'une expression au point, et son flottant ; `null` sans valeur finie. */
function valueAt(node: MathNode, point: Point): { node: MathNode; value: number } | null {
	try {
		const result = evaluate(atPoint(node, point), { mode: 'exact' });
		if (result.status !== 'value') return null;
		const value = computeNumericValue(result.node);
		return value === null || !Number.isFinite(value) ? null : { node: result.node, value };
	} catch {
		return null;
	}
}

/** Deux nombres dérivés égaux (valeurs venues d'écritures exactes). */
function sameValue(a: number, b: number): boolean {
	return Math.abs(a - b) <= 1e-12 * Math.max(1, Math.abs(a), Math.abs(b));
}

function atPoint(node: MathNode, point: Point): MathNode {
	return substitute(node, { [point.variable]: point.at }, { maxIterations: 1 });
}

/** Le point écrit comme on le tape : `1/2`, `−3`, `0,5`. */
function pointShown(at: MathNode): string {
	const exact = exactRationalOrNull(at);
	const text =
		exact !== null && exact.d !== 1n && toCustom(at).includes(':')
			? `${exact.n}/${exact.d}`
			: toCustom(at);
	return text.replace(/-/g, '−').replace(/(\d)\.(\d)/g, '$1,$2');
}

/** Le refus neutre : on ne sait pas, on ne dit rien de faux. */
function unknown(): DifferentiationError {
	return new DifferentiationError('Derivative at this point is not decided', 'function');
}

/**
 * La formule de `expression` sous des hypothèses (`avec x > 0`) : √(u²) → |u|,
 * puis |u| → u ou −u quand le signe de u est le même partout où u est défini
 * sous l'hypothèse. `null` si rien ne change.
 */
export function formulaUnderSigns(
	expression: MathNode,
	hypotheses: ReadonlyMap<string, Domain>
): MathNode | null {
	let changed = false;
	const rewritten = transformAST(expression, {
		leaveFunction(node) {
			const inner = squareRootOfSquare(node) ?? (isAbs(node) ? node.args[0] : null);
			if (inner === null) return undefined;
			const sign = signUnder(inner, hypotheses);
			if (sign === null) return undefined;
			changed = true;
			return sign === 'nonnegative' ? inner : negated(inner);
		}
	});
	return changed ? rewritten : null;
}

/** |u|, ⌊u⌋, ⌈u⌉ écrits simplement : un argument, sans puissance ni indice. */
function isLocalFunction(node: FunctionNode): boolean {
	return (
		LOCAL_FUNCTIONS.has(node.name) &&
		node.args.length === 1 &&
		node.power === undefined &&
		node.base === undefined &&
		node.derivativeOrder === undefined &&
		node.isInverse !== true
	);
}

function isAbs(node: FunctionNode): boolean {
	return node.name === 'abs' && isLocalFunction(node);
}

/** √(u²) → u ; `null` pour toute autre racine. */
function squareRootOfSquare(node: FunctionNode): MathNode | null {
	if (node.name !== 'sqrt' || node.args.length !== 1 || node.power !== undefined) return null;
	if (node.base !== undefined) return null;
	const [radicand] = node.args;
	if (!isSuperscript(radicand)) return null;
	const exponent = radicand.superscript;
	if (!isNumber(exponent) || exponent.value !== '2') return null;
	return radicand.base;
}

/**
 * Le signe de u sous l'hypothèse : u d'une seule lettre, l'ensemble où u est
 * défini sous l'hypothèse non vide, et chaque morceau de l'étude du signe
 * positif (ou nul), ou chaque morceau négatif (ou nul). Prudent : `null` sinon.
 */
function signUnder(u: MathNode, hypotheses: ReadonlyMap<string, Domain>): KnownSign | null {
	const letters = getVariables(u);
	if (letters.size !== 1) return null;
	const [letter] = letters;
	const assumed = hypotheses.get(letter);
	if (assumed === undefined) return null;
	try {
		const own = computeDomain(u, letter);
		if ((own.unresolved?.length ?? 0) > 0) return null;
		const domain = intersect(assumed, own.domain);
		if (isEmpty(domain)) return null;
		const study = analyzeSign(u, { variable: letter, domain });
		if (study.zerosUnresolved === true) return null;
		const signs = study.signedIntervals.map((piece) => piece.sign);
		if (signs.length === 0 || signs.includes('unknown')) return null;
		if (signs.every((sign) => sign !== 'negative')) return 'nonnegative';
		if (signs.every((sign) => sign !== 'positive')) return 'nonpositive';
		return null;
	} catch {
		return null;
	}
}

/** −u, entre parenthèses si u n'est pas d'un seul tenant (−(x − 2)). */
function negated(u: MathNode): MathNode {
	const atomic = u.type === 'number' || u.type === 'variable' || u.type === 'function';
	return opposite(atomic ? u : delimiter('parentheses', u, 'grouping'));
}
