/**
 * Déclinaisons côté éditeur : nom, pastille, cases, lignes d'une déclinaison (ADR 0050, 2b-2)
 */

import { describe, it, expect } from 'vitest';
import {
	editorLineLabel,
	hasNamedTracks,
	lineTrackBadge,
	lineTrackIds,
	linesOfTrack,
	sectionsOfTrack,
	trackDisplayName,
	type WorksheetTracksView
} from '../worksheet-tracks.ts';

const VIEW: WorksheetTracksView = {
	tracks: [
		{ id: 'p', name: null, is_main: true, assignments: [] },
		{ id: 'a', name: 'Autonomes', is_main: false, assignments: [] },
		{ id: 's', name: 'Soutien', is_main: false, assignments: [] }
	],
	exclusions: { l2: ['p'], l3: ['p', 's'] },
	labels: { p: { l1: '1' }, a: { l1: '1', l2: '1+', l3: '1++' }, s: { l1: '1', l2: '1+' } }
};

describe('déclinaisons côté éditeur', () => {
	it('la principale s’appelle « Principale »', () => {
		expect(trackDisplayName(VIEW.tracks[0])).toBe('Principale');
		expect(trackDisplayName(VIEW.tracks[1])).toBe('Autonomes');
	});

	it('carte, pastilles et menu seulement avec une déclinaison nommée (Q24, Q25)', () => {
		expect(hasNamedTracks(VIEW)).toBe(true);
		expect(hasNamedTracks({ tracks: [VIEW.tracks[0]] })).toBe(false);
		expect(hasNamedTracks(null)).toBe(false);
	});

	it('les déclinaisons cochées d’un exercice', () => {
		expect(lineTrackIds(VIEW, 'l1')).toEqual(['p', 'a', 's']);
		expect(lineTrackIds(VIEW, 'l2')).toEqual(['a', 's']);
		expect(lineTrackIds(VIEW, 'l3')).toEqual(['a']);
	});

	it('la pastille : « Toutes » ou « Réservé à : … », dans l’ordre des déclinaisons', () => {
		expect(lineTrackBadge(VIEW, 'l1')).toBe('Toutes');
		expect(lineTrackBadge(VIEW, 'l2')).toBe('Réservé à : Autonomes, Soutien');
		expect(lineTrackBadge(VIEW, 'l3')).toBe('Réservé à : Autonomes');
	});

	it('les lignes d’une déclinaison, avec leur numéro ; mélangée : sans numéro (Q18)', () => {
		const lines = [{ id: 'l1' }, { id: 'l4' }, { id: 'l2' }];
		expect(linesOfTrack(lines, VIEW.labels.a, false)).toEqual([
			{ id: 'l1', display_label: '1' },
			{ id: 'l2', display_label: '1+' }
		]);
		expect(linesOfTrack(lines, VIEW.labels.a, true)).toEqual([
			{ id: 'l1', display_label: null },
			{ id: 'l2', display_label: null }
		]);
	});

	it('le numéro dans la liste de l’éditeur : la principale, sinon la première déclinaison', () => {
		expect(editorLineLabel(VIEW, 'l1')).toBe('1');
		expect(editorLineLabel(VIEW, 'l2')).toBe('1+');
		expect(editorLineLabel(VIEW, 'inconnue')).toBeNull();
	});

	it('les sections d’une déclinaison : sans exercice de la déclinaison, cachée ; vide, gardée (Q17)', () => {
		const sections = [{ id: 'S1' }, { id: 'S2' }, { id: 'S3' }];
		const lines = [
			{ id: 'l1', section_id: 'S1' },
			{ id: 'l3', section_id: 'S2' }
		];
		expect(sectionsOfTrack(sections, lines, VIEW.labels.s)).toEqual([{ id: 'S1' }, { id: 'S3' }]);
		expect(sectionsOfTrack(sections, lines, VIEW.labels.a)).toEqual(sections);
	});
});
