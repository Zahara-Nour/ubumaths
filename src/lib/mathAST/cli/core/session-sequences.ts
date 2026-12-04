/**
 * Les suites de la session, lues par le registre (chantier `registre-reference`,
 * phase 0 « suites » du 2026-11-30, validée par David le 2026-12-01) :
 *
 * - une suite EXPLICITE est une fonction de la lettre n (`u(n) = 2n+1`, ou
 *   l'écriture du cours `u_n = 2n+1`), rangée dans `functions` ;
 * - une suite RÉCURRENTE d'ordre 1 (`u(n+1) = 0,5u(n)+3 avec u(0) = 3`) est
 *   rangée à part (`EvalState.recurrences`) : ce n'est pas une fonction de n,
 *   ses termes s'itèrent un par un (`withRecurrenceTerms`) — l'Atelier les lit
 *   ici depuis la PR C5.
 *
 * `u_5`, `u_{n+1}` se lisent `u(5)`, `u(n+1)` dès la lecture de la ligne. La
 * calculatrice et `pnpm math` n'ont pas d'Atelier devant eux : c'est ici que se
 * fait ce que l'Atelier fait pour ses cartes.
 */

import type { MathNode } from '../../types';
import type { EvalState, RecurrenceSequence } from './eval-state';
import { bindingsToRecord, removeFunctionBinding } from './eval-state';
import { compile } from '../../eval/compile';
import { getVariables, substitute } from '../../eval/substitute';
import { numericNode } from '../../common/numeric';
import { add, func, multiply, number, power, relation, variable } from '../../factory';
import {
	isDerivativeFunction,
	isFunction,
	isInverseFunction,
	isNumber,
	isRelation,
	isSubscript,
	isVariable
} from '../../guards';
import { mapNode } from '../../transforms';
import { substituteFunction } from '../../eval/function-bindings';
import { toCustom, toLatex } from '../../index';
import {
	exactRecurrenceTerm,
	exactTermNode,
	termBeyondFloat,
	writesDecimal
} from './recurrence-exact';

// =============================================================================
// Types
// =============================================================================

/** Une lecture : la valeur, ou le refus à dire tel quel. */
export type SequenceRead<T> =
	{ readonly ok: true; readonly value: T } | { readonly ok: false; readonly message: string };

/** Une expression dont les termes de récurrence sont calculés ; `approximate` si l'un n'est pas exact. */
export type TermsRead =
	| { readonly ok: true; readonly value: MathNode; readonly approximate: boolean }
	| { readonly ok: false; readonly message: string };

/** Une ligne `u(n+1) = …` lue : la suite à ranger, et la réponse à montrer. */
export interface RecurrenceLine {
	readonly name: string;
	readonly body: MathNode;
	/** `avec u(0) = 3` : le premier terme écrit sur la ligne */
	readonly first?: { readonly index: number; readonly term: MathNode };
}

// =============================================================================
// Constantes
// =============================================================================

/** La lettre du rang : une suite explicite est une fonction de n. */
const INDEX = 'n';

/** Le terme précédent, tel que l'itération le lit (le nom du grapheur, `PREV_TERM_VARIABLE`). */
const PREVIOUS_TERM = '__prev';

/** Comme l'Atelier (`MAX_SEQUENCE_TERMS` du grapheur) : au-delà, le calcul s'arrête. */
const MAX_TERMS = 1000;

/** Les rangs de départ qu'on écrit au registre (u₀ ou u₁). */
const FIRST_INDEXES: ReadonlySet<number> = new Set([0, 1]);

/**
 * `u(n+1) = …`, `u(n+2) = …` : une lettre, son appel au rang n + k, puis « = ».
 * Les parenthèses de MathLive aussi.
 */
const RECURRENCE_LINE =
	/^([A-Za-z])\s*(?:\\left)?\(\s*n\s*\+\s*(\d+)\s*(?:\\right)?\)\s*=(?![=>])\s*(.*)$/s;

