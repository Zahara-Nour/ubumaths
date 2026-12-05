/**
 * L'état d'évaluation d'UNE ligne : les valeurs, les fonctions, le mode, les
 * récurrences que lisent le parseur et les commandes, passé par
 * `CommandContext`. Le registre le construit d'après le contexte de calcul au
 * début de chaque appel et le jette ensuite (`withContext`) : ce n'est plus un
 * sac de session (PR C9b du chantier `registre-reference`, ADR 0048).
 *
 * @module mathAST/cli/core/eval-state
 */

import type { MathNode } from '../../types';
import type { EvalBindings } from '../../eval';
import type { FunctionBindings, FunctionDefinition } from '../../eval/function-bindings';
import type { Domain } from '../../domain/types';
import type { PiecewiseFunction } from './calculation-context';

// =============================================================================
// Types
// =============================================================================

/**
 * Evaluation mode for numeric results
 * - 'exact': Use Rational arithmetic when possible (e.g., 1/3 stays as fraction)
 * - 'decimal': Force decimal approximation (e.g., 1/3 becomes 0.333...)
 */
export type EvalMode = 'exact' | 'decimal';

/**
 * L'état d'évaluation d'une ligne : valeurs, fonctions, mode (construit
 * d'après le contexte de calcul, jamais gardé d'un appel à l'autre).
 */
export interface EvalState {
	/** Map of variable names to their bound MathNode values */
	bindings: Map<string, MathNode>;
	/** Map of function names to their definitions */
	functions: FunctionBindings;
	/** Set of function names for parser configuration */
	functionNames: Set<string>;
	/** Current evaluation mode (exact or decimal) */
	mode: EvalMode;
	/**
	 * Les suites RÉCURRENTES de la session (`u(n+1) = 0,5u(n)+3`), par nom. Une
	 * récurrence n'est pas une fonction de n : ses termes s'itèrent un par un
	 * (`session-sequences.ts`). Une suite explicite, elle, est une fonction de
	 * la lettre n, dans `functions`.
	 */
	recurrences: Map<string, RecurrenceSequence>;
	/**
	 * Le premier rang des suites réglé chez l'appelant (la carte de l'Atelier),
	 * quand il n'est pas 0 : `.variations u` et `.résoudre` sur les rangs partent
	 * de là. Donné par le contexte de calcul (PR C5).
	 */
	firstRanks?: ReadonlyMap<string, number>;
	/**
	 * L'ensemble des fonctions citées par la commande en cours (PR C6a) : `.domain`
	 * le croise avec le domaine de l'expression (`.domain f(x+1)`, f sur [0 ; +∞[).
	 * Posé par le registre le temps de la commande, d'après le contexte de calcul.
	 */
	studiedSet?: Domain;
	/**
	 * Les fonctions par morceaux de l'appelant (PR C6a) : `.solve` résout morceau par
	 * morceau (`piecewise-solve.ts`). Posées d'après le contexte de calcul.
	 */
	piecewise?: ReadonlyMap<string, PiecewiseFunction>;
}

/**
 * Une suite récurrente d'ordre 1 : `u(n+1) = corps`, le corps citant `u(n)`
 * (écrit comme un appel) et n ; le premier terme au rang 0 ou 1.
 */
export interface RecurrenceSequence {
	readonly body: MathNode;
	readonly firstIndex: number;
	readonly firstTerm: MathNode;
	/**
	 * La phrase de l'appelant quand la suite ne peut pas encore se calculer : sa
	 * relation ou son premier terme attend une valeur (« En attente de « b »… »,
	 * le message de sa carte). Ses termes se refusent avec elle (PR C5).
	 */
	readonly waiting?: string;
}

// =============================================================================
// Factory Functions
// =============================================================================

/**
 * Create a fresh evaluation state with default values
 * @returns New EvalState with empty bindings, no functions, and exact mode
 */
export function createEvalState(): EvalState {
	return {
		bindings: new Map(),
		functions: {},
		functionNames: new Set(),
		mode: 'exact',
		recurrences: new Map()
	};
}

// =============================================================================
// Conversion Functions
// =============================================================================

/**
 * Convert Map bindings to EvalBindings record for evaluate()
 * @param bindings - Map of variable bindings
 * @returns EvalBindings object compatible with evaluate() function
 */
export function bindingsToRecord(bindings: Map<string, MathNode>): EvalBindings {
	const record: Record<string, MathNode> = {};
	for (const [key, value] of bindings) {
		record[key] = value;
	}
	return record;
}

// =============================================================================
// Mode Operations
// =============================================================================

/**
 * Set the evaluation mode
 * @param state - Evaluation state to modify
 * @param mode - New evaluation mode
 */
export function setMode(state: EvalState, mode: EvalMode): void {
	state.mode = mode;
}

// =============================================================================
// Function Operations
// =============================================================================

/**
 * Create a function binding in the state
 * @param state - Evaluation state to modify
 * @param name - Function name (e.g., 'f', 'g')
 * @param params - Parameter names in order (e.g., ['x'] or ['x', 'y'])
 * @param expression - The function body as a MathNode
 * @param derivative - Optional pre-computed derivative expression
 * @param inverse - Optional pre-computed inverse expression
 * @param domain - Optional computed domain of definition
 */
export function createFunctionBinding(
	state: EvalState,
	name: string,
	params: readonly string[],
	expression: MathNode,
	derivative?: MathNode,
	inverse?: MathNode,
	domain?: Domain
): void {
	const definition: FunctionDefinition = {
		expression,
		parameters: params,
		...(derivative && { derivative }),
		...(inverse && { inverse }),
		...(domain && { domain })
	};

	state.functions[name] = definition;
	state.functionNames.add(name);
}

/**
 * Get a function definition from the state
 * @param state - Evaluation state
 * @param name - Function name
 * @returns The function definition or undefined if not found
 */
export function getFunction(state: EvalState, name: string): FunctionDefinition | undefined {
	return state.functions[name];
}
