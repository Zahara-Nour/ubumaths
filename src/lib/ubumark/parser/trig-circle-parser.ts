/**
 * Trigonometric Circle Parser - Parse Trig Circle Blocks
 * =======================================================
 *
 * This module parses markdown trigonometric circle blocks with support for:
 * - Preset angle collections (quarters, sixths, thirds, all, custom)
 * - Custom angle expressions (pi/5, 7*pi/6, etc.)
 * - Trigonometric equations and inequations (cos(x) > 1/2)
 * - Multiple display modes (points, arc, interactive)
 *
 * Syntax:
 * ```trig
 * preset: quarters
 * angles: pi/5, 7*pi/6
 * points: M = 2*pi/3, N = -pi/4
 * equation: cos(x) > 1/2
 * mode: arc
 * display: circle+table
 * projections: true
 * color: blue
 * grid: false
 * axes: true
 * mesures: principales
 * ```
 *
 * Point à placer (une question) : `placer: M = 2*pi/3 ; N = -pi/4`, chaque point
 * sur un cran de π/12 ; `case: N` est posée par le générateur
 * (`docs/archive/wip/cercle-trotteuse-progress.md` § 4).
 * Corrigé imprimé (outil 24) : `solution: oui` avec `placer:` dessine les points justes,
 * en vert, sur le cercle à crans ; ni geste ni case (un tel cercle n'est pas « à placer »).
 *
 * @module ubumark/parser/trig-circle-parser
 */

import type {
	TrigCircleNode,
	TrigCircleConfig,
	TrigAngle,
	TrigEquation,
	TrigSolution,
	TrigArc,
	TrigPreset,
	TrigDisplayMode,
	TrigDisplayType,
	TrigMeasures,
	TrigFunction,
	TrigOperator,
	TrigCircleParseError,
	TrigCircleParseWarning,
	TrigCircleParseResult,
	TrigCircleBlockRange,
	TrigNamedPoint
} from '../types/trig-circle';
import {
	DEFAULT_TRIG_CIRCLE_CONFIG,
	TRIG_MAX_NAMED_POINTS,
	getPresetAngles,
	REMARKABLE_ANGLES
} from '../types/trig-circle';
import { specialBlockEnd } from './unclosed-block';
import { unnestedLine } from './nested-line';
import { MASKED_VALUE } from '../utils/masked-value';
import { stepOfRadians } from '../utils/trig-steps';

/** Les clés du bloc : une ligne qui commence par l'une d'elles n'est jamais du texte (Q66) */
const BLOCK_KEYS = [
	'preset',
	'angles',
	'points',
	'equation',
	'mode',
	'display',
	'color',
	'labels',
	'axes',
	'axisvalues',
	'grid',
	'projections',
	'values',
	'mesures',
	'placer',
	'solution',
	'case'
];

// ============================================================================
// CONSTANTS
// ============================================================================

/**
 * Regex to identify trig circle block start: ```trig
 */
const TRIG_BLOCK_START_REGEX = /^```trig\s*$/;

/**
 * Regex to identify block end: ```
 */
