/**
 * Composants des formes de série, chargés à la demande
 * ====================================================
 *
 * La page du test ne télécharge que la forme demandée, pas les cinq, et montre son écran de départ
 * sans l'attendre (chantier `automaths-test-lcp`). ⚠️ `import type` seulement en tête de fichier.
 */

import type ClassroomSeries from './ClassroomSeries.svelte';
import type EvaluationResults from './EvaluationResults.svelte';
import type FlashSeries from './FlashSeries.svelte';
import type TestCourse from './TestCourse.svelte';
import type TestInteractive from './TestInteractive.svelte';
import type TypingSeries from './TypingSeries.svelte';
import type { TestMode } from '#lib/types/test.ts';

/** Formes déjà chargées */
export interface SeriesForms {
	display?: typeof ClassroomSeries;
	interactive?: typeof TestInteractive;
	course?: typeof TestCourse;
	flash?: typeof FlashSeries;
	typing?: typeof TypingSeries;
	/** Copie notée d'un contrôle */
	results?: typeof EvaluationResults;
}

export async function loadSeriesForm(mode: TestMode): Promise<SeriesForms> {
	switch (mode) {
		case 'display':
			return { display: (await import('./ClassroomSeries.svelte')).default };
		case 'interactive':
			return { interactive: (await import('./TestInteractive.svelte')).default };
		case 'course':
			return { course: (await import('./TestCourse.svelte')).default };
		case 'flash':
			return { flash: (await import('./FlashSeries.svelte')).default };
		case 'typing':
			return { typing: (await import('./TypingSeries.svelte')).default };
	}
}

/** Écran de la copie notée : chargé avant le contrôle, pour ne pas dépendre du réseau à la fin */
export async function loadEvaluationResults(): Promise<SeriesForms> {
	return { results: (await import('./EvaluationResults.svelte')).default };
}
