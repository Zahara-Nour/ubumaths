/**
 * `.simplifier` sans étape : ce qu'on montre quand le moteur pédagogique n'a
 * rien à raconter (chantier `fusion-moteurs`, décisions de David du 2026-12-13).
 *
 * ADR 0007 : ce qu'on ne sait pas expliquer, on ne le fait pas. Le résultat du
 * moteur de calcul (`simplify`) n'est donc montré que pour un calcul de
 * nombres : une expression sans lettre (π, e et i sont des nombres) ni
 * pourcentage, dont le résultat est un nombre exact écrit avec des
 * opérations, des puissances et des racines, s'il évalue quelque chose
 * (`10!/6!` → `5040`, `arctan(1)` → `π/4`) ou s'il raccourcit un nombre
 * déjà exact (`(3+i)/(2−i)` → `1 + i`, `1/(√2−1)` → `1 + √2` ; `1 − 1/e`
 * reste, pas `(e − 1)/e`).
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
import { findNodes } from '../transforms';
import { isNumber, isOpposite } from '../guards';
import { isTooLongToCompute } from '../cli/exact-size';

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
 * Ce que `.simplifier` montre sans étape : `computed` (le résultat du moteur
 * de calcul, domaine gardé) pour un calcul de nombres, sinon `written`
 * (l'expression mise au propre).
 */
export function shownWithoutSteps(
	input: MathNode,
	written: MathNode,
	computed: MathNode
): MathNode {
	return isNumberCalculation(input, computed) ? computed : written;
}

/** Une expression sans lettre ni pourcentage, dont le résultat est un nombre exact. */
function isNumberCalculation(input: MathNode, computed: MathNode): boolean {
	if (getVariables(input).size > 0) return false;
	if (findNodes(input, (node) => node.type === 'percentage').length > 0) return false;
	if (isTooLongToCompute(input)) return false;
	if (findNodes(input, isDecimal).length > 0) return isDecimalResult(computed);
	if (!isExactNumber(computed)) return false;
	// Déjà un nombre exact écrit : une réécriture n'est montrée que si elle
	// raccourcit (`1/(√2−1)` → `1 + √2`, mais `1 − 1/e` reste, famille C)
	return !isExactNumber(input) || nodeCount(computed) < nodeCount(input);
}

/** Fait seulement de nombres, π, e, i, opérations, puissances et racines. */
function isExactNumber(node: MathNode): boolean {
	return findNodes(node, (part) => !isExactNumberPart(part)).length === 0;
}

function nodeCount(node: MathNode): number {
	return findNodes(node, () => true).length;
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