const BLOCK_END_REGEX = /^```\s*$/;

/**
 * Valid preset values
 */
const VALID_PRESETS: TrigPreset[] = ['all', 'quarters', 'sixths', 'thirds', 'custom'];

/**
 * Valid display modes
 */
const VALID_MODES: TrigDisplayMode[] = ['points', 'arc', 'interactive'];

/**
 * Valid display types
 */
const VALID_DISPLAY_TYPES: TrigDisplayType[] = ['circle', 'table', 'circle+table'];

/** Valeurs de `mesures:` */
const VALID_MEASURES: TrigMeasures[] = ['0-2pi', 'principales'];

/** Plus grand dénominateur reconnu pour écrire un angle sous la forme kπ/d */
const MAX_PI_DENOMINATOR = 60;

/**
 * Valid trig functions
 */
const VALID_TRIG_FUNCTIONS: TrigFunction[] = ['cos', 'sin', 'tan'];

/**
 * Valid operators
 */
const VALID_OPERATORS: TrigOperator[] = ['=', '<', '>', '<=', '>='];

/** Clés reconnues, citées dans le message d'une clé inconnue */
const KNOWN_KEYS = [
	'preset',
	'angles',
	'points',
	'equation',
	'mode',
	'display',
	'projections',
	'color',
	'grid',
	'axes',
	'labels',
	'values',
	'mesures',
	'placer',
	'solution'
];

/** Nom de point : une lettre, des chiffres (indice), des primes (`'` ou `′`) */
const POINT_NAME_REGEX = /^([A-Za-z])(\d*)(['′]*)$/;

// ============================================================================
// DETECTION FUNCTIONS
// ============================================================================

/**
 * Check if a line is the start of a trig circle block
 */
export function isTrigCircleBlockStart(line: string): boolean {
	return TRIG_BLOCK_START_REGEX.test(line);
}

/**
 * Check if a line is the end of a code block
 */
export function isBlockEnd(line: string): boolean {
	return BLOCK_END_REGEX.test(line) && !TRIG_BLOCK_START_REGEX.test(line);
}

/**
 * Find all trig circle blocks in a list of lines
 */
export function findTrigCircleBlocks(lines: string[]): TrigCircleBlockRange[] {
	const blocks: TrigCircleBlockRange[] = [];
	let i = 0;

	while (i < lines.length) {
		if (isTrigCircleBlockStart(lines[i])) {
			const startIndex = i;
			// Fermé par un ``` qui ne fait pas lire du texte comme contenu (Q66),
			// sinon jusqu'à la première ligne vide (Q63)
			const { endIndex } = specialBlockEnd(lines, startIndex, isBlockEnd, BLOCK_KEYS);
			blocks.push({ startIndex, endIndex });
			i = endIndex;
		}
		i++;
	}

	return blocks;
}

/** Ligne `placer:` d'un bloc */
const PLACER_LINE_REGEX = /^\s*placer\s*:/i;

/** `solution: oui` : la réponse est dessinée, l'élève n'a rien à faire (pas de case) */
const SOLVED_LINE_REGEX = /^\s*solution\s*:\s*oui\s*$/i;

/**
 * Les cercles à points à placer (`placer:`) d'un énoncé, délimités comme le
 * parseur : corps sans clôtures, fermeture, et `nested` pour un bloc en retrait
 * ou cité (l'élève ne pourrait pas y répondre : sa case n'est pas créée)
 */
export function findTrigCirclesToPlace(markdown: string): {
	startIndex: number;
	body: string[];
	closed: boolean;
	nested: boolean;
}[] {
	const lines = markdown.split('\n');
	const plain = lines.map(unnestedLine);
	const found: { startIndex: number; body: string[]; closed: boolean; nested: boolean }[] = [];
	let i = 0;
	while (i < plain.length) {
		if (isTrigCircleBlockStart(plain[i])) {
			const { endIndex, closed } = specialBlockEnd(plain, i, isBlockEnd, BLOCK_KEYS);
			const body = plain.slice(i + 1, closed ? endIndex : endIndex + 1);
			if (
				body.some((line) => PLACER_LINE_REGEX.test(line)) &&
				!body.some((line) => SOLVED_LINE_REGEX.test(line))
			) {
				found.push({ startIndex: i, body, closed, nested: lines[i] !== plain[i] });
			}
			i = endIndex;
		}
		i++;
	}
	return found;
}

/** L'énoncé a-t-il un cercle trigonométrique à points à placer ? */
export function hasTrigCircleToPlace(markdown: string): boolean {
	return findTrigCirclesToPlace(markdown).length > 0;
}

// ============================================================================
// ANGLE PARSING
// ============================================================================

/**
 * Normalize an angle to [0, 2π) range
 */
export function normalizeAngle(radians: number): number {
	const twoPi = 2 * Math.PI;
	let normalized = radians % twoPi;
	if (normalized < 0) {
		normalized += twoPi;
	}
	// Handle floating point precision issues near 2π
	if (Math.abs(normalized - twoPi) < 1e-10) {
		normalized = 0;
	}
	return normalized;
}

/**
 * Parse an angle expression like "pi/3", "2*pi/3", "7*pi/6", "3pi/4", "90°"
 *
 * Supports formats:
 * - pi/n (π/n)
 * - n*pi/m or npi/m (nπ/m)
 * - n*pi or npi (nπ)
 * - pi (π)
 * - degrees: n° or ndeg (converted to radians)
 * - decimal numbers (interpreted as radians)
 *
 * @param expr - Angle expression string
 * @returns TrigAngle or null if parsing fails
 */
export function parseAngleExpression(expr: string): TrigAngle | null {
	const trimmed = expr.trim().toLowerCase();

	// Replace π with pi for parsing
	const normalized = trimmed.replace(/π/g, 'pi');

	// Pattern: degrees (e.g., "90°", "90deg", "45°")
	const degreesMatch = normalized.match(/^(-?\d+(?:\.\d+)?)\s*(?:°|deg)$/);
	if (degreesMatch) {
		const degrees = parseFloat(degreesMatch[1]);
		const radians = normalizeAngle((degrees * Math.PI) / 180);
		return {
			expression: `${degrees}°`,
			radians,
			latex: `${degrees}^\\circ`
		};
	}

	// Pattern: n*pi/m or npi/m (e.g., "2*pi/3", "7*pi/6", "3pi/4")
	const nPiOverM = normalized.match(/^(-?\d+)\s*\*?\s*pi\s*\/\s*(\d+)$/);
	if (nPiOverM) {
		const n = parseInt(nPiOverM[1], 10);
		const m = parseInt(nPiOverM[2], 10);
		if (m === 0) return null;
		const radians = normalizeAngle((n * Math.PI) / m);
		// Le signe se place devant la fraction : −2π/3, pas (−2π)/3
		const abs = Math.abs(n);
		return {
			expression: `${n}π/${m}`,
			radians,
			latex: `${n < 0 ? '-' : ''}${abs === 1 ? `\\frac{\\pi}{${m}}` : `\\frac{${abs}\\pi}{${m}}`}`
		};
	}

	// Pattern: pi/n or -pi/n (e.g., "pi/3", "-pi/6")
	const piOverN = normalized.match(/^(-?)pi\s*\/\s*(\d+)$/);
	if (piOverN) {
		const sign = piOverN[1];
		const n = parseInt(piOverN[2], 10);
		if (n === 0) return null;
		const radians = normalizeAngle(((sign ? -1 : 1) * Math.PI) / n);
		return {
			expression: `${sign}π/${n}`,
			radians,
			latex: `${sign}\\frac{\\pi}{${n}}`
		};
	}

	// Pattern: n*pi or npi (e.g., "2*pi", "2pi") - must have a digit before pi
	const nPi = normalized.match(/^(-?\d+)\s*\*?\s*pi$/);
	if (nPi) {
		const n = parseInt(nPi[1], 10);
		const radians = normalizeAngle(n * Math.PI);
		return {
			expression: `${n}π`,
			radians,
			latex: n === 1 ? '\\pi' : `${n}\\pi`
		};
	}

	// Pattern: just "pi" or "-pi"
	if (normalized === 'pi' || normalized === '-pi') {
		const sign = normalized.startsWith('-') ? '-' : '';
		return {
			expression: `${sign}π`,
			radians: Math.PI,
			latex: `${sign}\\pi`
		};
	}

	// Pattern: decimal number (radians)
	const decimal = parseFloat(normalized);
	if (!isNaN(decimal)) {
		const radians = normalizeAngle(decimal);
		return {
			expression: trimmed,
			radians,
			latex: trimmed
		};
	}

	return null;
}

/**
 * Parse a comma-separated list of angle expressions
 */
export function parseAngleList(list: string): TrigAngle[] {
	if (!list.trim()) return [];

	const expressions = list.split(',').map((s) => s.trim());
	const angles: TrigAngle[] = [];

	for (const expr of expressions) {
		const angle = parseAngleExpression(expr);
		if (angle) {
			angles.push(angle);
		}
	}

	return angles;
}

// ============================================================================
// EQUATION PARSING
// ============================================================================

/**
 * Known values for cos/sin with their numeric equivalents
 */
const KNOWN_VALUES: Record<string, number> = {
	'0': 0,
	'1': 1,
	'-1': -1,
	'1/2': 0.5,
	'-1/2': -0.5,
	'√2/2': Math.SQRT2 / 2,
	'sqrt(2)/2': Math.SQRT2 / 2,
	'\\frac{\\sqrt{2}}{2}': Math.SQRT2 / 2,
	'-√2/2': -Math.SQRT2 / 2,
	'-sqrt(2)/2': -Math.SQRT2 / 2,
	'-\\frac{\\sqrt{2}}{2}': -Math.SQRT2 / 2,
	'√3/2': Math.sqrt(3) / 2,
	'sqrt(3)/2': Math.sqrt(3) / 2,
	'\\frac{\\sqrt{3}}{2}': Math.sqrt(3) / 2,
	'-√3/2': -Math.sqrt(3) / 2,
	'-sqrt(3)/2': -Math.sqrt(3) / 2,
	'-\\frac{\\sqrt{3}}{2}': -Math.sqrt(3) / 2,
	'√3': Math.sqrt(3),
	'-√3': -Math.sqrt(3),
	'1/√3': 1 / Math.sqrt(3),
	'-1/√3': -1 / Math.sqrt(3)
};

/**
 * Parse a value expression (e.g., "1/2", "√2/2", "-√3/2")
 */
function parseValueExpression(expr: string): { value: string; numeric: number } | null {
	const trimmed = expr.trim();

	// Valeur non remarquable écrite avec une fonction : cos(pi/5), sin(2*pi/7),
	// éventuellement précédée d'UN moins : -sin(4*pi/12) = sin(-4*pi/12)
	const funcMatch = trimmed.match(/^(-\s*)?(cos|sin|tan)\s*\((.+)\)$/i);
	if (funcMatch) {
		const angle = parseAngleExpression(funcMatch[3]);
		if (!angle) return null;
		const fn = funcMatch[2].toLowerCase();
		const magnitude =
			fn === 'cos'
				? Math.cos(angle.radians)
				: fn === 'sin'
					? Math.sin(angle.radians)
					: Math.tan(angle.radians);
		const numeric = funcMatch[1] ? -magnitude : magnitude;
		return { value: trimmed, numeric };
	}

	// Check known values first
	const knownKey = Object.keys(KNOWN_VALUES).find(
		(k) => k.toLowerCase() === trimmed.toLowerCase() || k === trimmed
	);
	if (knownKey) {
		return { value: trimmed, numeric: KNOWN_VALUES[knownKey] };
	}

	// Try to parse as fraction a/b
	const fractionMatch = trimmed.match(/^(-?\d+)\s*\/\s*(\d+)$/);
	if (fractionMatch) {
		const num = parseInt(fractionMatch[1], 10);
		const denom = parseInt(fractionMatch[2], 10);
		if (denom !== 0) {
			return { value: trimmed, numeric: num / denom };
		}
	}

	// Try to parse as decimal
	const decimal = parseFloat(trimmed);
	if (!isNaN(decimal)) {
		return { value: trimmed, numeric: decimal };
	}

	return null;
}

/**
 * Parse a trigonometric equation or inequation
 *
 * Supports formats:
 * - cos(x) = 1/2
 * - sin(x) > √2/2
 * - tan(x) <= 1
 *
 * @param expr - Equation expression string
 * @returns TrigEquation or null if parsing fails
 */
export function parseEquation(expr: string): TrigEquation | null {
	const trimmed = expr.trim();

	// Pattern: func(x) operator value
	// func: cos, sin, tan
	// operator: =, <, >, <=, >=
	const match = trimmed.match(/^(cos|sin|tan)\s*\(\s*x\s*\)\s*(<=|>=|=|<|>)\s*(.+)$/i);
	if (!match) return null;

	const func = match[1].toLowerCase() as TrigFunction;
	const operator = match[2] as TrigOperator;
	const valueStr = match[3].trim();

	if (!VALID_TRIG_FUNCTIONS.includes(func)) return null;
	if (!VALID_OPERATORS.includes(operator)) return null;

	const parsed = parseValueExpression(valueStr);
	if (!parsed) return null;

	return {
		func,
		operator,
		value: parsed.value,
		numericValue: parsed.numeric
	};
}

// ============================================================================
// EQUATION SOLVING
// ============================================================================

/**
 * Solve a trigonometric equation or inequation
 *
 * @param equation - The equation to solve
 * @returns TrigSolution with angles and/or arcs
 */
export function solveEquation(equation: TrigEquation): TrigSolution {
	const { func, operator, numericValue } = equation;

	// Check for no solution cases
	if (func === 'cos' || func === 'sin') {
		if (Math.abs(numericValue) > 1) {
			return {
				type: operator === '=' ? 'equation' : 'inequation',
				angles: [],
				arcs: [],
				noSolution: true,
				allReals: false,
				error: `|${numericValue}| > 1, no solution for ${func}`
			};
		}
	}

	// Handle equations (=)
	if (operator === '=') {
		return solveEquality(func, numericValue);
	}

	// Handle inequations (<, >, <=, >=)
	return solveInequality(func, operator, numericValue);
}

/**
 * Solve cos(x) = k, sin(x) = k, or tan(x) = k
 */
function solveEquality(func: TrigFunction, k: number): TrigSolution {
	const angles: TrigAngle[] = [];

	if (func === 'cos') {
		// cos(x) = k has solutions at x = ±arccos(k)
		const baseAngle = Math.acos(k);
		// Principal solution
		angles.push(createAngleFromRadians(baseAngle));
		// Second solution (if not 0 or π)
		const secondAngle = normalizeAngle(-baseAngle);
		if (Math.abs(secondAngle - baseAngle) > 1e-10 && Math.abs(secondAngle) > 1e-10) {
			angles.push(createAngleFromRadians(secondAngle));
		}
	} else if (func === 'sin') {
		// sin(x) = k has solutions at x = arcsin(k) and x = π - arcsin(k)
		const baseAngle = Math.asin(k);
		angles.push(createAngleFromRadians(normalizeAngle(baseAngle)));
		const secondAngle = normalizeAngle(Math.PI - baseAngle);
		if (Math.abs(secondAngle - normalizeAngle(baseAngle)) > 1e-10) {
			angles.push(createAngleFromRadians(secondAngle));
		}
	} else if (func === 'tan') {
		// tan(x) = k has solution at x = arctan(k) (+ π periodicity)
		const baseAngle = Math.atan(k);
		angles.push(createAngleFromRadians(normalizeAngle(baseAngle)));
		const secondAngle = normalizeAngle(baseAngle + Math.PI);
		angles.push(createAngleFromRadians(secondAngle));
	}

	// Sort angles by radians
	angles.sort((a, b) => a.radians - b.radians);

	return {
		type: 'equation',
		angles,
		arcs: [],
		noSolution: false,
		allReals: false
	};
}

/**
 * Solve cos(x) < k, sin(x) > k, etc.
 */
function solveInequality(func: TrigFunction, operator: TrigOperator, k: number): TrigSolution {
	const arcs: TrigArc[] = [];
	const includeEndpoints = operator === '<=' || operator === '>=';

	if (func === 'cos') {
		const baseAngle = Math.acos(Math.min(1, Math.max(-1, k)));

		if (operator === '>' || operator === '>=') {
			// cos(x) > k: x ∈ (-arccos(k), arccos(k))
			// In [0, 2π): (0, arccos(k)) ∪ (2π - arccos(k), 2π)
			if (k < 1) {
				arcs.push({
					startAngle: normalizeAngle(-baseAngle),
					endAngle: baseAngle,
					includeStart: includeEndpoints,
					includeEnd: includeEndpoints
				});
			}
		} else {
			// cos(x) < k: x ∈ (arccos(k), 2π - arccos(k))
			if (k > -1) {
				arcs.push({
					startAngle: baseAngle,
					endAngle: normalizeAngle(-baseAngle),
					includeStart: includeEndpoints,
					includeEnd: includeEndpoints
				});
			}
		}
	} else if (func === 'sin') {
		const baseAngle = Math.asin(Math.min(1, Math.max(-1, k)));

		if (operator === '>' || operator === '>=') {
			// sin(x) > k: x ∈ (arcsin(k), π - arcsin(k))
			if (k < 1) {
				arcs.push({
					startAngle: normalizeAngle(baseAngle),
					endAngle: normalizeAngle(Math.PI - baseAngle),
					includeStart: includeEndpoints,
					includeEnd: includeEndpoints
				});
			}
		} else {
			// sin(x) < k: x ∈ (π - arcsin(k), 2π + arcsin(k))
			// In [0, 2π): (π - arcsin(k), 2π) ∪ (0, arcsin(k)) if k > 0
			if (k > -1) {
				arcs.push({
					startAngle: normalizeAngle(Math.PI - baseAngle),
					endAngle: normalizeAngle(baseAngle + 2 * Math.PI),
					includeStart: includeEndpoints,
					includeEnd: includeEndpoints
				});
			}
		}
	} else if (func === 'tan') {
		const baseAngle = Math.atan(k);

		if (operator === '>' || operator === '>=') {
			// tan(x) > k: x ∈ (arctan(k), π/2) ∪ (arctan(k) + π, 3π/2)
			arcs.push({
				startAngle: normalizeAngle(baseAngle),
				endAngle: Math.PI / 2,
				includeStart: includeEndpoints,
				includeEnd: false // Asymptote
			});
			arcs.push({
				startAngle: normalizeAngle(baseAngle + Math.PI),
				endAngle: (3 * Math.PI) / 2,
				includeStart: includeEndpoints,
				includeEnd: false // Asymptote
			});
		} else {
			// tan(x) < k: x ∈ (-π/2, arctan(k)) ∪ (π/2, arctan(k) + π)
			arcs.push({
				startAngle: normalizeAngle(-Math.PI / 2),
				endAngle: normalizeAngle(baseAngle),
				includeStart: false, // Asymptote
				includeEnd: includeEndpoints
			});
			arcs.push({
				startAngle: Math.PI / 2,
				endAngle: normalizeAngle(baseAngle + Math.PI),
				includeStart: false, // Asymptote
				includeEnd: includeEndpoints
			});
		}
	}

	return {
		type: 'inequation',
		angles: [],
		arcs,
		noSolution: arcs.length === 0,
		allReals: false
	};
}

/**
 * Create a TrigAngle from a radian value, trying to match remarkable angles
 */
function createAngleFromRadians(radians: number): TrigAngle {
	const normalized = normalizeAngle(radians);

	// Try to match a remarkable angle
	for (const [_key, value] of Object.entries(REMARKABLE_ANGLES)) {
		if (Math.abs(normalized - value.radians) < 1e-10) {
			return {
				expression: value.latex
					.replace(/\\frac\{([^}]+)\}\{([^}]+)\}/g, '$1/$2')
					.replace(/\\pi/g, 'π'),
				radians: normalized,
				latex: value.latex
			};
		}
	}

	// Multiple rationnel de π non remarquable (solution de cos(x) = cos(pi/5)) : 9π/5
	const fraction = piFractionLatex(normalized);
	if (fraction) return { ...fraction, radians: normalized };

	// No match found, return numeric representation
	const degrees = (normalized * 180) / Math.PI;
	return {
		expression: `${degrees.toFixed(2)}°`,
		radians: normalized,
		latex: `${degrees.toFixed(2)}^\\circ`
	};
}

