/**
 * Number Line Types - Type Definitions
 * =====================================
 *
 * Types for representing number lines (droites graduées) in the custom markdown AST.
 *
 * Features:
 * - Custom mathAST expressions for all numeric values (1/3, sqrt(2), \pi, etc.)
 * - Points with labels and colors
 * - Segments with open/closed endpoints
 * - Linear or logarithmic scale
 * - Hidden labels for interactive questions
 *
 * @module ubumark/types/number-line
 */

import type { BaseNode } from './ast';
import type { MathNode } from '#lib/mathAST/types.ts';

// ============================================================================
// VALUE TYPES
// ============================================================================

/**
 * A value on the number line: expression in custom mathAST syntax + parsed AST
 *
 * The AST is the source of truth for:
 * - Display: toLatex(value.ast) → MathLive rendering
 * - Comparison: compareNumericNodes(a.ast, b.ast) → -1 | 0 | 1
 * - Positioning: evaluateNodeToApproximatedNumber(value.ast) → SVG x coordinate
 *
 * @example
 * ```typescript
 * { expression: "1/3", ast: <parsed MathNode> }
 * { expression: "sqrt(2)", ast: <parsed MathNode> }
 * { expression: "-3", ast: <parsed MathNode> }
 * ```
 */
export interface NumberLineValue {
	/** Expression in custom mathAST syntax: "1/3", "sqrt(2)", "2.5", "-3", "\\pi" */
	expression: string;
	/** Parsed AST — source of truth for display, comparison, and positioning */
	ast: MathNode;
}

// ============================================================================
// POINT AND SEGMENT TYPES
// ============================================================================

/**
 * A labeled point on the number line
 *
 * @example
 * ```typescript
 * { label: "A", value: { expression: "sqrt(2)", ast: ... }, color: "red" }
 * ```
 */
export interface NumberLinePoint {
	/** Display label (e.g., "A", "B") */
	label: string;
	/** Position on the line */
	value: NumberLineValue;
	/** Couleur de la palette (français ou anglais) ou hex ; résolue par `resolveNumberLineColors` */
	color?: string;
}

/**
 * A segment (interval) on the number line, borné ou non (demi-droite)
 *
 * Notation française, extrémités dessinées en crochets :
 * - [ au début, ] à la fin = borne comprise (becs vers l'intérieur)
 * - ] au début, [ à la fin = borne exclue (becs vers l'extérieur)
 * - `-inf` / `+inf` (ou ∞, \infty) : borne infinie, toujours exclue
 *
 * @example
 * ```typescript
 * // [1, 3] — closed interval
 * { start: ..., end: ..., startOpen: false, endOpen: false }
 * // ]1, 3[ — open interval
 * { start: ..., end: ..., startOpen: true, endOpen: true }
 * ```
 */
export interface NumberLineSegment {
	/** Start value */
	start: NumberLineValue;
	/** End value */
	end: NumberLineValue;
	/** true = open endpoint (] in French notation) */
	startOpen: boolean;
	/** true = open endpoint ([ in French notation) */
	endOpen: boolean;
	/**
	 * Borne de gauche infinie (`]-inf, 3]`) : `start` vaut alors le début de la
	 * fenêtre, le trait va jusqu'au bout gauche de la droite, sans crochet.
	 */
	startInfinite?: boolean;
	/** Borne de droite infinie (`[2, +inf[`) : `end` vaut la fin de la fenêtre */
	endInfinite?: boolean;
	/** Couleur de la palette (français ou anglais) ou hex ; résolue par `resolveNumberLineColors` */
	color?: string;
}

// ============================================================================
// CONFIGURATION
// ============================================================================

/**
 * Scale type for the number line
 */
export type NumberLineScale = 'linear' | 'log';

/**
 * Configuration for the number line display
 */
export interface NumberLineConfig {
	/** Minimum value (left bound) */
	start: NumberLineValue;
	/** Maximum value (right bound) */
	end: NumberLineValue;
	/** Minor graduation step */
	step: NumberLineValue;
	/** One major graduation every N minor graduations (default: 1) */
	major: number;
	/** Values to display as labels (default: major graduations) */
	labels: NumberLineValue[];
	/** Labels to hide and replace with "?" (for student exercises) */
	hidden: NumberLineValue[];
	/** Show arrows at line endpoints */
	arrows: boolean;
	/** Scale type */
	scale: NumberLineScale;
	/**
	 * Étiquettes aux grandes graduations quand `labels` est vide (défaut : oui).
	 * Un zoom n'en a pas : l'élève retrouve lui-même les valeurs.
	 */
	autoLabels?: boolean;
}

/**
 * Droite à représenter (`representer: [2, +inf[`) : l'intervalle que l'élève
 * dessine (chantier `docs/archive/wip/demi-droite-progress.md`). `bounded` dit le geste :
 * deux bornes (intervalle borné) ou une borne et un côté (demi-droite).
 * `interval` null : valeur masquée (`representer: ?`, `? ; ?`), énoncé envoyé.
 */
