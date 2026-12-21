import { describe, expect, it } from 'vitest';

import { computerAnswer, computerMove, computerTraps, type ComputerLevel } from './computer.ts';
import { CURVE_CARDS, CURVE_QUESTIONS, formulaText, curveOf } from './curves.ts';
import { FIGURE_CARDS, FIGURE_QUESTIONS, figureLetter } from './figures.ts';
import { FRACTION_QUESTIONS, fractionCard } from './fractions.ts';
import { drawGrid, drawSecrets } from './grid.ts';
import {
	cardLabel,
	cardLetter,
	cardName,
	cardReveal,
	DUEL_PACK_IDS,
	isDuelPackId,
	isPackCard,
	PACK_IDS,
	PACK_WORDS,
	PACKS
} from './packs.ts';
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
	it('quatre packs : les entiers de 2 à 99, les fractions, les figures, puis les courbes', () => {
		expect(PACK_IDS).toEqual(['entiers-2-99', 'fractions', 'figures', 'courbes']);
		expect(PACKS.courbes.title).toBe('Les courbes');
		expect(PACKS['entiers-2-99'].title).toBe('Les nombres de 2 à 99');
		expect(PACKS.fractions.title).toBe('Les fractions');
		expect(PACKS.figures.title).toBe('Les figures');
	});

	it('les trois premiers packs se jouent aussi en duel (lot 5c) ; les courbes, en solo seulement (7c)', () => {
		expect(DUEL_PACK_IDS).toEqual(['entiers-2-99', 'fractions', 'figures']);
		expect(isDuelPackId('courbes')).toBe(false);
		expect(isDuelPackId('fractions')).toBe(true);
		expect(isDuelPackId('figures')).toBe(true);
		expect(isDuelPackId('geometrie')).toBe(false);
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
		expect(isPackCard('figures', 0)).toBe(true);
		expect(isPackCard('figures', FIGURE_CARDS.length)).toBe(false);
		expect(isPackCard('courbes', 0)).toBe(true);
		expect(isPackCard('courbes', CURVE_CARDS.length)).toBe(false);
	});

	it('une courbe se désigne par sa lettre ; sa formule n’apparaît qu’à la fin (D46)', () => {
		const grid = drawGrid(lehmer(5), 'courbes');
		const card = grid[10];
		expect(cardLetter('courbes', grid, card)).toBe('K');
		expect(cardName('courbes', grid, card)).toBe('la courbe K');
		expect(cardReveal('courbes', grid, card)).toBe(
			`la courbe K (y = ${formulaText(curveOf(card))})`
		);
		// une lettre pour les figures et les courbes seulement
		expect(cardLetter('figures', grid, grid[0])).toBe('A');
		expect(cardLetter('fractions', [], 3)).toBeNull();
		expect(cardLetter('entiers-2-99', [7, 42], 42)).toBeNull();
		// sauvegarde bricolée
		expect(cardLetter('courbes', grid, -1)).toBe('?');
	});

	it('une figure se désigne par sa lettre dans la grille ; son nom n’apparaît qu’à la fin (D34)', () => {
		const grid = drawGrid(lehmer(5), 'figures');
		const card = grid[10];
		expect(figureLetter(grid, grid[0])).toBe('A');
		expect(figureLetter(grid, card)).toBe('K');
		expect(figureLetter(grid, grid[23])).toBe('X');
		// sauvegarde bricolée : carte absente de la grille, l'écran ne plante pas
		expect(figureLetter(grid, -1)).toBe('?');
		expect(cardName('figures', grid, card)).toBe('la figure K');
		expect(cardReveal('figures', grid, card)).toMatch(/^la figure K \((le |l’)[a-zéè]/);
		// les autres packs ne changent pas
		expect(cardName('entiers-2-99', [7, 42], 42)).toBe('42');
		expect(cardReveal('fractions', [], fractionCard(3, 4))).toBe('3/4');
	});

	it('les mots de l’écran suivent le pack : une figure, un nombre', () => {
		expect(PACK_WORDS.figures.noun).toBe('figure');
		expect(PACK_WORDS.figures.feminine).toBe(true);
		expect(PACK_WORDS.courbes).toEqual({ noun: 'courbe', nouns: 'courbes', feminine: true });
		expect(PACK_WORDS.fractions.noun).toBe('nombre');
		expect(PACK_WORDS['entiers-2-99'].feminine).toBe(false);
	});

	it('une grille de figures : 24 cartes du catalogue, rangées, toutes séparables', () => {
		for (let seed = 1; seed <= 20; seed++) {
			const grid = drawGrid(lehmer(seed), 'figures');
			expect(grid).toHaveLength(24);
			expect([...grid].sort((a, b) => a - b)).toEqual(grid);
			for (const card of grid) expect(isPackCard('figures', card)).toBe(true);
		}
		expect(questionsOf('figures')).toBe(FIGURE_QUESTIONS);
	});

	it('une grille de courbes : 24 cartes du catalogue, rangées, avec les questions des courbes', () => {
		for (let seed = 1; seed <= 20; seed++) {
			const grid = drawGrid(lehmer(seed), 'courbes');
			expect(grid).toHaveLength(24);
			expect([...grid].sort((a, b) => a - b)).toEqual(grid);
			for (const card of grid) expect(isPackCard('courbes', card)).toBe(true);
		}
		expect(questionsOf('courbes')).toBe(CURVE_QUESTIONS);
	});

	it('une partie porte son pack ; sans pack, ce sont les entiers', () => {
		const grid = drawGrid(lehmer(3), 'fractions');
		const game = newGame(grid, drawSecrets(grid, lehmer(4)), 'fractions');
		expect(game.pack).toBe('fractions');
		const integers = drawGrid(lehmer(3));
		expect(newGame(integers, drawSecrets(integers, lehmer(4))).pack).toBe('entiers-2-99');
	});
});

function playOut(
	seed: number,
	level: ComputerLevel,
	pack: 'fractions' | 'figures' | 'courbes' = 'fractions'
): { state: GameState; turns: number } {
	const rng = lehmer(seed);
	const grid = drawGrid(rng, pack);
	let s = newGame(grid, drawSecrets(grid, rng), pack);
	let turns = 0;
	while (s.phase !== 'finished' && turns < 60) {
		const me: PlayerIndex = s.turn;
		const other: PlayerIndex = me === 0 ? 1 : 0;
		const move = computerMove(s, me, rng, level);
		if (move.type === 'guess') {
			s = ok(guess(s, me, move.card));
			break;
		}
		expect(questionsOf(pack)).toContainEqual(move.question);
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

describe('deux ordinateurs jouent une partie de figures', () => {
	it('elle se termine toujours par un Polonais trouvé, aux deux niveaux', () => {
		for (let seed = 1; seed <= 30; seed++) {
			for (const level of ['galopin', 'czar'] as const) {
				const { state, turns } = playOut(seed, level, 'figures');
				expect(state.outcome?.reason, `graine ${seed}, ${level}`).toBe('found');
				expect(turns, `graine ${seed}, ${level}`).toBeLessThanOrEqual(46);
			}
		}
	});
});

describe('deux ordinateurs jouent une partie de courbes', () => {
	it('elle se termine toujours par une carte trouvée, aux deux niveaux', () => {
		for (let seed = 1; seed <= 30; seed++) {
			for (const level of ['galopin', 'czar'] as const) {
				const { state, turns } = playOut(seed, level, 'courbes');
				expect(state.outcome?.reason, `graine ${seed}, ${level}`).toBe('found');
				expect(turns, `graine ${seed}, ${level}`).toBeLessThanOrEqual(46);
			}
		}
	});
});