/** `u(n) = …` : la ligne d'une suite explicite (son corps ne doit pas citer u). */
const EXPLICIT_LINE = /^([A-Za-z])\s*(?:\\left)?\(\s*n\s*(?:\\right)?\)\s*=(?![=>])\s*(.*)$/s;

/** `u(0) = 3`, `u_0 = 3`, `u_{1} = 5` : un terme posé à un rang entier. */
const TERM_LINE =
	/^([A-Za-z])\s*(?:(?:\\left)?\(\s*(\d+)\s*(?:\\right)?\)|_(\d)|_\{\s*(\d+)\s*\})\s*=(?![=>])\s*(\S.*)$/s;

/** `u_n = …`, `u_{n+1} = …` : l'écriture du cours, en tête de ligne. */
const COURSE_LINE = /^([A-Za-z])_(?:n|\{\s*(n(?:\s*\+\s*\d+)?)\s*\})\s*=(?![=>])/;

/** `u_3`, `u_{12}` tels que tapés sur une ligne : la lettre, puis l'indice entier. */
const TYPED_INDEXED_TERM = /(?<![A-Za-z_\\])([A-Za-z])_(?:(\d+)|\{\s*(\d+)\s*\})/g;

/** « avec » qui sépare la relation de son premier terme. */
const WITH_FIRST_TERM = /^(.*?)\s+avec\s+(.+)$/s;

// =============================================================================
// Fonctions — les noms
// =============================================================================

/** u est-elle une suite explicite de la session (une fonction de la lettre n) ? */
export function isExplicitSequence(state: EvalState, name: string): boolean {
	const parameters = state.functions[name]?.parameters;
	return parameters !== undefined && parameters.length === 1 && parameters[0] === INDEX;
}

/**
 * La formule en n d'une suite explicite, prête à calculer : les fonctions et
 * les VALEURS de la session remplacées (`a := 2`, `u(n) = a n` → `2n`) ; `null`
 * si `name` n'en est pas une.
 */
export function explicitSequenceBody(state: EvalState, name: string): MathNode | null {
	if (!isExplicitSequence(state, name)) return null;
	const expression = state.functions[name].expression;
	// n est le rang, même si la session lui donne une valeur
	const values = Object.fromEntries([...state.bindings].filter(([letter]) => letter !== INDEX));
	return substitute(withFunctionsReplaced(expression, state), values);
}

/** u est-elle une suite de la session, explicite ou récurrente ? */
function isSessionSequence(state: EvalState, name: string): boolean {
	return state.recurrences.has(name) || isExplicitSequence(state, name);
}

/** Le refus d'une récurrence citée dans une commande — le message de l'Atelier. */
export function recurrenceInCommandMessage(name: string): string {
	return `« ${name} » est une suite récurrente : les commandes ne s'en servent pas. Ses termes se calculent un par un, comme ${name}(5).`;
}

/** Une suite n'a pas de dérivée (le message de l'Atelier, `derivedSequence`). */
function derivativeMessage(name: string): string {
	return `« ${name} » est une suite : elle ne se dérive pas.`;
}

/** Ni de réciproque. */
function inverseMessage(name: string): string {
	return `« ${name} » est une suite : elle n'a pas de réciproque.`;
}

/** `u'(3)`, `u^{-1}(3)` d'une suite : le refus, ou `null` pour un appel. */
function derivedCallMessage(node: MathNode, name: string): string | null {
	if (!isFunction(node) || node.name !== name) return null;
	if (isDerivativeFunction(node)) return derivativeMessage(name);
	return isInverseFunction(node) ? inverseMessage(name) : null;
}

/** La première dérivée ou réciproque de la suite `name` dans l'arbre, dite en refus. */
function derivedCallIn(node: MathNode, name: string): string | null {
	let found: string | null = null;
	mapNode(node, (n) => {
		found ??= derivedCallMessage(n, name);
		return n;
	});
	return found;
}

