import { describe, expect, it } from 'vitest';

import { drawGrid, drawSecrets } from './grid.ts';
import { ask, answer, newGame, trap, type GameState, type MoveResult } from './referee.ts';
import { parseSoloSave, serializeSoloSave, type SoloSave } from './storage.ts';

const GRID = [
	3, 7, 10, 12, 15, 18, 21, 24, 27, 30, 33, 36, 40, 42, 45, 50, 55, 61, 64, 72, 77, 81, 90, 97
];

function ok(result: MoveResult): GameState {
	if (!result.ok) throw new Error(`coup refusé : ${result.error}`);
	return result.state;
}

function midGame(): GameState {
	let s = ok(trap(newGame(GRID, [7, 42]), 0, 3));
	s = ok(ask(s, 0, { kind: 'multiple_of', divisor: 3 }));
	return ok(answer(s, 1, true));
}

describe('sauvegarde de la partie solo', () => {
	it('une partie relue est identique à la partie écrite', () => {
		const save: SoloSave = { version: 1, level: 'galopin', state: midGame() };
		expect(parseSoloSave(serializeSoloSave(save))).toEqual(save);
	});

	it('rien d’écrit : aucune partie', () => {
		expect(parseSoloSave(null)).toBeNull();
	});

	it('une sauvegarde illisible est ignorée', () => {
		expect(parseSoloSave('{pas du json')).toBeNull();
		expect(parseSoloSave('"bonjour"')).toBeNull();
		expect(
			parseSoloSave(JSON.stringify({ version: 2, level: 'czar', state: midGame() }))
		).toBeNull();
		expect(
			parseSoloSave(JSON.stringify({ version: 1, level: 'roi', state: midGame() }))
		).toBeNull();
	});

	it('une sauvegarde incohérente est ignorée', () => {
		const state = midGame();
		const bad = (patch: Partial<Record<keyof GameState, unknown>>) =>
			parseSoloSave(JSON.stringify({ version: 1, level: 'czar', state: { ...state, ...patch } }));
		// Polonais hors de la grille, ou deux fois le même
		expect(bad({ secrets: [7, 100] })).toBeNull();
		expect(bad({ secrets: [7, 7] })).toBeNull();
		// question qui n'est pas dans la liste du pack
		expect(
			bad({ phase: 'answering', pendingQuestion: { kind: 'multiple_of', divisor: 7 } })
		).toBeNull();
		// question en attente hors de la phase de réponse
		expect(bad({ pendingQuestion: { kind: 'even' } })).toBeNull();
		// carte de la trappe hors de la grille
		expect(bad({ trap: [[{ card: 100, afterExchange: null }], []] })).toBeNull();
		// partie finie sans issue
		expect(bad({ phase: 'finished', outcome: null })).toBeNull();
		// carte hors de la plage 2-99
		expect(bad({ grid: [...GRID.slice(1), 100] })).toBeNull();
		// en solo, l'ordinateur ne reste jamais en phase de trappe, ni l'élève en attente de réponse
		expect(bad({ turn: 1 })).toBeNull();
		expect(bad({ turn: 0, phase: 'answering', pendingQuestion: { kind: 'even' } })).toBeNull();
		// phase de trappe sans aucun échange
		expect(bad({ exchanges: [] })).toBeNull();
		// « vraie » réponse fausse : 42 est un multiple de 3
		expect(
			bad({
				exchanges: [
					{ asker: 0, question: { kind: 'multiple_of', divisor: 3 }, given: true, truth: false }
				]
			})
		).toBeNull();
		// la même carte deux fois dans une trappe
		expect(
			bad({
				trap: [
					[
						{ card: 3, afterExchange: null },
						{ card: 3, afterExchange: null }
					],
					[]
				]
			})
		).toBeNull();
	});

	it('une partie de fractions se relit avec son pack', () => {
		const grid = drawGrid(() => 0.37, 'fractions');
		let state = newGame(
			grid,
			drawSecrets(grid, () => 0.5),
			'fractions'
		);
		state = ok(ask(state, 0, { kind: 'frac_simplifiable' }));
		state = ok(answer(state, 1, false));
		const save: SoloSave = { version: 1, level: 'czar', state };
		expect(parseSoloSave(serializeSoloSave(save))).toEqual(save);
	});

	it('une sauvegarde d’avant les packs est une partie des entiers de 2 à 99', () => {
		const { pack: _pack, ...old } = midGame();
		const parsed = parseSoloSave(JSON.stringify({ version: 1, level: 'czar', state: old }));
		expect(parsed?.state.pack).toBe('entiers-2-99');
		expect(parsed?.state.grid).toEqual(GRID);
	});

	it('une partie de fractions incohérente est ignorée', () => {
		const grid = drawGrid(() => 0.37, 'fractions');
		const state = newGame(
			grid,
			drawSecrets(grid, () => 0.5),
			'fractions'
		);
		const bad = (patch: Partial<Record<keyof GameState, unknown>>) =>
			parseSoloSave(JSON.stringify({ version: 1, level: 'czar', state: { ...state, ...patch } }));
		expect(bad({})).not.toBeNull();
		// question du pack des entiers dans une partie de fractions
		expect(bad({ phase: 'answering', turn: 1, pendingQuestion: { kind: 'even' } })).toBeNull();
		// carte hors de la liste des fractions, à la place d'une carte qui n'est pas un Polonais :
		// seule la garde du pack la refuse (la grille reste cohérente avec les Polonais)
		const replaced = grid.find((c) => !state.secrets.includes(c)) ?? -1;
		const outside = grid.map((c) => (c === replaced ? 162 : c));
		expect(bad({ grid: outside })).toBeNull();
		expect(bad({ grid: outside, trap: [[{ card: 162, afterExchange: null }], []] })).toBeNull();
		// pack inconnu
		expect(bad({ pack: 'polyedres' })).toBeNull();
	});
});
