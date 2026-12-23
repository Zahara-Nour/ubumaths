/**
 * « Un souci ? » : ce que partagent le bouton et son panneau
 * =========================================================
 *
 * Le bouton vit dans la barre du haut ; là où cette barre est couverte (une séance), il est
 * dans la ligne « Quitter », et celui de la barre s'efface : jamais deux à l'écran. Le
 * panneau, lui, est unique, posé par le layout racine.
 */

import type { WorkInProgress } from '#lib/types/bug-reports.ts';
import { currentWork } from './work-in-progress.svelte.ts';

// Variables
export const problemReport = $state<{
	/** Panneau ouvert */
	open: boolean;
	/** Nombre de boutons posés dans la page (deux un instant, d'une page à l'autre) */
	inPage: number;
	/** Question ou exercice affiché à l'ouverture du panneau */
	work: WorkInProgress[];
}>({ open: false, inPage: 0, work: [] });

// Functions

/**
 * Ouvre le panneau. Le travail en cours est relevé ici, pas à l'envoi : le chrono d'un contrôle
 * blanc peut faire passer à la question suivante pendant que l'élève écrit.
 */
export function openProblemReport(): void {
	try {
		problemReport.work = currentWork();
	} catch {
		// Un relevé en panne ne doit jamais empêcher de signaler
		problemReport.work = [];
	}
	problemReport.open = true;
}
