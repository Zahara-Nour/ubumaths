/**
 * Bloc ```courbe — forme du cadre
 * ===============================
 *
 * Par défaut, la fenêtre de l'auteur remplit un cadre 4:3 (repère anisotrope).
 * Avec `repere: orthonormé`, c'est le cadre qui prend la forme de la fenêtre :
 * une unité a la même longueur sur les deux axes. Une seule fonction pour
 * l'écran, les gestes, la place des noms et le PDF.
 *
 * @module ubumark/utils/courbe-frame
 */

import type { CourbeSpec } from '../types/courbe';

/** Ce qui décide de la forme du cadre */
export type CourbeFrameSpec = Pick<CourbeSpec, 'window' | 'orthonormal'>;

const DEFAULT_ASPECT_RATIO = 3 / 4;

/** Rapport hauteur / largeur extrême d'une fenêtre orthonormée (comme ```figure) */
export const COURBE_MAX_ASPECT = 4;

/**
 * Cadre de largeur `size` (px ou cm). Orthonormé, il tient dans un carré de ce
 * côté : une fenêtre plus haute que large donne un cadre moins large, jamais
 * une figure plus haute que `size`.
 */
export function fitCourbeFrame(
	size: number,
	spec: CourbeFrameSpec
): { width: number; height: number } {
	if (!spec.orthonormal) return { width: size, height: size * DEFAULT_ASPECT_RATIO };
	const w = spec.window;
	const ratio = (w.yMax - w.yMin) / (w.xMax - w.xMin);
	return ratio > 1 ? { width: size / ratio, height: size } : { width: size, height: size * ratio };
}

/** Pourquoi cette fenêtre ne peut pas être orthonormée ; null si elle le peut */
export function orthonormalProblem(w: CourbeSpec['window']): string | null {
	const ratio = (w.yMax - w.yMin) / (w.xMax - w.xMin);
	// Tolérance : 0,3 / 1,2 vaut 0,25 à l'arrondi machine près
	const max = COURBE_MAX_ASPECT * (1 + 1e-9);
	if (ratio <= max && ratio >= 1 / max) return null;
	return `fenêtre trop allongée pour un repère orthonormé (un côté fait plus de ${COURBE_MAX_ASPECT} fois l'autre) : rapprocher les étendues de x et de y`;
}
