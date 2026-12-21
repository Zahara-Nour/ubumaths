/**
 * Le Polonais masqué : l'arbitre. Fonctions pures : un coup reçoit l'état et rend un nouvel
 * état, ou un refus. Règles validées par David (journal docs/archive/wip/qui-est-ce-progress.md, D3 à D5) :
 *
 * - à son tour, on pose une question de la liste, ou on devine (« Est-ce … ? ») ;
 * - l'adversaire répond oui ou non ; une réponse fausse est corrigée et gardée dans
 *   l'historique, et celui qui a posé la question rejoue ;
 * - celui qui a posé la question passe des cartes à la trappe, puis finit son tour ;
 * - une devinette juste gagne, une devinette fausse perd.
 *
 * Chaque joueur a sa propre trappe ; il peut y passer une carte ou l'en sortir à tout moment
 * de la partie (c'est son tableau de recherche, cela ne change rien pour l'autre).
 */

import { DEFAULT_PACK, type PackId } from './pack-id.ts';
import { answerQuestion, type Question } from './questions.ts';

// ============================================================================
// Types
// ============================================================================

export type PlayerIndex = 0 | 1;
export type Phase = 'asking' | 'answering' | 'trapping' | 'finished';

/** Une question posée et sa réponse : `given` est ce qu'a dit l'adversaire, `truth` le vrai. */
export interface Exchange {
	asker: PlayerIndex;
	question: Question;
	given: boolean;
	truth: boolean;
}

/** Une carte dans la trappe, avec l'échange d'après lequel elle y est passée (null : avant tout). */
export interface TrapMark {
	card: number;
	afterExchange: number | null;
}

export interface Outcome {
	winner: PlayerIndex;
	reason: 'found' | 'wrong_guess';
}

export interface GameState {
	/** Le pack des cartes : il dit comment lire un numéro de carte, et quelles questions poser. */
	pack: PackId;
	grid: readonly number[];
	/** secrets[p] : le Polonais du joueur p, que l'autre cherche. */
	secrets: readonly [number, number];
	turn: PlayerIndex;
	phase: Phase;
	pendingQuestion: Question | null;
	exchanges: readonly Exchange[];
	trap: readonly [readonly TrapMark[], readonly TrapMark[]];
	outcome: Outcome | null;
}

export type MoveError = 'not_your_turn' | 'wrong_phase' | 'not_in_grid' | 'game_over';
export type MoveResult = { ok: true; state: GameState } | { ok: false; error: MoveError };

/**
 * Une carte passée à la trappe à tort : au moment où elle y est passée, elle était d'accord avec
 * toutes les réponses reçues jusque-là (`exchanges`, vides si elle y est passée avant toute
 * question). Le bilan peut ainsi montrer pourquoi elle restait possible.
 */
export interface WrongTrap {
	card: number;
	exchanges: Exchange[];
}

// ============================================================================
// Fonctions
// ============================================================================

function other(player: PlayerIndex): PlayerIndex {
	return player === 0 ? 1 : 0;
}

function refuse(error: MoveError): MoveResult {
	return { ok: false, error };
}

function accept(state: GameState): MoveResult {
	return { ok: true, state };
}

export function newGame(
	grid: readonly number[],
	secrets: readonly [number, number],
	pack: PackId = DEFAULT_PACK
): GameState {
	const [a, b] = secrets;
	if (!grid.includes(a) || !grid.includes(b)) {
		throw new Error('Les deux Polonais doivent être des cartes de la grille.');
	}
	if (a === b) throw new Error('Les deux Polonais doivent être différents.');
	return {
		pack,
		grid: [...grid],
		secrets: [a, b],
		turn: 0,
		phase: 'asking',
		pendingQuestion: null,
		exchanges: [],
		trap: [[], []],
		outcome: null
	};
}

export function ask(state: GameState, player: PlayerIndex, question: Question): MoveResult {
	if (state.phase === 'finished') return refuse('game_over');
	if (state.turn !== player) return refuse('not_your_turn');
	if (state.phase !== 'asking') return refuse('wrong_phase');
	return accept({ ...state, phase: 'answering', pendingQuestion: question });
}

