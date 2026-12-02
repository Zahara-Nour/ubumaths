/**
 * Le contexte de calcul (ADR 0048) : ce qu'un calcul a le droit de savoir des
 * objets de l'appelant. Le registre le reçoit avec la ligne, à chaque appel, et
 * ne retient rien ensuite ; c'est la mémoire des objets qui le fabrique.
 *
 * Étape C du chantier `registre-reference`, PR C1 : il porte ce que l'Atelier
 * recopiait dans le sac du registre — les valeurs, les fonctions et les suites
 * explicites PRÊTES. Il grossit ensuite famille par famille (objets en attente,
 * récurrences, ensembles « sur », morceaux…).
 *
 * @module mathAST/cli/core/calculation-context
 */

import type { MathNode } from '../../types';
import type { FunctionBindings } from '../../eval/function-bindings';

export interface CalculationContext {
	/** Les valeurs prêtes, par nom : leur expression, les autres noms déjà remplacés. */
	readonly values: ReadonlyMap<string, MathNode>;
	/**
	 * Les fonctions (en x) et les suites explicites (en n) prêtes, par nom : leur
	 * formule, `f'` et `f⁻¹` déjà dépliées.
	 */
	readonly functions: Readonly<FunctionBindings>;
}
