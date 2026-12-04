/**
 * Placement des étiquettes d'asymptotes.
 *
 * Extrait du composant pour être testable. Le défaut qui a motivé cette
 * extraction — **aucune étiquette visible dans le viewport par défaut** —
 * échappait à la fois aux tests et à la vérification à l'œil, parce que les
 * cadrages que j'avais choisis pour vérifier étaient justement ceux où
 * l'ancrage tombait dans le cadre.
 *
 * @module grapheur/asymptote-labels
 */

import type { CoordinateTransformer } from '#lib/geometry-core/viewport/index.ts';
import type { FunctionAnalysis, ObliqueAsymptote } from './types';
import { labelBoxCenterY, labelBoxHeight, labelBoxSpan } from './label-box';

// =============================================================================
// Constants
// =============================================================================

/** Marge entre l'étiquette et le bord du cadre, en pixels. */
const LABEL_MARGIN = 8;

/** Hauteur d'une bande d'empilement, en pixels. */
const LABEL_STACK = 22;

/** Écart minimal entre deux boîtes voisines, en pixels. */
const LABEL_GAP = 4;

/** Nombre de positions testées le long d'une branche pour y poser l'étiquette. */
const ANCHOR_PROBES = 24;

/**
 * Au-delà de ce nombre d'étiquettes dans la fenêtre, les pointillés restent
 * seuls : seule l'asymptote survolée montre la sienne (V178, tranché par David
 * le 2026-12-02 — tan x sur [−10 ; 10] en posait six, qui couvraient la courbe).
 */
export const LABEL_LIMIT = 3;

/** Distance, en pixels, sous laquelle le pointeur survole une asymptote. */
const HOVER_RADIUS = 12;

// =============================================================================
// Types
// =============================================================================

export interface AsymptoteLabel {
	readonly x: number;
	readonly y: number;
	readonly text: string;
	readonly latex: string;
	/** La courbe dont vient l'asymptote, pour lui emprunter sa couleur. */
	readonly functionId: string;
}

interface CanvasSize {
	readonly width: number;
	readonly height: number;
}

interface PlacementOptions {
	/** Nombre d'étiquettes au-delà duquel on n'en montre aucune au repos. */
	readonly limit?: number;
	/** Le pointeur, en coordonnées SVG ; `null` hors du repère. */
	readonly cursor?: { readonly x: number; readonly y: number } | null;
}

/** Une étiquette à poser, avec la distance du pointeur à son asymptote. */
interface Candidate {
	readonly anchorX: number;
	readonly anchorY: number;
	readonly latex: string;
	readonly functionId: string;
	/** Distance en pixels du point SVG à l'asymptote (∞ hors de sa branche). */
	readonly distanceTo: (point: { x: number; y: number }) => number;
}

// =============================================================================
// Functions
// =============================================================================

/**
 * Bornes en abscisse SVG du tracé d'une asymptote, selon sa direction.
 *
 * Une asymptote qui n'existe que d'un côté ne doit être ni tracée ni étiquetée
 * de l'autre : arctan a `y = π/2` en +∞ et `y = -π/2` en -∞, et les afficher
 * toutes deux sur toute la largeur montre deux droites dont chacune est fausse
 * sur la moitié du repère.
 */
export function branchBounds(
	direction: 'left' | 'right' | 'both',
	transformer: CoordinateTransformer,
	width: number
): [number, number] {
	if (direction === 'both') return [0, width];
	const origin = transformer.mathToSvg(0, 0).x;
	const cut = Math.min(Math.max(origin, 0), width);
	return direction === 'right' ? [cut, width] : [0, cut];
}

/**
 * Point d'accroche d'une étiquette sur une asymptote non horizontale.
 *
 * ⚠️ On BALAIE la branche au lieu de viser une fraction fixe de sa longueur.
 * Un ancrage figé aux deux tiers tombait hors cadre pour toutes les asymptotes
 * courbes du viewport par défaut — `y = x²` y sort du cadre dès x = 3,2 — et
 * la fonctionnalité échouait précisément sur les cas pour lesquels elle avait
 * été écrite.
 */
