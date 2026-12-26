/**
 * Variation Table Typst Generator - Convert variation tables to vartable
 * =======================================================================
 *
 * Generates Typst code using the vartable package for sign and variation tables.
 *
 * Features:
 * - Sign rows with markers (zero, asymptote, forbidden, discontinuity)
 * - Variation rows with positions and limits
 * - Math expressions converted from LaTeX to Typst
 * - Error comments for invalid input
 *
 * @module ubumark/generators/variation-table-typst
 */

import type {
	VariationTableNode,
	SignRow,
	VariationRow,
	VariationValue,
	DomainPoint,
	LimitSide
} from '../types/variation-table';
import { convertLatexToTypstMath, markDisplayFractions } from './typst-generator';
import { variationRowForDisplay, withImplicitEndpoints } from '../parser/variation-table-parser';
import { toLocaleDecimal } from '#lib/utils/french-math.ts';

// ============================================================================
// CONFIGURATION
// ============================================================================

interface VariationTableTypstOptions {
	/** Extra styling or configuration (reserved for future use) */
	extraOptions?: string;
	/** Langue du document : `en` garde le point décimal, sinon virgule (défaut : fr) */
	language?: string;
	/**
	 * Cellules cachées (`?` dans le bloc) : `blank` les laisse vides (énoncé, défaut),
	 * `filled` dessine leur valeur comme un tableau sans `?` (corrigé). Sans effet
	 * sur un tableau sans `?`.
	 */
	hiddenCells?: 'blank' | 'filled';
}

/** Case vide dessinée à la place d'une valeur de x ou d'un signe caché (garde la largeur) */
const BLANK_CELL = 'box(width: 1.4em, height: 1.1em, stroke: 0.4pt)';

/** Options de `tabvar` qui ne dessinent aucune flèche (énoncé à flèche cachée) */
const HIDDEN_ARROWS_OPTIONS = '    arrow-style: (stroke: none),\n    arrow-mark: (end: none),\n';

/** Cellules de lignes de signes à laisser vides : par indice de ligne, les clés cachées */
type BlankSignCells = Map<number, Set<string>>;

/** Fond blanc sous le « 0 » (équation bloc) que vartable dessine sur le trait d'une racine */
const ZERO_ON_BAR_SHOW_RULE =
	'#show math.equation.where(block: true): it => if it.body == [0] { box(fill: white, inset: (y: 2pt), it) } else { it }';

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

/**
 * Format an array of elements as a Typst tuple
 *
 * CRITICAL - Typst single-element tuple syntax:
 * In Typst, `(x)` is just parentheses around `x`, NOT a tuple with one element.
 * To create a single-element tuple, you MUST add a trailing comma: `(x,)`.
 *
 * This is a common source of bugs when generating Typst code:
 * - `(foo)` = parentheses = just `foo`
 * - `(foo,)` = tuple with one element = `(foo,)`
 *
 * Without the trailing comma, code like `tuple.at(0)` or `tuple.last()` will
 * operate on `foo` directly instead of on a tuple, causing type errors.
 *
 * @param elements - Array of stringified elements
 * @returns Properly formatted Typst tuple with trailing comma for single elements
 *
 * @example
 * formatTypstTuple(['$-$'])  // Returns "($-$,)" - note the trailing comma!
 * formatTypstTuple(['$+$', '$-$'])  // Returns "($+$, $-$)"
 */
function formatTypstTuple(elements: string[]): string {
	if (elements.length === 0) {
		return '()';
	}
	if (elements.length === 1) {
		// CRITICAL: Trailing comma required for single-element tuples in Typst!
		return `(${elements[0]},)`;
	}
	return `(${elements.join(', ')})`;
}

// ============================================================================
// MAIN GENERATOR FUNCTION
// ============================================================================

