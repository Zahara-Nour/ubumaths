/**
 * Les valeurs posées dans la session (`a := 2`), lues par les commandes du
 * registre comme par l'Atelier, qui remplace ses noms avant d'appeler le
 * registre : `.diff a*x+1` répond 2, `.simplify a*x+x` répond 3x (chantier
 * `registre-reference`, David, 2026-11-30).
 */

import type { MathNode } from '../../types';
import type { EvalState } from './eval-state';
import { hasVariable, substitute } from '../../eval/substitute';

// =============================================================================
// Types
// =============================================================================

export interface SessionValuesOptions {
	/** La variable du calcul : elle reste une lettre, même avec une valeur. */
	readonly variable?: string | null;
	/**
	 * Une valeur qui contient la variable (`a := 2x`) n'est pas posée : `.diff`
	 * garde alors la lettre a (cas laissé tel quel, David, 2026-11-30).
	 */
	readonly constantsOnly?: boolean;
}

// =============================================================================
// Functions
// =============================================================================

/** L'expression, ses lettres posées remplacées par leur valeur. */
export function withSessionValues(
	node: MathNode,
	state: EvalState | undefined,
	options: SessionValuesOptions = {}
): MathNode {
	if (state === undefined || state.bindings.size === 0) return node;
	const variable = options.variable ?? null;
	const values = Object.fromEntries(
		[...state.bindings].filter(
			([name, value]) =>
				name !== variable &&
				!(options.constantsOnly === true && variable !== null && hasVariable(value, variable))
		)
	);
	const names = Object.keys(values);
	if (names.length === 0) return node;
	const given = substitute(node, values);
	// Une valeur qui se cite (`a := a+1`, ou `a := b` et `b := a`) ne finit
	// jamais : la lettre reste, plutôt qu'un `a + 10` né des passes de
	// `substitute` (revue, 2026-11-30)
	return names.some((name) => hasVariable(given, name)) ? node : given;
}
