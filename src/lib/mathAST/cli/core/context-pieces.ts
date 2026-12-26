/**
 * Les fonctions par morceaux de l'appelant, lues dans une ligne (ADR 0048 ;
 * registre-reference, étape C, PR C6a) : ce que l'Atelier faisait à la main avant
 * d'appeler le registre (`atelier/piecewise-refusals.ts`).
 *
 * Q3 du chantier `fonctions-par-morceaux` (David, 2026-11-28) : les commandes
 * d'étude REFUSENT clairement une fonction par morceaux, et une fonction qui en
 * cite une. Se calculent : les images (`f(3)`, `.eval f en x=3` — Q-C6-1, David,
 * 2026-12-02), l'ensemble (`.domain f`), une équation (`.solve f(x) = 4`).
 *
 * @module mathAST/cli/core/context-pieces
 */

import type { CalculationContext } from './calculation-context';

// =============================================================================
// Types
// =============================================================================

/** Une fonction par morceaux citée : elle-même, ou une fonction qui en cite une. */
export interface CitedPiecewise {
	readonly name: string;
	readonly itself: boolean;
}

// =============================================================================
// Fonctions
// =============================================================================

function escaped(name: string): string {
	return name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/** `name` est-il cité dans `text` (pas dans un mot plus long, ni une commande LaTeX) ? */
function cites(text: string, name: string): boolean {
	return new RegExp(`(?<![A-Za-z_\\\\])${escaped(name)}(?![A-Za-z0-9_])`).test(text);
}

/**
 * Toutes les fonctions citées dans `text` qui sont par morceaux, ou qui en citent
 * une (`g(x) = f(x) + 1`), dans l'ordre de l'appelant. `f'` compte pour f.
 */
export function piecewiseFunctionsCitedIn(
	context: CalculationContext,
	text: string
): CitedPiecewise[] {
	const found: CitedPiecewise[] = [];
	for (const [name, piecewise] of context.piecewise ?? []) {
		if (cites(text, name)) found.push({ name, itself: piecewise.itself });
	}
	return found;
}

/** La première fonction de `piecewiseFunctionsCitedIn`, ou `null`. */
export function piecewiseCitedIn(context: CalculationContext, text: string): CitedPiecewise | null {
	return piecewiseFunctionsCitedIn(context, text)[0] ?? null;
}

/** « f est définie par morceaux : .résoudre ne l'étudie pas encore. … » */
export function piecewiseCommandMessage(cited: CitedPiecewise, what: string): string {
	if (!cited.itself) {
		// Pas de `.domaine` à proposer : il ne la lit pas non plus (V180)
		return `${cited.name} cite une fonction définie par morceaux : ${what} ne l'étudie pas encore. Calcule ses images, par exemple ${cited.name}(3).`;
	}
	return `${cited.name} est définie par morceaux : ${what} ne l'étudie pas encore. Calcule ses images, par exemple ${cited.name}(3), ou son ensemble avec .domaine ${cited.name}.`;
}

/** Le refus d'une commande (`.résoudre`, `.dériver`…) dont l'argument cite une fonction par morceaux, ou `null`. */
export function piecewiseCommandRefusal(
	context: CalculationContext,
	label: string,
	argument: string
): string | null {
	const cited = piecewiseCitedIn(context, argument);
	return cited === null ? null : piecewiseCommandMessage(cited, label);
}

/**
 * Une fonction par morceaux EN ATTENTE citée (`k` pas encore là), ou `null` : son
 * image ne se calcule pas, la phrase dit ce qu'elle attend.
 */
export function pendingPiecewiseRefusal(context: CalculationContext, text: string): string | null {
	for (const [name, piecewise] of context.piecewise ?? []) {
		if (piecewise.waiting !== undefined && cites(text, name)) return piecewise.waiting;
	}
	return null;
}