/**
 * Generate Typst code for a variation table using vartable package
 *
 * @param node - Variation table AST node
 * @param options - Generator options
 * @returns Typst code string
 *
 * @example
 * ```typescript
 * const typst = generateVariationTableTypst(variationNode);
 * // Returns:
 * // #import "@preview/vartable:0.2.3": tabvar
 * //
 * // #tabvar(
 * //   variable: $x$,
 * //   domain: ($-infinity$, $-1$, $0$, $1$, $+infinity$),
 * //   label: ($f'(x)$, $f(x)$),
 * //   contents: (
 * //     ($+$, ("0", $-$), ("0", $+$), ("0", $-$)),
 * //     ((bottom, $-infinity$), (top, $3$), (bottom, $0$), (top, $2$), (bottom, $-infinity$))
 * //   )
 * // )
 * ```
 */
export function generateVariationTableTypst(
	node: VariationTableNode,
	options: VariationTableTypstOptions = {}
): string {
	const language = options.language ?? 'fr';
	// Validate input
	if (node.rows.length === 0) {
		return '// Error: Variation table has no rows';
	}

	if (node.domain.length === 0) {
		return '// Error: Variation table has no domain points';
	}

	try {
		const importStatement = '#import "@preview/vartable:0.2.1": tabvar\n\n';
		const variable = formatVariable(node.variable);
		const blank = (options.hiddenCells ?? 'blank') === 'blank';
		const domain = generateDomain(node.domain, language, blank);
		const labels = generateLabels(node.rows, language);
		const content = generateContent(node, language, blankSignCells(node, blank), blank);
		// Flèche cachée à l'énoncé : vartable 0.2.1 n'en omet pas une seule (il tracerait
		// une flèche horizontale entre les deux valeurs centrées, lue « constante ») ;
		// aucune flèche du tableau n'est dessinée (choix de David, 2026-11-08)
		const hidesArrows = blank && (node.cases ?? []).some((cell) => cell.kind === 'fleche');

		// Wrap in a scaled block to fit column width
		// Text enlarged then scaled down = readable text but reduced padding
		// `reflow: true` (Typst ≥ 0.12) : la mise en page suit la taille réduite ;
		// sans lui, scale() garde la hauteur d'origine → grand blanc sous le tableau.
		// Règle `show` : vartable pose `$ 0 $` sur le trait des racines sans fond, le trait
		// barre alors le chiffre (« ø ») ; un fond blanc interrompt le trait sous le 0.
		// Échelle AJUSTÉE : 55 % au plus, moins si le tableau dépasserait la colonne
		// (`layout` donne la largeur disponible, `measure` celle du tableau). Une échelle
		// fixe coupait la droite d'un tableau large (5 abscisses et une double barre).
		return `${importStatement}#block(width: 100%, breakable: false)[
#set text(size: 1.6em)
${ZERO_ON_BAR_SHOW_RULE}
#layout(size => {
  let table = tabvar(
${hidesArrows ? HIDDEN_ARROWS_OPTIONS : ''}    variable: ${variable},
    domain: ${domain},
    label: ${labels},
    contents: (
${content}
    )
  )
  let natural = measure(table).width
  let k = calc.min(0.55, size.width / natural) * 100%
  scale(x: k, y: k, origin: top + left, reflow: true, table)
})
]`;
	} catch (error) {
		return `// Error: ${error instanceof Error ? error.message : 'Failed to generate variation table'}`;
	}
}

// ============================================================================
// VARIABLE FORMATTING
// ============================================================================

/**
 * Format variable for Typst
 *
 * @param variable - Variable name
 * @returns Formatted variable wrapped in $...$
 */
function formatVariable(variable: string): string {
	const converted = convertLatexToTypstMath(variable);
	return `$${converted}$`;
}

// ============================================================================
// DOMAIN GENERATION
// ============================================================================

/**
 * Generate the domain array for tabvar
 *
 * Format: ($point1$, $point2$, ...)
 *
 * @param domain - Array of domain points
 * @param language - Langue du document (séparateur décimal)
 * @returns Domain tuple string
 *
 * @example
 * "($-infinity$, $0$, $2$, $+infinity$)"
 */
