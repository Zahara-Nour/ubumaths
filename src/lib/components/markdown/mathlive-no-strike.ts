/**
 * Feuille de style adoptée par le shadow DOM d'un `<math-field>` : retire le trait
 * dont MathLive barre une case jugée « incorrect » (`svgOverlay` de la case, couleur
 * `--incorrect-color`). La réponse fausse reste lisible, colorée et encadrée.
 */

// Variables
let sheet: CSSStyleSheet | null | undefined;

// Functions
/** Une seule feuille, partagée par tous les champs ; `null` hors navigateur */
export function noStrikeSheet(): CSSStyleSheet | null {
	if (sheet !== undefined) return sheet;
	if (typeof CSSStyleSheet === 'undefined') {
		sheet = null;
		return null;
	}
	const created = new CSSStyleSheet();
	created.replaceSync('.ML__prompt-atom line { display: none; }');
	sheet = created;
	return created;
}
