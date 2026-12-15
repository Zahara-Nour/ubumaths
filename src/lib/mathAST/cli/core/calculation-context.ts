/**
 * Le contexte de calcul (ADR 0048) : ce qu'un calcul a le droit de savoir des
 * objets de l'appelant. Le registre le reçoit avec la ligne, à chaque appel, et
 * ne retient rien ensuite ; c'est la mémoire des objets qui le fabrique.
 *
 * Étape C du chantier `registre-reference`, PR C1 : il porte ce que l'Atelier
 * recopiait dans le sac du registre — les valeurs, les fonctions et les suites
 * explicites PRÊTES. Il grossit ensuite famille par famille : les objets en
 * attente d'une valeur (PR C3), les récurrences et le premier rang des suites
 * (PR C5), les ensembles « sur » (PR C6a), les réciproques (PR C6b), les listes
 * (PR C7a)…
 *
 * @module mathAST/cli/core/calculation-context
 */

import type { MathNode } from '../../types';
import type { Domain } from '../../domain/types';
import type { RenderedStep } from '../../common/step-renderer-base';
import type { FunctionBindings } from '../../eval/function-bindings';
import type { KnownKind } from './definition-line';
import type { AngleUnit } from './angle-unit';
import type { EvalMode, RecurrenceSequence } from './eval-state';
import type { QuantityAnswer } from '../quantities';
import type { ContextList } from './context-lists';

/** L'ensemble de définition d'une fonction de l'appelant, quand ce n'est pas son domaine naturel. */
export interface FunctionSet {
	/** L'ensemble : celui écrit après « sur » ou « pour », croisé avec l'ensemble hérité. */
	readonly domain: Domain;
	/** Écrit par l'élève (`chosen`), ou venu des fonctions que la définition cite (`inherited`). */
	readonly origin: 'chosen' | 'inherited';
	/** Hérité d'une composée (`g(x) = f(2x)`) : « 2x doit être dans [0 ; +∞[ ». */
	readonly conditions: readonly string[];
	/** La fonction est prête : `.domain f` répond la phrase de son ensemble. */
	readonly ready: boolean;
}

/** Une fonction par morceaux de l'appelant, ou une fonction qui en cite une. */
export interface PiecewiseFunction {
	/** Écrite par morceaux elle-même ; `false` : elle cite une fonction par morceaux. */
	readonly itself: boolean;
	/** Prête : `.domain f` répond la réunion des conditions de ses morceaux. */
	readonly ready: boolean;
	/** La lettre dans laquelle elle est écrite (`g(t) = …` : `t`). */
	readonly letter: string;
	/** En attente d'une valeur : la phrase qui dit ce qu'elle attend. */
	readonly waiting?: string;
	/** Prête et écrite par morceaux : chaque morceau, sa formule en x et son ensemble. */
	readonly pieces?: readonly { readonly value: MathNode; readonly domain: Domain }[];
}

/**
 * La réciproque d'une fonction de l'appelant, calculée par lui : sa formule et son
 * ensemble de départ, la ligne de `.reciprocal f` — ou la phrase du refus (f pas
 * bijective, pas une fonction, « n'existe pas »…).
 */
