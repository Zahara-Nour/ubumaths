/**
 * Cadre arrondi mesuré : la partie du LaTeX
 * =========================================
 *
 * La partie à encadrer est marquée `\class{cadre-mesure}{…}`, avec une cale de
 * chaque côté pour la marge horizontale ; aucun trait dans le LaTeX. Le cadre
 * est mesuré et dessiné à l'écran par `measuredFrames`
 * (`#lib/components/markdown/measured-frame.ts`), que `MathInline` pose sur
 * chaque formule qui porte ce marqueur. Pur.
 */

// Constantes
/** Classe du marqueur MathLive (`\class{…}`) de la partie encadrée */
export const MEASURED_FRAME_CLASS = 'cadre-mesure';

/** Marge du cadre autour des caractères, en px (`px` : un décimal deviendrait `0{,}5` en fr) */
export const MEASURED_FRAME_PAD_X = 5;
export const MEASURED_FRAME_PAD_Y = 3;

/** Cale de chaque côté de la partie : la place de la marge horizontale, plus le trait */
const SIDE_SPACE = String.raw`\hspace{${MEASURED_FRAME_PAD_X + 1}px}`;

// Fonctions
/** LaTeX d'une partie à encadrer */
export function framedLatex(body: string): string {
	return String.raw`\class{${MEASURED_FRAME_CLASS}}{${SIDE_SPACE}${body}${SIDE_SPACE}}`;
}

/** Le LaTeX porte-t-il une partie à encadrer ? */
export function hasMeasuredFrame(latex: string): boolean {
	return latex.includes(String.raw`\class{${MEASURED_FRAME_CLASS}}`);
}