/**
 * Le refus de donner à `name` une suite (une récurrence, ou `u_n = …`), ou
 * `null` — les règles de l'Atelier : une fonction de x ou un nombre gardent
 * leur type (V62), et une valeur `u_0` ferait désigner deux choses à `u_0`
 * (`indexedNameClash`). Une suite explicite (fonction de n) se change en
 * récurrence, et inversement.
 */
export function sequenceNameRefusal(state: EvalState, name: string): string | null {
	if (name in state.functions && !isExplicitSequence(state, name)) {
		return `« ${name} » est déjà une fonction : supprime-la ou choisis un autre nom pour créer une suite.`;
	}
	if (state.bindings.has(name)) {
		return `« ${name} » est déjà un nombre : supprime-le ou choisis un autre nom pour créer une suite.`;
	}
	const clash = [...state.bindings.keys()].find((bound) =>
		new RegExp(`^${name}_\\d+$`).test(bound)
	);
	if (clash === undefined) return null;
	const index = clash.slice(name.length + 1);
	return `${clash} existe déjà : avec une suite ${name}, ${clash} désignerait son terme de rang ${index}. Renomme ${clash}, ou choisis un autre nom.`;
}

/** Le refus d'un premier terme sans valeur (`u(0) = x`, `u(0) = u(1)`). */
function firstTermMessage(name: string, index: number): string {
	return `Le premier terme de ${name} doit être un nombre (ou une valeur de la session) : ${name}(${index}) = 3, par exemple.`;
}

/**
 * Le premier terme posé, s'il a une valeur dès maintenant (`3`, `1/3`, une
 * valeur `a` de la session) ; le refus sinon — rien n'est alors défini.
 */
export function checkedFirstTerm(
	state: EvalState,
	name: string,
	index: number,
	term: MathNode
): SequenceRead<MathNode> {
	return compiledValue(state, term) === null
		? { ok: false, message: firstTermMessage(name, index) }
		: { ok: true, value: term };
}

/** Le refus de ce qui n'est pas une récurrence d'ordre 1, avec la forme qu'on lit. */
function orderOneMessage(name: string): string {
	return `Je ne lis qu'une récurrence d'ordre 1 : ${name}(n+1) = … en fonction de ${name}(n).`;
}

/**
 * La récurrence de la session que cite l'argument d'une commande (`u`, `u(…)`,
 * `u_…`), ou `null`. Lue dans le texte, comme l'Atelier : l'argument porte des
 * mots (`en +∞`, `; t`) qu'aucun parseur ne lit en entier.
 */
export function citedRecurrence(state: EvalState, argument: string): string | null {
	for (const name of state.recurrences.keys()) {
		if (new RegExp(`(?<![A-Za-z\\\\])${name}(?![A-Za-z])`).test(argument)) return name;
	}
	return null;
}

// =============================================================================
// Fonctions — l'écriture du cours
// =============================================================================

/**
 * La ligne de définition `u_n = …` / `u_{n+1} = …` écrite en appels
 * (`u(n) = …`, `u(n+1) = …`), ses termes `u_n`, `u_0` compris — ou la ligne
 * telle quelle. Seul `u_n` (ou `u_{n+k}`) en tête DÉFINIT : `u_5 = 11` reste
 * un test.
 */
export function withCallNotation(line: string): string {
	const name = courseNotationName(line);
	return name === null ? line : subscriptsOfAsCalls(line, name);
}

/** La lettre d'une ligne `u_n = …` / `u_{n+1} = …`, ou `null`. */
export function courseNotationName(line: string): string | null {
	return COURSE_LINE.exec(line)?.[1] ?? null;
}

/** Chaque `u_X`, `u_{…}` de la lettre u écrit `u(X)`, `u(…)`. */
function subscriptsOfAsCalls(text: string, name: string): string {
	const subscripted = new RegExp(`(?<![A-Za-z\\\\])${name}_(?:\\{([^{}]*)\\}|([A-Za-z0-9]))`, 'g');
	return text.replace(
		subscripted,
		(_whole, braced: string | undefined, plain: string | undefined) =>
			`${name}(${(braced ?? plain ?? '').trim()})`
	);
}

