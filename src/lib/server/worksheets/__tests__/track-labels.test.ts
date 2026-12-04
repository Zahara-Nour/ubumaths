/**
 * Lignes et numéros d'une déclinaison : les fonctions pures (ADR 0050 point 10, Q18)
 */
import { describe, it, expect } from 'vitest';
import { keepTrackLines, withTrackLabels } from '../track-labels';

const LINES = [{ id: 'a' }, { id: 'b' }, { id: 'c' }];
const LABELS = new Map([
	['a', '1'],
	['c', '1+']
]);

describe('keepTrackLines', () => {
	it('garde les seules lignes de la déclinaison, dans l’ordre reçu', () => {
		expect(keepTrackLines(LINES, LABELS)).toEqual([{ id: 'a' }, { id: 'c' }]);
	});
});

describe('withTrackLabels', () => {
	it('pose le numéro de la déclinaison sur chaque ligne gardée', () => {
		expect(withTrackLabels(LINES, LABELS, false)).toEqual([
			{ id: 'a', display_label: '1' },
			{ id: 'c', display_label: '1+' }
		]);
	});

	it('copie mélangée : aucune ligne n’a de numéro posé (numérotation continue, Q18)', () => {
		expect(withTrackLabels(LINES, LABELS, true)).toEqual([
			{ id: 'a', display_label: null },
			{ id: 'c', display_label: null }
		]);
	});
});
