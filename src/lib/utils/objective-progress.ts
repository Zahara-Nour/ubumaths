/**
 * Avancement et rangement des objectifs d'un chapitre
 * ===================================================
 *
 * Partagé par la liste des objectifs, la page de l'élève et l'aperçu du prof :
 * un objectif est acquis s'il est vert, ou coché quand il n'a pas de modèle
 * « me tester » (chantier `objectifs-chapitre`).
 *
 * @module utils/objective-progress
 */

import type { ObjectiveStudy } from '#lib/types/chapters.ts';

// Types
/** Ce que l'avancement lit d'un objectif ; sans `study`, il se coche. */
export type ObjectiveState = { isCompleted: boolean; study?: ObjectiveStudy };

export type ObjectivesProgress = { done: number; total: number; percent: number };

export type ObjectiveGroup<T> = { name: string | null; items: T[] };

// Functions
/** Vert, ou coché s'il n'a pas d'état calculé ; `null` = illisible. */
export function objectiveAcquired(item: ObjectiveState): boolean | null {
	const mastery = item.study?.mastery ?? null;
	if (mastery === null) return item.isCompleted;
	if (mastery === 'unavailable') return null;
	return mastery.mastered === mastery.total;
}

/** Objectifs acquis sur le total ; `null` dès qu'un état est illisible. */
export function objectivesProgress(items: readonly ObjectiveState[]): ObjectivesProgress | null {
	const acquired = items.map(objectiveAcquired);
	if (acquired.includes(null)) return null;
	const done = acquired.filter(Boolean).length;
	const total = items.length;
	return { done, total, percent: total > 0 ? Math.round((done / total) * 100) : 0 };
}

/** Un groupe par titre, à la place de son premier objectif ; `null` = sans groupe. */
export function groupObjectives<T extends { groupName?: string | null }>(
	items: readonly T[]
): ObjectiveGroup<T>[] {
	const groups = new Map<string | null, T[]>();
	for (const item of items) {
		const name = item.groupName ?? null;
		const members = groups.get(name);
		if (members) members.push(item);
		else groups.set(name, [item]);
	}
	return [...groups].map(([name, members]) => ({ name, items: members }));
}