/**
 * Les termes d'une suite de la session écrits en appels : `u_{n+1}` → `u(n+1)`,
 * `u_5` → `u(5)`. Sans quoi la lettre u, remplacée par sa formule, laissait
 * l'indice derrière elle (`2n+1_{n+1}`). Pour une commande qui CALCULE
 * (`withSessionFunctions`).
 */
export function sequenceTermsAsCalls(node: MathNode, state: EvalState): MathNode {
	if (state.recurrences.size === 0 && Object.keys(state.functions).length === 0) return node;
	const ranked = rankedTermsAsCalls(node, state);
	return mapNode(ranked, (n) =>
		isSubscript(n) && isVariable(n.base) && isSessionSequence(state, n.base.name)
			? func(n.base.name, [n.subscript])
			: n
	);
}

/**
 * `u_5`, `u_{12}` d'une suite ou d'une fonction de la session : le terme de
 * rang 5, `u(5)` (le sens qu'il a dans une définition de l'Atelier). Sur une ligne de
 * calcul, `u_n` seul garde son écriture : c'est la notation, pas un calcul. `u_5`
 * reste un nom quand la session lui donne une valeur (`u_5 := 3`).
 */
export function rankedTermsAsCalls(node: MathNode, state: EvalState): MathNode {
	return mapNode(node, (n) => {
		if (!isVariable(n) || state.bindings.has(n.name)) return n;
		const indexed = /^([A-Za-z])_(\d+)$/.exec(n.name);
		if (indexed === null) return n;
		const [, name, rank] = indexed;
		const known = isSessionSequence(state, name) || state.functions[name]?.parameters.length === 1;
		return known ? func(name, [number(rank)]) : n;
	});
}

// =============================================================================
// Fonctions — définir
// =============================================================================

/**
 * `u(n) = u(n-1)+2` : une suite explicite qui se cite — le refus montre la
 * forme qu'on lit. `null` pour toute autre ligne.
 */
export function selfCitingExplicitRefusal(line: string): string | null {
	const match = EXPLICIT_LINE.exec(line);
	if (match === null) return null;
	const [, name, body] = match;
	return new RegExp(`(?<![A-Za-z\\\\])${name}\\s*(?:\\(|\\\\left|_)`).test(body)
		? orderOneMessage(name)
		: null;
}

/**
 * La ligne `u(n+1) = … [avec u(0) = 3]` lue, ou `null` si ce n'en est pas une
 * (ou si n a une valeur dans la session : `u(n+1) = 7` y est un test).
 */
export function readRecurrenceLine(
	line: string,
	state: EvalState,
	parseBody: (text: string, withName: string) => SequenceRead<MathNode>
): SequenceRead<RecurrenceLine> | null {
	const match = RECURRENCE_LINE.exec(line);
	if (match === null || state.bindings.has(INDEX)) return null;
	const [, name, shift, written] = match;
	const named = sequenceNameRefusal(state, name);
	if (named !== null) return { ok: false, message: named };
	if (shift !== '1') return { ok: false, message: orderOneMessage(name) };

	const { relation: bodyText, clause } = splitFirstTerm(written);
	const body = parseBody(bodyText, name);
	if (!body.ok) return body;
	const derived = derivedCallIn(body.value, name);
	if (derived !== null) return { ok: false, message: derived };
	if (!citesOnlyPreviousTerm(body.value, name))
		return { ok: false, message: orderOneMessage(name) };

	if (clause === null) return { ok: true, value: { name, body: body.value } };
	const first = readFirstTermClause(clause, name);
	if (!first.ok) return first;
	const { index, termText } = first.value;
	const parsed = parseBody(termText, name);
	const term = parsed.ok ? checkedFirstTerm(state, name, index, parsed.value) : parsed;
	if (!term.ok) return term;
	return { ok: true, value: { name, body: body.value, first: { index, term: term.value } } };
}

