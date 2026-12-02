/**
 * Une ligne de calcul lue dans l'unité d'angle du contexte (K0 du chantier
 * calculatrice, Q6 et Q7 de David, 2026-12-02).
 *
 * En degrés (`angleUnit: 'deg'`, la calculatrice du collège, la touche DEG du
 * lycée) :
 * - un sin, cos, tan, cot, sec, csc dont l'argument ne porte pas d'unité
 *   d'angle se lit en degrés : `cos(60)` devient `cos(60·π/180)`, réduit comme
 *   `angle-radians.ts` réduit `cos(60°)` (`simplifyExact` : valeur remarquable
 *   `1/2`, sinon `cos(π/180)`) — un NOMBRE, pas une grandeur : `cos(arccos(1/2))`
 *   se calcule (une grandeur en degrés n'accepte pas un arccos dedans, revue) ;
 * - une réciproque (arcsin, arccos, arctan, et leurs graphies `acos`,
 *   `\cos^{-1}`… que le parseur ramène à ces noms) répond en degrés, un nombre
 *   sans `°` : `arccos(1/2)` devient `(180/π)·arccos(1/2)`, soit `60`.
 *
 * Un argument qui porte déjà son unité (`cos(60°)`, `cos(1[rad])`) reste tel
 * quel, comme un argument où entre une lettre libre (`cos(x)` : une fonction,
 * pas un angle mesuré). En radians, ou sans unité donnée, rien ne change.
 *
 * @module mathAST/cli/core/angle-unit
 */

import type { FunctionNode, MathNode } from '../../types';
import { isFunction, isNumber, isOpposite, isUnit } from '../../guards';
import { divide, multiply, number, parentheses, piConstant } from '../../factory';
import { format as formatUnit } from '../../units';
import { simplifyExact } from '#lib/geometry-core/compute/geo-arithmetic.ts';
import { getVariables } from '../../eval/substitute';
import { findNodes, mapNode } from '../../transforms';

// =============================================================================
// Types
// =============================================================================

/** L'unité des angles sans unité d'une ligne de calcul : radians si absente. */
export type AngleUnit = 'deg' | 'rad';

// =============================================================================
// Constantes
// =============================================================================

/** Les fonctions qui prennent un angle. */
const TRIGONOMETRIC = new Set(['sin', 'cos', 'tan', 'cot', 'sec', 'csc']);

/** Celles dont `f^{-1}` est une réciproque que le moteur calcule (arcsin, arccos, arctan). */
const WITH_INVERSE = new Set(['sin', 'cos', 'tan']);

/** Les fonctions qui rendent un angle. */
const RECIPROCAL = new Set(['arcsin', 'arccos', 'arctan']);

// =============================================================================
// Fonctions
// =============================================================================

/** Un angle mesuré : une grandeur en `°` ou en `rad`. */
function isAngleUnit(node: MathNode): boolean {
	if (!isUnit(node)) return false;
	const symbol = formatUnit(node.unit, 'original');
	return symbol === '°' || symbol === 'rad';
}

/** Un argument sans lettre libre : toutes ses lettres ont une valeur. */
function isMeasured(argument: MathNode, known: ReadonlySet<string>): boolean {
	return [...getVariables(argument)].every((name) => known.has(name));
}

/** `\sin^{-1}(1)` : la réciproque écrite en puissance −1, que le moteur lit arcsin. */
function isInverseNotation(node: FunctionNode): boolean {
	const { power } = node;
	return (
		WITH_INVERSE.has(node.name) &&
		power !== undefined &&
		isOpposite(power) &&
		isNumber(power.operand) &&
		power.operand.value === '1'
	);
}

/**
 * Un argument qui porte LUI-MÊME son unité d'angle : `60°`, `π rad`. Pas celle
 * d'un sin, cos, tan imbriqué, qui rend un nombre — `cos(sin(30°))` lit
 * `sin(30°) = 1/2` en degrés, comme la calculatrice.
 */
function carriesAngleUnit(argument: MathNode): boolean {
	const outside = mapNode(argument, (node) =>
		isFunction(node) && TRIGONOMETRIC.has(node.name) ? number('0') : node
	);
	return findNodes(outside, isAngleUnit).length > 0;
}

/**
 * La ligne lue dans l'unité d'angle donnée : l'identité en radians ; en
 * degrés, `cos(60)` → `cos(π/3)`, réduit, et `arccos(1/2)` → `(180/π)·arccos(1/2)`.
 *
 * @param ast - La ligne de calcul lue
 * @param unit - L'unité du contexte de calcul
 * @param known - Les noms qui ont une valeur (le contexte) : `cos(a)` se mesure
 * @example
 * inAngleUnit(parse('cos(60)'), 'deg', new Set())  // 1/2
 */
export function inAngleUnit(ast: MathNode, unit: AngleUnit, known: ReadonlySet<string>): MathNode {
	if (unit === 'rad') return ast;
	// Les réciproques déjà mises en degrés : `cos(arccos(a))` les reprend telles quelles
	const inDegrees = new Map<MathNode, MathNode>();
	return mapNode(ast, (node) => {
		if (!isFunction(node) || node.args.length !== 1) return node;
		const [argument] = node.args;
		if (!isMeasured(argument, known)) return node;
		const reciprocal = RECIPROCAL.has(node.name) || isInverseNotation(node);
		const reciprocalInside = inDegrees.get(argument);
		if (TRIGONOMETRIC.has(node.name) && !reciprocal && reciprocalInside !== undefined) {
			return { ...node, args: [reciprocalInside] };
		}
		if (TRIGONOMETRIC.has(node.name) && !reciprocal && !carriesAngleUnit(argument)) {
			// Comme `radiansOf` d'`angle-radians.ts` pour un angle en degrés
			const radians = simplifyExact(
				divide(multiply(argument, piConstant(), 'implicit'), number('180'), 'fraction')
			);
			return simplifyExact({ ...node, args: [parentheses(radians)] });
		}
		if (reciprocal) {
			const degrees = multiply(divide(number('180'), piConstant(), 'fraction'), node, 'implicit');
			inDegrees.set(degrees, node);
			return degrees;
		}
		return node;
	});
}
