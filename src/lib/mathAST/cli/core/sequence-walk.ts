/**
 * Les termes d'une suite de la session, lus rang après rang en UNE passe
 * (K10b du chantier calculatrice : `.seuil` et `.somme`).
 *
 * `u(k)` tapé seul itère depuis le premier terme : mille appels pour mille
 * rangs coûtaient 5 s (mesuré le 2026-12-06, `u(n+1) = 0,5u(n) + 3`). Ici, le
 * terme suivant part du précédent. Chaque terme a sa valeur approchée et, tant
 * qu'il s'écrit, sa fraction exacte (V159) ; au-delà, l'itération continue en
 * flottants, comme `recurrenceTerm`.
 *
 * @module cli/core/sequence-walk
 */

import type { MathNode } from '../../types';
import type { Rational } from '../../normal/types';
import type { EvalState } from './eval-state';
import { bindingsToRecord } from './eval-state';
import { compile } from '../../eval/compile';
import { getVariables, substitute } from '../../eval/substitute';
import { number } from '../../factory';
import { rationalToNumber } from '../../normal/rational';
import {
	INDEX,
	PREVIOUS_TERM,
	compiledStep,
	compiledValue,
	explicitSequenceBody,
	isExplicitSequence,
	type SequenceRead
} from './session-sequences';
import {
	MAX_LARGE_TERM_CHARACTERS,
	exactRecurrenceTerms,
	notRealTermMessage,
	readable,
	tooLargeTermMessage,
	writesDecimal
} from './recurrence-exact';
import { MAX_EXACT_CHARACTERS } from '../exact-size';

// =============================================================================
// Types
// =============================================================================

/**
 * Un terme : sa fraction exacte s'il en a une lisible, et sa valeur approchée
 * (NaN pour un terme explicite sans valeur, `u(0)` de `1/n`).
 */
export interface WalkedTerm {
	readonly rank: number;
	readonly exact: Rational | null;
	readonly value: number;
}

/** Une suite qu'on parcourt : `termAt` se demande à des rangs croissants. */
export interface SequenceWalker {
	readonly name: string;
	readonly firstIndex: number;
	/** La suite s'écrit avec des décimaux (`0,5u(n) + 3`) : ses termes exacts aussi. */
	readonly decimalWritten: boolean;
	/** Le terme de rang `rank` (⩾ au précédent demandé), ou le refus qui dit pourquoi. */
	termAt(rank: number): SequenceRead<WalkedTerm>;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Le parcours de la suite `name` de la session, ou le refus (pas une suite,
 * premier terme manquant, lettre sans valeur).
 */
export function sequenceWalker(state: EvalState, name: string): SequenceRead<SequenceWalker> {
	const recurrence = state.recurrences.get(name);
	if (recurrence !== undefined) return recurrenceWalker(state, name);
	if (isExplicitSequence(state, name)) return explicitWalker(state, name);
	return { ok: false, message: `« ${name} » n'est pas une suite.` };
}

/** Une récurrence : la fraction exacte tant qu'elle s'écrit, puis les flottants. */
function recurrenceWalker(state: EvalState, name: string): SequenceRead<SequenceWalker> {
	const sequence = state.recurrences.get(name);
	if (sequence === undefined) return { ok: false, message: `« ${name} » n'est pas une suite.` };
	if (sequence.waiting !== undefined) return { ok: false, message: sequence.waiting };
	const step = compiledStep(state, name, sequence);
	if (!step.ok) return step;
	const first = compiledValue(state, sequence.firstTerm);
	if (first === null) {
		return { ok: false, message: `Le premier terme de ${name} n'est pas un nombre.` };
	}
	const firstTerm = substitute(sequence.firstTerm, bindingsToRecord(state.bindings));
	// Les termes qu'un flottant ne tient plus se calculent encore exactement
	// (V160), jusqu'à la même borne que `u(12)` tapé seul
	const exactTerms = exactRecurrenceTerms(
		{
			step: step.value.node,
			indexName: INDEX,
			previousName: PREVIOUS_TERM,
			firstIndex: sequence.firstIndex,
			firstTerm
		},
		MAX_LARGE_TERM_CHARACTERS
	);
	const firstIndex = sequence.firstIndex;
	let current: WalkedTerm | null = null;
	let failure: string | null = null;
	let exactAlive = true;

	const advance = (): SequenceRead<WalkedTerm> => {
		const rank = current === null ? firstIndex : current.rank + 1;
		const exact = exactAlive ? (exactTerms.next().value ?? null) : null;
		if (exact === null) exactAlive = false;
		let value: number;
		if (exact !== null) value = rationalToNumber(exact);
		else if (current === null) value = first;
		else value = step.value.compute({ [INDEX]: rank - 1, [PREVIOUS_TERM]: current.value });
		if (exact === null && !Number.isFinite(value)) {
			return {
				ok: false,
				message: Number.isNaN(value)
					? notRealTermMessage(name, rank)
					: tooLargeTermMessage(name, rank)
			};
		}
		current = { rank, exact, value };
		return { ok: true, value: current };
	};

	return {
		ok: true,
		value: {
			name,
			firstIndex,
			decimalWritten: writesDecimal(step.value.node, firstTerm),
			termAt(rank) {
				if (failure !== null) return { ok: false, message: failure };
				while (current === null || current.rank < rank) {
					const next = advance();
					if (!next.ok) {
						failure = next.message;
						return next;
					}
				}
				return { ok: true, value: current };
			}
		}
	};
}

/** Une suite explicite : chaque terme se calcule seul, d'après sa formule. */
function explicitWalker(state: EvalState, name: string): SequenceRead<SequenceWalker> {
	const body = explicitSequenceBody(state, name);
	if (body === null) return { ok: false, message: `« ${name} » n'est pas une suite.` };
	const unknown = [...getVariables(body)].find((letter) => letter !== INDEX);
	if (unknown !== undefined) {
		return { ok: false, message: `${name}(n) cite ${unknown}, qui n'a pas de valeur.` };
	}
	let compute: (vars: Record<string, number>) => number;
	try {
		compute = compile(body);
	} catch {
		return { ok: false, message: `Les termes de ${name} ne se calculent pas.` };
	}
	return {
		ok: true,
		value: {
			name,
			firstIndex: state.firstRanks?.get(name) ?? 0,
			decimalWritten: writesDecimal(body),
			termAt(rank) {
				const exact = readable(termOf(body, rank), MAX_EXACT_CHARACTERS);
				// Un terme sans valeur (`1/n` en 0) n'arrête pas le parcours : les suivants se
				// calculent sans lui. Sa valeur est NaN ; le seuil y lit une condition fausse,
				// la somme le refuse (revue de K10b)
				const value = exact === null ? compute({ [INDEX]: rank }) : rationalToNumber(exact);
				return { ok: true, value: { rank, exact, value: Number.isFinite(value) ? value : NaN } };
			}
		}
	};
}

/** La formule au rang `rank`. */
function termOf(body: MathNode, rank: number): MathNode {
	return substitute(body, { [INDEX]: number(String(rank)) });
}