/** Le corps d'une récurrence et ce qui suit « avec » (`u(0) = 3`), s'il y en a. */
export function splitFirstTerm(body: string): {
	readonly relation: string;
	readonly clause: string | null;
} {
	const match = WITH_FIRST_TERM.exec(body);
	return match === null
		? { relation: body, clause: null }
		: { relation: match[1], clause: match[2] };
}

/** `u(0) = 3` (ou `u_0 = 3`) derrière « avec » : le rang de départ (0 ou 1) et le terme tapé. */
export function readFirstTermClause(
	clause: string,
	name: string
): SequenceRead<{ readonly index: number; readonly termText: string }> {
	const term = readTermLine(clause.trim());
	if (term === null || term.name !== name || !FIRST_INDEXES.has(term.index)) {
		return {
			ok: false,
			message: `Après « avec », écris le premier terme : ${name}(0) = 3, par exemple.`
		};
	}
	return { ok: true, value: { index: term.index, termText: term.termText } };
}

/** `u(3) = 24`, `u_0 = 3` : la lettre, le rang et la valeur tapée — ou `null`. */
export function readTermLine(
	line: string
): { readonly name: string; readonly index: number; readonly termText: string } | null {
	const match = TERM_LINE.exec(line);
	if (match === null) return null;
	return { name: match[1], index: Number(match[2] ?? match[3] ?? match[4]), termText: match[5] };
}

/** Le premier terme se pose-t-il à ce rang (u₀ ou u₁) ? */
export function isFirstIndex(index: number): boolean {
	return FIRST_INDEXES.has(index);
}

/** Le corps ne cite-t-il la suite qu'au rang n (`u(n)`), jamais `u(n-1)`, `u(n+1)` ni `u` seule ? */
function citesOnlyPreviousTerm(body: MathNode, name: string): boolean {
	let only = true;
	mapNode(body, (n) => {
		if (isFunction(n) && n.name === name) {
			const [argument] = n.args;
			if (n.args.length !== 1 || !isVariable(argument) || argument.name !== INDEX) only = false;
		}
		if (
			(isVariable(n) && n.name === name) ||
			(isSubscript(n) && isVariable(n.base) && n.base.name === name)
		) {
			only = false;
		}
		return n;
	});
	return only;
}

/**
 * Ranger la récurrence : elle remplace la fonction u s'il y en avait une. Sans
 * premier terme écrit, celui d'avant reste (la relation retapée ne le perd
 * pas) ; sinon u₀ = 0.
 */
export function defineRecurrence(state: EvalState, line: RecurrenceLine): RecurrenceSequence {
	const before = state.recurrences.get(line.name);
	const sequence: RecurrenceSequence = {
		body: line.body,
		firstIndex: line.first?.index ?? before?.firstIndex ?? 0,
		firstTerm: line.first?.term ?? before?.firstTerm ?? number('0')
	};
	removeFunctionBinding(state, line.name);
	state.recurrences.set(line.name, sequence);
	return sequence;
}

/** La réponse d'une récurrence définie : la relation, puis son premier terme. */
export function recurrenceAnswer(
	name: string,
	sequence: RecurrenceSequence
): {
	readonly output: string;
	readonly answer: string;
	readonly ast: MathNode;
} {
	const defined = relation('=', func(name, [add(variable(INDEX), number('1'))]), sequence.body);
	const first = relation(
		'=',
		func(name, [number(String(sequence.firstIndex))]),
		sequence.firstTerm
	);
	return {
		output: `${toCustom(defined)} ; ${toCustom(first)}`,
		answer: `${toLatex(defined)} \\quad ${toLatex(first)}`,
		ast: defined
	};
}

/**
 * `u(0) = 3`, `u_1 = 5` tapé seul quand u est DÉJÀ une récurrence : le premier
 * terme, au rang 0 ou 1. `null` pour toute autre ligne : un autre rang, une
 * suite explicite, restent des tests d'égalité.
 */
export function firstTermLine(
	line: string,
	state: EvalState
): { readonly name: string; readonly index: number; readonly termText: string } | null {
	const term = readTermLine(line);
	return term !== null && state.recurrences.has(term.name) && isFirstIndex(term.index)
		? term
		: null;
}

