/**
 * « Un souci ? » : ce que partagent le bouton et son panneau
 * =========================================================
 *
 * Le bouton vit dans la barre du haut ; là où cette barre est couverte (une séance), il est
 * dans la ligne « Quitter », et celui de la barre s'efface : jamais deux à l'écran. Le
 * panneau, lui, est unique, posé par le layout racine.
 */

import type { WorkInProgress } from '#lib/types/bug-reports.ts';
import { canCapturePage, capturePage } from './page-capture.ts';
import { currentWork } from './work-in-progress.svelte.ts';

// Variables
export const problemReport = $state<{
	/** Panneau ouvert */
	open: boolean;
	/** Nombre de boutons posés dans la page (deux un instant, d'une page à l'autre) */
	inPage: number;
	/** Question ou exercice affiché à l'ouverture du panneau */
	work: WorkInProgress[];
	/** Image de la page, en préparation ou prête ; `null` : page sans image (messagerie…) */
	image: Promise<Blob | null> | null;
}>({ open: false, inPage: 0, work: [], image: null });

// Functions

/**
 * Ouvre le panneau. Le travail en cours est relevé ici, pas à l'envoi : le chrono d'un contrôle
 * blanc peut faire passer à la question suivante pendant que l'élève écrit. L'image aussi, sans
 * faire attendre le panneau.
 *
 * `work` : ce que vise un lien posé sous une correction, plutôt que ce qui est à l'écran.
 */
export function openProblemReport(
	routeId?: string | null,
	work?: () => WorkInProgress | null
): void {
	try {
		const target = work?.();
		problemReport.work = target ? [target] : currentWork();
	} catch {
		// Un relevé en panne ne doit jamais empêcher de signaler
		problemReport.work = [];
	}
	problemReport.image = canCapturePage(routeId) ? capturePage() : null;
	problemReport.open = true;
}
