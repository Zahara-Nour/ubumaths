/**
 * n est un RANG (chantier `registre-reference`, PR « n entier », phase 0
 * validée par David le 2026-12-01) : quand une ligne appelle une suite
 * explicite (`u(n)`, `u_n`), n est un entier, à partir du premier rang de la
 * suite. `.résoudre` résout sur ℝ avec le moteur, puis ramène l'ensemble aux
 * rangs entiers : `S = {5}`, `n ≥ 50`, `1 ≤ n ≤ 3`, « aucun rang » (et pourquoi),
 * « tous les rangs ».
 *
 * Partagé par le registre (`solve.command.ts`) et l'Atelier (`calcul.ts`) : un
 * seul calcul, une seule écriture. Le seuil en ln (`2^n > 100` → `n > ln(100)/
 * ln(2) ≈ 6,64`) reste tel que le moteur l'écrit (tranché) : `solveOnRanks`
 * rend alors `null`, et la ligne garde sa réponse.
 */

import type { MathNode, RelationNode } from '../../types';
import type { Rational } from '../../normal/types';
import type { Domain, Endpoint } from '../../domain/types';
import type { Solution } from '../../solve/types';
import { compile } from '../../eval/compile';
import { evaluate } from '../../eval/evaluate';
import { getVariables, substitute } from '../../eval/substitute';
import { exactValueToShow } from '../../eval/exact-value';
import { extractExactRational, numericNode } from '../../common/numeric';
import { subtract } from '../../factory';
import { isInfinity } from '../../guards';
import { toCustom } from '../../custom-generator';
import { solve } from '../../solve';
import { hasPeriodicFamily, isSolverFailure } from '../../solve/types';
import { solveInequality } from '../../solve/inequality';
import { intersect } from '../../domain/algebra';
import { computeDomain } from '../../domain/compute';
import { parseStudentDomain } from '../../domain/validation/parse-student-domain';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import { inequalityThresholdText, logarithmicBounds } from '../commands/solve-latex';

// =============================================================================
// Types
// =============================================================================

/** La réponse sur les rangs, ou le refus à dire tel quel. */
export type RankAnswer =
	| {
			readonly ok: true;
			/** La réponse brute, en LaTeX */
			readonly latex: string;
			/** La même, en texte */
			readonly text: string;
			/** Ce qui a été écarté, et pourquoi */
			readonly note?: string;
	  }
	| { readonly ok: false; readonly message: string };

/** Des rangs consécutifs, de `from` à `to` compris (`to` peut valoir +∞). */
export interface RankRun {
	readonly from: number;
	readonly to: number;
}

/** Ce qu'on sait d'une valeur : un entier, pas un entier, ou on ne sait pas trancher. */
type IntegerReading =
	| { readonly kind: 'integer'; readonly value: number }
	| { readonly kind: 'other' }
	| { readonly kind: 'near'; readonly value: number };

// =============================================================================
// Constantes
// =============================================================================

/** La lettre du rang. */
export const RANK = 'n';

/** Le refus d'une ligne sur les rangs qui garde une autre lettre que n. */
export const OTHER_LETTERS_ON_RANKS =
	'Je ne sais pas résoudre sur les rangs une ligne qui a une autre lettre que n.';

/** Les premiers termes calculés pour confirmer le premier rang lu sur l'ensemble. */
const CHECKED_TERMS = 200;

/** Écart sous lequel un flottant ne tranche pas entre un entier et un voisin. */
const NEAR_INTEGER = 1e-9;

/** Au-delà, un rang n'est plus un entier JS sûr. */
const MAX_RANK = 1e15;

const NO_RANK = { latex: '\\text{aucun rang}', text: 'aucun rang' } as const;
const EVERY_RANK = { latex: '\\text{tous les rangs}', text: 'tous les rangs' } as const;

// =============================================================================
// Fonctions — les suites citées
// =============================================================================