/**
 * Écrit `radians` sous la forme kπ/d (d ≤ MAX_PI_DENOMINATOR), signe devant la
 * fraction comme `parseAngleExpression` : −5π/6. `null` si ce n'est pas un
 * multiple rationnel de π.
 */
function piFractionLatex(radians: number): { expression: string; latex: string } | null {
	const ratio = radians / Math.PI;
	for (let d = 1; d <= MAX_PI_DENOMINATOR; d++) {
		const k = Math.round(ratio * d);
		if (Math.abs(ratio * d - k) > 1e-9) continue;
		if (k === 0) return { expression: '0', latex: '0' };
		const sign = k < 0 ? '-' : '';
		const abs = Math.abs(k);
		const num = abs === 1 ? '\\pi' : `${abs}\\pi`;
		const numText = abs === 1 ? 'π' : `${abs}π`;
		return d === 1
			? { expression: `${sign}${numText}`, latex: `${sign}${num}` }
			: { expression: `${sign}${numText}/${d}`, latex: `${sign}\\frac{${num}}{${d}}` };
	}
	return null;
}

/** Mesure principale, dans ]−π ; π], d'un angle de [0 ; 2π[ */
function principalRadians(radians: number): number {
	const normalized = normalizeAngle(radians);
	return normalized > Math.PI + 1e-10 ? normalized - 2 * Math.PI : normalized;
}

