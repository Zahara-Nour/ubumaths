/**
 * Les règles rejouées après la mise au propre de `cleanest` : elle fait paraître des
 * formes que le premier passage n'a pas vues.
 *
 * @module mathAST/pedagogical-simplify/after-tidy-rules
 */

import type { MathNode } from '../types';
import type { MatchBindings, Rule } from '../pattern/types';
import { getBindingNode } from '../pattern/types';
import { powerRules } from '../pattern/rule-sets/powers';
import { extractRational } from '../common/numeric';
import { findNodes } from '../transforms';
import { unwrapGrouping } from './expand-format';

// =============================================================================
// Constantes
// =============================================================================

/** `(√a)² = a`, `(√a)⁴ = a²` : `√x³·√x` → `(√x)⁴` (V79). */
const SQRT_POWERS: ReadonlySet<string> = new Set(['square-sqrt', 'even-power-sqrt']);

/** `eˣ·e = e^{x+1}`, facteurs voisins ou séparés : `x(−eˣ)e` → `−e x eˣ` (V83). */
const SAME_BASE: ReadonlySet<string> = new Set(['same-base-mul-bare', 'same-base-mul-spread']);

// =============================================================================
// Fonctions
// =============================================================================

/** Le nœud a-t-il une puissance d'un nombre (`2ˣ`, `(1/2)ˣ`) ? */
function hasNumberPower(node: MathNode | null): boolean {
	return (
		node !== null &&
		findNodes(
			node,
			(n) => n.type === 'superscript' && extractRational(unwrapGrouping(n.base)) !== null
		).length > 0
	);
}

/**
 * La règle, sauf sur la puissance d'un nombre : la mise au propre écrit `2ˣ + 2ˣ` en
 * `2 × 2ˣ`, qui ne doit pas devenir `2^{x+1}`.
 */
function exceptNumberPowers(rule: Rule): Rule {
	return {
		...rule,
		condition: (bindings: MatchBindings) =>
			(rule.condition?.(bindings) ?? true) &&
			!hasNumberPower(getBindingNode(bindings, 'l')) &&
			!hasNumberPower(getBindingNode(bindings, 'r'))
	};
}

export const AFTER_TIDY_RULES: readonly Rule[] = [
	...powerRules.filter((rule) => SQRT_POWERS.has(rule.name)),
	...powerRules.filter((rule) => SAME_BASE.has(rule.name)).map(exceptNumberPowers)
];
