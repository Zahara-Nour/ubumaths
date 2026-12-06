/**
 * `.seuil` et `.somme` d'une suite (K10b du chantier calculatrice, phase 0 de
 * K10 validée par David le 2026-12-06 : Q-K10-5 (a), Q-K10-6 (a)).
 *
 * - `.seuil u(n) < 0.01` : le premier rang n, depuis le premier terme, où la
 *   condition est vraie — l'algorithme du cours, termes calculés un par un ;
 *   au-delà de mille termes, « Pas atteint avant n = 1000. ».
 * - `.somme u de 0 à 10` : u(0) + … + u(10), exacte si tous les termes le
 *   sont, approchée sinon ; mille termes au plus.
 *
 * Les termes viennent de `sequence-walk.ts`, en une passe. La comparaison est
 * exacte quand les termes et la condition le sont (`u(n) ⩽ 1/8` s'arrête juste
 * sur 1/8), approchée sinon. En langue interne (point décimal) : la porte écrit
 * à la française.
 *
 * @module cli/core/threshold-sum
 */

import type { MathNode, RelationNode } from '../../types';
import type { Rational } from '../../normal/types';
import type { EvalState } from './eval-state';
import { compile } from '../../eval/compile';
import { getVariables, substitute } from '../../eval/substitute';
import { number, variable } from '../../factory';
import { isFunction, isVariable } from '../../guards';
import { mapNode } from '../../transforms';
import { rationalToNode } from '../../common/numeric';
import { addRational, compareRational, fromInteger, rationalToNumber } from '../../normal/rational';
import { toCustom } from '../../custom-generator';
import {
	INDEX,
	MAX_TERMS,
	isSessionSequence,
	sequenceTermsAsCalls,
	withFunctionsReplaced,
	type SequenceRead
} from './session-sequences';
import { MAX_LARGE_TERM_CHARACTERS, readable, sizeOf } from './recurrence-exact';
import { sequenceWalker, type SequenceWalker, type WalkedTerm } from './sequence-walk';
import { MAX_EXACT_CHARACTERS, isTooLongToCompute } from '../exact-size';

// =============================================================================
// Types
// =============================================================================

/** Les comparateurs d'un seuil, écrits en langue interne. */
export type ThresholdComparator = '<' | '>' | '<=' | '>=';

/** `.seuil` lu : les deux membres, tels que tapés, et le comparateur. */
export interface ThresholdReading {
	readonly left: string;
	readonly comparator: ThresholdComparator;
	readonly right: string;
}

/** `.somme` lue : le nom de la suite et les bornes tapées. */
export interface SumReading {
	readonly name: string;
	readonly from: string;
	readonly to: string;
}

/** Un terme d'une suite au rang trouvé, pour la phrase sous la réponse. */
export interface ThresholdTerm {
	readonly name: string;
	readonly term: WalkedTerm;
	readonly decimalWritten: boolean;
}

/** Le seuil trouvé : le rang, et les termes du rang d'avant et du rang trouvé. */
export interface ThresholdFound {
	readonly rank: number;
	readonly previous: readonly ThresholdTerm[];
	readonly found: readonly ThresholdTerm[];
}

