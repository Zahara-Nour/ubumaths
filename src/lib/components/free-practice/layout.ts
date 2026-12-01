/**
 * Travail libre : placement de la roue des branches et du nuage des notions
 * ========================================================================
 *
 * Calculs purs, en coordonnées du `viewBox` (le SVG s'étire ensuite à la
 * largeur de l'écran). Mesures de la prod au 2026-11-30 : 13 branches au plus
 * pour un niveau (2de), 8 notions au plus par branche, des noms de notion
 * jusqu'à 34 caractères.
 */

// ============================================================================
// TYPES
// ============================================================================

export interface WheelSlice {
	/** Chemin SVG de la part (couronne entre `inner` et `outer`) */
	path: string;
	/** Centre de l'étiquette */
	labelX: number;
	labelY: number;
	/** Rotation de l'étiquette (degrés) : 0 si elle tient à l'horizontale */
	labelRotation: number;
	/** Pastille « vu en classe » : près du bord extérieur, au milieu de la part */
	dotX: number;
	dotY: number;
}

export interface Bubble<T> {
	item: T;
	x: number;
	y: number;
	r: number;
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Au-delà, les étiquettes de la roue suivent le rayon (elles ne tiennent plus à plat) */
export const MAX_FLAT_LABELS = 8;

/** Écart entre deux bulles, et entre une bulle et le bord */
const BUBBLE_GAP = 6;

/** Rétrécissement du nuage quand une bulle ne trouve pas sa place */
const SHRINK = 0.92;

// Distance de la pastille « vu en classe » au bord extérieur de la roue
const DOT_INSET = 14;
// Écart de la pastille à l'axe de la part (fraction de la part) quand l'étiquette suit le rayon
const DOT_SHIFT = 0.32;

// ============================================================================
// FUNCTIONS
// ============================================================================

const point = (cx: number, cy: number, r: number, a: number) =>
	`${round(cx + r * Math.cos(a))},${round(cy + r * Math.sin(a))}`;

function round(value: number): number {
	return Math.round(value * 100) / 100;
}

/**
 * Parts égales d'une couronne de centre (`size`/2, `size`/2), la première en
 * haut, dans le sens des aiguilles d'une montre ; un petit jour entre deux.
 */
export function wheelSlices(count: number, size: number, inner: number, outer: number) {
	const c = size / 2;
	const gap = count > 1 ? 0.02 : 0;
	const step = (2 * Math.PI) / count;
	return Array.from({ length: count }, (_, i): WheelSlice => {
		const a0 = i * step - Math.PI / 2 + gap;
		// Une seule part : le cercle entier (deux demi-arcs, un arc de 360° ne se dessine pas)
		const a1 = count === 1 ? a0 + Math.PI : (i + 1) * step - Math.PI / 2 - gap;
		const large = a1 - a0 > Math.PI ? 1 : 0;
		const path =
			count === 1
				? `M${point(c, c, outer, a0)}A${outer},${outer} 0 1 1 ${point(c, c, outer, a0 + Math.PI)}` +
					`A${outer},${outer} 0 1 1 ${point(c, c, outer, a0)}` +
					`M${point(c, c, inner, a0)}A${inner},${inner} 0 1 0 ${point(c, c, inner, a0 + Math.PI)}` +
					`A${inner},${inner} 0 1 0 ${point(c, c, inner, a0)}Z`
				: `M${point(c, c, inner, a0)}L${point(c, c, outer, a0)}` +
					`A${outer},${outer} 0 ${large} 1 ${point(c, c, outer, a1)}` +
					`L${point(c, c, inner, a1)}A${inner},${inner} 0 ${large} 0 ${point(c, c, inner, a0)}Z`;
		const mid = count === 1 ? -Math.PI / 2 : (a0 + a1) / 2;
		const labelRadius = (inner + outer) / 2;
		const dotRadius = outer - DOT_INSET;
		const rotated = count > MAX_FLAT_LABELS;
		// Étiquette le long du rayon : la pastille s'écarte de l'axe pour ne pas la toucher
		const dotAngle = rotated ? mid + (a1 - a0) * DOT_SHIFT : mid;
		return {
			path,
			labelX: round(c + labelRadius * Math.cos(mid)),
			labelY: round(c + labelRadius * Math.sin(mid)),
			labelRotation: rotated ? radialRotation(mid) : 0,
			dotX: round(c + dotRadius * Math.cos(dotAngle)),
			dotY: round(c + dotRadius * Math.sin(dotAngle))
		};
	});
}

/** Étiquette le long du rayon, jamais la tête en bas (côté gauche : retournée) */
function radialRotation(angle: number): number {
	let degrees = (angle * 180) / Math.PI;
	degrees = ((degrees % 360) + 360) % 360;
	if (degrees > 90 && degrees <= 270) return round(degrees - 180);
	return round(degrees > 270 ? degrees - 360 : degrees);
}

/**
 * Coupe un intitulé en lignes de `maxChars` caractères au plus, aux espaces
 * (« Entiers : numération » se coupe après les deux-points). Un mot plus long
 * que la ligne reste entier.
 */
export function wrapLabel(text: string, maxChars: number): string[] {
	const lines: string[] = [];
	let current = '';
	for (const word of text.split(/\s+/).filter(Boolean)) {
		const candidate = current ? `${current} ${word}` : word;
		if (current && candidate.length > maxChars) {
			lines.push(current);
			current = word;
		} else {
			current = candidate;
		}
	}
	if (current) lines.push(current);
	return lines;
}

/**
 * Nuage de bulles : la plus lourde au centre, les autres en spirale autour,
 * sans chevauchement ni débordement du cadre `width` × `height`. Rayon d'une
 * bulle selon la racine de son poids, jamais sous `minRadius` (une notion
 * d'une seule question reste touchable au doigt) ; si une bulle ne trouve pas
 * sa place, tout le nuage rétrécit et recommence.
 */
export function packBubbles<T>(
	items: readonly T[],
	weight: (item: T) => number,
	width: number,
	height: number,
	minRadius: number,
	// Rang (le plus petit au centre) avant le poids : « vu en classe » en tête
	rank: (item: T) => number = () => 0
): Bubble<T>[] {
	if (items.length === 0) return [];
	const sorted = [...items].sort((a, b) => rank(a) - rank(b) || weight(b) - weight(a));
	const sizes = sorted.map((item) => Math.sqrt(Math.max(0, weight(item))) + 1.2);
	// Échelle de départ : les bulles couvrent environ la moitié du cadre
	const sumSquares = sizes.reduce((sum, s) => sum + s * s, 0);
	let scale = Math.sqrt((width * height * 0.5) / Math.PI / sumSquares);

	for (let attempt = 0; attempt < 40; attempt++) {
		const maxRadius = Math.min(width, height) / 2 - BUBBLE_GAP;
		const radii = sizes.map((s) => Math.min(maxRadius, Math.max(minRadius, s * scale)));
		const placed = placeSpiral(radii, width, height);
		if (placed) return placed.map((p, i) => ({ item: sorted[i], ...p }));
		scale *= SHRINK;
		// Plus rien à gagner : toutes les bulles sont au rayon minimal
		if (radii.every((r) => r === minRadius) && attempt > 0) minRadius *= SHRINK;
	}
	// Ne devrait pas arriver (8 notions au plus par branche) : une colonne de bulles
	const r = Math.min(minRadius, height / (2 * sorted.length));
	return sorted.map((item, i) => ({ item, x: width / 2, y: r + i * 2 * r, r }));
}

/** Place chaque rayon sur une spirale autour du centre ; `null` si l'un ne tient pas */
function placeSpiral(
	radii: number[],
	width: number,
	height: number
): { x: number; y: number; r: number }[] | null {
	const placed: { x: number; y: number; r: number }[] = [];
	// Cadre plus haut que large : la spirale s'étire en hauteur
	const stretch = height / width;
	for (const r of radii) {
		let found: { x: number; y: number } | null = null;
		for (let k = 0, angle = 0, dist = 0; k < 6000; k++, angle += 0.3, dist += 0.25) {
			const x = width / 2 + dist * Math.cos(angle);
			const y = height / 2 + dist * Math.sin(angle) * stretch;
			const inside =
				x - r >= BUBBLE_GAP &&
				x + r <= width - BUBBLE_GAP &&
				y - r >= BUBBLE_GAP &&
				y + r <= height - BUBBLE_GAP;
			if (inside && placed.every((p) => Math.hypot(p.x - x, p.y - y) >= p.r + r + BUBBLE_GAP)) {
				found = { x, y };
				break;
			}
		}
		if (!found) return null;
		placed.push({ x: round(found.x), y: round(found.y), r: round(r) });
	}
	return placed;
}
