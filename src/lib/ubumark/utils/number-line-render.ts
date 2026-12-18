/**
 * Shared number line rendering utilities.
 *
 * Used by both the static NumberLine.svelte
 * to avoid duplicating layout constants, coordinate mapping, and graduation logic.
 *
 * @module ubumark/utils/number-line-render
 */

import type {
	NumberLineValue,
	NumberLineConfig,
	NumberLineNode,
	NumberLinePoint,
	NumberLineSegment
} from '#lib/ubumark/types/number-line.ts';
import { resolveAuthorColor, type AuthorColor } from '#lib/theme/author-color.ts';
import { evaluateNodeToApproximatedNumber } from '#lib/mathAST/eval/evaluate.ts';
import { toLatex } from '#lib/mathAST/latex-generator.ts';
import { compareNumericNodes } from '#lib/mathAST/eval/compare-numeric.ts';

// =========================================================================
// LAYOUT CONSTANTS
// =========================================================================

export const NL_LAYOUT = {
	MARGIN_LEFT: 40,
	MARGIN_RIGHT: 40,
	SVG_WIDTH: 600,
	LINE_Y: 50,
	MINOR_TICK_HEIGHT: 6,
	MAJOR_TICK_HEIGHT: 12,
	LABEL_Y_OFFSET: 20,
	POINT_RADIUS: 5,
	POINT_Y_OFFSET: -18,
	POINT_LABEL_Y_OFFSET: -30,
	/** Écart (px) entre deux étages de segments qui se chevauchent, au-dessus de l'axe */
	SEGMENT_LEVEL_GAP: 10,
	ARROW_SIZE: 8,
	LINE_WIDTH: 600 - 40 - 40 // SVG_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
} as const;

/*
 * Largeur réelle (téléphone, `docs/archive/wip/reponses-a-placer-progress.md` § 8) :
 * l'écran dessine la droite à la largeur de son conteneur, en px, sans viewBox
 * réduite. Marges, chiffres, points et traits gardent leur taille ; seul
 * l'écart entre graduations se resserre. Sans largeur : `SVG_WIDTH` (PDF, tests).
 */
/** Largeur en dessous de laquelle on ne dessine plus (la ligne resterait sans place) */
export const NL_MIN_WIDTH = 160;
/** Conteneur de référence sur un écran de téléphone (360 px moins les marges de page) */
export const NL_PHONE_WIDTH = 320;
/** En dessous, une graduation est difficile à lire et à viser du doigt */
export const NL_MIN_GRADUATION_GAP = 20;

/** Longueur de la ligne graduée pour une droite dessinée sur `width` px */
function lineWidthFor(width: number): number {
	return width - NL_LAYOUT.MARGIN_LEFT - NL_LAYOUT.MARGIN_RIGHT;
}

// =========================================================================
// VALUE HELPERS
// =========================================================================

export function numVal(v: NumberLineValue): number {
	return evaluateNodeToApproximatedNumber(v.ast);
}

export function valLatex(v: NumberLineValue): string {
	return toLatex(v.ast);
}

// =========================================================================
// COORDINATE MAPPING
// =========================================================================

/**
 * Map a numeric value to a normalized position within a given output width.
 * Used by both SVG rendering and Typst generation.
 */
export function mapValueToRange(
	val: number,
	startNum: number,
	endNum: number,
	outputWidth: number,
	scale: 'linear' | 'log' = 'linear'
): number {
	if (scale === 'log') {
		const logStart = Math.log10(startNum);
		const logEnd = Math.log10(endNum);
		const logVal = Math.log10(val);
		return ((logVal - logStart) / (logEnd - logStart)) * outputWidth;
	}
	return ((val - startNum) / (endNum - startNum)) * outputWidth;
}

/**
 * Map a numeric value to SVG x coordinate.
 * Supports linear and logarithmic scales.
 */
export function valueToX(
	val: number,
	startNum: number,
	endNum: number,
	scale: 'linear' | 'log' = 'linear',
	width: number = NL_LAYOUT.SVG_WIDTH
): number {
	return NL_LAYOUT.MARGIN_LEFT + mapValueToRange(val, startNum, endNum, lineWidthFor(width), scale);
}

/**
 * Map an SVG x coordinate back to a numeric value (linear only).
 */
export function xToValue(
	x: number,
	startNum: number,
	endNum: number,
	width: number = NL_LAYOUT.SVG_WIDTH
): number {
	return startNum + ((x - NL_LAYOUT.MARGIN_LEFT) / lineWidthFor(width)) * (endNum - startNum);
}

/**
 * Snap a value to the nearest graduation step.
 */
export function snapToStep(val: number, startNum: number, stepNum: number): number {
	const steps = Math.round((val - startNum) / stepNum);
	return startNum + steps * stepNum;
}