function anchorOnBranch(
	coefficients: readonly number[],
	direction: 'left' | 'right' | 'both',
	transformer: CoordinateTransformer,
	size: CanvasSize
): { x: number; y: number } | null {
	const [from, to] = branchBounds(direction, transformer, size.width);
	if (to - from < 1) return null;

	const valueAt = (x: number): number =>
		coefficients.reduce((sum, coefficient, k) => sum + coefficient * x ** k, 0);

	// On part du milieu et on s'écarte : au bord, l'étiquette est à l'étroit ;
	// au milieu exact, elle se pose souvent sur la courbe, qui y est collée à
	// son asymptote.
	for (let step = 0; step <= ANCHOR_PROBES; step++) {
		const offset = (step / ANCHOR_PROBES) * 0.45;
		for (const position of [0.5 + offset, 0.5 - offset]) {
			const svgX = from + (to - from) * position;
			if (svgX < from || svgX > to) continue;

			const mathX = transformer.svgToMath(svgX, 0).x;
			const svgY = transformer.mathToSvg(0, valueAt(mathX)).y;
			if (svgY < LABEL_STACK || svgY > size.height - LABEL_MARGIN) continue;

			return { x: svgX, y: svgY - LABEL_MARGIN };
		}
	}
	return null;
}

/** Macros affichées en un seul signe : les limites symboliques écrivent e et π ainsi. */
const SINGLE_GLYPHS: Readonly<Record<string, string>> = {
	exponentialE: 'e',
	imaginaryI: 'i',
	pi: 'π',
	infty: '∞',
	sqrt: '√',
	approx: '≈'
};

/**
 * Version lisible d'un libellé LaTeX, pour la mesure de la boîte.
 *
 * ⚠️ `GraphLabel` déduit la largeur du fond de `content.text.length * 7` alors
 * qu'il AFFICHE `content.latex`. Passer le LaTeX brut aux deux fait compter
 * `\dfrac{1}{3}` pour 13 caractères au lieu des 3 qu'il occupe : un rectangle
 * sombre de 217 px derrière une formule de 70, et la bascule à gauche qui se
 * déclenche 100 px trop tôt.
 */
export function plainTextOf(latex: string): string {
	return latex
		.replace(/\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}/g, '$1/$2')
		.replace(/\\(left|right|,|;|!)/g, '')
		.replace(/\\([a-zA-Z]+)/g, (_, name: string) => SINGLE_GLYPHS[name] ?? name)
		.replace(/[{}]/g, '')
		.replace(/\s+/g, ' ')
		.trim();
}

/** Écart toléré pour reconnaître une constante dans une valeur calculée */
const CONSTANT_TOLERANCE = 1e-6;

/** Dénominateurs des multiples de π reconnus (les pôles de tan, de 1/sin…) */
const PI_DENOMINATORS = [1, 2, 3, 4, 6];

function nearly(value: number, target: number): boolean {
	return Math.abs(value - target) <= CONSTANT_TOLERANCE * Math.max(1, Math.abs(target));
}

function gcd(a: number, b: number): number {
	return b === 0 ? a : gcd(b, a % b);
}

/**
 * Une valeur d'étiquette en LaTeX, écrite comme en classe : `e`, `\frac{\pi}{2}`,
 * un entier, sinon 4 chiffres significatifs avec la virgule décimale (`2{,}5`).
 * Écart du lot 9 de verifs-auto (2026-10-26) : `x=2.718` pour x = e.
 */
export function valueLatex(value: number): string {
	if (nearly(value, Math.E)) return 'e';
	if (nearly(value, -Math.E)) return '-e';
	for (const denominator of PI_DENOMINATORS) {
		const numerator = Math.round((value * denominator) / Math.PI);
		if (numerator === 0 || !nearly(value, (numerator * Math.PI) / denominator)) continue;
		const divisor = gcd(Math.abs(numerator), denominator);
		const [top, bottom] = [numerator / divisor, denominator / divisor];
		const sign = top < 0 ? '-' : '';
		const times = Math.abs(top) === 1 ? '\\pi' : `${Math.abs(top)}\\pi`;
		return bottom === 1 ? `${sign}${times}` : `${sign}\\frac{${times}}{${bottom}}`;
	}
	return String(Number(value.toPrecision(4))).replace('.', '{,}');
}

/** Un coefficient entier s'écrit sans décimale : `3`, pas `3.00`. */
function formatCoefficient(value: number): string {
	return Number.isInteger(value) ? String(value) : String(Number(value.toPrecision(3)));
}