export type ContextReciprocal =
	| {
			readonly ok: true;
			/** La formule de f⁻¹, en x ; les valeurs que f cite y gardent leur lettre. */
			readonly formula: MathNode;
			/** L'ensemble de départ f(I) ; `null` : ℝ (ou un ensemble que l'appelant ne relit pas). */
			readonly departure: Domain | null;
			/** La ligne de `.reciprocal f`, en texte : `f⁻¹(x) = (x-3)/2, ℝ → ℝ`. */
			readonly output: string;
			/** La même, en LaTeX. */
			readonly answer: string;
			/** Résoudre y = f(x), renommer, dire les ensembles. */
			readonly steps: readonly RenderedStep[];
			/** « Étapes faites avec a = 2 ; la carte f⁻¹ suit les curseurs. » */
			readonly note?: string;
	  }
	| {
			readonly ok: false;
			readonly message: string;
			/** Le message cite des formules en `$…$` (réciproques par intervalle). */
			readonly formulas?: true;
	  };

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
	 * L'ensemble de définition des fonctions qui en ont un, par nom d'objet (`f`,
	 * et les cartes `f'`, `f^-1`) — PR C6a : écrit après « sur » ou « pour », hérité
	 * des fonctions citées, borne lue avec les valeurs du moment. Une image hors de
	 * l'ensemble se refuse, `.solve` et `.variations` étudient dessus
	 * (`context-sets.ts`). Absent : toutes sur leur domaine naturel.
	 */
	readonly sets?: ReadonlyMap<string, FunctionSet>;
	/**
	 * Les fonctions par morceaux, et celles qui en citent une, par nom (PR C6a) :
	 * les commandes d'étude les refusent, `.solve` résout morceau par morceau
	 * (`context-pieces.ts`). Leur formule est dans `functions`. Absent : aucune.
	 */
	readonly piecewise?: ReadonlyMap<string, PiecewiseFunction>;
	/**
	 * La réciproque d'un objet de l'appelant, calculée QUAND une ligne la cite
	 * (PR C6b) — `f⁻¹(5)`, `.variations f⁻¹`, `.reciprocal f sur I` : le registre
	 * remplace `f⁻¹` par sa formule, étudie sur son ensemble de départ, dit le
	 * refus (`context-reciprocals.ts`). Sans `on` : la réciproque telle qu'elle se
	 * cite (celle de la carte `f⁻¹` si elle est posée sur un intervalle) ; avec :
	 * sur l'intervalle tapé, croisé avec l'ensemble de f. Absent : pas de réciproque.
	 */
	readonly reciprocals?: (base: string, on?: string) => ContextReciprocal;
	/**
	 * Les listes de l'appelant qui ont un contenu, par nom (PR C7a) : leurs nombres
	 * et la ligne de la grille de chacun. Lues QUAND une ligne en a besoin — une
	 * liste suit des cellules que le contexte ne voit pas changer. `.stats L` et
	 * `.linreg L : M` lisent leurs valeurs, toute autre ligne qui en cite une comme
	 * un nombre est refusée (`context-lists.ts`). Absent : aucune liste.
	 */
	readonly lists?: () => ReadonlyMap<string, ContextList>;
	/**
	 * La loi RETENUE d'une variable aléatoire de l'appelant (PR C8b, Q-C8-3) : la
	 * ligne de tête du bloc ```loi (`X ~ B(10 ; 0,3)`) qu'une commande de loi a
	 * rendue (`law.head`) et que l'outil garde à côté de ses objets. `P(X ⩽ 3)`
	 * tapé seul la relit. Absent : aucune loi.
	 */
	readonly lawOf?: (variable: string) => string | undefined;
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
	/**
	 * Le mode exact / décimal de l'appelant (ADR 0048 ; PR C9a) : tenu par sa mémoire
	 * des objets, réglé par `.mode` (le registre le dit dans `ReplExecutionResult.mode`).
	 * Absent : exact.
	 */
	readonly mode?: EvalMode;
	/**
	 * La dernière réponse de l'appelant (PR C9a, Q-C9-1 (a)) : ce que reprend une
	 * commande sans expression (`.arbre`) et `.convert`. Tenue par sa mémoire des
	 * objets ; le registre rend la nouvelle dans `ReplExecutionResult.lastAnswer`.
	 */
	readonly previous?: LastAnswer;
}

/**
 * La dernière réponse d'une console (PR C9a) : sa dernière expression, et sa
 * dernière grandeur avec l'écriture que l'élève en a vue (une durée composée).
 */
export interface LastAnswer {
	readonly expression?: MathNode;
	readonly quantity?: MathNode;
	readonly written?: QuantityAnswer;
}

/**
 * Le contexte vide : aucun objet, mode exact, pas de dernière réponse. C'est
 * celui d'un appel sans contexte (PR C9b) — le corpus, les questions du
 * Grapheur : une ligne seule, rien d'avant.
 */
export const NO_CONTEXT: CalculationContext = Object.freeze({
	values: new Map(),
	functions: Object.freeze({}),
	names: new Map()
});
