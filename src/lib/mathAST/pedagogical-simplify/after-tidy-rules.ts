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
import { unwrapGrouping } from './expand-format';

// =============================================================================
// Constantes
// =============================================================================

/** `eˣ·e = e^{x+1}`, facteurs voisins ou séparés : `x(−eˣ)e` → `−e x eˣ` (V83). */
const SAME_BASE: ReadonlySet<string> = new Set(['same-base-mul-bare', 'same-base-mul-spread']);

// =============================================================================
// Fonctions
// =============================================================================

/** Le facteur est-il un nombre (`2`) ? */
function isNumeric(node: MathNode | null): boolean {
	return node !== null && extractRational(unwrapGrouping(node)) !== null;
}

/**
 * La règle, sauf entre un nombre et sa puissance : la mise au propre écrit `2ˣ + 2ˣ`
 * en `2 × 2ˣ`, qui ne doit pas devenir `2^{x+1}`. (`same-base-mul-spread` s'en garde
 * déjà.) Une puissance de nombre ailleurs dans le produit ne gêne pas : `2ˣ eˣ e`.
 */
function exceptNumberTimesPower(rule: Rule): Rule {
	return {
		...rule,
		condition: (bindings: MatchBindings) =>
			(rule.condition?.(bindings) ?? true) &&
			!isNumeric(getBindingNode(bindings, 'l')) &&
			!isNumeric(getBindingNode(bindings, 'r'))
	};
}

export const AFTER_TIDY_RULES: readonly Rule[] = powerRules
	.filter((rule) => SAME_BASE.has(rule.name))
	.map(exceptNumberTimesPower);