/** Poser le premier terme d'une récurrence. */
export function setFirstTerm(
	state: EvalState,
	name: string,
	index: number,
	term: MathNode
): RecurrenceSequence | null {
	const sequence = state.recurrences.get(name);
	if (sequence === undefined) return null;
	const next = { ...sequence, firstIndex: index, firstTerm: term };
	state.recurrences.set(name, next);
	return next;
}

// =============================================================================
// Fonctions — les termes
// =============================================================================

/**
 * L'expression, chaque terme d'une récurrence (`u(5)`) remplacé par sa valeur,
 * calculée en itérant — exacte tant qu'elle s'écrit (V159 : `1/9`,
 * `1152921504606846976`), approchée sinon, et `approximate` le dit ; un rang
 * refusé l'est en français, comme dans l'Atelier. Un rang non entier d'une suite explicite (`u(2,5)`) est refusé
 * aussi ; une fonction de x garde `f(2,5)`.
 */
export function withRecurrenceTerms(node: MathNode, state: EvalState, typed: string): TermsRead {
	let failure: string | null = null;
	let approximate = false;
	const replaced = mapNode(node, (n) => {
		if (failure !== null || !isFunction(n)) return n;
		const sequence = state.recurrences.get(n.name);
		// `u'(3)`, `u^{-1}(3)` : pas le terme de rang 3
		if (sequence !== undefined) failure = derivedCallMessage(n, n.name);
		if (failure !== null || n.args.length !== 1) return n;
		const [argument] = n.args;
		if (sequence === undefined) {
			if (isExplicitSequence(state, n.name) && isNumber(argument) && !isWhole(argument.value)) {
				failure = rankMessage(n.name, typed, (rank) => /^-?\d+[.,]\d+$/.test(rank));
			}
			// Un rang sous le premier de la carte : refusé comme pour une récurrence (V176)
			const first = state.firstRanks?.get(n.name) ?? 0;
			const rank = computedRank(state, argument);
			if (failure === null && isExplicitSequence(state, n.name) && rank !== null && rank < first) {
				failure = beforeFirstRankMessage(n.name, rank, first);
			}
			return n;
		}
		const rank = rankOf(argument);
		if (rank === null) {
			failure = rankMessage(n.name, typed, (written) => !isWhole(written));
			return n;
		}
		const term = recurrenceTerm(state, n.name, sequence, rank);
		if (!term.ok) {
			failure = term.message;
			return n;
		}
		approximate ||= !term.value.exact;
		return term.value.node;
	});
	return failure === null
		? { ok: true, value: replaced, approximate }
		: { ok: false, message: withTypedTerms(failure, typed, state) };
}

/**
 * Le refus d'un terme, rendu à ce qui a été tapé : `u_3 n'existe pas…` quand la
 * ligne écrit `u_3`, pas l'appel `u(3)` qu'on y a lu — l'élève ne doit pas lire
 * une écriture qu'il n'a pas faite.
 */
function withTypedTerms(message: string, typed: string, state: EvalState): string {
	let out = message;
	for (const [whole, name, plain, braced] of typed.matchAll(TYPED_INDEXED_TERM)) {
		if (!isSessionSequence(state, name) || state.bindings.has(`${name}_${plain ?? braced}`))
			continue;
		out = out.split(`${name}(${plain ?? braced})`).join(whole);
	}
	return out;
}

/**
 * `.évaluer u en n=3` (`u(n)`, `u_n`) d'une suite récurrente : la ligne du terme,
 * `u(3)` — ce que la commande répond (Q-C5-2, David, 2026-12-02 : « u(3), c'est
 * comme f(3) »). `null` pour toute autre ligne.
 */
