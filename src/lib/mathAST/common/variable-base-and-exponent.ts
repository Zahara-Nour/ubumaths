/**
 * Une puissance u^v dont la base ET l'exposant contiennent la variable (x^x,
 * (x + 1)^x) : définie seulement pour u > 0 (`domain/compute.ts`), elle vaut
 * e^{v ln u} — strictement positive, jamais nulle (écart V201).
 *
 * @module mathAST/common/variable-base-and-exponent
 */

import type { MathNode } from '../types';
import { isDelimiter, isSuperscript } from '../guards';
import { getVariables } from '../eval/substitute';

export function isVariablePower(node: MathNode, variable: string): boolean {
	if (isDelimiter(node)) return isVariablePower(node.content, variable);
	return (
		isSuperscript(node) &&
		getVariables(node.base).has(variable) &&
		getVariables(node.superscript).has(variable)
	);
}
