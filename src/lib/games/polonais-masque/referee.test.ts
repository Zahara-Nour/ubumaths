import { describe, expect, it } from 'vitest';

import type { Question } from './questions.ts';
import {
	answer,
	ask,
	candidates,
	endTurn,
	guess,
	newGame,
	trap,
	untrap,
	wrongTraps,
	type GameState,
	type MoveResult
} from './referee.ts';

const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];
const MULTIPLE_OF_3: Question = { kind: 'multiple_of', divisor: 3 };
const EVEN: Question = { kind: 'even' };

// Joueur 0 cherche 42 (le Polonais de 1) ; joueur 1 cherche 7 (celui de 0)
function start(): GameState {
	return newGame(GRID, [7, 42]);
}

function ok(result: MoveResult): GameState {
	if (!result.ok) throw new Error(`coup refusé : ${result.error}`);
	return result.state;
}

describe('newGame', () => {
	it('commence au tour du joueur 0, qui pose une question', () => {
		const s = start();
		expect(s.turn).toBe(0);
		expect(s.phase).toBe('asking');
		expect(s.outcome).toBeNull();
	});

	it('refuse un Polonais hors de la grille ou deux Polonais égaux', () => {
		expect(() => newGame(GRID, [8, 42])).toThrow();
		expect(() => newGame(GRID, [42, 42])).toThrow();
	});
});

describe('un tour nominal', () => {
	it('question, réponse juste, trappe, fin du tour : la main passe', () => {
		let s = ok(ask(start(), 0, MULTIPLE_OF_3));
		expect(s.phase).toBe('answering');
		s = ok(answer(s, 1, true)); // 42 est un multiple de 3
		expect(s.phase).toBe('trapping');
		expect(s.exchanges.at(-1)).toMatchObject({ asker: 0, given: true, truth: true });
		s = ok(trap(s, 0, 10));
		s = ok(endTurn(s, 0));
		expect(s.turn).toBe(1);
		expect(s.phase).toBe('asking');
	});
});

describe('réponse fausse (D3)', () => {
	it('est corrigée, et celui qui a posé la question rejoue', () => {
		let s = ok(ask(start(), 0, MULTIPLE_OF_3));
		s = ok(answer(s, 1, false)); // faux : 42 est un multiple de 3
		expect(s.exchanges.at(-1)).toMatchObject({ given: false, truth: true });
		expect(s.phase).toBe('trapping');
		s = ok(endTurn(s, 0));
		expect(s.turn).toBe(0);
		expect(s.phase).toBe('asking');
	});
});

describe('devinette « Est-ce … ? » (D5)', () => {
	it('juste : le joueur gagne', () => {
		const s = ok(guess(start(), 0, 42));
		expect(s.phase).toBe('finished');
		expect(s.outcome).toEqual({ winner: 0, reason: 'found' });
	});

	it('fausse : le joueur perd', () => {
		const s = ok(guess(start(), 0, 36));
		expect(s.outcome).toEqual({ winner: 1, reason: 'wrong_guess' });
	});

	it('une carte hors de la grille est refusée', () => {
		expect(guess(start(), 0, 8)).toEqual({ ok: false, error: 'not_in_grid' });
	});
});

describe('coups refusés', () => {
	it('hors de son tour', () => {
		expect(ask(start(), 1, EVEN)).toEqual({ ok: false, error: 'not_your_turn' });
		expect(guess(start(), 1, 7)).toEqual({ ok: false, error: 'not_your_turn' });
	});

	it('répondre à sa propre question', () => {
		const s = ok(ask(start(), 0, EVEN));
		expect(answer(s, 0, true)).toEqual({ ok: false, error: 'not_your_turn' });
	});

	it('dans la mauvaise phase', () => {
		expect(answer(start(), 1, true)).toEqual({ ok: false, error: 'wrong_phase' });
		expect(endTurn(start(), 0)).toEqual({ ok: false, error: 'wrong_phase' });
		const s = ok(ask(start(), 0, EVEN));
		expect(ask(s, 0, EVEN)).toEqual({ ok: false, error: 'wrong_phase' });
	});

	it('après la fin de la partie', () => {
		const s = ok(guess(start(), 0, 42));
		expect(ask(s, 1, EVEN)).toEqual({ ok: false, error: 'game_over' });
		expect(trap(s, 0, 10)).toEqual({ ok: false, error: 'game_over' });
	});

	it('passer à la trappe une carte hors de la grille', () => {
		expect(trap(start(), 0, 8)).toEqual({ ok: false, error: 'not_in_grid' });
	});
});

