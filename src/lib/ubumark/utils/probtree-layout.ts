/**
 * Place d'une probabilité sur une branche de l'arbre pondéré, à l'écran
 * =====================================================================
 *
 * Une probabilité longue (0,0001, 0,999999) était traversée par sa branche : longueur
 * de branche et écart au trait étaient fixes (V416). Le PDF fait le même calcul, mais
 * en Typst, avec la vraie largeur des textes (`probability-tree-typst.ts`).
 *
 * @module ubumark/utils/probtree-layout
 */

/** Longueur horizontale d'une branche aux probabilités courtes (px) */
export const MIN_BRANCH_LENGTH = 80;
/** Écart d'une probabilité courte à son trait (px) */
export const MIN_PROB_OFFSET = 14;

// Mesures à l'écran (MathLive, 0,9em) : un chiffre ≈ 7,2 px, une virgule ≈ 4 px
const DIGIT_WIDTH = 7.2;
const SEPARATOR_WIDTH = 4;
const HALF_HEIGHT = 5;
const AIR = 2;

/**
 * Largeur estimée d'une probabilité écrite (px). Une fraction LaTeX compte pour la plus
 * longue de ses deux lignes, une commande pour un caractère.
 */
export function estimateProbabilityWidth(text: string): number {
	const visible = text
		.replace(/\$/g, '')
		.replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, (_match, top: string, bottom: string) =>
			top.length > bottom.length ? top : bottom
		)
		.replace(/\\[a-zA-Z]+/g, 'X')
		.replace(/[{}\\\s]/g, '');
	const separators = (visible.match(/[.,]/g) ?? []).length;
	return (visible.length - separators) * DIGIT_WIDTH + separators * SEPARATOR_WIDTH;
}

/** Longueur commune des branches : deux fois la probabilité la plus large, 80 px au moins. */
export function branchLengthFor(probabilities: string[]): number {
	return Math.max(MIN_BRANCH_LENGTH, ...probabilities.map((p) => 2 * estimateProbabilityWidth(p)));
}

/**
 * Écart perpendiculaire entre le trait et le centre de la probabilité : sur une branche
 * pentue, un texte large descend vers le trait et doit s'en éloigner davantage.
 */
export function probabilityOffset(probability: string, dx: number, dy: number): number {
	const length = Math.hypot(dx, dy);
	if (length === 0) return MIN_PROB_OFFSET;
	const halfWidth = estimateProbabilityWidth(probability) / 2;
	const needed = (halfWidth * Math.abs(dy) + HALF_HEIGHT * Math.abs(dx)) / length + AIR;
	return Math.max(MIN_PROB_OFFSET, needed);
}
