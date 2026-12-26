/**
 * Probability Tree Typst Generator - Convert probability trees to CeTZ
 * ====================================================================
 *
 * Generates Typst code using the CeTZ (Canvas Extensions for Typst) package
 * for weighted probability trees.
 *
 * Features:
 * - Horizontal tree layout (root left, leaves right)
 * - Event labels on branches
 * - Probabilities on branches
 * - Optional outcomes column at leaves
 * - Math expressions converted from LaTeX to Typst
 *
 * @module ubumark/generators/probability-tree-typst
 */

import type { ProbabilityTreeNode, ProbTreeNode } from '../types/probability-tree';
import { convertLatexToTypstMath } from './typst-generator';
import { probTreeLabelLatex } from '../utils/probtree-label';

// ============================================================================
// CONFIGURATION
// ============================================================================

interface ProbTreeTypstOptions {
	/** Vertical spacing between siblings (default: 1.5) */
	siblingSpacing?: number;
	/** Langue du document : `en` garde le point décimal, sinon virgule (défaut : fr) */
	language?: string;
}

const DEFAULT_OPTIONS: Required<ProbTreeTypstOptions> = {
	siblingSpacing: 1.5,
	language: 'fr'
};

// Layout constants for label positioning
// These match the SVG component's layout logic
// Largeur réservée aux étiquettes et longueur des branches : des MINIMUMS. Le document
// les agrandit d'après la largeur réelle de ses textes (`measure`), dans la police du
// moment (standard, corrigé, lecture facile) : fixes, les branches traversaient
// « Gauche » et 0,999999 (V416). Mêmes règles à l'écran : `utils/probtree-layout.ts`.
const MIN_NODE_LABEL_WIDTH = 0.8;
const NODE_LABEL_AIR = 0.3; // Air autour de l'étiquette la plus large (0,15 de chaque côté)
const MIN_BRANCH_LENGTH = 2.2;
const LEAF_LABEL_GAP = 0.15; // Extra gap between branch end and leaf event label
const OUTCOME_OFFSET_X = 0.5; // Horizontal offset for outcome labels after event label
const MIN_PROBABILITY_OFFSET = 0.25; // Perpendicular offset for probability (above line)
const PROBABILITY_AIR = 0.04; // Air entre une probabilité large et son trait
// Demi-hauteur comptée au plus : un nombre. Une fraction garde l'écart minimal, sinon elle
// s'éloignerait de sa branche pour mordre sur celle du dessus.
const MAX_PROBABILITY_HALF_HEIGHT = 0.12;

// ============================================================================
// MAIN GENERATOR FUNCTION
// ============================================================================

/**
 * Generate Typst code for a probability tree using CeTZ
 *
 * @param node - Probability tree AST node
 * @param options - Generator options
 * @returns Typst code string
 *
 * @example
 * ```typescript
 * const typst = generateProbabilityTreeTypst(treeNode);
 * // Returns CeTZ code for the probability tree
 * ```
 */
export function generateProbabilityTreeTypst(
	node: ProbabilityTreeNode,
	options: ProbTreeTypstOptions = {}
): string {
	const opts = { ...DEFAULT_OPTIONS, ...options };

	// Validate input
	if (!node.root || node.root.branches.length === 0) {
		return '// Error: Probability tree has no branches';
	}

	try {
		const importStatement = '#import "@preview/cetz:0.3.0"\n\n';

		// Calculate positions and generate tree
		const treeData = generateTreeData(node.root, node.config.showOutcomes, opts);

		// Échelle AJUSTÉE, comme le tableau de variations : un arbre de Bernoulli à
		// 3 épreuves, placé sous une sous-question, débordait sur la colonne voisine.
		// `layout` donne la largeur disponible, `measure` celle de l'arbre ; on ne
		// réduit que s'il dépasse (jamais d'agrandissement). `reflow: true` : la mise
		// en page suit la taille réduite, sans blanc sous l'arbre.
		return `${importStatement}#layout(size => {
let widest(items) = calc.max(0pt, ..items.map(item => measure(item).width)) / 1cm
let events = ${typstArray(treeData.events)}
let probabilities = ${typstArray(treeData.probabilities)}
let label-width = calc.max(${MIN_NODE_LABEL_WIDTH}, widest(events) + ${NODE_LABEL_AIR})
let branch-length = calc.max(${MIN_BRANCH_LENGTH}, 2 * widest(probabilities))
let level-step = label-width + branch-length
// Centre d'une probabilité, au-dessus de sa branche (de hauteur dy), sans la toucher
let probability-at(level, y, dy, item) = {
  let length = calc.sqrt(branch-length * branch-length + dy * dy)
  let box = measure(item)
  let half-height = calc.min(${MAX_PROBABILITY_HALF_HEIGHT}, box.height / 2cm)
  let needed = (box.width / 2cm * calc.abs(dy) + half-height * branch-length) / length
  let offset = calc.max(${MIN_PROBABILITY_OFFSET}, needed + ${PROBABILITY_AIR})
  (
    level * level-step + label-width + branch-length / 2 - dy / length * offset,
    y + dy / 2 + branch-length / length * offset
  )
}
let tree = cetz.canvas({
  import cetz.draw: *

  // Styles
  set-style(
    content: (padding: 0.1),
    stroke: black
  )

${treeData.drawing}
})
let k = calc.min(1, size.width / measure(tree).width) * 100%
scale(x: k, y: k, origin: top + left, reflow: true, tree)
})`;
	} catch (error) {
		return `// Error: ${error instanceof Error ? error.message : 'Failed to generate probability tree'}`;
	}
}

