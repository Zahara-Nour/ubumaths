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
import { getVariables } from '../../eval/substitute';
import { rationalOf } from '../../eval/evaluate-with-modifiers';
import type { EvalState } from '../core/eval-state';
import type { CommandResult } from '../types';

// Types

export type IntegerReading =
	| { readonly kind: 'integer'; readonly value: bigint }
	/** Lu, mais sans valeur entière : une fraction, un décimal, un négatif hors calcul */
	| { readonly kind: 'not-integer' }
	/** Illisible, ou une lettre sans valeur (`x`) : la forme attendue */
	| { readonly kind: 'unreadable' };

// Constantes

/** La borne des deux commandes : la décomposition essaie un million de diviseurs au plus. */
export const MAX_INTEGER = 10n ** 12n;

/** Au-delà de la valeur approchée, rien ne se calcule exactement (marge d'arrondi). */
const BEYOND = 2 * Number(MAX_INTEGER);

/**
 * Les raisons du calcul approché qui disent un nombre trop grand pour un flottant
 * (`2^(10^9)`, `20!`) : pas « pas un entier », mais « trop grand » (revue de K6).
 */
const OUT_OF_SCALE = /hors d.échelle|too large/i;

/** Un nombre au-delà de la borne, que l'appelant refuse par `TOO_LARGE`. */
const BEYOND_READING: IntegerReading = { kind: 'integer', value: MAX_INTEGER + 1n };

export const TOO_LARGE = 'Nombre trop grand : 1 000 000 000 000 au plus.';

// Fonctions

/**
 * La valeur entière d'un calcul tapé, ou pourquoi il n'en a pas. La valeur
 * approchée d'abord : le calcul exact de `2^(10^9)` gèle (mesuré). Au-delà de
 * la borne, ou trop grand pour un flottant (`2^(10^9)`, `20!` : le calcul
 * approché dit « hors d'échelle »), un entier au-delà de `MAX_INTEGER`, que
 * l'appelant refuse.
 */
export function readInteger(text: string, state: EvalState | undefined): IntegerReading {
	const parsed = parse(text.trim());
	if (parsed.ast === undefined || parsed.errors.length > 0) return { kind: 'unreadable' };
	const ast = withSessionValues(parsed.ast, state);
	if (getVariables(ast).size > 0) return { kind: 'unreadable' };
	try {
		const approximate = evaluate(ast, { mode: 'decimal' });
		if (approximate.status === 'unevaluable' && OUT_OF_SCALE.test(approximate.reason)) {
			return BEYOND_READING;
		}
		if (approximate.status !== 'value' || typeof approximate.value !== 'number') {
			return { kind: 'not-integer' };
		}
		if (!(Math.abs(approximate.value) <= BEYOND)) {
			return approximate.value < 0 ? { kind: 'not-integer' } : BEYOND_READING;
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
