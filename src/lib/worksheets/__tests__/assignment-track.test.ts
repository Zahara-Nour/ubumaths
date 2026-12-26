/**
 * Déclinaison d'une affectation vue par le prof (ADR 0050, point 11 ; Q31, Q32, Q33)
 */
import { describe, it, expect } from 'vitest';
import {
	alreadyServedMessage,
	alreadyServedStudents,
	assignableTrackItems,
	assignmentBadgeLabel,
	assignmentTrackName,
	switchAssignmentTitle,
	type AssignmentTrack,
	type ServingAssignment
} from '../assignment-track.ts';

const principale: AssignmentTrack = { id: 't0', name: null, is_main: true };
const soutien: AssignmentTrack = { id: 't1', name: 'Soutien', is_main: false };
const autonomes: AssignmentTrack = { id: 't2', name: 'Autonomes', is_main: false };

describe('menu « Déclinaison » du formulaire (Q31)', () => {
	it('aucune déclinaison nommée : pas de menu', () => {
		expect(assignableTrackItems([principale])).toEqual([]);
		expect(assignableTrackItems([])).toEqual([]);
	});

	it('dès une déclinaison nommée : la Principale d’abord, puis les autres dans leur ordre', () => {
		expect(assignableTrackItems([soutien, principale, autonomes])).toEqual([
			{ value: 't0', label: 'Principale' },
			{ value: 't1', label: 'Soutien' },
			{ value: 't2', label: 'Autonomes' }
		]);
	});
});

describe('badge de la carte d’affectation (Q32)', () => {
	it('nom de la déclinaison ; rien pour la Principale ou une déclinaison inconnue', () => {
		const tracks = [principale, soutien];
		expect(assignmentTrackName(tracks, 't1')).toBe('Soutien');
		expect(assignmentTrackName(tracks, 't0')).toBeNull();
		expect(assignmentTrackName(tracks, 'disparue')).toBeNull();
	});

	it('« v2 · Soutien », « v2 », « Soutien », ou rien', () => {
		expect(assignmentBadgeLabel(2, 'Soutien')).toBe('v2 · Soutien');
		expect(assignmentBadgeLabel(2, null)).toBe('v2');
		expect(assignmentBadgeLabel(null, 'Soutien')).toBe('Soutien');
		expect(assignmentBadgeLabel(null, null)).toBeNull();
	});
});

describe('titre de la confirmation : une seule, version et déclinaison comprises (Q31)', () => {
	it('selon ce qui change', () => {
		expect(switchAssignmentTitle(true, false)).toBe('Changer la version de la fiche ?');
		expect(switchAssignmentTitle(false, true)).toBe('Changer la déclinaison ?');
		expect(switchAssignmentTitle(true, true)).toBe('Changer la version et la déclinaison ?');
	});
});

describe('élève nommé qui reçoit déjà la fiche par sa classe (Q33)', () => {
	const classe = (id: string, name: string): { id: string; name: string } => ({ id, name });
	const affectation = (
		classes: { id: string; name: string }[],
		status: ServingAssignment['status'] = 'active'
	): ServingAssignment => ({ classes, status });
	const eleves = {
		c3: [
			{ id: 'lea', firstname: 'Léa', lastname: 'Martin' },
			{ id: 'tom', firstname: 'Tom' }
		],
		c4: [{ id: 'zoe', firstname: 'Zoé', lastname: 'Petit' }]
	};

	it('rend l’élève nommé et la classe qui le sert déjà', () => {
		expect(
			alreadyServedStudents(['lea', 'zoe'], [affectation([classe('c3', '2de 3')])], eleves)
		).toEqual([{ studentId: 'lea', name: 'Léa Martin', className: '2de 3' }]);
	});

	it('seule une affectation active sert : brouillon, terminée ou annulée, non', () => {
		const servies = [
			affectation([classe('c3', '2de 3')], 'cancelled'),
			affectation([classe('c3', '2de 3')], 'completed'),
			affectation([classe('c4', '2de 4')], 'draft')
		];
		expect(alreadyServedStudents(['lea', 'zoe'], servies, eleves)).toEqual([]);
	});

	it('un élève servi par deux classes ne compte qu’une fois ; élèves d’une classe pas encore lue : rien', () => {
		const servies = [
			affectation([classe('c3', '2de 3'), classe('c4', '2de 4')]),
			affectation([classe('c3', '2de 3'), classe('c9', 'Club')])
		];
		expect(alreadyServedStudents(['tom', 'zoe'], servies, eleves)).toEqual([
			{ studentId: 'tom', name: 'Tom', className: '2de 3' },
			{ studentId: 'zoe', name: 'Zoé Petit', className: '2de 4' }
		]);
	});

	it('aucun élève nommé : rien', () => {
		expect(alreadyServedStudents([], [affectation([classe('c3', '2de 3')])], eleves)).toEqual([]);
	});

	it('message : un élève, puis plusieurs', () => {
		expect(alreadyServedMessage([])).toBeNull();
		expect(
			alreadyServedMessage([{ studentId: 'lea', name: 'Léa Martin', className: '2de 3' }])
		).toBe(
			'Léa Martin reçoit déjà cette fiche par sa classe (2de 3) : les deux affectations s’afficheront sur son tableau de bord.'
		);
		expect(
			alreadyServedMessage([
				{ studentId: 'lea', name: 'Léa Martin', className: '2de 3' },
				{ studentId: 'zoe', name: 'Zoé Petit', className: '2de 4' }
			])
		).toBe(
			'2 élèves reçoivent déjà cette fiche par leur classe : Léa Martin (2de 3), Zoé Petit (2de 4). Les deux affectations s’afficheront sur leur tableau de bord.'
		);
	});
});