describe('la trappe (D4)', () => {
	it('chacun a sa propre trappe, et une carte peut en ressortir', () => {
		let s = ok(trap(start(), 0, 10));
		s = ok(trap(s, 1, 12));
		expect(s.trap[0].map((m) => m.card)).toEqual([10]);
		expect(s.trap[1].map((m) => m.card)).toEqual([12]);
		s = ok(untrap(s, 0, 10));
		expect(s.trap[0]).toEqual([]);
	});

	it('passer deux fois la même carte ne la double pas', () => {
		let s = ok(trap(start(), 0, 10));
		s = ok(trap(s, 0, 10));
		expect(s.trap[0]).toHaveLength(1);
	});
});

describe('candidates et wrongTraps', () => {
	function afterMultipleOf3(): GameState {
		const s = ok(ask(start(), 0, MULTIPLE_OF_3));
		return ok(answer(s, 1, true));
	}

	it('candidates : les cartes d’accord avec toutes les vraies réponses reçues', () => {
		const c = candidates(afterMultipleOf3(), 0);
		expect(c).toContain(42);
		expect(c).toContain(36);
		expect(c).not.toContain(10);
	});

	it('candidates suit la vraie réponse, même quand l’adversaire s’est trompé', () => {
		let s = ok(ask(start(), 0, MULTIPLE_OF_3));
		s = ok(answer(s, 1, false));
		expect(candidates(s, 0)).toContain(42);
		expect(candidates(s, 0)).not.toContain(10);
	});

	it('wrongTraps : carte encore possible passée à la trappe, avec les réponses connues alors', () => {
		let s = afterMultipleOf3();
		s = ok(trap(s, 0, 36)); // à tort : 36 est un multiple de 3
		s = ok(trap(s, 0, 10)); // à raison
		const wrong = wrongTraps(s, 0);
		expect(wrong).toHaveLength(1);
		expect(wrong[0].card).toBe(36);
		expect(wrong[0].exchanges.map((e) => e.question)).toEqual([MULTIPLE_OF_3]);
	});

	it('wrongTraps : toutes les réponses reçues, pas seulement la dernière', () => {
		let s = afterMultipleOf3(); // échange 0 : multiple de 3, oui
		s = ok(endTurn(s, 0));
		s = ok(ask(s, 1, EVEN));
		s = ok(answer(s, 0, false)); // échange 1, posé par l'autre joueur : ignoré
		s = ok(endTurn(s, 1));
		s = ok(ask(s, 0, { kind: 'greater_than', threshold: 20 }));
		s = ok(answer(s, 1, true)); // échange 2 : plus grand que 20, oui
		s = ok(trap(s, 0, 36)); // à tort : 36 est un multiple de 3 et plus grand que 20
		const [wrong] = wrongTraps(s, 0);
		expect(wrong.exchanges.map((e) => e.question)).toEqual([
			MULTIPLE_OF_3,
			{ kind: 'greater_than', threshold: 20 }
		]);
	});

	it('wrongTraps : carte passée avant toute question, sans réponse connue', () => {
		const s = ok(trap(start(), 0, 36));
		expect(wrongTraps(s, 0)).toEqual([{ card: 36, exchanges: [] }]);
	});

	it('wrongTraps : carte passée au hasard, éliminée ensuite, compte quand même', () => {
		let s = ok(trap(start(), 0, 10)); // avant toute question
		s = ok(ask(s, 0, MULTIPLE_OF_3));
		s = ok(answer(s, 1, true)); // élimine 10 après coup
		expect(candidates(s, 0)).not.toContain(10);
		expect(wrongTraps(s, 0).map((w) => w.card)).toEqual([10]);
	});

	it('wrongTraps : carte sortie de la trappe, plus comptée', () => {
		let s = ok(trap(start(), 0, 36));
		s = ok(untrap(s, 0, 36));
		expect(wrongTraps(s, 0)).toEqual([]);
	});
});

describe('immutabilité', () => {
	it('un coup ne modifie pas l’état reçu', () => {
		const s = start();
		const copy = structuredClone(s);
		ok(ask(s, 0, EVEN));
		ok(trap(s, 0, 10));
		expect(s).toEqual(copy);
	});
});
