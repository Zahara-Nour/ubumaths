/**
 * `.simplifier` sans étape : ce qu'on montre quand le moteur pédagogique n'a
 * rien à raconter (chantier `fusion-moteurs`, décisions de David du 2026-12-13).
 *
 * ADR 0007 : ce qu'on ne sait pas expliquer, on ne le fait pas. Une valeur
 * calculée n'est donc montrée que pour un calcul de nombres : une expression
 * sans lettre (π, e et i sont des nombres) ni pourcentage, dont la valeur
 * exacte (`evaluate` exact, écrite par `exactValueToShow` ; le moteur de
 * calcul `simplify` jusqu'au chantier fusion-moteurs, § 3.15) est un nombre
 * écrit avec des opérations, des puissances et des racines, si elle évalue
 * quelque chose (`exp(0)` → `1`, `\binom{40}{20}`) ou si elle raccourcit un
 * nombre déjà exact. Un nombre déjà exact n'est jamais mis au même
 * dénominateur (famille C du § 3.1) : `1 − 1/e` et `e²/2 − 1/2` restent,
 * pas `(e − 1)/e` ni `(e² − 1)/2`. Une factorielle au-delà de 15! reste écrite
 * (`MAX_COMPUTED_FACTORIAL`).
 * Un résultat qui garde une fonction reste écrit (`3 ln 4`, pas `6 ln 2`).
 * Un décimal tapé reste décimal : le résultat n'est montré que s'il est un
 * décimal ou un entier (`0,5 + 0,25` → `0,75`, mais `0,5π` reste).
 * Sinon l'expression reste écrite : `7y(9−2y)`, `1/√x`, `100 %` (le % se
 * perdait : `1`).
 *
 * @module pedagogical-simplify/without-steps
 */

import type { MathNode } from '../types';
import { getVariables } from '../eval/substitute';
import { findNodes, mapNode } from '../transforms';
import { isImaginaryUnit, isNumber, isOpposite } from '../guards';
import { imaginaryUnit, number, opposite } from '../factory';
import { isTooLongToCompute } from '../cli/exact-size';
import { evaluate } from '../eval/evaluate';
import { exactValueToShow } from '../eval/exact-value';
import { computeCost } from '../simplify/cost';
import { MAX_COMPUTED_FACTORIAL } from './number-calculation';

/** Les nœuds d'un nombre exact écrit, hors constantes et fonctions. */
const EXACT_NUMBER_NODES: ReadonlySet<string> = new Set([
	'number',
	'complex',
	'addition',
	'subtraction',
	'multiplication',
	'division',
	'opposite',
	'superscript',
	'delimiter'
]);

/** π et e ; i est un nœud `complex`. */
const EXACT_CONSTANTS: ReadonlySet<string> = new Set(['pi', 'euler']);

/**
 * Ce que `.simplifier` montre sans étape : la valeur exacte d'un calcul de
 * nombres, sinon `written` (l'expression mise au propre).
 */
export function shownWithoutSteps(input: MathNode, written: MathNode): MathNode {
	if (!isComputable(input)) return written;
	const computed = exactValue(input);
	return computed !== null && isShownValue(input, computed) ? computed : written;
}

/** Une expression sans lettre ni pourcentage, ni factorielle au-delà de 15!. */
function isComputable(input: MathNode): boolean {
	if (getVariables(input).size > 0) return false;
	if (findNodes(input, (node) => node.type === 'percentage').length > 0) return false;
	if (findNodes(input, isLargeFactorial).length > 0) return false;
	return !isTooLongToCompute(input);
}

/** Un exposant entier écrit, parenthèses comprises (`3`, `(3)`) ; `null` sinon. */
function writtenExponent(node: MathNode): bigint | null {
	let bare = node;
	while (bare.type === 'delimiter') bare = bare.content;
	return isNumber(bare) && /^\d+$/.test(bare.value) ? BigInt(bare.value) : null;
}

/** `iⁿ`, n entier écrit, n ≥ 2. */
function isImaginaryPower(node: MathNode): boolean {
	return (
		node.type === 'superscript' &&
		isImaginaryUnit(node.base) &&
		(writtenExponent(node.superscript) ?? 0n) >= 2n
	);
}

