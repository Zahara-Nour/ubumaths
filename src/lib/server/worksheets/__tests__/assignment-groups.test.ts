import { describe, it, expect } from 'vitest';
import {
	assignmentGroupsSchema,
	startedMessage,
	studentsChangingTrack,
	type AssignmentGroup
} from '../assignment-groups.ts';

const ID = (n: number): string => `550e8400-e29b-41d4-a716-4466554400${String(n).padStart(2, '0')}`;

function groupe(name: string, track: string, student_ids: string[]): AssignmentGroup {
	return { name, worksheet_track_id: track, guidance_level: 'guided', student_ids };
}

describe('groupes d’une distribution (serveur)', () => {
	it('les élèves qui changent de déclinaison : déplacés, sortis, groupe changé de déclinaison', () => {
		const avant = [groupe('A', 'soutien', ['lea', 'tom']), groupe('B', 'principale', ['zoe'])];
		const apres = [groupe('A', 'soutien', ['lea']), groupe('B', 'soutien', ['zoe', 'hugo'])];
		// Tom sort vers le reste (principale) ; Zoé : B passe en soutien ; Hugo : du reste à soutien
		expect(studentsChangingTrack(avant, apres, 'principale').sort()).toEqual([
			'hugo',
			'tom',
			'zoe'
		]);
		// Rien ne change : personne
		expect(studentsChangingTrack(avant, avant, 'principale')).toEqual([]);
		// Groupe sur la déclinaison du reste : retirer les groupes ne change rien pour Zoé
		expect(studentsChangingTrack([groupe('B', 'principale', ['zoe'])], [], 'principale')).toEqual(
			[]
		);
	});

	it('le reste change de déclinaison dans le même enregistrement', () => {
		const apres = [groupe('P', 'principale', ['tom'])];
		// Tom (reste, principale) passe dans un groupe principale pendant que le reste passe en soutien
		expect(studentsChangingTrack([], apres, 'principale', 'soutien')).toEqual([]);
		// Zoé reste dans le reste : elle suit le reste, pas cette confirmation
		expect(studentsChangingTrack([], [], 'principale', 'soutien')).toEqual([]);
	});

	it('message de confirmation (Q4)', () => {
		expect(startedMessage(1)).toBe(
			'1 élève a commencé ; les exercices absents de leur nouvelle fiche disparaîtront pour eux.'
		);
		expect(startedMessage(3)).toMatch(/^3 élèves ont commencé ; /);
	});

	it('schéma : noms rognés, 12 groupes, un groupe par élève, guidage connu', () => {
		const ok = assignmentGroupsSchema.safeParse([
			{
				name: ' Soutien ',
				worksheet_track_id: ID(1),
				guidance_level: 'guided',
				student_ids: [ID(2)]
			}
		]);
		expect(ok.success && ok.data[0].name).toBe('Soutien');

		const treize = Array.from({ length: 13 }, (_, i) => ({
			name: `G${i}`,
			worksheet_track_id: ID(1),
			guidance_level: 'guided',
			student_ids: []
		}));
		expect(assignmentGroupsSchema.safeParse(treize).success).toBe(false);

		const deuxFois = assignmentGroupsSchema.safeParse([
			{ name: 'A', worksheet_track_id: ID(1), guidance_level: 'guided', student_ids: [ID(2)] },
			{ name: 'B', worksheet_track_id: ID(1), guidance_level: 'guided', student_ids: [ID(2)] }
		]);
		expect(deuxFois.success).toBe(false);

		const inconnu = assignmentGroupsSchema.safeParse([
			{ name: 'A', worksheet_track_id: ID(1), guidance_level: 'expert', student_ids: [] }
		]);
		expect(inconnu.success).toBe(false);
	});
});