/**
 * Les suites appelées AU RANG n dans la ligne (`u(n)`, `u(n+1)`, `u_n`,
 * `u_{n+1}`), parmi celles que `isSequence` reconnaît ; `u(x)`, `u(3)` ne
 * comptent pas.
 */
export function sequencesCalledAtRank(
	text: string,
	isSequence: (name: string) => boolean
): string[] {
	const calls = text.matchAll(
		/(?<![A-Za-z\\])([A-Za-z])\s*(?:(?:\\left)?\(\s*n(?![A-Za-z])|_n(?![A-Za-z])|_\{\s*n(?![A-Za-z]))/g
	);
	const names = [...calls].map((call) => call[1]).filter(isSequence);
	return [...new Set(names)];
}

/** Chaque `u_n`, `u_{n+1}` des suites `names` écrit en appel : `u(n)`, `u(n+1)`. */
export function rankSubscriptsAsCalls(text: string, names: readonly string[]): string {
	let written = text;
	for (const name of names) {
		written = written.replace(
			new RegExp(`(?<![A-Za-z\\\\])${name}_(?:\\{([^{}]*)\\}|([A-Za-z0-9]))`, 'g'),
			(_whole, braced: string | undefined, plain: string | undefined) =>
				`${name}(${(braced ?? plain ?? '').trim()})`
		);
	}
	return written;
}

/**
 * Le premier rang d'une suite explicite : 0, ou le rang qui suit le DERNIER
 * terme qui n'existe pas (`1/n` → 1, `√(n−2)` → 2, `1/(n−250)` → 251 ;
 * décision (1) de David), lu sur l'ensemble de définition de la formule — pas
 * sur quelques termes calculés. `null` : on ne peut pas le garantir (ensemble
 * non établi ou périodique, lettre sans valeur, terme qui ne se calcule pas).
 */
export function firstRankOf(body: MathNode): number | null {
	let domain: Domain;
	try {
		const read = computeDomain(body, RANK);
		if (read.unresolved !== undefined && read.unresolved.length > 0) return null;
		domain = read.domain;
	} catch {
		return null;
	}
	const runs = ranksOf(domain, 0);
	const last = runs?.at(-1);
	if (last === undefined || last.to !== Infinity) return null;
	const first = last.from;
	// Le calcul confirme : les premiers termes se calculent bien
	try {
		const compiled = compile(body);
		for (let rank = first; rank < first + CHECKED_TERMS; rank++) {
			if (!Number.isFinite(compiled({ [RANK]: rank }))) return null;
		}
	} catch {
		return null;
	}
	return first;
}

/** Le refus d'une suite dont on ne peut pas garantir le premier rang. */
export function noFirstRankMessage(name: string): string {
	return `Je ne sais pas calculer les termes de ${name} : je ne trouve pas son premier rang.`;
}

/**
 * « u est étudiée à partir du rang 4 : u(3) n'existe pas. », si le premier rang
 * n'est pas 0. `defined` : le premier rang où la formule existe, quand la carte
 * de l'Atelier fait commencer la suite plus loin — u(first − 1) existe alors,
 * et la phrase s'arrête au rang (« u est étudiée à partir du rang 3. »).
 */
export function studiedFromSentence(
	name: string,
	first: number,
	defined: number = first
): string | null {
	if (first === 0) return null;
	return first > defined
		? `${name} est étudiée à partir du rang ${first}.`
		: `${name} est étudiée à partir du rang ${first} : ${name}(${first - 1}) n'existe pas.`;
}

/** Où chercher les rangs : le premier, l'intervalle tapé, et la phrase qui dit le premier. */
export interface RankSetting {
	readonly first: number;
	readonly within: Domain | null;
	readonly note: string | null;
}

/**
 * Les rangs d'une ligne qui appelle les suites `sequences` (`u(n) = v(n)` :
 * le plus grand des premiers rangs), dans `dans [a;b]` s'il est tapé. Partagé
 * par `.résoudre` au registre et dans l'Atelier.
 */
export function rankSetting(
	sequences: readonly {
		readonly name: string;
		readonly body: MathNode;
		/** Le rang de départ réglé sur la carte de l'Atelier (« à partir du rang ») */
		readonly startsAt?: number;
	}[],
	interval: string | null
):
	| { readonly ok: true; readonly value: RankSetting }
	| { readonly ok: false; readonly message: string } {
	let first = 0;
	let note: string | null = null;
	for (const { name, body, startsAt } of sequences) {
		const defined = firstRankOf(body);
		if (defined === null) return { ok: false, message: noFirstRankMessage(name) };
		const rank = Math.max(defined, startsAt ?? 0);
		if (rank > first) [first, note] = [rank, studiedFromSentence(name, rank, defined)];
	}
	let within: Domain | null = null;
	if (interval !== null) {
		const read = parseStudentDomain(interval, RANK);
		if (!read.success) {
			return { ok: false, message: `Je n'ai pas su lire l'intervalle « ${interval.trim()} ».` };
		}
		within = read.domain;
	}
	return { ok: true, value: { first, within, note } };
}

// =============================================================================
// Fonctions — entiers et bornes
// =============================================================================

/** Le rationnel exact d'une valeur sans lettre, ou `null`. */
export function exactRationalOf(node: MathNode): Rational | null {
	try {
		const result = evaluate(node);
		if (result.status !== 'value' || !result.exact) return null;
		const value = extractExactRational(result.node);
		return value === null || value.d === 0n ? null : normalized(value);
	} catch {
		return null;
	}
}

function normalized(value: Rational): Rational {
	return value.d < 0n ? { n: -value.n, d: -value.d } : value;
}

/** ⌊n/d⌋, d > 0. */
function floorOf(value: Rational): bigint {
	const quotient = value.n / value.d;
	return value.n < 0n && quotient * value.d !== value.n ? quotient - 1n : quotient;
}

/** La valeur est-elle un entier ? Exacte d'abord, sinon le flottant s'il tranche. */
function integerReading(node: MathNode): IntegerReading | null {
	const exact = exactRationalOf(node);
	if (exact !== null) {
		if (exact.n % exact.d !== 0n) return { kind: 'other' };
		const value = Number(exact.n / exact.d);
		return Math.abs(value) > MAX_RANK ? null : { kind: 'integer', value };
	}
	const approximate = numericValue(node);
	if (approximate === null) return null;
	const nearest = Math.round(approximate);
	return Math.abs(approximate - nearest) > NEAR_INTEGER
		? { kind: 'other' }
		: { kind: 'near', value: nearest };
}

function numericValue(node: MathNode): number | null {
	try {
		const value = compile(node)({});
		return Number.isFinite(value) ? value : null;
	} catch {
		return null;
	}
}

/**
 * Le plus petit entier de la borne inférieure : ⌈a⌉ si elle est fermée,
 * ⌊a⌋ + 1 si elle est ouverte ; −∞ pour −∞. `null` : on ne sait pas trancher.
 */
function lowestInteger(endpoint: Endpoint): number | null {
	if (isInfinity(endpoint.value)) return endpoint.value.sign === 'negative' ? -Infinity : null;
	const exact = exactRationalOf(endpoint.value);
	if (exact !== null) {
		const floor = floorOf(exact);
		const whole = floor * exact.d === exact.n;
		const lowest = endpoint.type === 'closed' && whole ? floor : floor + 1n;
		return Number(lowest);
	}
	const value = endpointToNumber(endpoint.value);
	if (!Number.isFinite(value) || Math.abs(value - Math.round(value)) <= NEAR_INTEGER) return null;
	return Math.ceil(value);
}

/** Le plus grand entier de la borne supérieure, de même ; +∞ pour +∞. */
function highestInteger(endpoint: Endpoint): number | null {
	if (isInfinity(endpoint.value)) return endpoint.value.sign === 'positive' ? Infinity : null;
	const exact = exactRationalOf(endpoint.value);
	if (exact !== null) {
		const floor = floorOf(exact);
		const whole = floor * exact.d === exact.n;
		const highest = endpoint.type === 'open' && whole ? floor - 1n : floor;
		return Number(highest);
	}
	const value = endpointToNumber(endpoint.value);
	if (!Number.isFinite(value) || Math.abs(value - Math.round(value)) <= NEAR_INTEGER) return null;
	return Math.floor(value);
}

/**
 * Les rangs entiers d'un ensemble, à partir de `first` : des suites de rangs
 * consécutifs, rangées. `null` : un ensemble qu'on ne sait pas lire en rangs
 * (condition, famille périodique) ou une borne qu'on ne sait pas trancher.
 */
export function ranksOf(domain: Domain, first: number): RankRun[] | null {
	if (domain.kind === 'empty') return [];
	if (domain.kind === 'universal') return [{ from: first, to: Infinity }];
	if (domain.kind !== 'interval_set') return null;
	const runs: RankRun[] = [];
	for (const { lower, upper } of domain.intervals) {
		const low = lowestInteger(lower);
		const high = highestInteger(upper);
		if (low === null || high === null) return null;
		const from = Math.max(first, low);
		if (from <= high) runs.push({ from, to: high });
	}
	let kept: RankRun[] = runs;
	for (const { value } of domain.excludedPoints) {
		const reading = integerReading(value);
		if (reading === null || reading.kind === 'near') return null;
		if (reading.kind === 'integer') kept = withoutRank(kept, reading.value);
	}
	return mergedRuns(kept);
}

function withoutRank(runs: readonly RankRun[], rank: number): RankRun[] {
	return runs.flatMap((run) => {
		if (rank < run.from || rank > run.to) return [run];
		const pieces: RankRun[] = [];
		if (run.from <= rank - 1) pieces.push({ from: run.from, to: rank - 1 });
		if (rank + 1 <= run.to) pieces.push({ from: rank + 1, to: run.to });
		return pieces;
	});
}

/** Rangées, et collées quand elles se touchent (`0..2` et `3..5` → `0..5`). */
function mergedRuns(runs: readonly RankRun[]): RankRun[] {
	const ordered = [...runs].sort((a, b) => a.from - b.from);
	const merged: RankRun[] = [];
	for (const run of ordered) {
		const last = merged.at(-1);
		if (last !== undefined && run.from <= last.to + 1) {
			merged[merged.length - 1] = { from: last.from, to: Math.max(last.to, run.to) };
		} else {
			merged.push(run);
		}
	}
	return merged;
}

// =============================================================================
// Fonctions — écrire les rangs
// =============================================================================

/**
 * Les rangs écrits comme au cours : `n ≥ 50`, `n ≤ 4` (à partir du premier
 * rang), `1 ≤ n ≤ 3`, `n = 3`, reliés par « ou » ; « aucun rang », « tous les
 * rangs » (décision (2) de David).
 */
export function ranksWritten(
	runs: readonly RankRun[],
	first: number
): { readonly latex: string; readonly text: string } {
	if (runs.length === 0) return NO_RANK;
	if (runs.length === 1 && runs[0].from === first && runs[0].to === Infinity) return EVERY_RANK;
	const pieces = runs.map((run) => runWritten(run, first));
	return {
		latex: pieces.map((p) => p.latex).join(' \\text{ ou } '),
		text: pieces.map((p) => p.text).join(' ou ')
	};
}

function runWritten(run: RankRun, first: number): { latex: string; text: string } {
	const { from, to } = run;
	if (from === to) return { latex: `${RANK} = ${from}`, text: `${RANK} = ${from}` };
	if (to === Infinity) return { latex: `${RANK} \\geq ${from}`, text: `${RANK} ≥ ${from}` };
	// Le premier rang se voit quand il n'est pas 0 : `2 ≤ n ≤ 10`, pas `n ≤ 10`
	if (from === first && first === 0) {
		return { latex: `${RANK} \\leq ${to}`, text: `${RANK} ≤ ${to}` };
	}
	return {
		latex: `${from} \\leq ${RANK} \\leq ${to}`,
		text: `${from} ≤ ${RANK} ≤ ${to}`
	};
}

// =============================================================================
// Fonctions — résoudre sur les rangs
// =============================================================================

/**
 * Ce que rend `solveOnRanks` : la réponse sur les rangs (ou son refus), ou la
 * main laissée au moteur — `'threshold'` : un seuil en ln, écrit par le moteur
 * (R-L4, tranché) ; `'letters'` : une autre lettre que n (un paramètre).
 */
export type RankSolve = RankAnswer | 'threshold' | 'letters';

/** Les refus de `.résoudre`, mot pour mot (`solve.command.ts`). */
const EQUATION_UNSOLVED = 'Je ne sais pas encore résoudre cette équation.';
const INEQUALITY_UNSOLVED = 'Je ne sais pas encore résoudre cette inéquation.';

/**
 * La relation (en n, suites remplacées par leur formule) résolue sur les rangs
 * entiers ≥ `first`, dans `within` s'il est tapé (`dans [0;200]`). Ce que le
 * moteur ne sait pas résoudre est refusé : jamais de réponse sur ℝ.
 */
export function solveOnRanks(relation: RelationNode, setting: RankSetting): RankSolve {
	const letters = getVariables(relation);
	if ([...letters].some((letter) => letter !== RANK)) return 'letters';
	const solved =
		relation.relation === '='
			? equationOnRanks(relation, setting.first, setting.within)
			: inequalityOnRanks(relation, setting.first, setting.within);
	if (typeof solved === 'string' || !solved.ok || setting.note === null) return solved;
	const note = solved.note === undefined ? setting.note : `${setting.note} ${solved.note}`;
	return { ...solved, note };
}

function inequalityOnRanks(
	relation: RelationNode,
	first: number,
	within: Domain | null
): RankAnswer | 'threshold' {
	const unsolved = { ok: false as const, message: INEQUALITY_UNSOLVED };
	let solution: Domain;
	try {
		const result = solveInequality(relation, { variable: RANK });
		if (result.status === 'partial') return unsolved;
		solution = result.solution;
	} catch {
		return unsolved;
	}
	// Le seuil en ln reste écrit par le moteur (R-L4, tranché)
	if (inequalityThresholdText(solution, RANK) !== null || logarithmicBounds(solution).length > 0) {
		return 'threshold';
	}
	const restricted = within === null ? solution : intersect(solution, within);
	const runs = ranksOf(restricted, first);
	if (runs === null) return { ok: false, message: UNRANKED };
	return { ok: true, ...ranksWritten(runs, first) };
}

/** Le refus d'un ensemble qu'on ne sait pas ramener aux rangs. */
const UNRANKED = 'Je ne sais pas ramener ces solutions aux rangs entiers.';

function equationOnRanks(relation: RelationNode, first: number, within: Domain | null): RankAnswer {
	const unsolved = { ok: false as const, message: EQUATION_UNSOLVED };
	let solutions: readonly Solution[];
	try {
		const result = solve(relation, { variable: RANK });
		if (isSolverFailure(result)) return unsolved;
		if (hasPeriodicFamily(result)) return { ok: false, message: UNRANKED };
		if (result.status === 'infinite') {
			if (result.domainUnresolved !== undefined) return unsolved;
			const runs = within === null ? [{ from: first, to: Infinity }] : ranksOf(within, first);
			return runs === null
				? { ok: false, message: UNRANKED }
				: { ok: true, ...ranksWritten(runs, first) };
		}
		if (result.solutions.some((s) => s.condition !== undefined)) return unsolved;
		solutions = result.solutions;
	} catch {
		return unsolved;
	}

	const kept: number[] = [];
	const notInteger: string[] = [];
	const before: string[] = [];
	const outside: string[] = [];
	// Dans l'ordre des valeurs : `n = 2−2√2 et n = 2+2√2`
	const ordered = [...solutions].sort(
		(a, b) => (numericValue(a.value) ?? 0) - (numericValue(b.value) ?? 0)
	);
	for (const solution of ordered) {
		const shown = valueInWords(toCustom(exactValueToShow(solution.value)));
		const reading = integerReading(solution.value);
		const rank = reading === null ? null : rankOfReading(reading, relation);
		if (rank === undefined) return { ok: false, message: UNRANKED };
		if (rank === null) notInteger.push(shown);
		else if (rank < first) before.push(shown);
		else if (within !== null && !isInside(within, rank)) outside.push(shown);
		else kept.push(rank);
	}
	const note = droppedNote({ notInteger, before, outside }, first);
	const ranks = [...new Set(kept)].sort((a, b) => a - b);
	const answer =
		ranks.length === 0
			? NO_RANK
			: {
					latex: `S = \\left\\{ ${ranks.join(' \\,;\\, ')} \\right\\}`,
					text: `S = {${ranks.join(' ; ')}}`
				};
	return { ok: true, ...answer, ...(note !== null && { note }) };
}

/**
 * Le rang d'une solution : l'entier, `null` si ce n'en est pas un, `undefined`
 * si on ne sait pas trancher. Une valeur flottante voisine d'un entier k est k
 * seulement si l'égalité vaut EXACTEMENT en k.
 */
function rankOfReading(reading: IntegerReading, relation: RelationNode): number | null | undefined {
	if (reading.kind === 'integer') return reading.value;
	if (reading.kind === 'other') return null;
	const rank = { [RANK]: numericNode(String(reading.value)) };
	const gap = exactRationalOf(
		subtract(substitute(relation.left, rank), substitute(relation.right, rank))
	);
	if (gap === null) return undefined;
	return gap.n === 0n ? reading.value : null;
}

function isInside(within: Domain, rank: number): boolean {
	const runs = ranksOf(within, rank);
	return runs !== null && runs.some((run) => run.from <= rank && rank <= run.to);
}

/**
 * Une valeur dans une phrase : l'écriture du moteur, sans ses accolades ni
 * son `sqrt` (`{5-3sqrt(5)}/2` → `(5-3√5)/2`, vu à l'écran le 2026-12-01).
 */
export function valueInWords(custom: string): string {
	return custom
		.replace(/sqrt\((\d+(?:[.,]\d+)?)\)/g, '√$1')
		.replace(/sqrt\(/g, '√(')
		.replace(/\{([^{}]*)\}/g, (_, inner: string) =>
			/[+\-*/ ]/.test(inner) ? `(${inner})` : inner
		);
}

/** Les solutions écartées, et pourquoi : `n = 3/2 n'est pas un entier.` */
function droppedNote(
	dropped: {
		readonly notInteger: readonly string[];
		readonly before: readonly string[];
		readonly outside: readonly string[];
	},
	first: number
): string | null {
	const sentences: string[] = [];
	const { notInteger, before, outside } = dropped;
	if (notInteger.length > 0) {
		sentences.push(
			notInteger.length === 1
				? `${valuesListed(notInteger)} n'est pas un entier.`
				: `${valuesListed(notInteger)} ne sont pas des entiers.`
		);
	}
	if (before.length > 0) {
		const verb = before.length === 1 ? 'est écarté' : 'sont écartés';
		const reason = first === 0 ? 'un rang est positif' : `les rangs commencent à ${first}`;
		sentences.push(`${valuesListed(before)} ${verb} : ${reason}.`);
	}
	if (outside.length > 0) {
		const verb = outside.length === 1 ? "n'est pas" : 'ne sont pas';
		sentences.push(`${valuesListed(outside)} ${verb} dans l'intervalle.`);
	}
	return sentences.length === 0 ? null : sentences.join(' ');
}

/** `n = a`, `n = a et n = b`, `n = a, n = b et n = c`. */
function valuesListed(values: readonly string[]): string {
	const written = values.map((value) => `${RANK} = ${value}`);
	return written.length === 1
		? written[0]
		: `${written.slice(0, -1).join(', ')} et ${written[written.length - 1]}`;
}