function generateDomain(domain: DomainPoint[], language: string, blank = false): string {
	const points = domain.map((point) => {
		// Valeur cachée : case vide à l'énoncé ; un jeton `??n` n'a jamais de valeur à dessiner
		if (point.hidden && (blank || point.expression.startsWith('??'))) return BLANK_CELL;
		const expr = formatMathExpression(point.expression, language);
		// Note: vartable doesn't have built-in open bound notation like LaTeX ]a[
		// Open bounds would need to be handled via styling if supported
		return `$${expr}$`;
	});

	return formatTypstTuple(points);
}

/**
 * Format a math expression for Typst
 *
 * Converts LaTeX expressions to Typst math syntax
 *
 * @param expr - Math expression (may be LaTeX)
 * @param language - Langue du document (séparateur décimal)
 * @returns Typst math expression
 */
function formatMathExpression(expr: string, language: string): string {
	// Strip $...$ delimiters if present - in variation tables everything is math,
	// so users may write $e^{-1/4}$ but the generator already wraps in $...$
	let cleaned = expr.trim();
	if (cleaned.startsWith('$') && cleaned.endsWith('$') && cleaned.length > 1) {
		cleaned = cleaned.slice(1, -1);
	}

	// Handle infinity special cases
	if (cleaned === '-inf' || cleaned === '-∞') {
		return '-infinity';
	}
	if (cleaned === '+inf' || cleaned === 'inf' || cleaned === '∞') {
		return '+infinity';
	}

	// Nombres selon la langue du document, puis conversion en Typst
	return convertLatexToTypstMath(toLocaleDecimal(cleaned, language));
}

// ============================================================================
// LABELS GENERATION
// ============================================================================

/**
 * Generate labels array for tabvar
 *
 * Format: (([label1], "s"), ([label2], "v"), ...)
 * where "s" is for sign rows and "v" is for variation rows
 * Labels use content blocks [...] with embedded math
 *
 * @param rows - Table rows
 * @param language - Langue du document (séparateur décimal)
 * @returns Labels tuple string
 *
 * @example
 * "([$f'(x)$], \"s\"), ([$f(x)$], \"v\"))"
 */
function generateLabels(rows: (SignRow | VariationRow)[], language: string): string {
	const labels = rows.map((row) => {
		// Strip $...$ delimiters if present - labels are already wrapped in $...$
		let label = row.label.trim();
		if (label.startsWith('$') && label.endsWith('$') && label.length > 1) {
			label = label.slice(1, -1);
		}
		// Étiquette en `\dfrac` : taille normale, comme dans le texte (V409)
		const converted = convertLatexToTypstMath(
			markDisplayFractions(toLocaleDecimal(label, language))
		);
		const rowType = row.type === 'sign' ? 's' : 'v';
		// Use content blocks [...] for labels, with embedded math
		// vartable 0.2.1 format: ([label], "type") - no height parameter in this version
		return `([$${converted}$], "${rowType}")`;
	});

	return formatTypstTuple(labels);
}

/**
 * Cellules de lignes de signes cachées à laisser vides (énoncé) ; vide si `filled`
 * ou si le tableau n'a aucun `?`.
 */
function blankSignCells(node: VariationTableNode, blank: boolean): BlankSignCells {
	const result: BlankSignCells = new Map();
	if (!blank) return result;
	for (const cell of node.cases ?? []) {
		if (cell.row === 'domain') continue;
		const keys = result.get(cell.row) ?? new Set<string>();
		keys.add(cell.key);
		result.set(cell.row, keys);
	}
	return result;
}

// ============================================================================
// CONTENT GENERATION
// ============================================================================

/**
 * Generate content array for tabvar
 *
 * Each row becomes a tuple in the content array.
 *
 * IMPORTANT - Typst single-element tuple syntax:
 * In Typst, `(x)` is just parentheses around `x`, NOT a tuple with one element.
 * To create a single-element tuple, you MUST add a trailing comma: `(x,)`.
 *
 * Without the trailing comma, vartable receives `x` directly instead of a tuple
 * containing `x`, which causes "type alignment has no method `last`" errors
 * when vartable tries to iterate over the contents.
 *
 * Example:
 * - `((top, $0$))` = parentheses around a tuple = just `(top, $0$)` (WRONG)
 * - `((top, $0$),)` = tuple containing one tuple = correct single-row contents
 *
 * @param node - Variation table node
 * @param language - Langue du document (séparateur décimal)
 * @returns Content rows indented and formatted
 */
