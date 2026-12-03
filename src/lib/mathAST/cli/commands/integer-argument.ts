/**
 * L'argument entier de `.divide` et `.decompose` (K6 du chantier calculatrice,
 * Q-K6-3) : tout calcul dont la valeur exacte est un entier (`2^10`, `12*30`,
 * `sqrt(49)`), pas seulement un nombre écrit en chiffres. Les noms de l'appelant
 * sont déjà remplacés (`withContextArgument`) ; ceux d'une session, ici.
 *
 * @module mathAST/cli/commands/integer-argument
 */

import { parse } from '../core/pipeline';
import { withSessionValues } from '../core/session-values';
import { evaluate } from '../../eval';
import { rationalOf } from '../../eval/evaluate-with-modifiers';
import type { EvalState } from '../core/eval-state';
import type { CommandResult } from '../types';

// Types

export type IntegerReading =
	| { readonly kind: 'integer'; readonly value: bigint }
	/** Lu, mais sans valeur entière : une fraction, un décimal, une lettre libre */
	| { readonly kind: 'not-integer' }
	| { readonly kind: 'unreadable' };

// Constantes

/** La borne des deux commandes : la décomposition essaie un million de diviseurs au plus. */
export const MAX_INTEGER = 10n ** 12n;

/** Au-delà de la valeur approchée, rien ne se calcule exactement (marge d'arrondi). */
const BEYOND = 2 * Number(MAX_INTEGER);

export const TOO_LARGE = 'Nombre trop grand : 1 000 000 000 000 au plus.';

// Fonctions

/**
 * La valeur entière d'un calcul tapé, ou pourquoi il n'en a pas. La valeur
 * approchée d'abord : le calcul exact de `2^(10^9)` gèlerait avant que la borne
 * ne soit lue (mesuré) ; au-delà, l'entier rendu dépasse `MAX_INTEGER` et
 * l'appelant le refuse.
 */
export function readInteger(text: string, state: EvalState | undefined): IntegerReading {
	const parsed = parse(text.trim());
	if (parsed.ast === undefined || parsed.errors.length > 0) return { kind: 'unreadable' };
	const ast = withSessionValues(parsed.ast, state);
	try {
		const approximate = evaluate(ast, { mode: 'decimal' });
		if (approximate.status !== 'value' || typeof approximate.value !== 'number') {
			return { kind: 'not-integer' };
		}
		if (!(Math.abs(approximate.value) <= BEYOND)) {
			return { kind: 'integer', value: (approximate.value < 0 ? -1n : 1n) * (MAX_INTEGER + 1n) };
		}
		const exact = evaluate(ast, { mode: 'exact' });
		const value = exact.status === 'value' ? rationalOf(exact.node) : null;
		if (value === null || value.d !== 1n) return { kind: 'not-integer' };
		return { kind: 'integer', value: value.n };
	} catch {
		return { kind: 'not-integer' };
	}
}

/** Un refus de la commande, avec sa phrase. */
export function integerRefusal(message: string): CommandResult {
	return { success: false, output: '', error: { code: 'INPUT_REFUSED', message } };
}