// ============================================================================
// TREE DATA GENERATION
// ============================================================================

interface NodePosition {
	/** Étape de l'arbre (0 = racine) ; l'abscisse est `level * level-step`, connue du document seul */
	level: number;
	y: number;
}

interface TreeData {
	/** Code CeTZ du dessin */
	drawing: string;
	/** Étiquettes d'évènements (contenus Typst), racine comprise */
	events: Set<string>;
	/** Probabilités (contenus Typst), à leur taille imprimée */
	probabilities: Set<string>;
}

/** Tableau Typst ; virgule finale, sans quoi un seul élément n'est pas un tableau */
function typstArray(items: Set<string>): string {
	return items.size === 0 ? '()' : `(${[...items].join(', ')},)`;
}

/**
 * Generate the complete tree drawing code
 */
function generateTreeData(
	root: ProbTreeNode,
	showOutcomes: boolean,
	opts: Required<ProbTreeTypstOptions>
): TreeData {
	const positions = new Map<string, NodePosition>();
	const lines: string[] = [];
	const events = new Set<string>();
	const probabilities = new Set<string>();

	// Calculate positions (similar to SVG component)
	calculatePositions(root, 0, 0, positions, opts);

	// Generate root label if present and non-empty (positioned at root node)
	if (root.label) {
		const rootPos = positions.get(root.id);
		if (rootPos) {
			const label = formatTypstMath(root.label, opts.language);
			// Only generate label if non-empty after processing
			// Negate Y to match Typst canvas coordinate system
			// Center the label in the label-width space
			if (label.trim()) {
				events.add(`$${label}$`);
				lines.push(`  content((label-width / 2, ${-rootPos.y}), $${label}$)`);
			}
		}
	}

	// Generate branches recursively
	generateBranches(root, positions, showOutcomes, { lines, events, probabilities }, opts);

	return { drawing: lines.join('\n'), events, probabilities };
}

/**
 * Calculate node positions (depth-first)
 */
function calculatePositions(
	node: ProbTreeNode,
	level: number,
	yStart: number,
	positions: Map<string, NodePosition>,
	opts: Required<ProbTreeTypstOptions>
): number {
	const subtreeHeight = getSubtreeHeight(node, opts.siblingSpacing);

	if (node.isLeaf) {
		const y = yStart + subtreeHeight / 2;
		positions.set(node.id, { level, y });
		return subtreeHeight;
	}

	let currentY = yStart;
	let minChildY = Infinity;
	let maxChildY = -Infinity;

	for (const branch of node.branches) {
		const childHeight = calculatePositions(branch.child, level + 1, currentY, positions, opts);
		const childPos = positions.get(branch.child.id);
		if (childPos) {
			minChildY = Math.min(minChildY, childPos.y);
			maxChildY = Math.max(maxChildY, childPos.y);
		}
		currentY += childHeight;
	}

	// Center parent between children
	const y = (minChildY + maxChildY) / 2;
	positions.set(node.id, { level, y });

	return subtreeHeight;
}

/**
 * Calculate subtree height
 */
function getSubtreeHeight(node: ProbTreeNode, siblingSpacing: number): number {
	if (node.isLeaf) {
		return siblingSpacing;
	}
	let totalHeight = 0;
	for (const branch of node.branches) {
		totalHeight += getSubtreeHeight(branch.child, siblingSpacing);
	}
	return totalHeight;
}

/**
 * Generate branch lines and labels
 *
 * Layout follows the reference SVG component:
 * - Branch lines START after parent's event label space (label-width)
 * - Branch lines END at child position (next level)
 * - Event labels are centered in the label-width space at child position
 * - Probability labels ABOVE the branch line (perpendicular offset)
 * - Y axis is negated to match Typst canvas (Y up) vs SVG (Y down)
 */
