/**
 * « Un souci ? » : ce que partagent le bouton et son panneau
 * =========================================================
 *
 * Le bouton vit dans la barre du haut ; là où cette barre est couverte (une séance), il est
 * dans la ligne « Quitter », et celui de la barre s'efface : jamais deux à l'écran. Le
 * panneau, lui, est unique, posé par le layout racine.
 */

// Variables
export const problemReport = $state<{
	/** Panneau ouvert */
	open: boolean;
	/** Nombre de boutons posés dans la page (deux un instant, d'une page à l'autre) */
	inPage: number;
}>({ open: false, inPage: 0 });
