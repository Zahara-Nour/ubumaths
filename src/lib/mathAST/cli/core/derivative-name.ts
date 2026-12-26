/**
 * `.dériver f` : la dérivée d'une fonction NOMMÉE garde son nom, `f′(x) = 2x` ;
 * celle d'une expression (`.dériver 2x+3`, `.dériver f(x)+1`) est rendue seule
 * (David, 2026-11-30 ; chantier `registre-reference`, comme `.réciproque`).
 *
 * Partagé par le registre (`diff.command`) et l'Atelier (`calcul.ts`), qui
 * remplace lui-même ses fonctions avant d'appeler le registre.
 */

import { toCustom } from '../../custom-generator';
import { derivativeFunc, variable } from '../../factory';
import { toLatex } from '../../latex-generator';
import type { UnderCondition } from '../../pedagogical-simplify/under-condition';

// =============================================================================
// Types
// =============================================================================

/** Ce qui est tapé après `.dériver` quand c'est un nom seul : `f`, `f(x)`, `f'`, `u_1(t)`. */
export interface TypedFunctionName {
	readonly name: string;
	/** Le nombre de primes tapées : 0 pour `f`, 1 pour `f'` */
	readonly order: number;
	/** La lettre entre parenthèses, si elle est tapée */
	readonly argument?: string;
}

/** La dérivée à nommer : `f`, d'ordre 1 (`f′`), en `x`. */
export interface DerivativeName {
	readonly name: string;
	/** L'ordre de la dérivée RENDUE : 1 pour `.dériver f`, 2 pour `.dériver f'` */
	readonly order: number;
	readonly letter: string;
}

/** Ce que la mise au nom lit et réécrit d'un résultat de `.diff`. */
interface DerivativeResult {
	readonly success: boolean;
	readonly output: string;
	readonly answer?: string;
	readonly restriction?: UnderCondition;
}

// =============================================================================
// Constantes
// =============================================================================

const NAMED = /^([A-Za-z](?:_\d+)?)('*)\s*(?:\(\s*([A-Za-z])\s*\))?$/;

/** Ce qui sépare, dans le texte de la ligne, `d/dx(…)` de la dérivée. */
const EQUALS = ' = ';

// =============================================================================
// Fonctions
// =============================================================================

/** Le nom de fonction tapé seul, ou `null` pour une expression (`f(x)+1`, `f(2x)`, `2x`). */
export function typedFunctionName(typed: string): TypedFunctionName | null {
	const match = NAMED.exec(typed.trim());
	if (match === null) return null;
	const [, name, primes, argument] = match;
	return { name, order: primes.length, ...(argument !== undefined && { argument }) };
}

/**
 * Le nom tapé désigne-t-il la fonction elle-même ? `f` ou `f(x)` pour f
 * définie en x, sans autre variable demandée. `f(t)` pour f en x est une
 * expression (Q-D1), comme `.dériver f ; t`.
 */
export function namesTheFunction(
	typed: TypedFunctionName,
	letter: string,
	variable: string | null | undefined
): boolean {
	if (typed.argument !== undefined && typed.argument !== letter) return false;
	return variable === null || variable === undefined || variable === letter;
}

/** `f'(x)`, en LaTeX et en texte. */
export function derivativeHeading(named: DerivativeName): {
	readonly latex: string;
	readonly text: string;
} {
	const node = derivativeFunc(named.name, [variable(named.letter)], named.order);
	return { latex: toLatex(node), text: toCustom(node) };
}

/**
 * Le résultat de `.diff` mis au nom de la fonction : réponse `f'(x) = 2x`,
 * texte `f'(x) = 2x` à la place de `d/dx(…) = 2x`. Un refus est rendu tel quel.
 */
export function namedDerivative<R extends DerivativeResult>(result: R, named: DerivativeName): R {
	if (!result.success || result.answer === undefined) return result;
	const heading = derivativeHeading(named);
	const equals = result.output.indexOf(EQUALS);
	return {
		...result,
		output: equals === -1 ? result.output : heading.text + result.output.slice(equals),
		answer: `${heading.latex} = ${result.answer}`,
		// `avec x > 0` recompose la réponse depuis celle de la restriction
		...(result.restriction !== undefined && {
			restriction: {
				...result.restriction,
				answer: `${heading.latex} = ${result.restriction.answer}`
			}
		})
	};
}
