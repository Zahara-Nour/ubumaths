/**
 * La formule d'une expression là où le signe de ce qu'elle contient est connu
 * (écarts V151, V204, V208, décisions de David du 2026-12-07).
 *
 * Le moteur refuse de dériver |u| et ⌊u⌋ (`differentiate`) : ils ne sont pas
 * dérivables partout. Mais près d'un point où u a un signe strict, |u| vaut u
 * ou −u ; près d'un point où u n'est pas entier, ⌊u⌋ vaut un entier fixe. La
 * formule locale se dérive alors comme les autres :
 *
 * - **en un point** (`localFormulaAt`) : le nombre dérivé `g'(3)` de
 *   g(x) = |x − 2|, la pente de `.tangente abs(x) en -3` ;
 * - **sur un ensemble** (`formulaUnderSigns`) : `avec x > 0`, l'hypothèse de
 *   `.simplifier` et `.dériver` — √(u²) vaut |u|, puis |u| vaut u ou −u si le
 *   signe de u est le même sur tout l'ensemble.
 *
 * Au point où u s'annule (|u|) ou devient entier (⌊u⌋), rien ne se remplace :
 * `localFormulaAt` lève `NotDifferentiableAt`, dont le message dit la raison.
 *
 * @module mathAST/differentiation/local-formula
 */

import type { FunctionNode, MathNode } from '../types';
import type { Domain } from '../domain/types';
import { delimiter, opposite } from '../factory';
import { isNumber, isSuperscript } from '../guards';
import { numericNode } from '../common/numeric';
import { computeNumericValue } from '../eval/numeric-value';
import { getVariables, substitute } from '../eval/substitute';
import { transformAST } from '../visitor';
import { toCustom } from '../custom-generator';
import { analyzeSign } from '../sign';
import { computeDomain } from '../domain/compute';
import { intersect, isEmpty } from '../domain/algebra';
import { DifferentiationError } from './types';

// =============================================================================
// Types
// =============================================================================

/** Le signe de u sur tout l'ensemble regardé, ou `null` s'il change ou ne se sait pas. */
type KnownSign = 'nonnegative' | 'nonpositive';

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

/** Un flottant à ce près d'un entier (ou de 0) l'est : `|x − √2|` en √2. */
const TOLERANCE = 1e-9;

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
 * La formule de `expression` près de `variable = at` (un nombre exact, `3`,
 * `-1/2`) : |u| → u ou −u selon le signe de u en `at`, ⌊u⌋ et ⌈u⌉ → leur
 * valeur en `at`. Sans |u| ni ⌊u⌋, l'expression telle quelle.
 *
 * @throws NotDifferentiableAt si u s'annule en `at` (|u|) ou y est entier (⌊u⌋)
 */
export function localFormulaAt(expression: MathNode, variable: string, at: MathNode): MathNode {
	if (!hasLocalFunctions(expression)) return expression;
	const shown = () => toCustom(at).replace(/-/g, '−');
	return transformAST(expression, {
		leaveFunction(node) {
			if (!isLocalFunction(node)) return undefined;
			const [u] = node.args;
			const value = computeNumericValue(substitute(u, { [variable]: at }, { maxIterations: 1 }));
			if (value === null) return undefined;
			if (node.name === 'abs') {
				if (Math.abs(value) <= TOLERANCE) {
					throw new NotDifferentiableAt(
						`la valeur absolue n'est pas dérivable en ${shown()} : |u| y vaut u d'un côté, −u de l'autre.`
					);
				}
				return value > 0 ? u : negated(u);
			}
			if (Math.abs(value - Math.round(value)) <= TOLERANCE) {
				throw new NotDifferentiableAt(
					`la partie entière n'est pas dérivable en ${shown()} : elle y saute.`
				);
			}
			return numericNode(node.name === 'floor' ? Math.floor(value) : Math.ceil(value));
		}
	});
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