export function evaluatedTermLine(
	argument: string,
	isRecurrence: (name: string) => boolean
): string | null {
	const match =
		/^\s*([A-Za-z])(?:_n|_\{\s*n\s*\}|\s*(?:\\left)?\(\s*n\s*(?:\\right)?\))?\s+en\s+n\s*=\s*([^;=]+?)\s*$/.exec(
			argument
		);
	return match !== null && isRecurrence(match[1]) ? `${match[1]}(${match[2]})` : null;
}

function isWhole(value: string): boolean {
	return /^\d+$/.test(value);
}

/** Le rang écrit, s'il est un entier positif ou nul (`5`) ; `null` sinon (`n`, `2.5`, `-1`). */
function rankOf(argument: MathNode): number | null {
	return isNumber(argument) && isWhole(argument.value) ? Number(argument.value) : null;
}

/**
 * Le rang d'une suite explicite, calculé s'il le faut (`u(2-1)`, `u(k)` avec
 * k = 1 : revue du lot, V176) ; `null` s'il cite une lettre sans valeur ou
 * n'est pas entier.
 */
function computedRank(state: EvalState, argument: MathNode): number | null {
	const written = rankOf(argument);
	if (written !== null) return written;
	const ready = substitute(argument, bindingsToRecord(state.bindings));
	if (getVariables(ready).size > 0) return null;
	const value = compiledValue(state, argument);
	return value !== null && Number.isInteger(value) ? value : null;
}

/**
 * Le refus d'un rang, qui cite le rang tel que tapé (`u(5/1)`, pas sa forme
 * relue) : le premier argument de `name(…)` dans la ligne que `refused` refuse.
 */
function rankMessage(name: string, typed: string, refused: (rank: string) => boolean): string {
	const calls = typed.matchAll(new RegExp(`(?<![A-Za-z\\\\])${name}\\s*\\(([^()]*)\\)`, 'g'));
	const shown = [...calls].map((call) => call[1].trim()).find(refused);
	// Un rang calculé (`u(u(1))`, `u(f(2))`) ne se retrouve pas tel quel dans la ligne
	return shown === undefined
		? `Le rang de ${name} doit être un entier positif : ${name}(5), par exemple.`
		: `Le rang de ${name} doit être un entier positif : ${name}(5), pas ${name}(${shown}).`;
}

/** « u(1) n'existe pas : la suite commence au rang 3. », récurrente ou explicite. */
function beforeFirstRankMessage(name: string, rank: number, first: number): string {
	return `${name}(${rank}) n'existe pas : la suite commence au rang ${first}.`;
}

/**
 * Le terme de rang `rank`, itéré depuis le premier : en fractions tant que
 * c'est possible (V159), sinon en flottants — 15 chiffres significatifs, comme
 * l'Atelier — et le terme n'est alors pas exact.
 */
function recurrenceTerm(
	state: EvalState,
	name: string,
	sequence: RecurrenceSequence,
	rank: number
): SequenceRead<{ readonly node: MathNode; readonly exact: boolean }> {
	if (sequence.waiting !== undefined) return { ok: false, message: sequence.waiting };
	if (rank < sequence.firstIndex) {
		return {
			ok: false,
			message: beforeFirstRankMessage(name, rank, sequence.firstIndex)
		};
	}
	if (rank - sequence.firstIndex >= MAX_TERMS) {
		return {
			ok: false,
			message: `${name}(${rank}) : le calcul est limité aux ${MAX_TERMS} premiers termes.`
		};
	}
	const step = compiledStep(state, name, sequence);
	if (!step.ok) return step;
	const first = compiledValue(state, sequence.firstTerm);
	if (first === null) {
		return { ok: false, message: `Le premier terme de ${name} n'est pas un nombre.` };
	}
	const firstTerm = substitute(sequence.firstTerm, bindingsToRecord(state.bindings));
	const recurrence = {
		step: step.value.node,
		indexName: INDEX,
		previousName: PREVIOUS_TERM,
		firstIndex: sequence.firstIndex,
		firstTerm
	};
	const exact = exactRecurrenceTerm(recurrence, rank);
	if (exact !== null) {
		const node = exactTermNode(exact, writesDecimal(step.value.node, firstTerm));
		return { ok: true, value: { node, exact: true } };
	}
	let value = first;
	for (let n = sequence.firstIndex; n < rank; n++) {
		value = step.value.compute({ [INDEX]: n, [PREVIOUS_TERM]: value });
		// V160 : trop grand pour un flottant — le terme exact, approché, ou un refus
		// qui le dit ; plus jamais « la suite diverge »
		if (!Number.isFinite(value)) {
			const large = termBeyondFloat(recurrence, name, rank, !Number.isNaN(value));
			return large.ok ? { ok: true, value: { node: large.node, exact: false } } : large;
		}
	}
	return { ok: true, value: { node: termNode(Number(value.toPrecision(15))), exact: false } };
}

