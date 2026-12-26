/**
 * Plein écran du navigateur pour les séries (chantier `panier-test-ux`, décision 3)
 * ================================================================================
 *
 * « Niveau 1 » : la page entière (`document.documentElement`) en plein écran.
 * Le navigateur ne l'accorde qu'à un geste de l'utilisateur : à appeler DANS le
 * clic qui lance la série (« Commencer » du panier, « C'est parti ! »), avant
 * tout `await`. Un lien ouvert directement n'y entre donc pas tout seul.
 *
 * iPhone : l'API n'existe pas pour une page (Safari d'iOS) → rien, le calque
 * de la page de test (« niveau 2 », sans en-tête ni menu) suffit.
 *
 * « En classe » a son propre plein écran (diaporama, réglage « Plein écran au
 * lancement ») : ne pas l'appeler pour cette forme.
 */

/** Entre en plein écran si le navigateur le permet et qu'on n'y est pas ; refus ignoré */
export function enterBrowserFullscreen(): void {
	if (typeof document === 'undefined') return;
	const root = document.documentElement;
	if (!document.fullscreenEnabled || document.fullscreenElement || !root.requestFullscreen) return;
	root.requestFullscreen().catch(() => {
		// Refus (pas de geste, réglage du navigateur) : la série continue sans
	});
}

/**
 * Sort du plein écran de la PAGE (celui d'`enterBrowserFullscreen`) ; un autre
 * élément en plein écran (diaporama d'« En classe ») n'est pas touché
 */
export function exitBrowserFullscreen(): void {
	if (typeof document === 'undefined') return;
	if (document.fullscreenElement !== document.documentElement || !document.exitFullscreen) return;
	document.exitFullscreen().catch(() => {});
}