// =========================================================================
// AUTO LABELS
// =========================================================================

/**
 * Format an auto-generated label for a graduation value.
 * Returns LaTeX string for integers and common fractions, decimal fallback otherwise.
 */
export function formatAutoLabel(val: number): string {
	if (Math.abs(val - Math.round(val)) < 1e-9) {
		return String(Math.round(val));
	}
	for (const denom of [2, 3, 4, 5, 6, 8, 10]) {
		const numer = val * denom;
		if (Math.abs(numer - Math.round(numer)) < 1e-9) {
			return `\\frac{${Math.round(numer)}}{${denom}}`;
		}
	}
	return val.toFixed(2).replace(/\.?0+$/, '');
}

// =========================================================================
// GRADUATIONS
// =========================================================================

export interface Graduation {
	x: number;
	value: number;
	isMajor: boolean;
	label: string | null;
	hidden: boolean;
	lineValue: NumberLineValue | null;
}

/**
 * Compute all graduations for a number line configuration.
 * Pure function — no Svelte reactivity.
 */
export function computeGraduations(
	config: NumberLineConfig,
	width: number = NL_LAYOUT.SVG_WIDTH
): Graduation[] {
	const grads: Graduation[] = [];
	const startNum = numVal(config.start);
	const endNum = numVal(config.end);
	const stepNum = numVal(config.step);
	const { major } = config;
	const hasExplicitLabels = config.labels.length > 0;
	const tolerance = stepNum * 0.001;
	const scale = config.scale ?? 'linear';

	let tickIndex = 0;
	for (let val = startNum; val <= endNum + tolerance; val += stepNum) {
		const isMajor = tickIndex % major === 0;
		const x = valueToX(val, startNum, endNum, scale, width);

		let lineValue: NumberLineValue | null = null;
		let label: string | null = null;
		let hidden = false;

		if (hasExplicitLabels) {
			const matchingLabel = config.labels.find((lv) => Math.abs(numVal(lv) - val) < tolerance);
			if (matchingLabel) {
				lineValue = matchingLabel;
				hidden = config.hidden.some((h) => compareNumericNodes(h.ast, matchingLabel.ast) === 0);
				label = hidden ? '?' : valLatex(matchingLabel);
			}
		} else if (isMajor && config.autoLabels !== false) {
			label = formatAutoLabel(val);
			const matchingHidden = config.hidden.find((hv) => Math.abs(numVal(hv) - val) < tolerance);
			if (matchingHidden) {
				hidden = true;
				label = '?';
			}
		}

		grads.push({ x, value: val, isMajor, label, hidden, lineValue });
		tickIndex++;
	}

	return grads;
}

// =========================================================================
// ÉTIQUETTES TROP SERRÉES (téléphone, écarts E63 et E82)
// =========================================================================

/*
 * Largeurs mesurées à l'écran (encre du `math-field` des étiquettes, Safari, Chrome et Firefox) :
 * un chiffre 8 px, « −6 » 20,5 px. Le reste est estimé à partir de ces deux mesures.
 */
const LABEL_DIGIT_PX = 8;
const LABEL_MINUS_PX = 12.5;
const LABEL_SEPARATOR_PX = 4.5;
const LABEL_THIN_SPACE_PX = 2.7;
/** Une commande LaTeX (`\pi`, `\sqrt`) ou un autre signe */
const LABEL_OTHER_PX = 10;
/** Débord du trait d'une fraction de part et d'autre de son terme le plus large */
const LABEL_FRACTION_PAD_PX = 3;
/** Air entre deux étiquettes voisines, en px */
const LABEL_GAP_PX = 4;

const FRACTION_PATTERN = /\\d?frac\{([^{}]*)\}\{([^{}]*)\}/;

/** Largeur estimée (px) d'une étiquette de graduation écrite en LaTeX, à l'écran */
export function estimateLabelWidth(latex: string): number {
	let rest = latex;
	let width = 0;
	// Fractions : le plus large du numérateur et du dénominateur
	for (let match = FRACTION_PATTERN.exec(rest); match; match = FRACTION_PATTERN.exec(rest)) {
		width +=
			Math.max(estimateLabelWidth(match[1]), estimateLabelWidth(match[2])) + LABEL_FRACTION_PAD_PX;
		rest = rest.replace(match[0], '');
	}
	const thinSpaces = rest.split('\\,').length - 1;
	width += thinSpaces * LABEL_THIN_SPACE_PX;
	rest = rest.replaceAll('\\,', '');
	const commands = rest.match(/\\[a-zA-Z]+/g) ?? [];
	width += commands.length * LABEL_OTHER_PX;
	rest = rest.replace(/\\[a-zA-Z]+/g, '').replace(/[{}\s]/g, '');
	for (const char of rest) {
		if (char >= '0' && char <= '9') width += LABEL_DIGIT_PX;
		else if (char === '-' || char === '−') width += LABEL_MINUS_PX;
		else if (char === '.' || char === ',') width += LABEL_SEPARATOR_PX;
		else width += LABEL_OTHER_PX;
	}
	return width;
}

