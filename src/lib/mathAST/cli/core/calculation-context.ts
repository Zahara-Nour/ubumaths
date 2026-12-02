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
import type { KnownKind } from './definition-line';
import type { AngleUnit } from './angle-unit';

export interface CalculationContext {
	/** Les valeurs prêtes, par nom : leur expression, les autres noms déjà remplacés. */
	readonly values: ReadonlyMap<string, MathNode>;
	/**
	 * Les fonctions (en x) et les suites explicites (en n) prêtes, par nom : leur
	 * formule, `f'` et `f⁻¹` déjà dépliées.
	 */
	readonly functions: Readonly<FunctionBindings>;
	/**
	 * TOUS les noms pris chez l'appelant et leur genre, prêts ou non (PR C2) : ce
	 * que la lecture d'une ligne qui définit a besoin de savoir (`definition-line.ts`).
	 */
	readonly names: ReadonlyMap<string, KnownKind>;
	/**
	 * L'unité des angles sans unité des lignes de calcul (K0 du chantier
	 * calculatrice) : en `'deg'`, `cos(60)` vaut `1/2` et `arccos(1/2)` vaut `60`
	 * (un nombre, sans `°`). Absente ou `'rad'` : radians, comme avant. Les
	 * commandes (`.solve`, `.diff`…) ne la lisent pas encore ; `cos(60°)` reste
	 * en degrés dans les deux unités.
	 */
	readonly angleUnit?: AngleUnit;
	/**
	 * La valeur approchée à pleine précision, `fullDecimal` (K0 du chantier
	 * calculatrice) : la calculatrice la demande. Absent ou `false` : pas de
	 * `fullDecimal`, et aucun coût — sa borne d'erreur relance le calcul une fois
	 * par flottant de la ligne. L'Atelier, `pnpm math` et le corpus ne la
	 * demandent pas.
	 */
	readonly fullPrecision?: boolean;
}