/** `player` est celui qui répond, sur son propre Polonais. */
export function answer(state: GameState, player: PlayerIndex, value: boolean): MoveResult {
	if (state.phase === 'finished') return refuse('game_over');
	if (state.phase !== 'answering' || state.pendingQuestion === null) return refuse('wrong_phase');
	if (player !== other(state.turn)) return refuse('not_your_turn');
	const exchange: Exchange = {
		asker: state.turn,
		question: state.pendingQuestion,
		given: value,
		truth: answerQuestion(state.secrets[player], state.pendingQuestion)
	};
	return accept({
		...state,
		phase: 'trapping',
		pendingQuestion: null,
		exchanges: [...state.exchanges, exchange]
	});
}

/** Fin du tour de celui qui a posé la question. Réponse fausse : il rejoue (D3). */
export function endTurn(state: GameState, player: PlayerIndex): MoveResult {
	if (state.phase === 'finished') return refuse('game_over');
	if (state.turn !== player) return refuse('not_your_turn');
	if (state.phase !== 'trapping') return refuse('wrong_phase');
	const last = state.exchanges.at(-1);
	const replay = last !== undefined && last.given !== last.truth;
	return accept({ ...state, phase: 'asking', turn: replay ? player : other(player) });
}

/** « Est-ce … ? » : juste, le joueur gagne ; fausse, il perd (D5). */
export function guess(state: GameState, player: PlayerIndex, card: number): MoveResult {
	if (state.phase === 'finished') return refuse('game_over');
	if (state.turn !== player) return refuse('not_your_turn');
	if (state.phase !== 'asking') return refuse('wrong_phase');
	if (!state.grid.includes(card)) return refuse('not_in_grid');
	const found = state.secrets[other(player)] === card;
	return accept({
		...state,
		phase: 'finished',
		outcome: found
			? { winner: player, reason: 'found' }
			: { winner: other(player), reason: 'wrong_guess' }
	});
}

function lastExchangeOf(state: GameState, player: PlayerIndex): number | null {
	for (let i = state.exchanges.length - 1; i >= 0; i--) {
		if (state.exchanges[i].asker === player) return i;
	}
	return null;
}

function withTrap(state: GameState, player: PlayerIndex, marks: readonly TrapMark[]): GameState {
	const trap: GameState['trap'] = player === 0 ? [marks, state.trap[1]] : [state.trap[0], marks];
	return { ...state, trap };
}

export function trap(state: GameState, player: PlayerIndex, card: number): MoveResult {
	if (state.phase === 'finished') return refuse('game_over');
	if (!state.grid.includes(card)) return refuse('not_in_grid');
	const marks = state.trap[player];
	if (marks.some((m) => m.card === card)) return accept(state);
	const mark: TrapMark = { card, afterExchange: lastExchangeOf(state, player) };
	return accept(withTrap(state, player, [...marks, mark]));
}

export function untrap(state: GameState, player: PlayerIndex, card: number): MoveResult {
	if (state.phase === 'finished') return refuse('game_over');
	if (!state.grid.includes(card)) return refuse('not_in_grid');
	const marks = state.trap[player].filter((m) => m.card !== card);
	return accept(withTrap(state, player, marks));
}

function exchangesOf(state: GameState, player: PlayerIndex, upTo: number | null): Exchange[] {
	if (upTo === null) return [];
	return state.exchanges.slice(0, upTo + 1).filter((e) => e.asker === player);
}

function fits(card: number, exchanges: readonly Exchange[]): boolean {
	return exchanges.every((e) => answerQuestion(card, e.question) === e.truth);
}

/** Les cartes qui peuvent encore être le Polonais cherché par `player`, d'après les vraies réponses. */
export function candidates(state: GameState, player: PlayerIndex): number[] {
	const mine = exchangesOf(state, player, state.exchanges.length - 1);
	return state.grid.filter((card) => fits(card, mine));
}

/**
 * Bilan de fin de partie (D4) : les cartes passées à la trappe alors qu'elles restaient possibles
 * À CE MOMENT-LÀ. Une carte passée au hasard avant la question qui l'aurait éliminée compte comme
 * une erreur, même si la suite lui a donné raison.
 */
export function wrongTraps(state: GameState, player: PlayerIndex): WrongTrap[] {
	return state.trap[player].flatMap((m) => {
		const known = exchangesOf(state, player, m.afterExchange);
		return fits(m.card, known) ? [{ card: m.card, exchanges: known }] : [];
	});
}