/**
 * Part en deçà de laquelle un coefficient est tenu pour nul dans le libellé.
 *
 * ⚠️ RELATIVE au plus grand coefficient, et non absolue. L'estimation numérique
 * rend `-1,4e-5` là où la valeur est zéro : affiché tel quel, l'élève lit
 * `y = x² − 0,000014`. Le chantier symbolique donnera le zéro exact ; en
 * attendant, on ne montre pas le bruit.
 */
const LABEL_RELATIVE_EPSILON = 1e-4;

/** Forme LaTeX d'un polynôme, du plus haut degré au plus bas. */
export function polynomialLatex(coefficients: readonly number[]): string {
	const terms: string[] = [];
	const scale = Math.max(...coefficients.map((c) => Math.abs(c)), 1);
	const negligible = LABEL_RELATIVE_EPSILON * scale;

	for (let degree = coefficients.length - 1; degree >= 0; degree--) {
		const coefficient = coefficients[degree];
		if (Math.abs(coefficient) < negligible) continue;

		const power = degree === 0 ? '' : degree === 1 ? 'x' : `x^{${degree}}`;
		const unit = degree > 0 && Math.abs(Math.abs(coefficient) - 1) < negligible;
		const magnitude = unit ? '' : formatCoefficient(Math.abs(coefficient));
		const sign = coefficient < 0 ? '-' : terms.length === 0 ? '' : '+';
		terms.push(`${sign}${magnitude}${power}`);
	}

	return `y = ${terms.join('') || '0'}`;
}

/**
 * Étiquettes à poser, pour une ou plusieurs analyses.
 *
 * L'anti-chevauchement est **partagé entre les analyses** : deux courbes qui
 * ont la même asymptote — `1/x` et `2/x`, toutes deux `y = 0` — posaient sinon
 * deux boîtes exactement au même endroit.
 */