/** Arrondi à 2 décimales, sans zéros inutiles */
function formatDecimal(n: number): string {
	return String(Number(n.toFixed(2)));
}

/**
 * Récrit l'étiquette d'un angle avec sa mesure principale. Les radians (la
 * place du point sur le cercle) ne changent pas. Un angle en degrés reste en
 * degrés ; un réel qui n'est pas un multiple rationnel de π s'écrit en décimal.
 */
export function toPrincipalLabel(angle: TrigAngle): TrigAngle {
	const principal = principalRadians(angle.radians);
	if ((angle.latex ?? '').includes('^\\circ')) {
		const degrees = formatDecimal((principal * 180) / Math.PI);
		return { ...angle, expression: `${degrees}°`, latex: `${degrees}^\\circ` };
	}
	const fraction = piFractionLatex(principal);
	if (fraction) return { ...angle, ...fraction };
	const decimal = formatDecimal(principal);
	return { ...angle, expression: decimal, latex: decimal };
}

// ============================================================================
// CONTENT PARSING
// ============================================================================

/**
 * Parse the content of a trig circle block (without the ``` markers)
 *
 * @param content - Either a string (will be split by newlines) or an array of lines
 */
export function parseTrigCircleContent(content: string | string[]): TrigCircleParseResult {
	const errors: TrigCircleParseError[] = [];
	const warnings: TrigCircleParseWarning[] = [];

	// Normalize input to array of lines
	const lines = typeof content === 'string' ? content.split('\n') : content;

	// Parse configuration
	const config: TrigCircleConfig = { ...DEFAULT_TRIG_CIRCLE_CONFIG };
	let equation: TrigEquation | undefined;
	const points: TrigNamedPoint[] = [];
	/** Points à placer (`placer:`), et ceux dont l'angle est masqué (`M = ?`) */
	const placer: TrigNamedPoint[] = [];
	const masked = new Set<TrigNamedPoint>();
	let placerLine: number | undefined;
	let caseIndex: number | undefined;
	let caseLine = 1;
	/** `solution: oui` : les points de `placer:` dessinés justes (corrigé imprimé) */
	let solutionLine: number | undefined;

	/** Erreur située : « Ligne N : … », comme le bloc ```courbe */
	const fail = (lineNum: number, message: string, line: string) =>
		errors.push({ message: `Ligne ${lineNum} : ${message}`, line: lineNum, content: line });

	for (let i = 0; i < lines.length; i++) {
		const line = lines[i].trim();
		const lineNum = i + 1;

		// Skip empty lines and comments
		if (line === '' || line.startsWith('#')) {
			continue;
		}

		// Parse key: value pairs
		const colonIndex = line.indexOf(':');
		if (colonIndex === -1) {
			fail(lineNum, `ligne illisible « ${line} » (forme attendue : « clé: valeur »)`, line);
			continue;
		}

		const rawKey = line.slice(0, colonIndex).trim();
		const key = rawKey.toLowerCase();
		const value = line.slice(colonIndex + 1).trim();

		switch (key) {
			case 'preset':
				if (VALID_PRESETS.includes(value.toLowerCase() as TrigPreset)) {
					config.preset = value.toLowerCase() as TrigPreset;
				} else {
					fail(
						lineNum,
						`preset inconnu « ${value} » (possibles : ${VALID_PRESETS.join(', ')})`,
						line
					);
				}
				break;

			case 'angles':
				config.customAngles = parseAngleList(value);
				if (config.customAngles.length === 0 && value.trim() !== '') {
					warnings.push({
						message: `Ligne ${lineNum} : aucun angle lisible dans « ${value} »`,
						line: lineNum,
						context: line
					});
				}
				break;

			case 'points':
				parseNamedPoints(value, points, (message) => fail(lineNum, message, line));
				break;

			case 'placer':
				placerLine = lineNum;
				parsePlacerTargets(value, placer, masked, (message) => fail(lineNum, message, line));
				break;

			case 'solution':
				if (value.toLowerCase() !== 'oui') {
					fail(lineNum, `solution « ${value} » : seulement « oui »`, line);
				} else {
					solutionLine = lineNum;
				}
				break;

			case 'case':
				caseLine = lineNum;
				if (!/^\d+$/.test(value)) {
					fail(lineNum, `case « ${value} » : numéro de case entier`, line);
				} else {
					caseIndex = Number(value);
				}
				break;

			case 'equation':
				equation = parseEquation(value) ?? undefined;
				if (!equation) {
					fail(
						lineNum,
						`équation illisible « ${value} » (exemples : cos(x) = 1/2, sin(x) > √2/2)`,
						line
					);
				}
				break;

			case 'mode':
				if (VALID_MODES.includes(value.toLowerCase() as TrigDisplayMode)) {
					config.mode = value.toLowerCase() as TrigDisplayMode;
				} else {
					fail(lineNum, `mode inconnu « ${value} » (possibles : ${VALID_MODES.join(', ')})`, line);
				}
				break;

			case 'display':
				if (VALID_DISPLAY_TYPES.includes(value.toLowerCase() as TrigDisplayType)) {
					config.display = value.toLowerCase() as TrigDisplayType;
				} else {
					fail(
						lineNum,
						`affichage inconnu « ${value} » (possibles : ${VALID_DISPLAY_TYPES.join(', ')})`,
						line
					);
				}
				break;

			case 'mesures':
				if (VALID_MEASURES.includes(value.toLowerCase() as TrigMeasures)) {
					config.measures = value.toLowerCase() as TrigMeasures;
				} else {
					fail(
						lineNum,
						`mesures inconnues « ${value} » (possibles : ${VALID_MEASURES.join(', ')})`,
						line
					);
				}
				break;

			case 'projections':
				config.showProjections = value.toLowerCase() === 'true';
				break;

			case 'color':
				config.color = value;
				break;

			case 'grid':
				config.showGrid = value.toLowerCase() === 'true';
				break;

			case 'axes':
				config.showAxes = value.toLowerCase() !== 'false';
				break;

			case 'labels':
				config.showLabels = value.toLowerCase() !== 'false';
				break;

			case 'values':
			case 'axisvalues':
				config.showAxisValues = value.toLowerCase() !== 'false';
				break;

			default:
				// Une clé inconnue était ignorée en silence : l'auteur ne savait pas
				// pourquoi `noms: M` ne dessinait rien (2026-10-02)
				fail(
					lineNum,
					`clé inconnue « ${rawKey} » (clés possibles : ${KNOWN_KEYS.join(', ')})`,
					line
				);
		}
	}

	if (caseIndex !== undefined && placerLine === undefined) {
		fail(caseLine, 'case: sans objet sans placer:', `case: ${caseIndex}`);
	}
	if (solutionLine !== undefined) {
		const line = lines[solutionLine - 1].trim();
		if (placerLine === undefined) fail(solutionLine, 'solution: oui sans objet sans placer:', line);
		else if (caseIndex !== undefined)
			fail(solutionLine, 'solution: oui ne se combine pas avec case:', line);
		else if (masked.size > 0)
			fail(solutionLine, 'solution: oui avec un angle masqué (M = ?)', line);
	}
	if (placerLine !== undefined && errors.length === 0) {
		const problems = placerProblems(placer, masked, config, equation, points);
		for (const problem of problems) fail(placerLine, problem, lines[placerLine - 1].trim());
	}

	// Validate custom preset requires angles
	if (
		errors.length === 0 &&
		config.preset === 'custom' &&
		config.customAngles.length === 0 &&
		points.length === 0 &&
		!equation
	) {
		errors.push({
			message:
				'Le preset « custom » demande au moins un angle (« angles: »), un point (« points: ») ou une équation (« equation: »)',
			content: 'preset: custom'
		});
	}

	// Bloc en erreur : un nœud quand même, qui porte ses erreurs — le renderer
	// montre le message au prof et un cadre neutre à l'élève (comme ```courbe)
	if (errors.length > 0) {
		return {
			node: {
				type: 'trig-circle',
				config: { ...DEFAULT_TRIG_CIRCLE_CONFIG },
				angles: [],
				points: [],
				errors
			},
			errors,
			warnings
		};
	}

	// Store equation in config
	config.equation = equation;

	// Combine preset angles with custom angles
	const presetAngles = getPresetAngles(config.preset);
	const allAngles = [...presetAngles, ...config.customAngles];

	// Remove duplicates (by radians, with tolerance)
	const uniqueAngles: TrigAngle[] = [];
	for (const angle of allAngles) {
		const exists = uniqueAngles.some((a) => Math.abs(a.radians - angle.radians) < 1e-10);
		if (!exists) {
			uniqueAngles.push(angle);
		}
	}

	// Sort by radians
	uniqueAngles.sort((a, b) => a.radians - b.radians);

	// Solve equation if present
	let solution: TrigSolution | undefined;
	if (equation) {
		solution = solveEquation(equation);
	}

	// Mesures principales : seules les étiquettes changent, pas les radians
	if (config.measures === 'principales') {
		config.customAngles = config.customAngles.map(toPrincipalLabel);
		uniqueAngles.splice(0, uniqueAngles.length, ...uniqueAngles.map(toPrincipalLabel));
		if (solution) solution = { ...solution, angles: solution.angles.map(toPrincipalLabel) };
	}

	const node: TrigCircleNode = {
		type: 'trig-circle',
		config,
		angles: uniqueAngles,
		solution,
		points,
		errors: [],
		...(placerLine !== undefined && { placer }),
		...(caseIndex !== undefined && { caseIndex }),
		...(solutionLine !== undefined && { solved: true as const })
	};

	return { node, errors: [], warnings };
}

