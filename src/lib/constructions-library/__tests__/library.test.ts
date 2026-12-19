/**
 * Bibliothèque de constructions : filtre par niveau et regroupement des manières
 * (chantier constructions-bibliotheque, phase 0 validée le 2026-12-09).
 */
import { describe, it, expect } from 'vitest';
import {
	LEVEL_FILTERS,
	filterByLevel,
	groupByManner,
	libraryFieldsToBody,
	type LibraryItem
} from '../library.ts';

function item(
	id: string,
	grade: LibraryItem['grade'],
	group_label: string | null,
	rank: number | null
): LibraryItem {
	return { id, grade, group_label, rank };
}

describe('filtre par niveau', () => {
	const items = [
		item('cm1', 'CM1', null, 1),
		item('ce2', 'CE2', null, 2),
		item('six', '6', null, 3),
		item('cinq', '5', null, 4),
		item('loin', null, null, 5)
	];

	it('« Tous » garde tout, dans l’ordre', () => {
		expect(filterByLevel(items, 'all').map((c) => c.id)).toEqual([
			'cm1',
			'ce2',
			'six',
			'cinq',
			'loin'
		]);
	});

	it('un niveau ne garde que ce niveau, pas ceux d’avant', () => {
		expect(filterByLevel(items, '5').map((c) => c.id)).toEqual(['cinq']);
	});

	it('« CE–CM » réunit l’école', () => {
		expect(filterByLevel(items, 'ecole').map((c) => c.id)).toEqual(['cm1', 'ce2']);
	});

	it('« Pour aller plus loin » = sans niveau', () => {
		expect(filterByLevel(items, 'plus-loin').map((c) => c.id)).toEqual(['loin']);
	});

	it('un niveau sans construction rend une liste vide', () => {
		expect(filterByLevel(items, '3')).toEqual([]);
	});

	it('les filtres proposés, dans l’ordre', () => {
		expect(LEVEL_FILTERS.map((f) => f.label)).toEqual([
			'Tous',
			'CE–CM',
			'6e',
			'5e',
			'4e',
			'3e',
			'2de',
			'Pour aller plus loin'
		]);
	});
});

describe('regroupement des manières', () => {
	it('les manières d’un groupe sont côte à côte, à la place de la première', () => {
		const groupes = groupByManner([
			item('perp-equerre', 'CM1', 'Perpendiculaire', 1),
			item('mediatrice-regle', '6', 'Médiatrice', 2),
			item('triangle', '6', null, 3),
			item('perp-compas', '5', 'Perpendiculaire', 4),
			item('mediatrice-compas', '6', 'Médiatrice', 5)
		]);
		expect(groupes.map((g) => [g.label, g.items.map((c) => c.id)])).toEqual([
			['Perpendiculaire', ['perp-equerre', 'perp-compas']],
			['Médiatrice', ['mediatrice-regle', 'mediatrice-compas']],
			[null, ['triangle']]
		]);
	});

	it('une manière seule de son groupe : carte seule, sans titre de groupe', () => {
		const groupes = groupByManner([item('a', '6', 'Médiatrice', 1)]);
		expect(groupes).toEqual([{ label: null, items: [item('a', '6', 'Médiatrice', 1)] }]);
	});

	it('après le filtre, un groupe peut n’avoir plus qu’une carte', () => {
		const items = [item('a', '6', 'Médiatrice', 1), item('b', '5', 'Médiatrice', 2)];
		const groupes = groupByManner(filterByLevel(items, '5'));
		expect(groupes).toEqual([{ label: null, items: [items[1]] }]);
	});

	it('liste vide → aucun groupe', () => {
		expect(groupByManner([])).toEqual([]);
	});
});

describe('champs de l’éditeur → API', () => {
	it('niveau, groupe et rang remplis', () => {
		expect(libraryFieldsToBody({ grade: '6', groupLabel: ' Médiatrice ', rank: '120' })).toEqual({
			grade: '6',
			group_label: 'Médiatrice',
			rank: 120
		});
	});

	it('champs vides → null', () => {
		expect(libraryFieldsToBody({ grade: '', groupLabel: '  ', rank: '' })).toEqual({
			grade: null,
			group_label: null,
			rank: null
		});
	});

	it('rang numérique (champ number lié) accepté', () => {
		expect(libraryFieldsToBody({ grade: '5', groupLabel: '', rank: 7 }).rank).toBe(7);
	});

	it('champ number vidé (null) → null', () => {
		expect(libraryFieldsToBody({ grade: '5', groupLabel: '', rank: null }).rank).toBeNull();
	});

	it('rang décimal envoyé tel quel : l’API le refuse, rien n’est effacé', () => {
		expect(libraryFieldsToBody({ grade: '5', groupLabel: '', rank: '1.5' }).rank).toBe(1.5);
	});
});