export interface NumberLineRepresenter {
	bounded: boolean;
	interval: NumberLineSegment | null;
}

/**
 * Droite à graduer (`graduer: 3`, outil n° 61) : l'élève partage lui-même chaque
 * intervalle de `step` en `parts` parts égales (puis pose les points de `placer:`
 * sur ses graduations). `parts` null : valeur masquée (`graduer: ?`), énoncé envoyé.
 */
export interface NumberLineGraduer {
	parts: number | null;
}

// ============================================================================
// AST NODE
// ============================================================================

/**
 * Point d'une droite à placer : `A=3` dans `placer: A=3 ; B=7`. Nom vide pour
 * un point seul écrit sans nom (`placer: 7`).
 */
export interface NumberLineTarget {
	name: string;
	value: NumberLineValue;
}

/**
 * Number Line AST Node
 *
 * Represents a complete number line visualization with:
 * - Configurable range, step, and graduations
 * - Named points with labels and colors
 * - Colored segments with open/closed endpoints
 * - Hidden labels for interactive exercises
 *
 * @example Basic number line
 * ```
 * ```line
 * start: -3
 * end: 5
 * step: 1
 * ```
 * ```
 *
 * @example With points and segments
 * ```
 * ```line
 * start: -3
 * end: 5
 * step: 0.5
 * major: 2
 * points: A=sqrt(2) red, B=-1 blue
 * segments: [-1, 3] green, ]3, 5[ orange
 * ```
 * ```
 */
export interface NumberLineNode extends BaseNode {
	type: 'number-line';
	/** Display configuration */
	config: NumberLineConfig;
	/** Named points on the line */
	points: NumberLinePoint[];
	/** Segments (intervals) on the line */
	segments: NumberLineSegment[];
	/**
	 * Droite à placer (`placer:`) : les points que l'élève doit poser, dans l'ordre
	 * écrit (chantier `docs/archive/wip/reponses-a-placer-progress.md`). Jamais dessinés.
	 */
	placer?: NumberLineTarget[];
	/**
	 * Zooms (`zoom: 12.4 ; 12.5 ; step 0.01`, outil n° 54) : droites agrandies, chacune
	 * sous la précédente et dans ses bornes, reliées par deux pointillés ; 4 au plus.
	 * Les points se dessinent sur toutes les droites où ils tombent.
	 */
	zooms?: NumberLineConfig[];
	/** Droite à représenter (`representer:`) : l'intervalle de l'élève. Jamais dessiné. */
	representer?: NumberLineRepresenter;
	/** Droite à graduer (`graduer:`) : le nombre de parts attendu. Jamais dessiné. */
	graduer?: NumberLineGraduer;
	/**
	 * PDF (`unite: 6 cm`) : longueur réelle d'un intervalle de `step`, en cm ; la
	 * droite n'est réduite que si la colonne est trop étroite. Sans effet à l'écran.
	 */
	unitCm?: number;
	/**
	 * Première case d'une droite à placer dans une question (`case: N`, posée par
	 * le générateur) : le point k a la case N + k ; droite à graduer : la case N est
	 * le nombre de parts, le point k a la case N + 1 + k
	 */
	caseIndex?: number;
	/**
	 * Texte source du bloc ```line, sans les délimiteurs.
	 *
	 * Le nœud est STRUCTURÉ, mais l'éditeur riche, lui, stocke la droite sous
	 * forme de texte. Sans cette source, l'aller-retour markdown ne pouvait pas
	 * la reconstruire : elle disparaissait purement et simplement.
	 */
	source?: string;
}

// ============================================================================
// PARSER TYPES
// ============================================================================

/**
 * Parser error information
 */
export interface NumberLineParseError {
	/** Error message */
	message: string;
	/** Line number where error occurred (1-based, relative to block start) */
	line?: number;
	/** The problematic line content */
	content?: string;
}

/**
 * Parser warning information (non-fatal issues)
 */
export interface NumberLineParseWarning {
	/** Warning message */
	message: string;
	/** Line number where warning occurred (1-based) */
	line?: number;
	/** Additional context */
	context?: string;
}

/**
 * Result of parsing a number line block
 */
export interface NumberLineParseResult {
	/** Parsed node, null if parsing failed */
	node: NumberLineNode | null;
	/** Errors encountered during parsing (fatal) */
	errors: NumberLineParseError[];
	/** Warnings encountered during parsing (non-fatal) */
	warnings: NumberLineParseWarning[];
}

/**
 * Block range for number line detection
 */
export interface NumberLineBlockRange {
	/** Start line index (0-based, inclusive) */
	startIndex: number;
	/** End line index (0-based, inclusive) */
	endIndex: number;
}