/**
 * Ajoute à `points` les points de `M = 2*pi/3, N = -pi/4`. Plusieurs lignes
 * `points:` s'additionnent : le doublon et le plafond portent sur l'ensemble.
 */
function parseNamedPoints(
	value: string,
	points: TrigNamedPoint[],
	fail: (message: string) => void
): void {
	if (value === '') {
		fail('« points: » sans point (exemple : points: M = 2*pi/3, N = -pi/4)');
		return;
	}
	for (const item of value.split(',').map((s) => s.trim())) {
		const eq = item.match(/^(\S+)\s*=\s*(.+)$/);
		if (!eq) {
			fail(`point mal écrit « ${item} » (forme attendue : M = 2*pi/3)`);
			return;
		}
		const name = eq[1];
		const parts = name.match(POINT_NAME_REGEX);
		if (!parts) {
			fail(
				`nom de point invalide « ${name} » (une lettre, éventuellement suivie de chiffres ou de primes : M, A1, M')`
			);
			return;
		}
		const angle = parseAngleExpression(eq[2]);
		if (!angle) {
			fail(`angle illisible « ${eq[2].trim()} » pour le point ${name}`);
			return;
		}
		if (points.some((p) => p.name === name)) {
			fail(`point « ${name} » défini deux fois`);
			return;
		}
		if (points.length >= TRIG_MAX_NAMED_POINTS) {
			fail(`${TRIG_MAX_NAMED_POINTS} points nommés au plus`);
			return;
		}
		points.push({ name, base: parts[1], sub: parts[2], primes: parts[3].length, angle });
	}
}