function generateContent(
	node: VariationTableNode,
	language: string,
	blankCells: BlankSignCells,
	blank = false
): string {
	const lines: string[] = [];

	for (let i = 0; i < node.rows.length; i++) {
		const row = node.rows[i];
		const isLast = i === node.rows.length - 1;

		// IMPORTANT: For single-element tuples in Typst, we MUST add a trailing comma.
		// Without it, `(row)` is just parentheses, not a tuple containing `row`.
		// This causes vartable to fail with "type alignment has no method `last`".
		const needsComma = node.rows.length === 1 || !isLast;

		if (row.type === 'sign') {
			const line = generateSignRow(row, node.domain, blankCells.get(i) ?? new Set());
			lines.push(`    ${line}${needsComma ? ',' : ''}`);
		} else {
			// Ligne sans case : la sortie d'un tableau sans `?` (revue #2456)
			const line =
				blank && blankCells.has(i)
					? generateHiddenVariationRow(node, i, language, blankCells.get(i) ?? new Set())
					: generateVariationRow(row, node.domain, language);
			lines.push(`    ${line}${needsComma ? ',' : ''}`);
		}
	}

	return lines.join('\n');
}

// ============================================================================
// SIGN ROW GENERATION
// ============================================================================

/**
 * Generate a sign row for vartable
 *
 * Vartable uses interval-based format: n-1 elements for n domain points.
 * Each element represents an interval.
 * If there's a marker at the START of an interval, it's combined as a tuple.
 *
 * Format: ($+$, ("0", $-$), ...) or ($+$, $-$, ...)
 *
 * @param row - Sign row
 * @param domain - Domain points
 * @returns Sign row tuple with n-1 elements
 *
 * @example
 * Domain: [-inf, 0, +inf] with sign +, zero at 0, sign -
 * Output: "($+$, (\"z\", $-$))"
 */
function generateSignRow(
	row: SignRow,
	domain: DomainPoint[],
	blankKeys: Set<string> = new Set()
): string {
	const values: string[] = [];

	// n-1 elements for n domain points (interval-based)
	for (let i = 0; i < domain.length - 1; i++) {
		const startPoint = domain[i].expression;
		const endPoint = domain[i + 1].expression;

		// Get the sign for this interval
		const intervalKey = `${startPoint},${endPoint}`;
		const intervalValue = row.values.get(intervalKey);

		// Get marker at this domain point (if any)
		// For i=0: vartable draws "||" at the left border when the first element starts with "||"
		// For i>0: marker is combined with the following sign as a tuple (marker, sign)
		let marker: string | null = null;
		const markerValue = row.values.get(startPoint);
		// Marque cachée à l'énoncé : ni trait ni « 0 », la colonne reste
		if (markerValue && markerValue.type === 'marker' && !blankKeys.has(startPoint)) {
			marker = convertSignMarkerToTypst(markerValue.marker);
		}
		// Borne de gauche : vartable 0.2.1 n'y dessine que "||" (un « 0 » est ignoré)
		if (i === 0 && marker !== '"||"') marker = null;

		// Format the element
		let signStr = '""';
		if (blankKeys.has(intervalKey)) {
			signStr = BLANK_CELL;
		} else if (intervalValue) {
			if (intervalValue.type === 'sign') {
				signStr = `$${intervalValue.value}$`;
			} else {
				// Interval itself is a marker (e.g., hatched region)
				signStr = convertSignMarkerToTypst(intervalValue.marker);
			}
		}

		if (marker) {
			// Combine marker with sign as tuple: (marker, sign)
			values.push(`(${marker}, ${signStr})`);
		} else {
			values.push(signStr);
		}
	}

	// Check for trailing marker at the LAST domain point (separate element)
	// vartable handles "||" at the end by drawing a bar at the boundary.
	// Seule "||" est permise en borne de droite : un « 0 » final fait planter la
	// compilation de vartable 0.2.1 (division par zéro). Le zéro en borne reste
	// affiché à l'écran ; au PDF, la borne n'a pas de marque.
	const lastPoint = domain[domain.length - 1].expression;
	const trailingValue = row.values.get(lastPoint);
	if (trailingValue && trailingValue.type === 'marker' && !blankKeys.has(lastPoint)) {
		const trailing = convertSignMarkerToTypst(trailingValue.marker);
		if (trailing === '"||"') values.push(trailing);
	}

	return formatTypstTuple(values);
}

