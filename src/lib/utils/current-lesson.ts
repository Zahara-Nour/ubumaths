/**
 * Le cours particulier en cours, demandé au serveur par les écrans du professeur
 * =============================================================================
 *
 * @module utils/current-lesson
 */

import type { CurrentLesson } from '#lib/utils/class-lessons.ts';

/**
 * `null` : aucun cours, l'emploi du temps répond. `undefined` : lecture impossible, rien n'est
 * proposé (la classe de l'emploi du temps pourrait être la mauvaise).
 */
export async function fetchCurrentLesson(): Promise<CurrentLesson | null | undefined> {
	try {
		const response = await fetch('/api/teacher/current-lesson');
		if (!response.ok) throw new Error(`HTTP ${response.status}`);
		const { lesson } = (await response.json()) as { lesson: CurrentLesson | null };
		return lesson;
	} catch (reason) {
		console.error('Cours en cours illisible :', reason);
		return undefined;
	}
}