/**
 * Ajoute à `placer` les points de `M = 2*pi/3 ; N = -pi/4` (séparés par « ; »,
 * comme les autres blocs à placer). `M = ?` : énoncé d'une évaluation notée,
 * l'angle est de remplacement (`masked`), rien à vérifier.
 */
function parsePlacerTargets(
	value: string,
	placer: TrigNamedPoint[],
	masked: Set<TrigNamedPoint>,
	fail: (message: string) => void
): void {
	if (value === '') {
		fail('« placer: » sans point (exemple : placer: M = 2*pi/3 ; N = -pi/4)');
		return;
	}
	for (const item of value.split(';').map((s) => s.trim())) {
		if (item === '') {
			fail(`placer : ${value} — point vide (un « ; » en trop ?)`);
			return;
		}
		const eq = item.match(/^(\S+?)\s*=\s*(.+)$/);
		if (!eq) {
			fail(`placer : « ${item} » — chaque point porte un nom (exemple : placer: M = 2*pi/3)`);
			return;
		}
		const name = eq[1];
		const parts = name.match(POINT_NAME_REGEX);
		if (!parts) {
			fail(
				`nom de point invalide « ${name} » (une lettre, éventuellement suivie de chiffres ou de primes : M, A1, M')`
			);
			return;
		}
		const hidden = eq[2].trim() === MASKED_VALUE;
		const angle: TrigAngle | null = hidden
			? { expression: MASKED_VALUE, radians: 0 }
			: parseAngleExpression(eq[2]);
		if (!angle) {
			fail(`angle illisible « ${eq[2].trim()} » pour le point ${name}`);
			return;
		}
		if (placer.some((p) => p.name === name)) {
			fail(`placer : point « ${name} » nommé deux fois`);
			return;
		}
		if (placer.length >= TRIG_MAX_NAMED_POINTS) {
			fail(`placer : ${TRIG_MAX_NAMED_POINTS} points à placer au plus`);
			return;
		}
		const target = { name, base: parts[1], sub: parts[2], primes: parts[3].length, angle };
		if (hidden) masked.add(target);
		placer.push(target);
	}
}

