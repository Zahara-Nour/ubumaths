/**
 * Points périodiques qui sont de simples nœuds (les valeurs interdites du
 * domaine) : recopies et périodes écrites exactement quand elles se lisent
 * `c + q·π` (`π/4`, `1 + π/2`, `3π/2`).
 *
 * @module mathAST/periodic-points/node-kit
 */

import type { MathNode } from '../types';
import type { Period, PointKit } from './types';
import { addRational, mulRational, divRational } from '../normal/rational';
import { add, divide, multiply, number as numberNode } from '../factory';
import { compile } from '../eval/compile';
import { piAffineNode, piAffineParts, piMultipleNode, piPeriodParts } from './exact';

/** Valeur numérique (via `compile`, seul générateur sûr) ; `null` si non finie. */
export function nodeNumber(node: MathNode): number | null {
	try {
		const value = compile(node)({});
		return typeof value === 'number' && Number.isFinite(value) ? value : null;
	} catch {
		return null;
	}
}

function integer(k: number): { n: bigint; d: bigint } {
	return { n: BigInt(k), d: 1n };
}

function translate(point: MathNode, k: number, period: Period): MathNode {
	if (k === 0) return point;
	const parts = piAffineParts(point);
	const q = piPeriodParts(period.node);
	if (parts !== null && q !== null) {
		return piAffineNode(parts.c, addRational(parts.q, mulRational(q, integer(k))));
	}
	return add(point, multiply(numberNode(String(k)), period.node, 'implicit'));
}

export const nodeKit: PointKit<MathNode> = {
	node: (point) => point,
	numeric: nodeNumber,
	translate,
	multiplyPeriod: (period, m) => {
		const q = piPeriodParts(period);
		return q === null
			? multiply(numberNode(String(m)), period, 'implicit')
			: piMultipleNode(mulRational(q, integer(m)));
	},
	dividePeriod: (period, d) => {
		const q = piPeriodParts(period);
		return q === null
			? divide(period, numberNode(String(d)), 'fraction')
			: piMultipleNode(divRational(q, integer(d)));
	}
};
