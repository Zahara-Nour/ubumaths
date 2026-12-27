/** Avancement d'un chapitre : objectifs verts et cases cochées (objectifs-chapitre, PR 3). */
import { describe, it, expect } from 'vitest';
import { groupObjectives, objectiveAcquired, objectivesProgress } from '../objective-progress';
import type { ObjectiveStudy } from '#lib/types/chapters.ts';

function item(
	isCompleted: boolean,
	mastery: ObjectiveStudy['mastery'] = null,
	groupName: string | null = null
) {
	return {
		id: 'o',
		isCompleted,
		groupName,
		study: { practiceHref: null, testHref: null, mastery }
	};
}
const GREEN = { mastered: 2, total: 2, started: true };
const ORANGE = { mastered: 1, total: 2, started: true };

describe('objectiveAcquired', () => {
	it('état calculé : vert seulement ; une ancienne case cochée ne compte plus', () => {
		expect(objectiveAcquired(item(false, GREEN))).toBe(true);
		expect(objectiveAcquired(item(true, ORANGE))).toBe(false);
	});
	it('sans modèle : la case', () => {
		expect(objectiveAcquired(item(true))).toBe(true);
		expect(objectiveAcquired({ isCompleted: true })).toBe(true);
	});
	it('illisible : ni acquis ni manqué', () => {
		expect(objectiveAcquired(item(true, 'unavailable'))).toBeNull();
	});
});

describe('objectivesProgress', () => {
	it('compte les verts et les cases cochées', () => {
		expect(objectivesProgress([item(false, GREEN), item(true), item(false, ORANGE)])).toEqual({
			done: 2,
			total: 3,
			percent: 67
		});
	});
	it('une réponse illisible : pas d’avancement', () => {
		expect(objectivesProgress([item(true), item(false, 'unavailable')])).toBeNull();
	});
	it('aucun objectif : 0 %', () => {
		expect(objectivesProgress([])).toEqual({ done: 0, total: 0, percent: 0 });
	});
});

describe('groupObjectives', () => {
	it('un groupe par titre, dans l’ordre de sa première apparition', () => {
		const groups = groupObjectives([
			item(false, null, 'Formes'),
			item(false),
			item(false, null, 'Racines'),
			item(true, null, 'Formes')
		]);
		expect(groups.map((g) => [g.name, g.items.length])).toEqual([
			['Formes', 2],
			[null, 1],
			['Racines', 1]
		]);
	});
});