/**
 * Une étiquette sur combien, pour que deux nombres écrits voisins ne se touchent pas (1 = toutes).
 * La plus large des étiquettes, plus un peu d'air, doit tenir dans le plus petit écart entre deux
 * graduations étiquetées.
 */
export function labelStride(graduations: readonly Graduation[]): number {
	const labeled = graduations.filter((g) => g.label !== null);
	if (labeled.length < 2) return 1;
	let spacing = Infinity;
	for (let i = 1; i < labeled.length; i++) {
		spacing = Math.min(spacing, labeled[i].x - labeled[i - 1].x);
	}
	if (!(spacing > 0)) return 1;
	const needed = Math.max(...labeled.map((g) => estimateLabelWidth(g.label ?? ''))) + LABEL_GAP_PX;
	return Math.max(1, Math.ceil(needed / spacing - 1e-9));
}

/**
 * Écran : les nombres écrits trop serrés pour la largeur ne sont écrits qu'une fois sur deux (ou
 * sur trois…), tous les traits gardés. Le zéro reste écrit s'il l'était, sinon la première
 * étiquette : le dernier nombre de la droite peut donc ne plus être écrit (de 0 à 9 : 0, 2, 4, 6, 8).
 * Un « ? » (nombre caché, la question posée) reste toujours ; un nombre qui le toucherait est retiré.
 * Le rythme est celui du plus petit écart : des `labels:` irréguliers ou une échelle log sont
 * éclaircis partout dès qu'un seul écart est trop serré.
 */
export function thinLabels(graduations: Graduation[]): Graduation[] {
	const stride = labelStride(graduations);
	if (stride === 1) return graduations;
	const labeled = graduations.filter((g) => g.label !== null);
	const zero = labeled.findIndex((g) => Math.abs(g.value) < 1e-9);
	const anchor = zero === -1 ? 0 : zero;
	const hidden = labeled.filter((g) => g.hidden);
	/** Un nombre écrit toucherait-il un « ? » voisin (gardé d'office, hors du rythme) ? */
	const touchesHidden = (g: Graduation) =>
		hidden.some(
			(h) =>
				Math.abs(h.x - g.x) <
				(estimateLabelWidth(g.label ?? '') + estimateLabelWidth(h.label ?? '')) / 2 + LABEL_GAP_PX
		);
	const kept = new Set(
		labeled.filter((g, i) => g.hidden || ((i - anchor) % stride === 0 && !touchesHidden(g)))
	);
	return graduations.map((g) => (g.label === null || kept.has(g) ? g : { ...g, label: null }));
}

// =========================================================================
// ZOOMS (outil n° 54)
// =========================================================================

/** Les points qui tombent sur une droite de `startNum` à `endNum` (un zoom), bouts compris */
export function pointsInside(
	points: NumberLinePoint[],
	startNum: number,
	endNum: number
): NumberLinePoint[] {
	const tolerance = 1e-9 * Math.max(1, Math.abs(endNum - startNum));
	return points.filter((p) => {
		const v = numVal(p.value);
		return v >= startNum - tolerance && v <= endNum + tolerance;
	});
}

/**
 * PDF (l'écran lit ses graduations éclaircies, `thinLabels`) :
 * la graduation de `value` porte-t-elle un nombre écrit ? (un pointillé de zoom qui en part
 * commence sous ce nombre, sinon il le barre)
 */
export function isLabeledAt(config: NumberLineConfig, value: number): boolean {
	const tolerance = numVal(config.step) * 0.001;
	return computeGraduations(config).some(
		(g) => g.label !== null && Math.abs(g.value - value) < tolerance
	);
}

// =========================================================================
// ARROW POSITIONS
// =========================================================================

/**
 * Compute the start/end x positions of the main line, accounting for arrows.
 */
export function computeLineExtents(
	arrows: boolean,
	width: number = NL_LAYOUT.SVG_WIDTH
): { lineStartX: number; lineEndX: number } {
	const { MARGIN_LEFT, ARROW_SIZE } = NL_LAYOUT;
	const offset = arrows ? ARROW_SIZE + 2 : 0;
	return {
		lineStartX: MARGIN_LEFT - offset,
		lineEndX: MARGIN_LEFT + lineWidthFor(width) + offset
	};
}

// =========================================================================
// CROCHETS (extrémités des segments, chantier `docs/archive/wip/demi-droite-progress.md`)
// =========================================================================

