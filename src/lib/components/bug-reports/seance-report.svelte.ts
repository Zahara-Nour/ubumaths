/**
 * « Signaler un problème » dans la ligne « Quitter » d'une révision (E123)
 * ========================================================================
 *
 * Au téléphone, le bouton fixe en bas à droite couvrait « Voir la correction ».
 * `BugReportFAB` (layout du tableau de bord) publie ici de quoi ouvrir le dialogue ;
 * l'en-tête de la séance montre le bouton (`BugReportSeanceButton`) et le dit ici :
 * le bouton fixe s'efface tant que l'en-tête le remplace.
 */

// Variables
export const seanceReport = $state<{
	/** `null` : bouton désactivé par l'admin, ou page hors du tableau de bord */
	open: (() => void) | null;
	/** Nombre d'en-têtes qui montrent le bouton (deux un instant, d'une page à l'autre) */
	headers: number;
}>({ open: null, headers: 0 });