function generateBranches(
	node: ProbTreeNode,
	positions: Map<string, NodePosition>,
	showOutcomes: boolean,
	out: { lines: string[]; events: Set<string>; probabilities: Set<string> },
	opts: Required<ProbTreeTypstOptions>
): void {
	const parentPos = positions.get(node.id);
	if (!parentPos) return;

	for (const branch of node.branches) {
		const childPos = positions.get(branch.child.id);
		if (!childPos) continue;

		// Negate Y to convert from SVG coordinates (Y down) to Typst canvas (Y up)
		const parentY = -parentPos.y;
		const childY = -childPos.y;

		const parentX = `${parentPos.level} * level-step`;
		const childX = `${childPos.level} * level-step`;

		// Branch starts AFTER parent's event label, ends at child position
		out.lines.push(`  line((${parentX} + label-width, ${parentY}), (${childX}, ${childY}))`);

		// Probability label (above line, perpendicular offset)
		const probLabel = formatTypstMath(branch.probability.display, opts.language);
		const probability = `text(size: 0.8em)[$${probLabel}$]`;
		out.probabilities.add(probability);
		out.lines.push(
			`  content(probability-at(${parentPos.level}, ${parentY}, ${childY - parentY}, ${probability}), ${probability})`
		);

		// Event label at child position (centered in label-width space)
		// Add extra gap for leaf nodes to avoid labels being too close to branch ends
		// Même lecture qu'à l'écran : `G_1` indicé, `Pile` en texte droit
		const eventLabel = formatTypstMath(probTreeLabelLatex(branch.eventLabel), opts.language);
		out.events.add(`$${eventLabel}$`);
		const leafGap = branch.child.isLeaf ? LEAF_LABEL_GAP : 0;
		out.lines.push(
			`  content((${childX} + ${leafGap} + label-width / 2, ${childY}), $${eventLabel}$)`
		);

		// Outcome at leaf (positioned to the right of event label space)
		if (showOutcomes && branch.child.isLeaf && branch.child.outcome) {
			const outcomeLabel = formatTypstMath(branch.child.outcome, opts.language);
			out.lines.push(
				// Ancrée à gauche : centrée, une issue longue débordait sur l'étiquette de l'évènement
				`  content((${childX} + label-width + ${OUTCOME_OFFSET_X}, ${childY}), text(size: 0.85em)[$${outcomeLabel}$], anchor: "west")`
			);
		}

		// Recurse for children
		generateBranches(branch.child, positions, showOutcomes, out, opts);
	}
}

// ============================================================================
// UTILITIES
// ============================================================================

/**
 * Convert decimal numbers to French notation for Typst math mode.
 * Uses Typst string comma "," for proper decimal display.
 * En anglais, le point est gardé (décision du 2026-09-25).
 *
 * @example
 * "0.85" → "0{,}85" (puis `0","85` après conversion)
 *
 * @param text - Text containing decimal numbers
 * @param language - Langue du document
 * @returns Text with decimals converted to French format
 */
function toFrenchDecimalTypst(text: string, language: string): string {
	if (language === 'en') return text;
	// Virgule LaTeX `{,}`, que le convertisseur transforme en `","` : préparer ici
	// `","` directement faisait repasser ses guillemets dans le convertisseur, qui en
	// faisait des primes doubles (`0″,″3` dans le PDF).
	return text.replace(/(\d+)\.(\d+)/g, '$1{,}$2');
}

/**
 * Format expression for Typst math mode
 *
 * Handles:
 * - LaTeX command conversion
 * - French decimal notation (0.85 → 0","85)
 * - Dollar sign stripping
 *
 * @param expr - Expression (may contain LaTeX)
 * @param language - Langue du document (séparateur décimal)
 * @returns Typst math expression
 */
function formatTypstMath(expr: string, language: string): string {
	// Strip surrounding $...$ delimiters if present (they'll be added by the generator)
	let result = expr.trim();
	if (result.startsWith('$') && result.endsWith('$')) {
		result = result.slice(1, -1);
	}

	// Handle infinity shorthand
	result = result
		.replace(/\+inf/g, '+infinity')
		.replace(/-inf/g, '-infinity')
		.replace(/^inf$/g, 'infinity');

	// Convert decimal numbers to French notation BEFORE LaTeX conversion
	// This ensures "0.85" becomes "0","85" in Typst
	result = toFrenchDecimalTypst(result, language);

	// Convert any LaTeX commands to Typst
	result = convertLatexToTypstMath(result);

	return result;
}

// ============================================================================
// EXPORTS
// ============================================================================

export type { ProbTreeTypstOptions };