/**
 * Sens des becs d'un crochet : +1 vers la droite, −1 vers la gauche.
 * Borne comprise : becs vers l'intérieur du segment ; exclue : vers l'extérieur.
 * `[2, …` → +1, `]2, …` → −1, `…, 5]` → −1, `…, 5[` → +1.
 */
export function bracketDirection(side: 'start' | 'end', open: boolean): 1 | -1 {
	const inward = side === 'start' ? 1 : -1;
	return open ? (-inward as 1 | -1) : inward;
}

/**
 * Étage de chaque segment : 0 = sur l'axe ; un segment qui chevauche un segment
 * déjà posé monte d'un étage (au-dessus de l'axe). Deux intervalles d'une réunion,
 * disjoints, restent tous deux sur l'axe. Bornes infinies = ±Infinity.
 */
export function segmentLevels(segments: NumberLineSegment[]): number[] {
	const placed: { level: number; from: number; to: number }[] = [];
	return segments.map((s) => {
		const from = s.startInfinite ? -Infinity : numVal(s.start);
		const to = s.endInfinite ? Infinity : numVal(s.end);
		let level = 0;
		// Un bout commun ([1, 2] et [2, 3]) compte comme un chevauchement : les crochets se gêneraient
		while (placed.some((p) => p.level === level && from <= p.to && p.from <= to)) level++;
		placed.push({ level, from, to });
		return level;
	});
}

/**
 * Les quatre points d'un crochet en abscisse `x`, ordonnée `y` : bec du haut,
 * coin du haut, coin du bas, bec du bas. `height` = demi-hauteur, `beak` = longueur
 * des becs. Repère quelconque (px à l'écran, cm au PDF).
 */
export function bracketPoints(
	x: number,
	y: number,
	direction: 1 | -1,
	height: number,
	beak: number
): [number, number][] {
	const tip = x + direction * beak;
	return [
		[tip, y - height],
		[x, y - height],
		[x, y + height],
		[tip, y + height]
	];
}

// =========================================================================
// ÉCART ENTRE GRADUATIONS (téléphone)
// =========================================================================

/** Plus petit écart (px) entre deux graduations voisines, droite dessinée sur `width` px */
export function minGraduationGap(config: NumberLineConfig, width: number): number {
	const xs = computeGraduations(config, width).map((g) => g.x);
	let gap = Infinity;
	for (let i = 1; i < xs.length; i++) gap = Math.min(gap, xs[i] - xs[i - 1]);
	return gap;
}

/**
 * Avertissement pour le prof, droite à placer : sur un téléphone, les graduations
 * seraient trop serrées pour être visées du doigt. `null` si elles tiennent.
 * (Une droite d'affichage peut avoir des graduations fines : pas d'avertissement.)
 */
export function phoneGapWarning(config: NumberLineConfig): string | null {
	const gap = minGraduationGap(config, NL_PHONE_WIDTH);
	if (gap >= NL_MIN_GRADUATION_GAP) return null;
	return (
		`sur un téléphone, les graduations ne seraient écartées que de ${Math.floor(gap)} px ` +
		`(moins de ${NL_MIN_GRADUATION_GAP} px) : difficiles à viser du doigt. ` +
		`Moins de graduations, ou une droite plus courte.`
	);
}

// =========================================================================
// COLORS (lot 3 des couleurs thémables)
// =========================================================================

/** Couleur d'un point sans couleur (ou de couleur inconnue) */
export const NL_DEFAULT_POINT_COLOR = 'rouge';
/** Couleur d'un segment sans couleur (ou de couleur inconnue) */
export const NL_DEFAULT_SEGMENT_COLOR = 'bleu';

export interface NumberLineColors {
	points: AuthorColor[];
	segments: AuthorColor[];
	/** Avertissements pour l'auteur, situés (« Point A : … », « Segment 2 : … ») */
	warnings: string[];
}

/**
 * Couleurs des points et segments, communes à l'écran et au PDF : palette
 * nommée (français ou anglais), hex tel quel, sinon le défaut avec un
 * avertissement. Ne lève jamais.
 */
export function resolveNumberLineColors(node: NumberLineNode): NumberLineColors {
	const warnings: string[] = [];
	const points = node.points.map((p) => {
		const color = resolveAuthorColor(p.color, NL_DEFAULT_POINT_COLOR);
		if (color.warning) warnings.push(`Point ${p.label} : ${color.warning}`);
		return color;
	});
	const segments = node.segments.map((s, i) => {
		const color = resolveAuthorColor(s.color, NL_DEFAULT_SEGMENT_COLOR);
		if (color.warning) warnings.push(`Segment ${i + 1} : ${color.warning}`);
		return color;
	});
	return { points, segments, warnings };
}
