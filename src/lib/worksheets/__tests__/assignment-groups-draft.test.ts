import { describe, it, expect } from 'vitest';
import {
	addGroup,
	copyClassGroups,
	groupDraftsError,
	groupKeyOf,
	groupsChanged,
	groupsPayload,
	moveStudent,
	newGroupName,
	restStudentIds,
	type GroupDraft
} from '../assignment-groups-draft.ts';

const REST = { worksheet_track_id: 'principale', guidance_level: 'guided' as const };

function draft(key: string, name: string, student_ids: string[] = []): GroupDraft {
	return { key, name, worksheet_track_id: 'principale', guidance_level: 'guided', student_ids };
}

describe('groupes d’une distribution en cours d’édition', () => {
	it('recopie les groupes de la classe au réglage du reste, sans les élèves partis', () => {
		const copied = copyClassGroups(
			[
				{ id: 'g1', name: 'Autonomes', studentIds: ['lea', 'parti'] },
				{ id: 'g2', name: 'Besoin d’aide', studentIds: ['tom'] }
			],
			{ worksheet_track_id: 'soutien', guidance_level: 'autonomous' },
			['lea', 'tom', 'zoe']
		);
		expect(groupsPayload(copied)).toEqual([
			{
				name: 'Autonomes',
				worksheet_track_id: 'soutien',
				guidance_level: 'autonomous',
				student_ids: ['lea']
			},
			{
				name: 'Besoin d’aide',
				worksheet_track_id: 'soutien',
				guidance_level: 'autonomous',
				student_ids: ['tom']
			}
		]);
		expect(new Set(copied.map((g) => g.key)).size).toBe(2);
	});

	it('déplacer un élève le retire de son groupe d’avant ; vers le reste : d’aucun groupe', () => {
		let groups = [draft('a', 'A', ['lea']), draft('b', 'B', ['tom'])];
		groups = moveStudent(groups, 'lea', 'b');
		expect(groups.map((g) => g.student_ids)).toEqual([[], ['tom', 'lea']]);
		expect(groupKeyOf(groups, 'lea')).toBe('b');
		groups = moveStudent(groups, 'lea', null);
		expect(groupKeyOf(groups, 'lea')).toBeNull();
		expect(restStudentIds(groups, ['lea', 'tom', 'zoe'])).toEqual(['lea', 'zoe']);
	});

	it('ajoute « Groupe N » au premier nom libre, 12 au plus', () => {
		expect(newGroupName([draft('a', 'Groupe 2')])).toBe('Groupe 3');
		expect(newGroupName([draft('a', 'Groupe 1'), draft('b', 'groupe 3')])).toBe('Groupe 4');
		let groups: GroupDraft[] = [];
		for (let i = 0; i < 14; i += 1) groups = addGroup(groups, REST);
		expect(groups).toHaveLength(12);
	});

	it('refuse un nom vide, trop long ou en double (casse ignorée)', () => {
		expect(groupDraftsError([draft('a', '  ')])).toBe('Un groupe n’a pas de nom.');
		expect(groupDraftsError([draft('a', 'x'.repeat(41))])).toMatch(/40 caractères/);
		expect(groupDraftsError([draft('a', 'Soutien'), draft('b', 'soutien ')])).toBe(
			'Deux groupes portent le même nom.'
		);
		expect(groupDraftsError([draft('a', 'Soutien'), draft('b', 'Autonomes')])).toBeNull();
	});

	it('envoie des noms sans espace en bord ; voit un changement, pas un réordonnancement', () => {
		const initial = groupsPayload([draft('a', 'Soutien', ['lea', 'tom'])]);
		expect(groupsChanged(initial, [draft('x', ' Soutien ', ['tom', 'lea'])])).toBe(false);
		expect(groupsChanged(initial, [draft('x', 'Soutien', ['tom'])])).toBe(true);
	});
});
