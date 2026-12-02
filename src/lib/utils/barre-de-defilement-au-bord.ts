/**
 * Barre de défilement qui apparaît quand le curseur arrive au bord droit
 *
 * Sur Mac, la barre « superposée » du système n'apparaît qu'en faisant défiler
 * (deux doigts sur le trackpad, molette). Un élève qui ne sait pas faire ce geste
 * reste bloqué quand la page dépasse l'écran (police agrandie). La barre reste
 * invisible (pas de barre permanente : choix de David, 2026-12-02) et se montre :
 * - quand le curseur est sur le bord droit de la zone, pour pouvoir la tirer ;
 * - pendant un défilement, comme la barre du système.
 *
 * L'attache marque l'élément (`data-barre-au-bord`) et y pose `data-barre-visible` ;
 * l'apparence est dans app.css (`[data-barre-au-bord]::-webkit-scrollbar…`). Sans
 * l'attache, aucune règle ne s'applique : la barre du système reste.
 */

import type { Attachment } from 'svelte/attachments';

// Largeur, en pixels, du bord droit qui montre la barre
export const LARGEUR_DU_BORD = 24;
// Délai avant de cacher la barre, quand le curseur quitte le bord ou que le défilement s'arrête
const DELAI_AVANT_DE_CACHER = 1000;

export function estAuBord(clientX: number, bordDroit: number, largeur = LARGEUR_DU_BORD): boolean {
	return clientX <= bordDroit && bordDroit - clientX <= largeur;
}

export const barreAuBord: Attachment<HTMLElement> = (element) => {
	let minuterie: ReturnType<typeof setTimeout> | undefined;
	// Bouton enfoncé sur le bord : on tire la barre, elle reste visible jusqu'au relâchement
	let enTrainDeTirer = false;

	function montrer() {
		clearTimeout(minuterie);
		element.dataset.barreVisible = '';
	}

	function cacherBientot() {
		clearTimeout(minuterie);
		minuterie = setTimeout(() => {
			if (!enTrainDeTirer) delete element.dataset.barreVisible;
		}, DELAI_AVANT_DE_CACHER);
	}

	function auBord(event: PointerEvent): boolean {
		return estAuBord(event.clientX, element.getBoundingClientRect().right);
	}

	function onpointermove(event: PointerEvent) {
		if (event.pointerType !== 'mouse') return;
		if (auBord(event)) montrer();
		else if (!enTrainDeTirer && 'barreVisible' in element.dataset) cacherBientot();
	}

	function onpointerdown(event: PointerEvent) {
		if (event.pointerType === 'mouse' && auBord(event)) {
			enTrainDeTirer = true;
			montrer();
		}
	}

	function onpointerup() {
		if (!enTrainDeTirer) return;
		enTrainDeTirer = false;
		cacherBientot();
	}

	function onpointerleave() {
		if (!enTrainDeTirer) cacherBientot();
	}

	function onscroll() {
		if (enTrainDeTirer) return;
		montrer();
		cacherBientot();
	}

	element.dataset.barreAuBord = '';
	element.addEventListener('pointermove', onpointermove);
	element.addEventListener('pointerdown', onpointerdown);
	element.addEventListener('pointerleave', onpointerleave);
	element.addEventListener('scroll', onscroll, { passive: true });
	window.addEventListener('pointerup', onpointerup);

	return () => {
		clearTimeout(minuterie);
		element.removeEventListener('pointermove', onpointermove);
		element.removeEventListener('pointerdown', onpointerdown);
		element.removeEventListener('pointerleave', onpointerleave);
		element.removeEventListener('scroll', onscroll);
		window.removeEventListener('pointerup', onpointerup);
		delete element.dataset.barreVisible;
		delete element.dataset.barreAuBord;
	};
};