/**
 * `iⁿ`, n entier écrit : i^(n mod 4), soit 1, i, −1 ou −i. Le calcul exact
 * garde `i³` écrit, que le moteur de calcul d'avant rendait `−i` (revue du
 * retrait, chantier fusion-moteurs, § 3.15).
 */
function withImaginaryPowersReduced(node: MathNode): MathNode {
	return mapNode(node, (part) => {
		if (part.type !== 'superscript' || !isImaginaryUnit(part.base)) return part;
		const exponent = writtenExponent(part.superscript);
		if (exponent === null) return part;
		switch (exponent % 4n) {
			case 0n:
				return number('1');
			case 1n:
				return imaginaryUnit();
			case 2n:
				return opposite(number('1'));
			default:
				return opposite(imaginaryUnit());
		}
	});
}

/** La valeur exacte à afficher, `null` si le calcul exact échoue. */
function exactValue(input: MathNode): MathNode | null {
	try {
		// Les puissances de i calculées d'abord, et lues comme source : avec `i³` pour
		// source, la valeur à afficher redevient `i³`
		const source = withImaginaryPowersReduced(input);
		const result = evaluate(source, { mode: 'exact' });
		return result.status === 'value' ? exactValueToShow(result.node, { source }) : null;
	} catch {
		return null;
	}
}

/** Une valeur montrée : un nombre exact écrit, décimal si un décimal est tapé. */
function isShownValue(input: MathNode, computed: MathNode): boolean {
	if (findNodes(input, isDecimal).length > 0) return isDecimalResult(computed);
	if (!isExactNumber(computed)) return false;
	// Une puissance de i n'est pas un nombre fini d'écrire (`i³` → `−i`, à coût égal)
	if (!isExactNumber(input) || findNodes(input, isImaginaryPower).length > 0) return true;
	// Déjà un nombre exact écrit : une réécriture n'est montrée que si elle
	// raccourcit (le coût de `simplify/cost.ts`, comme le moteur de calcul
	// d'avant : `4/(2 + √2)` reste, `4 − 2√2` ne l'est pas), et jamais au même
	// dénominateur (`1 − 1/e`, `e²/2 − 1/2` restent, famille C)
	return computeCost(computed) < computeCost(input) && !hasSumOverDenominator(computed);
}

/** `(e² − 1)/2` : une fraction dont le numérateur est une somme. */
function hasSumOverDenominator(node: MathNode): boolean {
	return (
		findNodes(node, (part) => {
			if (part.type !== 'division') return false;
			let top = part.numerator;
			while (top.type === 'delimiter') top = top.content;
			return top.type === 'addition' || top.type === 'subtraction';
		}).length > 0
	);
}

/** `16!` : une factorielle qui reste écrite (`number-calculation.ts`). */
function isLargeFactorial(node: MathNode): boolean {
	if (node.type !== 'function' || node.name !== 'factorial' || node.args.length !== 1) return false;
	try {
		const result = evaluate(node.args[0], { mode: 'decimal' });
		return !(
			result.status === 'value' &&
			typeof result.value === 'number' &&
			result.value <= MAX_COMPUTED_FACTORIAL
		);
	} catch {
		return true;
	}
}

/** Fait seulement de nombres, π, e, i, opérations, puissances et racines. */
function isExactNumber(node: MathNode): boolean {
	return findNodes(node, (part) => !isExactNumberPart(part)).length === 0;
}

/** `0,5` : un nombre tapé avec une virgule. */
function isDecimal(node: MathNode): boolean {
	return isNumber(node) && node.value.includes('.');
}

/** `0,75`, `10`, `−0,3`. */
function isDecimalResult(node: MathNode): boolean {
	return isNumber(node) || (isOpposite(node) && isNumber(node.operand));
}

/** Un nœud d'un nombre exact : nombres, π, e, i, opérations, puissances, racines. */
function isExactNumberPart(node: MathNode): boolean {
	if (EXACT_NUMBER_NODES.has(node.type)) return true;
	if (node.type === 'constant') return EXACT_CONSTANTS.has(node.constant);
	return node.type === 'function' && node.name === 'sqrt';
}
