import { describe, expect, it } from 'vitest';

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
	});
});
