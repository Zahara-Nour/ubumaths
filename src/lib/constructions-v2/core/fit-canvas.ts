/**
 * Taille de la toile du lecteur dans la largeur disponible.
 *
 * Sur un écran plus étroit que la toile (iPhone : 800 px ne tiennent pas), la
 * toile prend la largeur disponible et l'échelle baisse d'autant : même
 * fenêtre mathématique, figure entière, noms et traits à leur taille. Le ratio
 * est arrondi au centième vers le bas : la toile ne dépasse jamais, et il ne
 * change pas à chaque pixel de redimensionnement (il remonte la toile). Calcul
 * en entiers (0,57 × 100 ≠ 57 en flottants) ; plancher à 0,1 pour qu'une
 * largeur de quelques pixels (mise en page en cours) ne donne pas une échelle
 * nulle.
 */

import { PIXELS_PER_UNIT } from '../constants';

const MIN_RATIO = 0.1;

export interface CanvasFit {
	/** Rapport à la taille pleine (1 = toile entière, pas de réduction). */
	ratio: number;
	width: number;
	height: number;
	/** Échelle de départ de la toile (pixels par unité). */
	pixelsPerUnit: number;
}

/**
 * `available` : largeur mesurée ; 0 = pas encore mesurée (avant le montage,
 * ou jsdom) → taille pleine.
 */
export function fitCanvas(available: number, width: number, height: number): CanvasFit {
	const ratio =
		available > 0 && available < width
			? Math.max(MIN_RATIO, Math.floor((available * 100) / width) / 100)
			: 1;
	return {
		ratio,
		width: Math.round(width * ratio),
		height: Math.round(height * ratio),
		pixelsPerUnit: PIXELS_PER_UNIT * ratio
	};
}
