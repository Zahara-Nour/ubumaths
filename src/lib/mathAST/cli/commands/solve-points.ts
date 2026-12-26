/**
 * Les POINTS d'une réponse de `.solve` (PR C10b-1 du chantier
 * `registre-reference`) : chaque solution d'une équation à une inconnue, avec
 * son ordonnée. La vue Graphe les lit pour marquer zéros, antécédents et
 * intersections (ADR 0049, complément du 2026-12-03 : une seule réponse par
 * question, calculée au registre).
 *
 * @module mathAST/cli/commands/solve-points
 */

import type { MathNode, RelationNode } from '../../types';
import type { AnswerCoordinate, AnswerPoint } from '../web/types';
import { toCustom } from '../../custom-generator';
import { toLatex } from '../../latex-generator';
import { exactValueToShow } from '../../eval/exact-value';
import { evaluate } from '../../eval/evaluate';
import { computeNumericValue } from '../../eval/numeric-value';
import { getVariables, substitute } from '../../eval/substitute';
import { compile } from '../../eval/compile';
import { numericNode } from '../../common/numeric';
import { approximateDigitsOf, approximationLatex, approximationText } from '../approximation';

// =============================================================================
// Types
// =============================================================================

/** Une solution, comme le solveur ou le balayage la rendent (`Solution`, `ZeroInfo`). */
export interface SolvedValue {
	readonly value: MathNode;
	readonly approximate?: number;
	readonly exact: boolean;
	readonly condition?: MathNode;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Une coordonnée exacte : l'écriture à afficher de `node`, sa valeur ; `null`
 * sans valeur réelle (une lettre, un paramètre).
 */
export function exactCoordinate(
	node: MathNode,
	decimal: boolean,
	approximate?: number
): AnswerCoordinate | null {
	const shown = exactValueToShow(node, { decimal });
	const value = approximate ?? computeNumericValue(shown);
	if (value === null || !Number.isFinite(value)) return null;
	return { value, exact: true, text: toCustom(shown), latex: toLatex(shown), node: shown };
}

/** Une coordonnée approchée : la valeur, écrite à 4 décimales (règle du bouton ≈). */
export function approximateCoordinate(value: number): AnswerCoordinate | null {
	if (!Number.isFinite(value)) return null;
	const digits = approximateDigitsOf(numericNode(value));
	if (digits === null) return null;
	return {
		value,
		exact: false,
		text: approximationText(digits),
		latex: approximationLatex(digits)
	};
}

/** La valeur exacte d'une expression sans inconnue (`(0)^2 - 4·0 + 1` → 1), ou `null`. */
export function evaluatedExactly(node: MathNode, decimal: boolean): AnswerCoordinate | null {
	try {
		const result = evaluate(node, { mode: 'exact' });
		if (result.status !== 'value') return null;
		const shown = exactValueToShow(result.node, { source: node, decimal });
		const value = computeNumericValue(shown);
		if (value === null || !Number.isFinite(value)) return null;
		return { value, exact: true, text: toCustom(shown), latex: toLatex(shown), node: shown };
	} catch {
		return null;
	}
}

/** La valeur approchée du membre de gauche en `x` (abscisse seulement approchée). */
function leftAt(relation: RelationNode, variable: string, x: number): number | null {
	try {
		const value = compile(relation.left)({ [variable]: x });
		return Number.isFinite(value) ? value : null;
	} catch {
		return null;
	}
}

/**
 * L'ordonnée d'une solution : le membre de droite quand il ne contient pas
 * l'inconnue (`f(x) = 3` : 3, `f(x) = 0` : 0), sinon le membre de gauche en la
 * solution (`f(x) = g(x)` : f(x)) — exact quand l'abscisse l'est.
 */
function ordinate(
	relation: RelationNode,
	variable: string,
	solution: SolvedValue,
	x: AnswerCoordinate,
	decimal: boolean
): AnswerCoordinate | null {
	if (!getVariables(relation.right).has(variable)) {
		return evaluatedExactly(relation.right, decimal);
	}
	if (solution.exact) {
		const exact = evaluatedExactly(
			substitute(relation.left, { [variable]: solution.value }),
			decimal
		);
		if (exact !== null) return exact;
	}
	const value = leftAt(relation, variable, x.value);
	return value === null ? null : approximateCoordinate(value);
}

/**
 * Les points d'une équation à une inconnue dont l'ensemble est FINI, triés par
 * abscisse (`point1`, `point2`…). `null` sans solution, ou si l'une est sous
 * condition, ou n'a pas de valeur réelle (un paramètre) : la réponse ne se
 * range pas en points.
 *
 * @param relation - L'équation résolue (après substitution des noms)
 * @param variable - L'inconnue
 * @param solutions - Ses solutions, exactes ou approchées
 * @param decimal - Un décimal tapé : les valeurs exactes s'écrivent en décimal (`0.05`)
 */
export function solutionPoints(
	relation: RelationNode,
	variable: string,
	solutions: readonly SolvedValue[],
	decimal: boolean
): AnswerPoint[] | null {
	if (solutions.length === 0) return null;
	const pairs: { x: AnswerCoordinate; y: AnswerCoordinate }[] = [];
	for (const solution of solutions) {
		if (solution.condition !== undefined) return null;
		const x = solution.exact
			? exactCoordinate(solution.value, decimal, solution.approximate)
			: approximateCoordinate(solution.approximate ?? computeNumericValue(solution.value) ?? NaN);
		if (x === null) return null;
		const y = ordinate(relation, variable, solution, x, decimal);
		if (y === null) return null;
		pairs.push({ x, y });
	}
	return pairs
		.sort((a, b) => a.x.value - b.x.value)
		.map((pair, index) => ({ id: `point${index + 1}`, ...pair }));
}
