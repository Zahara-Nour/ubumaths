import { describe, expect, it } from 'vitest';

import { answerQuestion } from './questions.ts';
import { candidates, newGame, trap, type GameState, type MoveResult } from './referee.ts';
import {
	COMPUTER,
	computerPlays,
	newSoloGame,
	STUDENT,
	studentAnswers,
	studentAsks,
	studentEndsTurn
} from './solo.ts';

const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];

function ok(result: MoveResult): GameState {
	if (!result.ok) throw new Error(`coup refusé : ${result.error}`);
	return result.state;
}

describe('newSoloGame', () => {
	it('tire une grille de 24 cartes et deux Polonais ; l’élève commence', () => {
		const s = newSoloGame(Math.random);
		expect(s.grid).toHaveLength(24);
		expect(s.turn).toBe(STUDENT);
		expect(s.phase).toBe('asking');
		expect(s.secrets[0]).not.toBe(s.secrets[1]);
	});
});

describe('studentAsks', () => {
	it('l’ordinateur répond aussitôt, juste, et l’élève passe à la trappe', () => {
		// Polonais de l'élève : 7 ; celui de l'ordinateur : 42
		const s = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		expect(s.phase).toBe('trapping');
		expect(s.turn).toBe(STUDENT);
		expect(s.exchanges.at(-1)).toMatchObject({ asker: STUDENT, given: true, truth: true });
	});

	it('refuse une question hors de son tour', () => {
		const s = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		expect(studentAsks(s, { kind: 'even' })).toEqual({ ok: false, error: 'wrong_phase' });
	});
});

describe('studentEndsTurn', () => {
	it('passe la main à l’ordinateur', () => {
		let s = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		s = ok(studentEndsTurn(s));
		expect(s.turn).toBe(COMPUTER);
		expect(s.phase).toBe('asking');
	});
});

describe('computerPlays', () => {
	it('pose une question à l’élève, qui doit répondre', () => {
		let s = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		s = ok(studentEndsTurn(s));
		s = ok(computerPlays(s, 'czar', () => 0.5));
		expect(s.phase).toBe('answering');
		expect(s.pendingQuestion).not.toBeNull();
	});

	it('devine quand il ne lui reste qu’une carte, et la partie finit', () => {
		let s = newGame([10, 11], [10, 11]);
		s = ok(studentAsks(s, { kind: 'multiple_of', divisor: 5 }));
		s = ok(studentEndsTurn(s));
		s = ok(computerPlays(s, 'galopin', Math.random));
		const question = s.pendingQuestion;
		if (question === null) throw new Error('question attendue');
		s = ok(studentAnswers(s, answerQuestion(10, question)));
		// l'élève a répondu juste : la main lui revient
		expect(s.turn).toBe(STUDENT);
		s = ok(studentAsks(s, { kind: 'even' }));
		s = ok(studentEndsTurn(s));
		s = ok(computerPlays(s, 'galopin', Math.random));
		expect(s.phase).toBe('finished');
		expect(s.outcome).toEqual({ winner: COMPUTER, reason: 'found' });
	});

	it('refuse de jouer hors de son tour', () => {
		expect(computerPlays(newGame(GRID, [7, 42]), 'czar', Math.random)).toEqual({
			ok: false,
			error: 'not_your_turn'
		});
	});
});

describe('studentAnswers', () => {
	function computerAsked(): GameState {
		let s = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		s = ok(studentEndsTurn(s));
		return ok(computerPlays(s, 'czar', () => 0.5));
	}

	it('réponse juste : l’ordinateur passe à la trappe les cartes éliminées, puis rend la main', () => {
		const asked = computerAsked();
		const question = asked.pendingQuestion;
		if (question === null) throw new Error('question attendue');
		const s = ok(studentAnswers(asked, answerQuestion(7, question)));
		expect(s.turn).toBe(STUDENT);
		expect(s.phase).toBe('asking');
		const trapped = s.trap[COMPUTER].map((m) => m.card).sort((a, b) => a - b);
		const possible = candidates(s, COMPUTER);
		expect(trapped).toEqual(GRID.filter((n) => !possible.includes(n)));
	});

	it('réponse fausse : elle est gardée corrigée, et l’ordinateur rejoue (D3)', () => {
		const asked = computerAsked();
		const question = asked.pendingQuestion;
		if (question === null) throw new Error('question attendue');
		const s = ok(studentAnswers(asked, !answerQuestion(7, question)));
		expect(s.exchanges.at(-1)).toMatchObject({
			asker: COMPUTER,
			given: !answerQuestion(7, question)
		});
		expect(s.turn).toBe(COMPUTER);
		expect(s.phase).toBe('asking');
		// l'ordinateur se fie à la vraie réponse : son Polonais cherché reste possible
		expect(candidates(s, COMPUTER)).toContain(7);
	});
});

describe('la trappe de l’élève', () => {
	it('se modifie à tout moment, même pendant le tour de l’ordinateur', () => {
		let s = ok(studentAsks(newGame(GRID, [7, 42]), { kind: 'even' }));
		s = ok(studentEndsTurn(s));
		s = ok(trap(s, STUDENT, 3));
		expect(s.trap[STUDENT].map((m) => m.card)).toEqual([3]);
	});
});
