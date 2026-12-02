/**
 * Le contexte de calcul (ADR 0048) : ce qu'un calcul a le droit de savoir des
 * objets de l'appelant. Le registre le reçoit avec la ligne, à chaque appel, et
 * ne retient rien ensuite ; c'est la mémoire des objets qui le fabrique.
 *
 * Étape C du chantier `registre-reference`, PR C1 : il porte ce que l'Atelier
 * recopiait dans le sac du registre — les valeurs, les fonctions et les suites
 * explicites PRÊTES. Il grossit ensuite famille par famille : les objets en
 * attente d'une valeur (PR C3), les récurrences et le premier rang des suites
 * (PR C5), puis ensembles « sur », morceaux…
 *
 * @module mathAST/cli/core/calculation-context
 */

import type { MathNode } from '../../types';
import type { FunctionBindings } from '../../eval/function-bindings';
import type { KnownKind } from './definition-line';
import type { AngleUnit } from './angle-unit';
import type { RecurrenceSequence } from './eval-state';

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
	 * Les objets EN ATTENTE d'une valeur (PR C3) : `f(x) = a x` et `u(n) = a n`
	 * sans a, `a = b + 1` sans b. Leur formule, tout ce qui est connu déjà
	 * remplacé : seules les lettres attendues y restent. Une ligne de calcul
	 * répond avec ces lettres (`f(2)` → `2a`), une égalité ou une comparaison se
	 * refuse (`context-calls.ts`). Les commandes les lisent de même (PR C4,
	 * `context-arguments.ts`). Absent : aucun objet en attente.
	 */
	readonly pending?: {
		/** Fonctions (en x) et suites explicites (en n). */
		readonly functions: Readonly<FunctionBindings>;
		readonly values: ReadonlyMap<string, MathNode>;
		/** Par nom d'objet en attente, les lettres qu'il attend. */
		readonly awaited: ReadonlyMap<string, readonly string[]>;
	};
	/**
	 * La lettre des fonctions, prêtes ou en attente, écrites avec une autre lettre
	 * que x (`g(t) = t^3` → `g` : `t`) — PR C4. Leur formule, elle, est toujours en
	 * x : une commande qui cite `g` seule répond dans sa lettre (`g'(t) = 3t^2`).
	 * Absent : toutes en x.
	 */
	readonly letters?: ReadonlyMap<string, string>;
	/**
	 * Les objets qu'aucune ligne ne peut citer, et la phrase du refus (PR C4) : un
	 * objet en erreur (« « f » est mal définie… »), une fonction en attente d'une
	 * FONCTION (`p(x) = q(x) + 1` sans q : le message de sa carte — Q-C4-1, David,
	 * 2026-12-02). Absent : aucun.
	 */
	readonly refused?: ReadonlyMap<string, string>;
	/**
	 * Les suites RÉCURRENTES, par nom (PR C5) : leur relation (les noms connus
	 * déjà remplacés, le terme précédent écrit `u(n)` ou `u_n`), leur premier rang
	 * et leur premier terme. Le registre itère leurs termes (`u(5)`, `u_5`) et les
	 * refuse dans une commande ; `waiting` porte la phrase de la carte quand la
	 * suite attend une valeur. Absent : aucune récurrence.
	 */
	readonly recurrences?: ReadonlyMap<string, RecurrenceSequence>;
	/**
	 * Le premier rang des suites EXPLICITES qui ne commencent pas à 0 (le réglage
	 * de la carte) — PR C5 : `.variations u` et `.résoudre` sur les rangs partent
	 * de là. Absent : toutes commencent au rang 0.
	 */
	readonly firstRanks?: ReadonlyMap<string, number>;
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
