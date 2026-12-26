/**
 * Lignes et numéros d'une déclinaison : les fonctions pures (ADR 0050 point 10, Q18)
 */
import { describe, it, expect } from 'vitest';
import {
	keepTrackLines,
	mergeTrackLabels,
	withTrackLabels,
	type TrackLabels
} from '../track-labels';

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

describe('lignes de plusieurs déclinaisons (distribution par groupes, ADR 0054)', () => {
	const labels = (...pairs: [string, string][]): TrackLabels => new Map(pairs);

	it('l’ordre de la première, les lignes en plus insérées après leur voisine', () => {
		const reste = labels(['a', '1'], ['b', '2'], ['d', '3']);
		const soutien = labels(['a', '1'], ['a2', '1+'], ['b', '2'], ['c', '2+'], ['d', '3']);
		const experts = labels(['x', '0+'], ['d', '3'], ['e', '3+']);
		expect([...mergeTrackLabels([reste, soutien, experts])]).toEqual([
			['x', '0+'],
			['a', '1'],
			['a2', '1+'],
			['b', '2'],
			['c', '2+'],
			['d', '3'],
			['e', '3+']
		]);
	});

	it('une seule déclinaison : elle-même ; une ligne déjà vue garde son premier numéro', () => {
		const reste = labels(['a', '1'], ['b', '2']);
		expect([...mergeTrackLabels([reste])]).toEqual([...reste]);
		expect(mergeTrackLabels([reste, labels(['a', '9'])]).get('a')).toBe('1');
	});
});
