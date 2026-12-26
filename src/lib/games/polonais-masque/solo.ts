/**
 * Le Polonais masqué : la partie solo contre l'ordinateur (lot 2 du journal
 * docs/archive/wip/qui-est-ce-progress.md). L'élève est le joueur 0 et commence ; l'ordinateur est
 * le joueur 1. Chaque fonction enchaîne les coups de l'arbitre qui n'attendent pas l'élève :
 * l'ordinateur répond aussitôt à sa question, et passe ses cartes à la trappe puis finit son
 * tour dès que l'élève a répondu.
 */

import { computerAnswer, computerMove, computerTraps, type ComputerLevel } from './computer.ts';
import { drawGrid, drawSecrets } from './grid.ts';
import { DEFAULT_PACK, type PackId } from './pack-id.ts';
import type { Question } from './questions.ts';
import {
	answer,
	ask,
	endTurn,
	guess,
	newGame,
	trap,
	type GameState,
	type MoveResult,
	type PlayerIndex
} from './referee.ts';

// ============================================================================
// Constantes
// ============================================================================

export const STUDENT: PlayerIndex = 0;
export const COMPUTER: PlayerIndex = 1;

// ============================================================================
// Fonctions
// ============================================================================

export function newSoloGame(rng: () => number, pack: PackId = DEFAULT_PACK): GameState {
	const grid = drawGrid(rng, pack);
	return newGame(grid, drawSecrets(grid, rng), pack);
}

/** L'élève pose sa question ; l'ordinateur répond aussitôt, toujours juste. */
export function studentAsks(state: GameState, question: Question): MoveResult {
	const asked = ask(state, STUDENT, question);
	if (!asked.ok) return asked;
	return answer(asked.state, COMPUTER, computerAnswer(asked.state, COMPUTER));
}

/** L'élève a fini de passer ses cartes à la trappe : la main passe à l'ordinateur. */
export function studentEndsTurn(state: GameState): MoveResult {
	return endTurn(state, STUDENT);
}

/** L'ordinateur pose sa question à l'élève, ou devine s'il ne lui reste qu'une carte. */
export function computerPlays(
	state: GameState,
	level: ComputerLevel,
	rng: () => number
): MoveResult {
	if (state.phase === 'finished') return { ok: false, error: 'game_over' };
	if (state.turn !== COMPUTER) return { ok: false, error: 'not_your_turn' };
	const move = computerMove(state, COMPUTER, rng, level);
	if (move.type === 'guess') return guess(state, COMPUTER, move.card);
	return ask(state, COMPUTER, move.question);
}

/**
 * L'élève répond à la question de l'ordinateur. Celui-ci passe à la trappe les cartes devenues
 * impossibles (d'après la vraie réponse) et finit son tour ; si l'élève s'est trompé, l'ordinateur
 * rejoue (D3).
 */
export function studentAnswers(state: GameState, value: boolean): MoveResult {
	const answered = answer(state, STUDENT, value);
	if (!answered.ok) return answered;
	let next = answered.state;
	for (const card of computerTraps(next, COMPUTER)) {
		const trapped = trap(next, COMPUTER, card);
		if (!trapped.ok) return trapped;
		next = trapped.state;
	}
	return endTurn(next, COMPUTER);
}