export function placeAsymptoteLabels(
	analyses: FunctionAnalysis | readonly FunctionAnalysis[],
	transformer: CoordinateTransformer,
	size: CanvasSize,
	options: PlacementOptions = {}
): AsymptoteLabel[] {
	const { limit = LABEL_LIMIT, cursor = null } = options;
	const list = Array.isArray(analyses) ? analyses : [analyses as FunctionAnalysis];
	const placed: AsymptoteLabel[] = [];
	/** Les boîtes AFFICHÉES des étiquettes posées (`GraphLabel`, bascule comprise) */
	const boxes: { left: number; right: number; top: number; bottom: number }[] = [];

	/**
	 * Pose une étiquette en évitant celles déjà posées.
	 *
	 * Deux boîtes ne se gênent que si elles partagent une bande horizontale ET
	 * se recouvrent en abscisse : une ordonnée d'ancrage constante faisait
	 * descendre en escalier les six pôles de tan(x), pourtant répartis sur
	 * toute la largeur. L'abscisse est celle de la boîte affichée, retournée à
	 * gauche près du bord droit (E6) ; la hauteur, celle d'une fraction s'il y
	 * en a une.
	 */
	const place = (
		anchorX: number,
		anchorY: number,
		text: string,
		latex: string,
		functionId: string
	): void => {
		const { left, right } = labelBoxSpan(anchorX, text, size.width);
		const height = labelBoxHeight(latex);
		// Le rectangle affiché pour une ordonnée d'ancrage : `GraphLabel` pose la
		// boîte au-dessus du point, ou dessous près du bord haut
		const verticalSpan = (anchor: number) => {
			const center = labelBoxCenterY(anchor, height, size.height);
			return { top: center - height / 2, bottom: center + height / 2 };
		};
		let y = anchorY;

		for (let attempt = 0; attempt < 12; attempt++) {
			const { top, bottom } = verticalSpan(y);
			const collides = boxes.some(
				(other) =>
					top < other.bottom + LABEL_GAP &&
					other.top < bottom + LABEL_GAP &&
					left < other.right + LABEL_GAP &&
					other.left < right + LABEL_GAP
			);
			if (!collides) break;
			y += LABEL_STACK;
		}

		// Rester dans le cadre : `GraphLabel` replaque sinon la boîte lui-même,
		// ce qui défait l'empilement calculé ici.
		const bounded = Math.min(Math.max(y, LABEL_STACK), size.height - LABEL_MARGIN);
		placed.push({ x: anchorX, y: bounded, text, latex, functionId });
		boxes.push({ left, right, ...verticalSpan(bounded) });
	};

	const candidates: Candidate[] = [];
	const polynomialAt = (coefficients: readonly number[], svgX: number): number => {
		const mathX = transformer.svgToMath(svgX, 0).x;
		const value = coefficients.reduce((sum, coefficient, k) => sum + coefficient * mathX ** k, 0);
		return transformer.mathToSvg(0, value).y;
	};
	/** Distance verticale à une branche, infinie hors de ses bornes. */
	const branchDistance =
		(bounds: [number, number], svgYAt: (svgX: number) => number) =>
		(point: { x: number; y: number }): number =>
			point.x < bounds[0] || point.x > bounds[1] ? Infinity : Math.abs(point.y - svgYAt(point.x));

	for (const analysis of list) {
		const { functionId } = analysis;

		for (const asymptote of analysis.verticalAsymptotes) {
			const svgX = transformer.mathToSvg(asymptote.x, 0).x;
			if (svgX < 0 || svgX > size.width) continue;
			// Idem pour l'abscisse : une valeur négligeable devant la largeur du
			// cadre est un zéro, pas `x = -4,441e-17`.
			const span = Math.abs(transformer.svgToMath(size.width, 0).x - transformer.svgToMath(0, 0).x);
			const rounded = Math.abs(asymptote.x) < LABEL_RELATIVE_EPSILON * span ? 0 : asymptote.x;
			candidates.push({
				anchorX: svgX + LABEL_MARGIN,
				anchorY: LABEL_STACK + LABEL_MARGIN,
				// L'écriture du registre quand elle est exacte (`x = \\dfrac{\\pi}{2}`, C10b-4)
				latex: asymptote.exactLatex ?? `x = ${valueLatex(rounded)}`,
				functionId,
				distanceTo: (point) => Math.abs(point.x - svgX)
			});
		}

		for (const asymptote of analysis.horizontalAsymptotes) {
			const svgY = transformer.mathToSvg(0, asymptote.y).y;
			if (svgY < 0 || svgY > size.height) continue;
			const bounds = branchBounds(asymptote.direction, transformer, size.width);
			if (bounds[1] - bounds[0] < 1) continue;
			const height = Math.abs(
				transformer.svgToMath(0, 0).y - transformer.svgToMath(0, size.height).y
			);
			const level = Math.abs(asymptote.y) < LABEL_RELATIVE_EPSILON * height ? 0 : asymptote.y;
			candidates.push({
				anchorX: bounds[0] + LABEL_MARGIN,
				anchorY: svgY - LABEL_MARGIN,
				latex: asymptote.exactLatex ?? `y = ${valueLatex(level)}`,
				functionId,
				distanceTo: branchDistance(bounds, () => svgY)
			});
		}

		const curved = [
			...analysis.obliqueAsymptotes.map((asymptote: ObliqueAsymptote) => ({
				coefficients: [asymptote.b, asymptote.m],
				direction: asymptote.direction,
				exactLatex: asymptote.exactLatex
			})),
			...analysis.polynomialAsymptotes
		];
		for (const { coefficients, direction, exactLatex } of curved) {
			const anchor = anchorOnBranch(coefficients, direction, transformer, size);
			if (anchor === null) continue;
			const bounds = branchBounds(direction, transformer, size.width);
			candidates.push({
				anchorX: anchor.x,
				anchorY: anchor.y,
				latex: exactLatex ?? polynomialLatex(coefficients),
				functionId,
				distanceTo: branchDistance(bounds, (svgX) => polynomialAt(coefficients, svgX))
			});
		}
	}

	// Trop d'étiquettes : aucune au repos, celle de l'asymptote la plus proche
	// du pointeur quand il en survole une.
	let shown = candidates;
	if (candidates.length > limit) {
		const nearest = cursor
			? candidates
					.map((candidate) => ({ candidate, distance: candidate.distanceTo(cursor) }))
					.filter(({ distance }) => distance <= HOVER_RADIUS)
					.sort((a, b) => a.distance - b.distance)[0]
			: undefined;
		shown = nearest ? [nearest.candidate] : [];
	}

	for (const candidate of shown) {
		place(
			candidate.anchorX,
			candidate.anchorY,
			plainTextOf(candidate.latex),
			candidate.latex,
			candidate.functionId
		);
	}

	return placed;
}
