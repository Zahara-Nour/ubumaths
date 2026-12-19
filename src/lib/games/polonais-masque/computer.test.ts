import { describe, expect, it } from 'vitest';

import { computerAnswer, computerMove, computerTraps, type ComputerLevel } from './computer.ts';
import { drawGrid, drawSecrets } from './grid.ts';
import { answerQuestion, QUESTIONS_2_99, type Question } from './questions.ts';
import {
	answer,
	ask,
	candidates,
	endTurn,
	guess,
	newGame,
	trap,
	type GameState,
	type MoveResult,
	type PlayerIndex
} from './referee.ts';

const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];

function ok(result: MoveResult): GameState {
	if (!result.ok) throw new Error(`coup refusé : ${result.error}`);
	return result.state;
}

describe('computerAnswer', () => {
	it('répond toujours juste sur son propre Polonais', () => {
		// l'ordinateur est le joueur 1, son Polonais est 42
		const s = ok(ask(newGame(GRID, [7, 42]), 0, { kind: 'multiple_of', divisor: 3 }));
		expect(computerAnswer(s, 1)).toBe(true);
		const s2 = ok(ask(newGame(GRID, [7, 42]), 0, { kind: 'units_digit', digit: 5 }));
		expect(computerAnswer(s2, 1)).toBe(false);
	});
});

describe('computerMove', () => {
	it('pose la question qui coupe ses cartes possibles au plus près de la moitié', () => {
		const s = newGame(GRID, [42, 7]); // l'ordinateur (0) cherche 7
		const move = computerMove(s, 0, () => 0.5);
		expect(move.type).toBe('ask');
		if (move.type !== 'ask') return;
		const gap = (q: Question) =>
			Math.abs(2 * GRID.filter((n) => answerQuestion(n, q)).length - GRID.length);
		const best = Math.min(...QUESTIONS_2_99.map(gap));
		expect(gap(move.question)).toBe(best);
	});

	it('devine quand il ne reste qu’une carte possible', () => {
		let s = newGame([10, 11], [10, 11]); // grille minuscule : 0 cherche 11
		s = ok(ask(s, 0, { kind: 'even' }));
		s = ok(answer(s, 1, false));
		expect(candidates(s, 0)).toEqual([11]);
		s = ok(endTurn(s, 0));
		s = ok(ask(s, 1, { kind: 'even' }));
		s = ok(answer(s, 0, true));
		s = ok(endTurn(s, 1));
		expect(computerMove(s, 0, Math.random)).toEqual({ type: 'guess', card: 11 });
	});
});

describe('computerMove, niveau Galopin', () => {
	it('pose toujours une question qui coupe ses cartes possibles', () => {
		const s = newGame(GRID, [42, 7]);
		for (let k = 0; k < 50; k++) {
			const move = computerMove(s, 0, Math.random, 'galopin');
			expect(move.type).toBe('ask');
			if (move.type !== 'ask') return;
			const yes = GRID.filter((n) => answerQuestion(n, move.question)).length;
			expect(yes).toBeGreaterThan(0);
			expect(yes).toBeLessThan(GRID.length);
		}
	});

	it('pose aussi des questions qui ne coupent pas au plus près de la moitié', () => {
		const s = newGame(GRID, [42, 7]);
		const gap = (q: Question) =>
			Math.abs(2 * GRID.filter((n) => answerQuestion(n, q)).length - GRID.length);
		const best = Math.min(...QUESTIONS_2_99.map(gap));
		const gaps = new Set<number>();
		for (let k = 0; k < 40; k++) {
			const move = computerMove(s, 0, () => k / 40, 'galopin');
			if (move.type === 'ask') gaps.add(gap(move.question));
		}
		expect([...gaps].some((g) => g > best)).toBe(true);
	});

	it('devine lui aussi quand il ne reste qu’une carte possible', () => {
		let s = newGame([10, 11], [10, 11]);
		s = ok(ask(s, 0, { kind: 'even' }));
		s = ok(answer(s, 1, false));
		s = ok(endTurn(s, 0));
		s = ok(ask(s, 1, { kind: 'even' }));
		s = ok(answer(s, 0, true));
		s = ok(endTurn(s, 1));
		expect(computerMove(s, 0, Math.random, 'galopin')).toEqual({ type: 'guess', card: 11 });
	});
});

