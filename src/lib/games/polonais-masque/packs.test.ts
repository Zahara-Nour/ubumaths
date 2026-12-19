import { describe, expect, it } from 'vitest';

import { computerAnswer, computerMove, computerTraps, type ComputerLevel } from './computer.ts';
import { FRACTION_QUESTIONS, fractionCard } from './fractions.ts';
import { drawGrid, drawSecrets } from './grid.ts';
import { cardLabel, isPackCard, PACK_IDS, PACKS } from './packs.ts';
import { questionFromKey, questionKey, questionsOf, QUESTIONS_2_99 } from './questions.ts';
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

function ok(result: MoveResult): GameState {
	if (!result.ok) throw new Error(`coup refusé : ${result.error}`);
	return result.state;
}

function lehmer(seed: number): () => number {
	let x = seed;
	return () => {
		x = (x * 16807) % 2147483647;
		return x / 2147483647;
	};
}

describe('les packs', () => {
	it('deux packs : les entiers de 2 à 99, puis les fractions', () => {
		expect(PACK_IDS).toEqual(['entiers-2-99', 'fractions']);
		expect(PACKS['entiers-2-99'].title).toBe('Les nombres de 2 à 99');
		expect(PACKS.fractions.title).toBe('Les fractions');
	});

	it('chaque pack a sa liste de questions, et une clé ne se lit que dans son pack', () => {
		expect(questionsOf('entiers-2-99')).toBe(QUESTIONS_2_99);
		expect(questionsOf('fractions')).toBe(FRACTION_QUESTIONS);
		const fractionKey = questionKey({ kind: 'frac_simplifiable' });
		expect(questionFromKey(fractionKey, 'fractions')).toEqual({ kind: 'frac_simplifiable' });
		expect(questionFromKey(fractionKey, 'entiers-2-99')).toBeUndefined();
		expect(questionFromKey('even', 'fractions')).toBeUndefined();
		// sans pack : les entiers, comme avant
		expect(questionFromKey('even')).toEqual({ kind: 'even' });
	});

	it('une carte se lit selon son pack', () => {
		expect(cardLabel('entiers-2-99', 42)).toBe('42');
		expect(cardLabel('fractions', fractionCard(3, 4))).toBe('3/4');
		expect(isPackCard('entiers-2-99', 1)).toBe(false);
		expect(isPackCard('entiers-2-99', 99)).toBe(true);
		expect(isPackCard('fractions', 0)).toBe(true);
		expect(isPackCard('fractions', 162)).toBe(false);
		expect(isPackCard('fractions', -1)).toBe(false);
		expect(isPackCard('fractions', 1.5)).toBe(false);
	});

	it('une partie porte son pack ; sans pack, ce sont les entiers', () => {
		const grid = drawGrid(lehmer(3), 'fractions');
		const game = newGame(grid, drawSecrets(grid, lehmer(4)), 'fractions');
		expect(game.pack).toBe('fractions');
		const integers = drawGrid(lehmer(3));
		expect(newGame(integers, drawSecrets(integers, lehmer(4))).pack).toBe('entiers-2-99');
	});
});

function playOut(seed: number, level: ComputerLevel): { state: GameState; turns: number } {
	const rng = lehmer(seed);
	const grid = drawGrid(rng, 'fractions');
	let s = newGame(grid, drawSecrets(grid, rng), 'fractions');
	let turns = 0;
	while (s.phase !== 'finished' && turns < 60) {
		const me: PlayerIndex = s.turn;
		const other: PlayerIndex = me === 0 ? 1 : 0;
		const move = computerMove(s, me, rng, level);
		if (move.type === 'guess') {
			s = ok(guess(s, me, move.card));
			break;
		}
		expect(FRACTION_QUESTIONS).toContainEqual(move.question);
		s = ok(ask(s, me, move.question));
		s = ok(answer(s, other, computerAnswer(s, other)));
		for (const card of computerTraps(s, me)) s = ok(trap(s, me, card));
		s = ok(endTurn(s, me));
		turns++;
	}
	return { state: s, turns };
}

describe('deux ordinateurs jouent une partie de fractions', () => {
	it('elle se termine toujours par un Polonais trouvé, aux deux niveaux', () => {
		for (let seed = 1; seed <= 30; seed++) {
			for (const level of ['galopin', 'czar'] as const) {
				const { state, turns } = playOut(seed, level);
				expect(state.outcome?.reason, `graine ${seed}, ${level}`).toBe('found');
				expect(turns, `graine ${seed}, ${level}`).toBeLessThanOrEqual(46);
			}
		}
	});
});
