/**
 * `.simplifier` sans étape : ce qu'on montre quand le moteur pédagogique n'a
 * rien à raconter (chantier `fusion-moteurs`, décision de David du 2026-12-13).
 *
 * ADR 0007 : ce qu'on ne sait pas expliquer, on ne le fait pas. Le résultat du
 * moteur de calcul (`simplify`) n'est donc montré que pour un calcul de
 * nombres : une expression sans lettre ni pourcentage dont le résultat
 * s'écrit simplement — entier, décimal, fraction d'entiers, ou a + bi de
 * tels nombres (`10!/6!` → `5040`, `(3+i)/(2−i)` → `1 + i`). Sinon
 * l'expression reste écrite : `7y(9−2y)`, `1/√x`, `3 ln 4`, `1/(√2−1)`,
 * `100 %` (le % se perdait : `1`).
 *
 * @module pedagogical-simplify/without-steps
 */

import type { MathNode } from '../types';
import { getVariables } from '../eval/substitute';
import { findNodes } from '../transforms';
import {
	isAddition,
	isComplex,
	isDivision,
	isMultiplication,
	isNumber,
	isOpposite,
	isSubtraction
} from '../guards';
import { isTooLongToCompute } from '../cli/exact-size';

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

/** Une expression sans lettre ni pourcentage, dont le résultat s'écrit simplement. */
function isNumberCalculation(input: MathNode, computed: MathNode): boolean {
	if (getVariables(input).size > 0) return false;
	if (findNodes(input, (node) => node.type === 'percentage').length > 0) return false;
	if (isTooLongToCompute(input)) return false;
	return isPlainNumber(computed);
}

/** Entier, décimal, fraction d'entiers, ou a + bi de tels nombres. */
function isPlainNumber(node: MathNode): boolean {
	if (isPlainReal(node) || isImaginaryTerm(node)) return true;
	if (isAddition(node) || isSubtraction(node)) {
		return isPlainReal(node.left) && isImaginaryTerm(node.right);
	}
	return false;
}

/** `3`, `0,25`, `2/7`, `−1/4`. */
function isPlainReal(node: MathNode): boolean {
	if (isNumber(node)) return true;
	if (isOpposite(node)) return isPlainReal(node.operand);
	return isDivision(node) && isNumber(node.numerator) && isNumber(node.denominator);
}

/** `i`, `3i`, `i/2`, `−2i`. */
function isImaginaryTerm(node: MathNode): boolean {
	if (isComplex(node)) return isPlainReal(node.real) && isPlainReal(node.imaginary);
	if (isOpposite(node)) return isImaginaryTerm(node.operand);
	if (isMultiplication(node)) return isPlainReal(node.left) && isImaginaryTerm(node.right);
	if (isDivision(node)) return isImaginaryTerm(node.numerator) && isNumber(node.denominator);
	return false;
}