describe('computerMove, cartes qu’aucune question ne sépare', () => {
	it('devine parmi elles au lieu de poser une question vide', () => {
		// 91 et 991 (écart de 900, tous deux au-dessus de 90) : aucune question du pack ne les
		// distingue ; cela n'arrive que hors de la plage 2-99
		const s = newGame([91, 991, 50], [50, 91]);
		for (const level of ['galopin', 'czar'] as const) {
			const move = computerMove({ ...s, grid: [91, 991] }, 0, () => 0, level);
			expect(move.type).toBe('guess');
		}
	});
});

describe('computerTraps', () => {
	it('passe à la trappe exactement les cartes devenues impossibles', () => {
		let s = ok(ask(newGame(GRID, [7, 42]), 0, { kind: 'even' }));
		s = ok(answer(s, 1, true));
		const traps = computerTraps(s, 0);
		expect(traps).toEqual(GRID.filter((n) => n % 2 === 1));
		for (const card of traps) s = ok(trap(s, 0, card));
		expect(computerTraps(s, 0)).toEqual([]);
	});
});

/** Partie entière entre deux ordinateurs du même niveau ; rend le nombre de tours. */
function playOut(seed: number, level: ComputerLevel): { state: GameState; turns: number } {
	let x = seed;
	const rng = () => {
		x = (x * 16807) % 2147483647;
		return x / 2147483647;
	};
	const grid = drawGrid(rng);
	let s = newGame(grid, drawSecrets(grid, rng));
	let turns = 0;
	while (s.phase !== 'finished' && turns < 60) {
		const me: PlayerIndex = s.turn;
		const other: PlayerIndex = me === 0 ? 1 : 0;
		const move = computerMove(s, me, rng, level);
		if (move.type === 'guess') {
			s = ok(guess(s, me, move.card));
			break;
		}
		s = ok(ask(s, me, move.question));
		s = ok(answer(s, other, computerAnswer(s, other)));
		for (const card of computerTraps(s, me)) s = ok(trap(s, me, card));
		s = ok(endTurn(s, me));
		turns++;
	}
	return { state: s, turns };
}

describe('Galopin contre Galopin', () => {
	it('la partie se termine toujours par un Polonais trouvé, plus lentement qu’entre Czars', () => {
		let galopinTurns = 0;
		let czarTurns = 0;
		for (let seed = 1; seed <= 30; seed++) {
			const galopin = playOut(seed, 'galopin');
			expect(galopin.state.outcome?.reason, `graine ${seed}`).toBe('found');
			// chaque question coupe au moins une carte : au plus 23 questions par joueur
			expect(galopin.turns, `graine ${seed}`).toBeLessThanOrEqual(46);
			galopinTurns += galopin.turns;
			czarTurns += playOut(seed, 'czar').turns;
		}
		expect(galopinTurns).toBeGreaterThan(czarTurns);
	});
});

describe('deux ordinateurs jouent une partie entière', () => {
	it('la partie se termine toujours, en moins de 16 tours, par un Polonais trouvé', () => {
		for (let seed = 1; seed <= 30; seed++) {
			let x = seed;
			const rng = () => {
				x = (x * 16807) % 2147483647;
				return x / 2147483647;
			};
			const grid = drawGrid(rng);
			let s = newGame(grid, drawSecrets(grid, rng));
			let turns = 0;
			while (s.phase !== 'finished' && turns < 40) {
				const me: PlayerIndex = s.turn;
				const other: PlayerIndex = me === 0 ? 1 : 0;
				const move = computerMove(s, me, rng);
				if (move.type === 'guess') {
					s = ok(guess(s, me, move.card));
					break;
				}
				s = ok(ask(s, me, move.question));
				s = ok(answer(s, other, computerAnswer(s, other)));
				for (const card of computerTraps(s, me)) s = ok(trap(s, me, card));
				s = ok(endTurn(s, me));
				turns++;
			}
			expect(s.outcome?.reason, `graine ${seed}`).toBe('found');
			expect(turns, `graine ${seed}`).toBeLessThan(16);
		}
	});
});
