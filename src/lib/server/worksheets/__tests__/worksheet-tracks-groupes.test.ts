/**
 * Déclinaisons employées par les groupes d'une distribution (ADR 0054)
 * ====================================================================
 *
 * La carte « Déclinaisons » et le refus de suppression nomment aussi les distributions dont un
 * groupe emploie la déclinaison : sans cela, « Pas encore distribuée » s'affichait à tort.
 */

import { describe, it, expect } from 'vitest';
import { assignmentsByTrackFrom } from '../worksheet-tracks.ts';

describe('distributions par déclinaison, groupes compris', () => {
	it('la déclinaison d’un groupe nomme la distribution et le groupe', () => {
		const byTrack = assignmentsByTrackFrom([
			{
				worksheet_track_id: 'principale',
				worksheet_assignment_classes: [{ classes: { name: '4eA' } }],
				worksheet_assignment_students: [],
				worksheet_assignment_groups: [
					{ worksheet_track_id: 'soutien', name: 'Besoin d’aide' },
					{ worksheet_track_id: 'soutien', name: 'Rattrapage' },
					// Groupe sur la déclinaison du reste : la distribution y est déjà
					{ worksheet_track_id: 'principale', name: 'Autonomes' }
				]
			}
		]);
		expect(byTrack.get('principale')).toEqual(['4eA']);
		expect(byTrack.get('soutien')).toEqual(['4eA (groupes Besoin d’aide, Rattrapage)']);
	});

	it('sans groupe : comme avant', () => {
		const byTrack = assignmentsByTrackFrom([
			{
				worksheet_track_id: 'principale',
				worksheet_assignment_classes: [],
				worksheet_assignment_students: [{ id: 'x' }],
				worksheet_assignment_groups: null
			}
		]);
		expect([...byTrack]).toEqual([['principale', ['1 élève']]]);
	});
});
