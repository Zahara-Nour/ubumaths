/**
 * Deux façons de changer la fenêtre du graphe, calculées sans le DOM :
 * le zoom à deux doigts (`pinchViewport`) et la touche « Ajuster »
 * (`fitToCurves`). Chantier calculatrice, K5 (décision 26) : elles servent à
 * la calculatrice comme à l'atelier, qui partagent le même graphe.
 */

import { clampViewport, createTransformer } from './viewport';
import type { Point, Viewport } from './types';

// =============================================================================
// Types
// =============================================================================

/** Une courbe vue par « Ajuster » : son ordonnée, ou `null` là où elle n'existe pas. */
export type CurveEvaluator = (x: number) => number | null;

// =============================================================================
// Constantes
// =============================================================================

/** En dessous (en pixels), deux doigts sont confondus : pas de rapport d'écart. */
const MIN_FINGER_GAP = 1;

/** Abscisses où « Ajuster » lit chaque courbe (bords compris). */
const FIT_SAMPLES = 401;

/** Part des ordonnées laissée de chaque côté quand une asymptote les étire. */
const FIT_TRIM = 0.02;

/**
 * Au-delà de ce rapport entre toutes les ordonnées et celles qui restent sans
 * les 2 % extrêmes, les extrêmes sont des valeurs près d'un pôle : on les laisse
 * sortir du cadre. En deçà (x² − 40, eˣ), la courbe est montrée en entier.
 */
const FIT_OUTLIER_RATIO = 4;

/** Marge au-dessus et au-dessous de la courbe, en part de la hauteur. */
const FIT_MARGIN = 0.1;

// =============================================================================
// Zoom à deux doigts
// =============================================================================

/**
 * La fenêtre après un geste à deux doigts, depuis celle du début du geste.
 *
 * L'écart entre les doigts fixe le zoom (le même sur les deux axes), et le point
 * du repère qui était sous le milieu des doigts reste sous ce milieu : écarter
 * zoome là où l'on regarde, glisser à deux doigts déplace la vue.
 *
 * @param start - La fenêtre au moment où le second doigt s'est posé
 * @param size - Taille du graphe en pixels
 * @param from - Les deux doigts au début du geste (pixels du graphe)
 * @param to - Les deux doigts maintenant
 */
export function pinchViewport(
	start: Viewport,
	size: { width: number; height: number },
	from: readonly [Point, Point],
	to: readonly [Point, Point]
): Viewport {
	const gapBefore = Math.hypot(from[1].x - from[0].x, from[1].y - from[0].y);
	if (gapBefore < MIN_FINGER_GAP || size.width <= 0 || size.height <= 0) return start;
	// Doigts joints au bout du geste : on garde le zoom le plus fort permis, sans fenêtre vide.
	const gapAfter = Math.max(MIN_FINGER_GAP, Math.hypot(to[1].x - to[0].x, to[1].y - to[0].y));
	const ratio = gapBefore / gapAfter;

	const midBefore = { x: (from[0].x + from[1].x) / 2, y: (from[0].y + from[1].y) / 2 };
	const midAfter = { x: (to[0].x + to[1].x) / 2, y: (to[0].y + to[1].y) / 2 };
	const anchor = createTransformer(start, size.width, size.height).svgToMath(
		midBefore.x,
		midBefore.y
	);

	const width = (start.xMax - start.xMin) * ratio;
	const height = (start.yMax - start.yMin) * ratio;
	const xMin = anchor.x - (midAfter.x / size.width) * width;
	const yMax = anchor.y + (midAfter.y / size.height) * height;

	return clampViewport({ xMin, xMax: xMin + width, yMin: yMax - height, yMax });
}

// =============================================================================
// « Ajuster »
// =============================================================================

/**
 * La fenêtre que propose « Ajuster » : mêmes abscisses, ordonnées choisies pour
 * montrer les courbes (comme ZoomFit d'une calculatrice de lycée). Les valeurs
 * près d'une asymptote verticale sont laissées hors du cadre, sinon elles
 * écraseraient le reste de la courbe en un trait plat.
 *
 * @param viewport - La fenêtre actuelle, dont les abscisses sont gardées
 * @param curves - Les courbes visibles
 * @param points - Les points visibles (nuages, termes de suites), tous montrés
 * @returns La fenêtre, ou `null` si aucune courbe n'a de point dans ces abscisses
 */
export function fitToCurves(
	viewport: Viewport,
	curves: readonly CurveEvaluator[],
	points: readonly Point[] = []
): Viewport | null {
	const range = curvesRange(viewport, curves);
	// Les points (nuages, termes de suites) sont tous montrés : seul un pôle
	// de courbe a des valeurs à laisser hors du cadre.
	let low = range?.low ?? Infinity;
	let high = range?.high ?? -Infinity;
	for (const p of points) {
		if (p.x < viewport.xMin || p.x > viewport.xMax || !Number.isFinite(p.y)) continue;
		low = Math.min(low, p.y);
		high = Math.max(high, p.y);
	}
	if (low > high) return null;

	if (high - low < 1e-9) {
		// Courbe plate : une unité de part et d'autre.
		return clampViewport({
			xMin: viewport.xMin,
			xMax: viewport.xMax,
			yMin: low - 1,
			yMax: high + 1
		});
	}
	const margin = (high - low) * FIT_MARGIN;
	return clampViewport({
		xMin: viewport.xMin,
		xMax: viewport.xMax,
		yMin: low - margin,
		yMax: high + margin
	});
}

/**
 * Les ordonnées à montrer pour les courbes, valeurs d'un pôle écartées ;
 * `null` si aucune n'a de point entre ces abscisses.
 *
 * Prix assumé de l'écrêtage : un pic plus étroit que 4 % de la fenêtre
 * (e^(−x²) entre −100 et 100) passe pour un pôle et sort du cadre.
 */
function curvesRange(
	viewport: Viewport,
	curves: readonly CurveEvaluator[]
): { low: number; high: number } | null {
	const ys: number[] = [];
	const step = (viewport.xMax - viewport.xMin) / (FIT_SAMPLES - 1);
	for (const curve of curves) {
		for (let i = 0; i < FIT_SAMPLES; i++) {
			const y = curve(viewport.xMin + i * step);
			if (y !== null && Number.isFinite(y)) ys.push(y);
		}
	}
	if (ys.length === 0) return null;

	ys.sort((a, b) => a - b);
	const low = ys[0];
	const high = ys.at(-1) ?? low;
	const trimmedLow = ys[Math.floor(FIT_TRIM * (ys.length - 1))];
	const trimmedHigh = ys[Math.ceil((1 - FIT_TRIM) * (ys.length - 1))];
	if (high - low > FIT_OUTLIER_RATIO * (trimmedHigh - trimmedLow)) {
		return { low: trimmedLow, high: trimmedHigh };
	}
	return { low, high };
}