/**
 * Le corps prêt à itérer : `u(n)` devient le terme précédent, les fonctions et
 * les valeurs de la session leur formule. Une lettre sans valeur est refusée.
 */
function compiledStep(
	state: EvalState,
	name: string,
	sequence: RecurrenceSequence
): SequenceRead<{
	readonly node: MathNode;
	readonly compute: (vars: Record<string, number>) => number;
}> {
	const previous = variable(PREVIOUS_TERM);
	// `v_n` d'une suite explicite citée dans le corps : l'appel `v(n)`
	const withPrevious = mapNode(sequenceTermsAsCalls(sequence.body, state), (n) =>
		isFunction(n) && n.name === name && derivedCallMessage(n, name) === null ? previous : n
	);
	// n est le rang qu'on itère, même si la session lui donne une valeur
	const values = Object.fromEntries([...state.bindings].filter(([letter]) => letter !== INDEX));
	const ready = substitute(withFunctionsReplaced(withPrevious, state), values);
	const unknown = [...getVariables(ready)].find((v) => v !== INDEX && v !== PREVIOUS_TERM);
	if (unknown !== undefined) {
		return { ok: false, message: `${name}(n+1) cite ${unknown}, qui n'a pas de valeur.` };
	}
	try {
		return { ok: true, value: { node: ready, compute: compile(ready) } };
	} catch {
		return { ok: false, message: `Les termes de ${name} ne se calculent pas.` };
	}
}

/** Les fonctions de la session citées par le corps (`u(n+1) = f(u(n))`), remplacées par leur formule. */
function withFunctionsReplaced(node: MathNode, state: EvalState): MathNode {
	try {
		return substituteFunction(node, state.functions);
	} catch {
		return node;
	}
}

/** La valeur d'un premier terme (`3`, `1/2`, `a`), ou `null`. */
function compiledValue(state: EvalState, term: MathNode): number | null {
	if (isRelation(term)) return null;
	try {
		const value = compile(substitute(term, bindingsToRecord(state.bindings)))({});
		return Number.isFinite(value) ? value : null;
	} catch {
		return null;
	}
}

/** Un nombre calculé en nœud : `5.8125`, ou `3.2·10^301` pour l'écriture en puissance de JS. */
function termNode(value: number): MathNode {
	const [mantissa, exponent] = String(value).split('e');
	return exponent === undefined
		? numericNode(mantissa)
		: multiply(
				numericNode(mantissa),
				power(number('10'), numericNode(exponent.replace('+', ''))),
				'dot'
			);
}

// =============================================================================
// Fonctions — `.limite u`
// =============================================================================

/**
 * `.limite u`, `.limite u_n`, `.limite u(n)` sans « en … », u suite explicite :
 * la limite en +∞ (question 5 de la phase 0) ; `null` pour toute autre ligne —
 * une fonction de x garde le refus « Il manque le point ».
 */
export function sequenceLimitAtInfinity(
	argument: string,
	state: EvalState | undefined
): string | null {
	if (state === undefined) return null;
	const match = /^([A-Za-z])(?:_n|_\{\s*n\s*\}|\s*\(\s*n\s*\))?$/.exec(argument.trim());
	return match !== null && isExplicitSequence(state, match[1]) ? `${argument.trim()} en +∞` : null;
}