/**
 * Convert a sign marker to Typst representation
 *
 * @param marker - Marker type
 * @returns Typst string for the marker
 */
function convertSignMarkerToTypst(marker: string): string {
	switch (marker) {
		case 'zero':
			// vartable 0.2.1 : seul "0" dessine le trait AVEC le « 0 » exigé par l'usage
			// français ; tout autre marqueur (dont "z") donne un trait nu.
			return '"0"';
		case 'asymptote':
			return '"||"';
		case 'forbidden':
			return '"||"'; // Use same as asymptote - vartable may support hatching
		case 'discontinuity':
			return '"||"'; // Use asymptote notation for discontinuity
		default:
			return '""';
	}
}

// ============================================================================
// VARIATION ROW GENERATION
// ============================================================================

/**
 * Generate a variation row for vartable
 *
 * Vartable uses a point-based model where each element describes
 * the value at that domain point (n elements for n domain points).
 *
 * Each point element is a tuple:
 * - Normal: (position, $value$)
 * - Asymptote with limits: (leftPos, rightPos, "||", $leftValue$, $rightValue$)
 *
 * @param row - Variation row
 * @param domain - Domain points
 * @param language - Langue du document (séparateur décimal)
 * @returns Variation row tuple with n elements
 *
 * @example
 * // Domain: (-inf, 0, +inf) with values: -inf->bottom, 0->top, +inf->bottom
 * // Generates: ((bottom, $-infinity$), (top, $0$), (bottom, $-infinity$))
 */
function generateVariationRow(row: VariationRow, domain: DomainPoint[], language: string): string {
	const elements: string[] = [];
	// Bornes sans valeur (tableau de 1re) : une colonne vide `()` en bout de ligne fait planter vartable
	const filled = withImplicitEndpoints(row, domain);

	// Generate one element per domain point (n elements for n domain points)
	for (let i = 0; i < domain.length; i++) {
		const point = domain[i].expression;
		const value = filled.values.get(point);

		// Format the element for this domain point
		const formatted = formatPointVariation(value, language);
		elements.push(formatted);
	}

	return formatTypstTuple(elements);
}

/**
 * Ligne `variation:` de l'énoncé (cellules cachées vides) : la ligne telle que l'élève
 * la voit (`variationRowForDisplay` : valeurs qui encadrent une flèche cachée au
 * milieu), chaque valeur cachée en case vide à sa hauteur. Une colonne sans valeur en
 * bout de ligne (borne implicite voisine d'une flèche cachée) reçoit une valeur vide
 * au milieu : `()` en bout de ligne fait planter vartable.
 */
function generateHiddenVariationRow(
	node: VariationTableNode,
	rowIndex: number,
	language: string,
	blankKeys: Set<string>
): string {
	const shown = variationRowForDisplay(node, rowIndex);
	const last = node.domain.length - 1;
	const elements = node.domain.map((point, i) => {
		const value = shown.values.get(point.expression);
		if (value && blankKeys.has(point.expression) && !value.marker) {
			return `(${convertPositionForVartable(value.position)}, ${BLANK_CELL})`;
		}
		if (!value && (i === 0 || i === last)) return '(center, $$)';
		if (value?.marker === 'asymptote' && blankKeys.has(point.expression)) {
			return formatAsymptoteWithHiddenLimits(
				value,
				hiddenLimitSides(node, rowIndex, point.expression),
				language
			);
		}
		return formatPointVariation(value, language);
	});
	return formatTypstTuple(elements);
}

