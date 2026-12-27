/**
 * Pedagogical Simplify — les puissances de `i` écrites (`i²`, `i³`)
 *
 * @module mathAST/pedagogical-simplify/imaginary-powers
 */

import type { MathNode } from '../types';
import { imaginaryUnit, number, opposite } from '../factory';
import { isImaginaryUnit, isNumber } from '../guards';
import { mapNode } from '../transforms';

/** Un exposant entier écrit, parenthèses comprises (`3`, `(3)`) ; `null` sinon. */
function writtenExponent(node: MathNode): bigint | null {
	let bare = node;
	while (bare.type === 'delimiter') bare = bare.content;
	return isNumber(bare) && /^\d+$/.test(bare.value) ? BigInt(bare.value) : null;
}

/** `iⁿ`, n entier écrit, n ≥ 2. */
export function isImaginaryPower(node: MathNode): boolean {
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
export function withImaginaryPowersReduced(node: MathNode): MathNode {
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