/** La somme : exacte (fraction lisible), ou sa valeur approchée seule. */
export interface SumFound {
	readonly exact: Rational | null;
	readonly value: number;
	readonly decimalWritten: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

export const THRESHOLD_USAGE = 'Écris par exemple .seuil u(n) < 0,01.';

export const SUM_USAGE = 'Écris par exemple .somme u de 0 à 10.';

/** Une somme : mille termes au plus (Q-K10-6 (a)), comme le calcul des termes. */
export const SUM_MAX_TERMS = MAX_TERMS;

/** Les comparateurs tapés, et leur écriture interne. */
const COMPARATORS: Readonly<Record<string, ThresholdComparator>> = {
	'<': '<',
	'>': '>',
	'<=': '<=',
	'>=': '>=',
	'⩽': '<=',
	'⩾': '>=',
	'≤': '<=',
	'≥': '>='
};

/** Un comparateur (le plus long d'abord), ou une égalité qui n'en est pas un. */
const COMPARATOR = /<=|>=|⩽|⩾|≤|≥|<|>/g;

/** `u de 0 à 10`, `u(n) de 0 à 10`, `u_n de 0 à 10`. */
const SUM_COMMAND = /^(\S+?)(?:\(n\)|_n|_\{n\})?\s+de\s+(\S+)\s+à\s+(\S+)$/;

/** Une lettre seule : le nom d'une suite. */
const SEQUENCE_NAME = /^[A-Za-z]$/;

/** Deux membres plus proches que ça (en relatif) se comparent en fractions. */
const CLOSE = 1e-9;

/** Le terme d'une suite dans la condition, tel que le parcours le remplace. */
const TERM_PREFIX = '__term_';

// =============================================================================
// Fonctions — lire
// =============================================================================

/**
 * Ce que dit `.seuil …` : les deux membres et le comparateur, ou le refus.
 *
 * @example
 * readThreshold('u(n) < 0.01') // { ok: true, value: { left: 'u(n)', comparator: '<', right: '0.01' } }
 * readThreshold('u(n) = 3')    // { ok: false, message: 'Un seuil compare avec <, >, ⩽ ou ⩾ : …' }
 */
export function readThreshold(argument: string): SequenceRead<ThresholdReading> {
	// Les comparateurs de MathLive (`\\le`, `\\geqslant`) : ceux du texte
	const text = argument
		.replace(/\\(?:leqslant|leq|le)(?![A-Za-z])/g, '<=')
		.replace(/\\(?:geqslant|geq|ge)(?![A-Za-z])/g, '>=')
		.replace(/\\lt(?![A-Za-z])/g, '<')
		.replace(/\\gt(?![A-Za-z])/g, '>')
		.trim();
	if (text === '') return { ok: false, message: THRESHOLD_USAGE };
	const found = [...text.matchAll(COMPARATOR)];
	if (found.length === 0) {
		return {
			ok: false,
			message: 'Un seuil compare avec <, >, ⩽ ou ⩾ : écris par exemple .seuil u(n) < 0,01.'
		};
	}
	if (found.length > 1) {
		return { ok: false, message: 'Un seuil a un seul comparateur : .seuil u(n) < 0,01.' };
	}
	const [match] = found;
	const index = match.index ?? 0;
	const left = text.slice(0, index).trim();
	const right = text.slice(index + match[0].length).trim();
	if (left === '' || right === '') return { ok: false, message: THRESHOLD_USAGE };
	return { ok: true, value: { left, comparator: COMPARATORS[match[0]], right } };
}

/**
 * Ce que dit `.somme …` : le nom et les bornes, ou le refus.
 *
 * @example
 * readSum('u de 0 à 10')      // { ok: true, value: { name: 'u', from: '0', to: '10' } }
 * readSum('2n+1 de 0 à 10')   // { ok: false, message: 'On somme les termes d’une suite nommée…' }
 */
export function readSum(argument: string): SequenceRead<SumReading> {
	const text = argument.trim();
	if (text === '') return { ok: false, message: SUM_USAGE };
	const full = SUM_COMMAND.exec(text);
	const name = full === null ? text.split(/\s+de\s+/)[0] : full[1];
	if (!SEQUENCE_NAME.test(name.replace(/\(n\)$|_n$|_\{n\}$/, ''))) {
		const range = /\s+de\s+(\S+)\s+à\s+(\S+)$/.exec(text);
		return {
			ok: false,
			message: `On somme les termes d’une suite nommée : définis-la d’abord, par exemple u(n) = ${name}, puis .somme u${range === null ? ' de 0 à 10' : ` de ${range[1]} à ${range[2]}`}.`
		};
	}
	if (full === null) return { ok: false, message: SUM_USAGE };
	return { ok: true, value: { name: full[1], from: full[2], to: full[3] } };
}

// =============================================================================
// Fonctions — la condition
// =============================================================================

/** La condition prête : ses deux membres, où les termes de rang n sont des lettres. */
export interface PreparedCondition {
	readonly left: MathNode;
	readonly right: MathNode;
	readonly comparator: ThresholdComparator;
	/** Les suites citées, dans l'ordre où la condition les écrit */
	readonly names: readonly string[];
}

/**
 * Les deux membres lus, prêts à comparer rang après rang : `u(n)` (ou `u_n`)
 * devient une lettre que le parcours remplace ; les fonctions et les valeurs
 * de la session, leur formule. Un terme d'un autre rang (`u(n+1)`), une lettre
 * sans valeur, une condition sans suite sont refusés.
 */
export function prepareCondition(
	relation: Pick<RelationNode, 'left' | 'right'>,
	comparator: ThresholdComparator,
	state: EvalState
): SequenceRead<PreparedCondition> {
	const names: string[] = [];
	let failure: string | null = null;
	const prepare = (side: MathNode): MathNode => {
		const called = sequenceTermsAsCalls(side, state);
		const replaced = mapNode(called, (node) => {
			if (failure !== null || !isFunction(node) || !isSessionSequence(state, node.name)) {
				return node;
			}
			const [argument] = node.args;
			if (node.args.length !== 1 || !isVariable(argument) || argument.name !== INDEX) {
				failure = `Le seuil compare les termes de rang n : écris ${node.name}(n), pas ${toCustom(node)}.`;
				return node;
			}
			if (!names.includes(node.name)) names.push(node.name);
			return variable(`${TERM_PREFIX}${node.name}`);
		});
		// n est le rang qu'on parcourt, même si la session lui donne une valeur
		const values = Object.fromEntries([...state.bindings].filter(([letter]) => letter !== INDEX));
		return substitute(withFunctionsReplaced(replaced, state), values);
	};
	const left = prepare(relation.left);
	const right = prepare(relation.right);
	if (failure !== null) return { ok: false, message: failure };
	if (names.length === 0) {
		return {
			ok: false,
			message: 'La condition cite les termes d’une suite : .seuil u(n) < 0,01, par exemple.'
		};
	}
	for (const side of [left, right]) {
		const unknown = [...getVariables(side)].find(
			(letter) => letter !== INDEX && !letter.startsWith(TERM_PREFIX)
		);
		if (unknown !== undefined) return { ok: false, message: `« ${unknown} » n’a pas de valeur.` };
	}
	return { ok: true, value: { left, right, comparator, names } };
}

// =============================================================================
// Fonctions — calculer
// =============================================================================

/** Les parcours des suites citées, ou le premier refus. */
function walkersOf(
	state: EvalState,
	names: readonly string[]
): SequenceRead<readonly SequenceWalker[]> {
	const walkers: SequenceWalker[] = [];
	for (const name of names) {
		const walker = sequenceWalker(state, name);
		if (!walker.ok) return walker;
		walkers.push(walker.value);
	}
	return { ok: true, value: walkers };
}

/** La phrase du seuil non atteint, et pourquoi si un terme manque en chemin. */
function notReachedMessage(limit: number, reason: string | null): string {
	return reason === null
		? `Pas atteint avant n = ${limit}.`
		: `Pas atteint avant n = ${limit} : ${reason.charAt(0).toLowerCase()}${reason.slice(1)}`;
}

/**
 * Le premier rang où la condition est vraie, depuis le plus grand des premiers
 * rangs des suites citées, mille rangs au plus.
 */
export function findThreshold(
	state: EvalState,
	condition: PreparedCondition
): SequenceRead<ThresholdFound> {
	const walkers = walkersOf(state, condition.names);
	if (!walkers.ok) return walkers;
	const start = Math.max(...walkers.value.map((walker) => walker.firstIndex));
	const limit = start + MAX_TERMS;
	const compiled = compiledSides(condition);
	if (!compiled.ok) return compiled;
	let previous: ThresholdTerm[] = [];
	for (let rank = start; rank < limit; rank++) {
		const terms: ThresholdTerm[] = [];
		for (const walker of walkers.value) {
			const term = walker.termAt(rank);
			if (!term.ok) return { ok: false, message: notReachedMessage(rank, term.message) };
			terms.push({ name: walker.name, term: term.value, decimalWritten: walker.decimalWritten });
		}
		if (holds(condition, compiled.value, rank, terms)) {
			return { ok: true, value: { rank, previous, found: terms } };
		}
		previous = terms;
	}
	return { ok: false, message: notReachedMessage(limit, null) };
}

/** Les deux membres compilés pour les flottants. */
function compiledSides(condition: PreparedCondition): SequenceRead<{
	readonly left: (vars: Record<string, number>) => number;
	readonly right: (vars: Record<string, number>) => number;
}> {
	try {
		return { ok: true, value: { left: compile(condition.left), right: compile(condition.right) } };
	} catch {
		return { ok: false, message: 'La condition ne se calcule pas.' };
	}
}

/** La condition au rang `rank` : exacte si tout l'est, approchée sinon. */
function holds(
	condition: PreparedCondition,
	compiled: {
		readonly left: (vars: Record<string, number>) => number;
		readonly right: (vars: Record<string, number>) => number;
	},
	rank: number,
	terms: readonly ThresholdTerm[]
): boolean {
	const vars: Record<string, number> = { [INDEX]: rank };
	for (const { name, term } of terms) vars[`${TERM_PREFIX}${name}`] = term.value;
	const left = compiled.left(vars);
	const right = compiled.right(vars);
	const difference = left - right;
	// Les flottants tranchent quand les deux membres sont nettement séparés ; près de
	// l'égalité (`u(n) ⩽ 1/8`) ou au-delà d'un flottant, les fractions (revue de K10b :
	// en fractions à chaque rang, `t(n)^n > 10^300` calculait 480 000 chiffres)
	const separated =
		Number.isFinite(difference) &&
		Math.abs(difference) > CLOSE * Math.max(1, Math.abs(left), Math.abs(right));
	const sign = separated
		? Math.sign(difference)
		: (exactComparison(condition, rank, terms) ??
			(Number.isNaN(difference) ? null : Math.sign(difference)));
	// Une condition qui n'a pas de sens à ce rang (`ln` d'un négatif) n'est pas vraie
	if (sign === null) return false;
	switch (condition.comparator) {
		case '<':
			return sign < 0;
		case '>':
			return sign > 0;
		case '<=':
			return sign <= 0;
		case '>=':
			return sign >= 0;
	}
}

/** Le signe de gauche − droite en fractions, ou `null` si un terme ou un membre n'est pas exact. */
function exactComparison(
	condition: PreparedCondition,
	rank: number,
	terms: readonly ThresholdTerm[]
): number | null {
	const values: Record<string, MathNode> = { [INDEX]: number(String(rank)) };
	for (const { name, term } of terms) {
		if (term.exact === null) return null;
		values[`${TERM_PREFIX}${name}`] = rationalToNode(term.exact);
	}
	const sides = [condition.left, condition.right].map((side) => substitute(side, values));
	// Un calcul exact qui figerait la page n'est pas tenté : les flottants décident
	if (sides.some(isTooLongToCompute)) return null;
	const [left, right] = sides.map((side) => readable(side, MAX_LARGE_TERM_CHARACTERS));
	if (left === null || right === null) return null;
	return compareRational(left, right);
}

/**
 * u(from) + … + u(to) : en fractions tant que chaque terme en est une (la
 * somme gardée si elle reste lisible), en flottants sinon.
 */
export function sequenceSum(
	state: EvalState,
	name: string,
	from: number,
	to: number
): SequenceRead<SumFound> {
	const walker = sequenceWalker(state, name);
	if (!walker.ok) return walker;
	let exact: Rational | null = fromInteger(0);
	let value = 0;
	for (let rank = from; rank <= to; rank++) {
		const term = walker.value.termAt(rank);
		if (!term.ok) return term;
		// Un terme explicite sans valeur (`1/n` en 0) : la somme n'en a pas
		if (!Number.isFinite(term.value.value) && term.value.exact === null) {
			return { ok: false, message: missingTermMessage(name, rank) };
		}
		value += term.value.value;
		exact =
			exact === null || term.value.exact === null ? null : addRational(exact, term.value.exact);
	}
	const readableSum = exact !== null && sizeOf(exact) <= MAX_EXACT_CHARACTERS ? exact : null;
	return {
		ok: true,
		value: {
			exact: readableSum,
			// La somme exacte trop longue garde une valeur juste, pas l'addition des flottants
			value: exact === null ? value : rationalToNumber(exact),
			decimalWritten: walker.value.decimalWritten
		}
	};
}

// =============================================================================
// Fonctions — les phrases
// =============================================================================

/** Un terme d'une suite explicite sans valeur (`u(0)` de `1/n`). */
export function missingTermMessage(name: string, rank: number): string {
	return `${name}(${rank}) n'a pas de valeur.`;
}

/** Une suite inconnue dans `.somme` ou `.seuil`. */
export function unknownSequenceMessage(name: string): string {
	return `« ${name} » n’existe pas : définis-la d’abord, par exemple ${name}(n) = 2n + 1.`;
}

/** Un nom qui n'est pas une suite (`.somme f de 0 à 3`). */
export function notASequenceMessage(name: string): string {
	return `On somme les termes d’une suite : « ${name} » n’en est pas une.`;
}

export function sumStartMessage(name: string, firstRank: number): string {
	return `${name} commence au rang ${firstRank} : la somme part de ${firstRank} au plus tôt.`;
}

export function sumIntegerMessage(): string {
	return 'Un rang est un nombre entier : écris par exemple .somme u de 0 à 10.';
}

export function sumOrderMessage(): string {
	return 'La fin doit être après le début.';
}

export function tooManyTermsMessage(count: number): string {
	return `Cette somme aurait ${count} termes, au plus ${SUM_MAX_TERMS}.`;
}

/** Le rang n tel que la réponse l'écrit. */
export function thresholdAnswer(rank: number): string {
	return `n = ${rank}`;
}