/** Les quatre repères (0, π/2, π, 3π/2) : toujours étiquetés, ils ne disent pas la réponse */
function isQuarterAngle(radians: number): boolean {
	const step = stepOfRadians(radians);
	return step !== null && step % 6 === 0;
}

/**
 * Ce qui empêche l'élève de placer ces points : un mode sans geste, un angle
 * entre deux crans, un nom pris, ou un cercle qui montre déjà l'angle attendu
 * (`angles:`, un préréglage plus fin que les repères, un point donné)
 */
function placerProblems(
	placer: TrigNamedPoint[],
	masked: Set<TrigNamedPoint>,
	config: TrigCircleConfig,
	equation: TrigEquation | undefined,
	points: TrigNamedPoint[]
): string[] {
	if (config.mode === 'interactive') return ['placer: ne se combine pas avec mode: interactive'];
	if (equation) return ['placer: ne se combine pas avec equation:'];
	if (config.display !== 'circle') {
		return [`placer: ne se combine pas avec display: ${config.display}`];
	}
	const same = (a: number, b: number) =>
		stepOfRadians(a) !== null && stepOfRadians(a) === stepOfRadians(b);
	const problems: string[] = [];
	for (const target of placer) {
		const { name, angle } = target;
		if (points.some((p) => p.name === name)) {
			problems.push(`${name} est déjà un point donné (points:) ; choisis un autre nom`);
			continue;
		}
		if (masked.has(target)) continue;
		if (stepOfRadians(angle.radians) === null) {
			problems.push(
				`placer : ${name} = ${angle.expression} — un point à placer tombe sur un multiple de π/12 (π/6, π/4, π/3…)`
			);
			continue;
		}
		const shownBy = points.some((p) => same(p.angle.radians, angle.radians))
			? 'points:'
			: isQuarterAngle(angle.radians)
				? null
				: config.customAngles.some((a) => same(a.radians, angle.radians))
					? 'angles:'
					: getPresetAngles(config.preset).some((a) => same(a.radians, angle.radians))
						? `preset: ${config.preset}`
						: null;
		if (shownBy !== null) {
			problems.push(
				`l’angle de ${name} est déjà sur le cercle (${shownBy}) : la réponse serait écrite ; retire-le`
			);
		}
	}
	return problems;
}

// ============================================================================
// BLOCK PARSING
// ============================================================================

/**
 * Parse a trig circle block from lines array with start/end indices
 */
export function parseTrigCircle(
	lines: string[],
	startIndex: number,
	endIndex: number
): TrigCircleParseResult {
	const contentLines = lines.slice(startIndex + 1, endIndex);
	const result = parseTrigCircleContent(contentLines);
	// Conserver le texte d'origine : c'est lui, et non la structure, que
	// l'éditeur riche sait réafficher (cf. number-line-parser).
	if (result.node) result.node.source = contentLines.join('\n');
	return result;
}