/** Côtés de la double barre dont la limite est cachée (`3: ||, ?-inf, +inf` → gauche) */
function hiddenLimitSides(node: VariationTableNode, rowIndex: number, key: string): Set<LimitSide> {
	const sides = new Set<LimitSide>();
	for (const cell of node.cases ?? []) {
		if (cell.row === rowIndex && cell.key === key && cell.side) sides.add(cell.side);
	}
	return sides;
}

/**
 * Double barre de l'énoncé : chaque limite cachée devient une case vide à sa hauteur,
 * les autres restent écrites (même tuple vartable que `formatPointVariation`)
 */
function formatAsymptoteWithHiddenLimits(
	value: VariationValue,
	hiddenSides: Set<LimitSide>,
	language: string
): string {
	const shown = (expression: string, side: LimitSide) =>
		hiddenSides.has(side) ? BLANK_CELL : `$${formatMathExpression(expression, language)}$`;
	if (value.limits) {
		const [left, right] = value.limits;
		const leftPos = convertPositionForVartable(left.position);
		const rightPos = convertPositionForVartable(right.position);
		return `(${leftPos}, ${rightPos}, "||", ${shown(left.expression, 'left')}, ${shown(right.expression, 'right')})`;
	}
	if (value.limitSide) {
		const pos = convertPositionForVartable(value.position);
		return `(${pos}, "||", ${shown(value.expression, value.limitSide)})`;
	}
	return '"||"';
}

/**
 * Format a variation point for vartable
 *
 * vartable 0.2.3 format:
 * - (top, $value$) for maximum
 * - (bottom, $value$) for minimum
 * - () for intermediate points (no value displayed)
 * - "||" for asymptotes
 *
 * @param value - Value at the domain point
 * @param language - Langue du document (séparateur décimal)
 * @returns Formatted point tuple
 */
function formatPointVariation(value: VariationValue | undefined, language: string): string {
	// Handle missing values - empty tuple for intermediate points
	if (!value) {
		return '()';
	}

	// Handle asymptote
	if (value.marker === 'asymptote') {
		// For asymptote with two limits: (leftPos, rightPos, "||", leftValue, rightValue)
		if (value.limits) {
			const [leftLimit, rightLimit] = value.limits;
			const leftExpr = formatMathExpression(leftLimit.expression, language);
			const rightExpr = formatMathExpression(rightLimit.expression, language);
			const leftPos = convertPositionForVartable(leftLimit.position);
			const rightPos = convertPositionForVartable(rightLimit.position);
			return `(${leftPos}, ${rightPos}, "||", $${leftExpr}$, $${rightExpr}$)`;
		}
		// For single-limit asymptote (left side): show limit then asymptote bar
		if (value.limitSide === 'left') {
			const limitExpr = formatMathExpression(value.expression, language);
			const limitPos = convertPositionForVartable(value.position);
			return `(${limitPos}, "||", $${limitExpr}$)`;
		}
		// For single-limit asymptote (right side): position, then asymptote bar, then value
		// vartable always expects (position, "||", $value$) — direction is determined by
		// element position in the domain array, not by tuple element order
		if (value.limitSide === 'right') {
			const limitExpr = formatMathExpression(value.expression, language);
			const limitPos = convertPositionForVartable(value.position);
			return `(${limitPos}, "||", $${limitExpr}$)`;
		}
		// For asymptote without explicit limits: just the marker
		return '"||"';
	}

	// Normal value: (position, $value$)
	const expr = formatMathExpression(value.expression, language);
	const pos = convertPositionForVartable(value.position);
	return `(${pos}, $${expr}$)`;
}

/**
 * Convert position to vartable format
 *
 * vartable supports 'top', 'bottom', and 'center' positions.
 *
 * @param position - Position from AST
 * @returns Position string for vartable (top, bottom, or center)
 */
function convertPositionForVartable(position: string | undefined): string {
	switch (position) {
		case 'top':
		case 'limit-top':
			return 'top';
		case 'bottom':
		case 'limit-bottom':
			return 'bottom';
		case 'center':
		default:
			// Default to center for intermediate values
			return 'center';
	}
}

// ============================================================================
// EXPORTS
// ============================================================================

export type { VariationTableTypstOptions };
