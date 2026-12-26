/**
 * Markdown Parser - Main Orchestrator
 * ====================================
 *
 * This is the main parser that coordinates all sub-parsers to convert
 * markdown text into an AST (Abstract Syntax Tree).
 *
 * Parse Process:
 * 1. Extract math expressions ($...$ and $$...$$) → placeholders
 * 2. Split text into lines
 * 3. Identify block structures (lists, tables, paragraphs)
 * 4. Parse each block with appropriate sub-parser
 * 5. Parse inline content (bold, italic, math placeholders)
 * 6. Reconstruct final AST with math nodes restored
 *
 * @module ubumark/parser/markdown-parser
 */

import type {
	BlockNode,
	DocumentNode,
	ParagraphNode,
	InlineNode,
	TextNode,
	ParseOptions,
	MathPlaceholder,
	ImageNode,
	VideoNode,
	ListNode,
	BlockquoteNode,
	ImageSizeClass,
	ImageAlignment,
	BlankNode,
	LinkNode,
	HashtagNode,
	MentionNode,
	HintReferenceNode,
	LineBreakNode,
	InternalLinkNode,
	CurriculumPointNode,
	InternalLinkReferenceType
} from '../types';
import {
	extractMathOutside,
	isMathPlaceholder,
	findPlaceholder,
	splitTextWithPlaceholders,
	restoreMathPlaceholders,
	restoreRawMath
} from './math-extractor';
import { parseList, findListBlocks, isListItem, parseColumnsMarker } from './list-parser';
import {
	parseTable,
	findTableBlocksWithDirective,
	isTableRow,
	isAlignmentRow
} from './table-parser';
import {
	isBlockquoteLine,
	findBlockquoteBlocks,
	extractBlockquoteContent,
	extractCalloutMarker
} from './blockquote-parser';
import { isCodeFence, findCodeBlocks, parseCodeBlock } from './code-block-parser';
import { dedentIndentedFences } from './indented-fences';
import { blockLineRanges, isSpecialBlockEnd } from './block-ranges';
import {
	INLINE_CODE_REGEX,
	SPAN_MARK_REGEX,
	maskSpans,
	parseSpanClasses
} from '../utils/detail-kinds';
import {
	findVariationBlocks,
	parseVariationTable,
	isVariationBlockStart
} from './variation-table-parser';
import {
	findProbTreeBlocks,
	parseProbabilityTree,
	isProbTreeBlockStart
} from './probability-tree-parser';
import {
	findTrigCircleBlocks,
	parseTrigCircle,
	isTrigCircleBlockStart
} from './trig-circle-parser';
import {
	findNumberLineBlocks,
	parseNumberLine,
	isNumberLineBlockStart
} from './number-line-parser';
import { findQrBlocks, parseQr, parseQrContent, isQrBlockStart } from './qr-parser';
import {
	findEngrenagesBlocks,
	parseEngrenages,
	parseEngrenagesContent,
	isEngrenagesBlockStart
} from './engrenages-parser';
import { findTriBlocks, parseTri, parseTriContent, isTriBlockStart } from './tri-parser';
import {
	findScratchBlocks,
	parseScratch,
	parseScratchContent,
	isScratchBlockStart
} from './scratch-parser';
import {
	findHorlogeBlocks,
	parseHorloge,
	parseHorlogeContent,
	isHorlogeBlockStart
} from './horloge-parser';
import {
	findTortueBlocks,
	parseTortue,
	parseTortueContent,
	isTortueBlockStart
} from './tortue-parser';
import {
	findCalculBlocks,
	parseCalcul,
	parseCalculContent,
	isCalculBlockStart
} from './calcul-parser';
import {
	findPythonAEcrireBlocks,
	parsePythonAEcrire,
	parsePythonAEcrireContent,
	isPythonAEcrireBlockStart
} from './python-a-ecrire-parser';
import { findRobotBlocks, parseRobot, parseRobotContent, isRobotBlockStart } from './robot-parser';
import {
	findLabyrintheBlocks,
	parseLabyrinthe,
	parseLabyrintheContent,
	isLabyrintheBlockStart
} from './labyrinthe-parser';
import { findRayerBlocks, parseRayer, parseRayerContent, isRayerBlockStart } from './rayer-parser';
import {
	findTraverserBlocks,
	parseTraverser,
	parseTraverserContent,
	isTraverserBlockStart
} from './traverser-parser';
import {
	findYohakuBlocks,
	parseYohaku,
	parseYohakuContent,
	isYohakuBlockStart
} from './yohaku-parser';
import {
	findTableurBlocks,
	parseTableur,
	parseTableurContent,
	isTableurBlockStart
} from './tableur-parser';
import {
	findEchiquierBlocks,
	parseEchiquier,
	parseEchiquierContent,
	isEchiquierBlockStart
} from './echiquier-parser';
import { findMotifBlocks, parseMotif, parseMotifContent, isMotifBlockStart } from './motif-parser';
import {
	findPartageBlocks,
	parsePartage,
	parsePartageContent,
	isPartageBlockStart
} from './partage-parser';
import {
	findEspaceBlocks,
	parseEspace,
	parseEspaceContent,
	isEspaceBlockStart
} from './espace-parser';
import {
	findOperationBlocks,
	parseOperation,
	parseOperationContent,
	isOperationBlockStart
} from './operation-parser';
import {
	findCollectionBlocks,
	parseCollection,
	parseCollectionContent,
	isCollectionBlockStart
} from './collection-parser';
import {
	findMonnaieBlocks,
	parseMonnaie,
	parseMonnaieContent,
	isMonnaieBlockStart
} from './monnaie-parser';
import {
	findSchemaBarresBlocks,
	parseSchemaBarres,
	parseSchemaBarresContent,
	isSchemaBarresBlockStart
} from './schema-barres-parser';
import { findChoiceBlocks, parseChoiceBlock } from './choix-parser';
import {
	findRangerBlocks,
	isRangerBlockStart,
	parseRangerBlock,
	parseRangerContent
} from './ranger-parser';
import { findAssocierBlocks, parseAssocierBlock, parseAssocierContent } from './associer-parser';
import { findTrousBlocks, parseTrousBlock, parseTrousContent } from './trous-parser';
import {
	findCourbeBlocks,
	isCourbeBlockStart,
	parseCourbe,
	parseCourbeContent
} from './courbe-parser';
import {
	findFigureBlocks,
	isFigureBlockStart,
	parseConstructionFigureContent,
	parseFigure,
	parseFigureContent
} from './figure-parser';
import {
	findStatChartBlocks,
	isStatChartBlockStart,
	isStatChartKind,
	parseStatChart,
	parseStatChartContent
} from './stat-chart-parser';

// ============================================================================
// REGULAR EXPRESSIONS
// ============================================================================

/**
 * Regex for markdown images with optional attributes: ![alt](url "title"){attrs}
 *
 * Captures:
 * - Group 1: alt text
 * - Group 2: URL
 * - Group 3: optional title (inside quotes)
 * - Group 4: optional attributes (inside curly braces)
 *
 * @example Standard markdown
 * ```
 * ![alt](url.png)
 * ![alt](url.png "title")
 * ```
 *
 * @example Extended syntax with attributes
 * ```
 * ![alt](url.png){size=medium}
 * ![alt](url.png "title"){size=large align=center caption="Figure 1"}
 * ```
 */
const IMAGE_REGEX = /!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)(?:\{([^}]*)\})?/g;

/**
 * Regex for markdown videos: !video[alt](url "title"){attrs}
 *
 * Captures:
 * - Group 1: alt text
 * - Group 2: URL (video file or YouTube URL)
 * - Group 3: optional title (inside quotes)
 * - Group 4: optional attributes (inside curly braces)
 *
 * @example HTML5 video
 * ```
 * !video[Demo](video.mp4)
 * !video[Demo](video.mp4 "title")
 * ```
 *
 * @example Extended syntax with attributes
 * ```
 * !video[Demo](video.mp4){controls}
 * !video[Demo](video.mp4 "title"){size=large align=center controls autoplay loop muted}
 * ```
 *
 * @example YouTube video
 * ```
 * !video[Tutorial](https://youtube.com/watch?v=VIDEO_ID){size=large}
 * !video[Tutorial](https://youtu.be/VIDEO_ID){align=center}
 * ```
 */
const VIDEO_REGEX = /!video\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)(?:\{([^}]*)\})?/;

/**
 * Regex for linked images: [![alt](src "imgTitle")](href "linkTitle"){attrs}
 *
 * Captures:
 * - Group 1: alt text
 * - Group 2: image URL (src)
 * - Group 3: optional image title
 * - Group 4: link URL (href)
 * - Group 5: optional link title
 * - Group 6: optional attributes (inside curly braces)
 *
 * @example Basic linked image
 * ```
 * [![Click me](image.png)](https://example.com)
 * ```
 *
 * @example Linked image with titles
 * ```
 * [![Click me](image.png "Image title")](https://example.com "Link title")
 * ```
 *
 * @example Linked image with attributes
 * ```
 * [![Click me](image.png)](https://example.com){size=medium align=center}
 * ```
 */
const LINKED_IMAGE_REGEX =
	/\[!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)(?:\{([^}]*)\})?/g;

/**
 * Regex for headings: # Heading or ## Heading, etc.
 */
const HEADING_REGEX = /^(#{1,6})\s+(.+)$/;

/**
 * Check if a line is a heading (starts with 1-6 # followed by space)
 */
function isHeading(line: string): boolean {
	return HEADING_REGEX.test(line);
}

/**
 * Check if a line is a horizontal rule (ubumark uses -- not ---, ***, ___)
 */
function isHorizontalRule(line: string): boolean {
	return /^-{2,}$/.test(line.trim());
}

/**
 * Regex for blank placeholders: {{blank:N}} where N is a positive integer
 *
 * Used in fill-in-the-blank questions. The index N is 1-based.
 * Note: This pattern is distinct from variable placeholders {{varName}}
 * which use alphanumeric names, not "blank:" prefix.
 *
 * @example
 * ```
 * {{blank:1}} → BlankNode with index 1
 * {{blank:42}} → BlankNode with index 42
 * ```
 */
const BLANK_REGEX = /\{\{blank:(\d+)\}\}/g;

/**
 * Regex for markdown links: [text](url) or [text](url "title")
 *
 * Uses negative lookbehind to NOT match images (which have ! prefix).
 *
 * Captures:
 * - Group 1: link text
 * - Group 2: URL
 * - Group 3: optional title (inside quotes)
 *
 * @example
 * ```
 * [text](https://example.com)
 * [text](https://example.com "title")
 * ```
 */
const LINK_REGEX = /(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)/g;

/**
 * Regex for hashtags: #tag (must start with lowercase letter, supports accents)
 *
 * Uses negative lookbehind to NOT match if preceded by alphanumeric.
 * Does NOT match:
 * - Headings: "# Heading" (space after #)
 * - Hex colors: "#FF0000" (uppercase only)
 *
 * Starts with lowercase letter to avoid matching hex colors (#AABBCC).
 *
 * Captures:
 * - Group 1: tag name (without #)
 *
 * @example
 * ```
 * #mathematiques
 * #equation-2nde
 * #algebre_II
 * ```
 */
// Ne se termine jamais par un tiret : « #geo- » donne « geo »
const HASHTAG_REGEX =
	/(?<![a-zA-Z0-9])#([a-zàâäéèêëïîôùûüçœæ](?:[a-zA-Zàâäéèêëïîôùûüçœæ0-9_-]*[a-zA-Zàâäéèêëïîôùûüçœæ0-9_])?)/g;

/**
 * Regex for mentions: @username (must start with letter)
 *
 * Uses negative lookbehind to NOT match if preceded by alphanumeric, dot, or @.
 * This prevents matching emails like "user@example.com".
 *
 * Captures:
 * - Group 1: username (without @)
 *
 * @example
 * ```
 * @alice
 * @jean.dupont
 * @user_123
 * ```
 */
// Ne se termine jamais par un point ou un tiret : « Merci @cotice. » donne « cotice »
const MENTION_REGEX = /(?<![a-zA-Z0-9.@])@([a-zA-Z](?:[a-zA-Z0-9_.-]*[a-zA-Z0-9_])?)/g;

/**
 * Regex for hint references: {{hint:id}} where id starts with a letter
 *
 * Used in exercises to reference hints defined in the variation's hints array.
 * The hint ID must start with a letter and can contain letters, numbers, dashes, underscores.
 *
 * Note: This pattern is distinct from:
 * - Variable placeholders {{varName}} which don't have the "hint:" prefix
 * - Blank placeholders {{blank:N}} which use numeric indices
 *
 * Captures:
 * - Group 1: hint ID (without "hint:" prefix)
 *
 * @example
 * ```
 * {{hint:derivative-rule}} → HintReferenceNode with hintId 'derivative-rule'
 * {{hint:formula1}} → HintReferenceNode with hintId 'formula1'
 * {{hint:rappel_addition}} → HintReferenceNode with hintId 'rappel_addition'
 * ```
 */
const HINT_REFERENCE_REGEX = /\{\{hint:([a-zA-Z][a-zA-Z0-9_-]*)\}\}/g;

/**
 * Valid reference types for internal links
 */
const VALID_INTERNAL_LINK_TYPES: InternalLinkReferenceType[] = [
	'chapter',
	'document',
	'exercise',
	'assessment',
	'series',
	'question',
	'worksheet',
	'worksheet_exercise',
	'python_exercise',
	'python_notebook',
	'construction',
	'blockly_exercise'
];

/**
 * Regex for internal links: [[type:uuid|label]]
 *
 * Links to internal resources like chapters, documents, exercises, assessments.
 * UUID must be a valid 36-character UUID (8-4-4-4-12 format).
 * Label can contain any character except ].
 *
 * Captures:
 * - Group 1: reference type (chapter, document, exercise, assessment, question)
 * - Group 2: UUID (36 chars, lowercase hex with dashes)
 * - Group 3: label (display text)
 *
 * @example
 * ```
 * [[chapter:550e8400-e29b-41d4-a716-446655440000|Chapitre Fractions]]
 * [[exercise:123e4567-e89b-12d3-a456-426614174000|Exercice 5]]
 * ```
 */
const INTERNAL_LINK_REGEX =
	/\[\[(\w+):([a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12})(#[\d,-]{1,60})?\|([^\]]+)\]\]/gi;

// ============================================================================
// EXPRESSION MARKER DETECTION
// ============================================================================

/**
 * Regex for expression markers: <<expr:NAME>> at the start of math content
 *
 * The content-resolver inserts these markers before expression variable values.
 * NAME starts with "expression" followed by alphanumeric characters.
 *
 * @example
 * ```
 * "<<expr:expression1>>10^2" → name: "expression1", content: "10^2"
 * ```
 */
const EXPRESSION_MARKER_REGEX = /^<<expr:(expression[a-zA-Z0-9]*)>>/;

/**
 * Extract expression marker from math content if present
 *
 * @param expression - Math expression content (may start with <<expr:NAME>>)
 * @returns Object with cleaned expression and optional expressionName
 */
function extractExpressionMarker(expression: string): {
	expression: string;
	expressionName?: string;
} {
	const match = expression.match(EXPRESSION_MARKER_REGEX);
	if (match) {
		return {
			expression: expression.slice(match[0].length).trim(),
			expressionName: match[1]
		};
	}
	return { expression };
}

// ============================================================================
// MAIN PARSE FUNCTION
// ============================================================================

/**
 * Parse markdown text into an AST
 *
 * This is the main entry point for parsing markdown content.
 *
 * @param markdown - Raw markdown text
 * @param options - Parse options
 * @returns DocumentNode (root of AST)
 *
 * @example
 * const ast = parseMarkdown("# Hello\n\nCalculate $x^2$");
 */
export function parseMarkdown(markdown: string, options: ParseOptions = {}): DocumentNode {
	// Normalize line endings ; fences indentées ramenées à la marge (Q56-Q59)
	const normalized = dedentIndentedFences(markdown.replace(/\r\n/g, '\n'));

	// Keep original lines for code blocks (before math extraction)
	const originalLines = normalized.split('\n');

	// Step 1: Extract math expressions — hors des blocs (Q60)
	const { text, placeholders } = extractMathOutside(normalized, blockLineRanges(originalLines));

	// Step 2: Split into lines
	const lines = text.split('\n');

	// Step 3: Parse blocks (pass both original and processed lines)
	const blocks = parseBlocks(lines, placeholders, options, originalLines);

	return {
		type: 'document',
		// Parcours seulement s'il peut y avoir une pastille (presque jamais hors du cahier)
		children:
			options.curriculumPoints || !/\[\[point:/i.test(markdown)
				? blocks
				: (pointsAsText(blocks) as BlockNode[])
	};
}

/**
 * Hors du cahier de texte, une pastille `[[point:…|…]]` redevient le texte tapé.
 *
 * Elle ne rend rien (invisible pour l'élève) : interprétée partout, elle
 * permettrait de CACHER du texte au prof qui modère un chat (audit de la PR 3).
 * Parcours générique : une pastille peut se trouver dans n'importe quel nœud
 * qui porte du texte (paragraphe, titre, cellule, élément de liste…).
 */
function pointsAsText(value: unknown): unknown {
	if (Array.isArray(value)) {
		const mapped = value.map(pointsAsText);
		return mapped.some((v, i) => v !== value[i]) ? mapped : value;
	}
	// Objets ordinaires seulement : un nœud peut porter une `Map`, une instance…
	// qu'une copie champ par champ casserait (tableaux de variations).
	if (value === null || typeof value !== 'object') return value;
	if (Object.getPrototypeOf(value) !== Object.prototype) return value;
	const node = value as Record<string, unknown>;
	if (node.type === 'curriculum-point') {
		const point = node as unknown as CurriculumPointNode;
		const text: TextNode = { type: 'text', content: `[[point:${point.uuid}|${point.label}]]` };
		return text;
	}
	let changed = false;
	const out: Record<string, unknown> = {};
	for (const [key, child] of Object.entries(node)) {
		out[key] = pointsAsText(child);
		if (out[key] !== child) changed = true;
	}
	return changed ? out : value;
}

// ============================================================================
// BLOCK PARSING
// ============================================================================

/**
 * Parse lines into block nodes
 *
 * This function identifies and parses all block-level structures:
 * - Code blocks (HIGHEST PRIORITY - contains verbatim content)
 * - Blockquotes
 * - Lists
 * - Tables
 * - Paragraphs
 * - Images
 * - Math blocks (standalone $$...$$)
 *
 * @param lines - Array of text lines (with math placeholders)
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @param originalLines - Original lines before math extraction (for code blocks)
 * @returns Array of block nodes
 */
function parseBlocks(
	lines: string[],
	placeholders: MathPlaceholder[],
	options: ParseOptions,
	originalLines: string[] = lines
): BlockNode[] {
	const blocks: BlockNode[] = [];
	let i = 0;

	// Find all structured blocks (code, variation tables, probability trees, trig circles, blockquotes, lists, tables)
	// Code blocks, variation tables, probability trees, and trig circles have highest priority as their content is verbatim
	// Use original lines for code blocks to preserve math expressions
	// Repérés sur `lines`, les indices de la boucle : leurs lignes y sont
	// intactes depuis que les formules ne sont plus extraites des blocs (Q60).
	// Repérés sur `originalLines`, une formule sur plusieurs lignes placée
	// avant les décalait (le tableau s'affichait en bloc de code).
	const variationBlocks = findVariationBlocks(lines);
	const probTreeBlocks = findProbTreeBlocks(lines);
	const trigCircleBlocks = findTrigCircleBlocks(lines);
	const numberLineBlocks = findNumberLineBlocks(lines);
	const qrBlocks = findQrBlocks(lines);
	const scratchBlocks = findScratchBlocks(lines);
	const horlogeBlocks = findHorlogeBlocks(lines);
	const tortueBlocks = findTortueBlocks(lines);
	const calculBlocks = findCalculBlocks(lines);
	const robotBlocks = findRobotBlocks(lines);
	const labyrintheBlocks = findLabyrintheBlocks(lines);
	const rayerBlocks = findRayerBlocks(lines);
	const traverserBlocks = findTraverserBlocks(lines);
	const yohakuBlocks = findYohakuBlocks(lines);
	const tableurBlocks = findTableurBlocks(lines);
	const echiquierBlocks = findEchiquierBlocks(lines);
	const motifBlocks = findMotifBlocks(lines);
	const pythonAEcrireBlocks = findPythonAEcrireBlocks(lines);
	const engrenagesBlocks = findEngrenagesBlocks(lines);
	const triBlocks = findTriBlocks(lines);
	const partageBlocks = findPartageBlocks(lines);
	const espaceBlocks = findEspaceBlocks(lines);
	const operationBlocks = findOperationBlocks(lines);
	const collectionBlocks = findCollectionBlocks(lines);
	const monnaieBlocks = findMonnaieBlocks(lines);
	const schemaBarresBlocks = findSchemaBarresBlocks(lines);
	// Bloc ```choix (case « choix ») : ses choix restent du markdown, rendus un à un
	const choiceBlocks = findChoiceBlocks(lines);
	// Bloc ```ranger (étiquettes à ranger) : ses étiquettes restent du markdown
	const rangerBlocks = findRangerBlocks(lines);
	// Bloc ```associer (associer deux colonnes) : éléments et étiquettes restent du markdown
	const associerBlocks = findAssocierBlocks(lines);
	// Bloc ```trous (texte à trous à étiquettes) : le texte et les étiquettes restent du markdown
	const trousBlocks = findTrousBlocks(lines);
	type SpecialParse = (
		source: string[],
		start: number,
		end: number
	) => { node: BlockNode | null | undefined };
	const SPECIALS: {
		ranges: { startIndex: number; endIndex: number }[];
		parse: SpecialParse;
		// Un langage absent de `SPECIAL_BLOCK_LANGUAGES` ne compile pas
		language: SpecialBlockLanguage;
	}[] = [
		{ ranges: variationBlocks, parse: parseVariationTable, language: 'variation' },
		{ ranges: probTreeBlocks, parse: parseProbabilityTree, language: 'probtree' },
		{ ranges: trigCircleBlocks, parse: parseTrigCircle, language: 'trig' },
		{ ranges: numberLineBlocks, parse: parseNumberLine, language: 'line' },
		{ ranges: qrBlocks, parse: parseQr, language: 'qr' },
		{ ranges: scratchBlocks, parse: parseScratch, language: 'scratch' },
		{ ranges: horlogeBlocks, parse: parseHorloge, language: 'horloge' },
		{ ranges: tortueBlocks, parse: parseTortue, language: 'tortue' },
		{ ranges: calculBlocks, parse: parseCalcul, language: 'calcul' },
		{ ranges: robotBlocks, parse: parseRobot, language: 'robot' },
		{ ranges: labyrintheBlocks, parse: parseLabyrinthe, language: 'labyrinthe' },
		{ ranges: rayerBlocks, parse: parseRayer, language: 'rayer' },
		{ ranges: traverserBlocks, parse: parseTraverser, language: 'traverser' },
		{ ranges: yohakuBlocks, parse: parseYohaku, language: 'yohaku' },
		{ ranges: tableurBlocks, parse: parseTableur, language: 'tableur' },
		{ ranges: echiquierBlocks, parse: parseEchiquier, language: 'echiquier' },
		{ ranges: motifBlocks, parse: parseMotif, language: 'motif' },
		{
			ranges: pythonAEcrireBlocks,
			parse: parsePythonAEcrire,
			language: 'python-a-ecrire'
		},
		{ ranges: engrenagesBlocks, parse: parseEngrenages, language: 'engrenages' },
		{ ranges: triBlocks, parse: parseTri, language: 'tri' },
		{ ranges: partageBlocks, parse: parsePartage, language: 'partage' },
		{ ranges: espaceBlocks, parse: parseEspace, language: 'cubes' },
		{ ranges: operationBlocks, parse: parseOperation, language: 'operation' },
		{ ranges: collectionBlocks, parse: parseCollection, language: 'collection' },
		{ ranges: monnaieBlocks, parse: parseMonnaie, language: 'monnaie' },
		{ ranges: schemaBarresBlocks, parse: parseSchemaBarres, language: 'schema-barres' },
		{ ranges: choiceBlocks, parse: parseChoiceBlock, language: 'choix' },
		{ ranges: rangerBlocks, parse: parseRangerBlock, language: 'ranger' },
		{ ranges: associerBlocks, parse: parseAssocierBlock, language: 'associer' },
		{ ranges: trousBlocks, parse: parseTrousBlock, language: 'trous' }
	];
	const specialBlockAt = (index: number) => {
		for (const { ranges, parse, language } of SPECIALS) {
			const range = ranges.find((r) => index >= r.startIndex && index <= r.endIndex);
			if (range) return { range, parse, language };
		}
		return null;
	};
	// Bloc ```courbe : repéré dans `lines` (indices de la boucle) ET dans
	// `originalLines` (contenu intact), apparié par rang — comme les blocs de
	// code, pour survivre à une formule $$ sur plusieurs lignes placée avant.
	const courbeBlocks = findCourbeBlocks(lines);
	const originalCourbeBlocks = findCourbeBlocks(originalLines);
	// Bloc ```figure : même appariement par rang que ```courbe
	const figureBlocks = findFigureBlocks(lines);
	const originalFigureBlocks = findFigureBlocks(originalLines);
	// Blocs ```barres / ```circulaire : même appariement par rang que ```courbe
	const statChartBlocks = findStatChartBlocks(lines);
	const originalStatChartBlocks = findStatChartBlocks(originalLines);

	// =========================================================================
	// CODE BLOCK LINE INDEX MISMATCH FIX
	// =========================================================================
	// PROBLEM: Math extraction can REDUCE line counts when multi-line block math
	// ($$...\n...\n...$$) collapses into a single placeholder line.
	//
	// Example: If originalLines has 106 lines and extractMath produces 101 lines,
	// a code block at originalLines[105] would be at lines[100].
	//
	// Previously, findCodeBlocks was only called on originalLines, returning
	// code block ranges like {startIndex: 105, endIndex: 126}. But the main loop
	// iterates over `lines` (101 elements, indices 0-100), so the condition
	// `i >= 105` was NEVER true, causing the "```" fence at lines[100] to be
	// parsed as a paragraph instead of a code block.
	//
	// When the inline parser encountered the unclosed "```" in paragraph mode,
	// the backtick regex caused catastrophic backtracking, freezing the parser.
	//
	// SOLUTION: Find code blocks in BOTH arrays:
	// - codeBlocks (from lines): indices match the loop, used for detection
	// - originalCodeBlocks (from originalLines): used for content extraction
	//   to preserve original math expressions (not placeholders) in code blocks
	//
	// We map between them by index: the Nth code block in `lines` corresponds
	// to the Nth code block in `originalLines`.
	// =========================================================================
	// Les lignes d'un bloc ```courbe sont masquées pour la recherche des blocs
	// de code : sinon un ```courbe NON FERMÉ ouvrirait un bloc de code qui
	// avalerait la suite du document (même nombre de lignes : indices intacts).
	const maskCourbe = (source: string[], ranges: { startIndex: number; endIndex: number }[]) =>
		source.map((line, index) =>
			ranges.some((r) => index >= r.startIndex && index <= r.endIndex) ? '' : line
		);
	// Tous les blocs spéciaux sont masqués (Q63) : un ```variation non fermé
	// ouvrait sinon un bloc de code qui avalait la suite du document
	const codeBlocks = findCodeBlocks(
		maskCourbe(lines, [
			...variationBlocks,
			...probTreeBlocks,
			...trigCircleBlocks,
			...numberLineBlocks,
			...qrBlocks,
			...scratchBlocks,
			...horlogeBlocks,
			...tortueBlocks,
			...calculBlocks,
			...robotBlocks,
			...labyrintheBlocks,
			...rayerBlocks,
			...traverserBlocks,
			...yohakuBlocks,
			...tableurBlocks,
			...echiquierBlocks,
			...motifBlocks,
			...pythonAEcrireBlocks,
			...engrenagesBlocks,
			...triBlocks,
			...partageBlocks,
			...espaceBlocks,
			...operationBlocks,
			...collectionBlocks,
			...monnaieBlocks,
			...schemaBarresBlocks,
			...choiceBlocks,
			...rangerBlocks,
			...associerBlocks,
			...trousBlocks,
			...courbeBlocks,
			...figureBlocks,
			...statChartBlocks
		])
	);
	const originalCodeBlocks = findCodeBlocks(
		maskCourbe(originalLines, [
			...findVariationBlocks(originalLines),
			...findProbTreeBlocks(originalLines),
			...findTrigCircleBlocks(originalLines),
			...findNumberLineBlocks(originalLines),
			...findQrBlocks(originalLines),
			...findScratchBlocks(originalLines),
			...findHorlogeBlocks(originalLines),
			...findTortueBlocks(originalLines),
			...findCalculBlocks(originalLines),
			...findRobotBlocks(originalLines),
			...findLabyrintheBlocks(originalLines),
			...findRayerBlocks(originalLines),
			...findTraverserBlocks(originalLines),
			...findYohakuBlocks(originalLines),
			...findTableurBlocks(originalLines),
			...findEchiquierBlocks(originalLines),
			...findMotifBlocks(originalLines),
			...findPythonAEcrireBlocks(originalLines),
			...findEngrenagesBlocks(originalLines),
			...findTriBlocks(originalLines),
			...findPartageBlocks(originalLines),
			...findEspaceBlocks(originalLines),
			...findOperationBlocks(originalLines),
			...findCollectionBlocks(originalLines),
			...findMonnaieBlocks(originalLines),
			...findSchemaBarresBlocks(originalLines),
			...findChoiceBlocks(originalLines),
			...findRangerBlocks(originalLines),
			...findAssocierBlocks(originalLines),
			...findTrousBlocks(originalLines),
			...originalCourbeBlocks,
			...originalFigureBlocks,
			...originalStatChartBlocks
		])
	);
	const blockquoteBlocks = findBlockquoteBlocks(lines);
	const listBlocks = findListBlocks(lines);
	const tableBlocks = findTableBlocksWithDirective(lines);

	/**
	 * `:colonnes N` → index de la liste qu'il annonce (lignes vides tolérées),
	 * ou null s'il n'est suivi d'aucune liste : il reste alors du texte visible.
	 */
	const listAfterColumnsMarker = (index: number): number | null => {
		if (parseColumnsMarker(lines[index]) === null) return null;
		let next = index + 1;
		while (next < lines.length && lines[next].trim() === '') next++;
		return listBlocks.some(([start]) => start === next) ? next : null;
	};
	let pendingColumns: number | null = null;

	while (i < lines.length) {
		const line = lines[i];

		// Skip empty lines
		if (line.trim() === '') {
			i++;
			continue;
		}

		// PRIORITY 1a-1d: ```variation, ```probtree, ```trig, ```line
		// (contenu verbatim, priorité sur les blocs de code)
		const special = specialBlockAt(i);
		if (special) {
			const { range, parse, language } = special;
			// Les parseurs lisent jusqu'à `end` EXCLU (la fence de fin) : un bloc
			// non fermé (Q63) perdait sinon sa dernière ligne
			const closed = isSpecialBlockEnd(lines[range.endIndex]) && range.endIndex > range.startIndex;
			const result = parse(lines, range.startIndex, closed ? range.endIndex : range.endIndex + 1);
			if (result.node) {
				// ```trig porte ses erreurs dans le nœud (message au prof,
				// « Figure indisponible » à l'élève), comme ```courbe
				blocks.push(result.node);
			} else {
				// Invalide : sa source en bloc de code, plus un trou sans un mot (Q64)
				blocks.push({
					type: 'code-block',
					language,
					code: lines
						.slice(range.startIndex + 1, closed ? range.endIndex : range.endIndex + 1)
						.join('\n')
				});
			}
			i = range.endIndex + 1;
			continue;
		}

		// PRIORITY 1d bis: bloc ```courbe — TOUJOURS un nœud, même en erreur (Q48) :
		// le renderer montre le message à l'auteur et un cadre neutre à l'élève.
		const courbeBlock = courbeBlocks.find((range) => i >= range.startIndex && i <= range.endIndex);
		if (courbeBlock) {
			const original = originalCourbeBlocks[courbeBlocks.indexOf(courbeBlock)];
			blocks.push(
				original
					? parseCourbe(originalLines, original.startIndex, original.endIndex)
					: parseCourbe(lines, courbeBlock.startIndex, courbeBlock.endIndex)
			);
			i = courbeBlock.endIndex + 1;
			continue;
		}

		// PRIORITY 1d ter: bloc ```figure — TOUJOURS un nœud, même en erreur (Q48)
		const figureBlock = figureBlocks.find((range) => i >= range.startIndex && i <= range.endIndex);
		if (figureBlock) {
			const original = originalFigureBlocks[figureBlocks.indexOf(figureBlock)];
			blocks.push(
				original
					? parseFigure(originalLines, original.startIndex, original.endIndex)
					: parseFigure(lines, figureBlock.startIndex, figureBlock.endIndex)
			);
			i = figureBlock.endIndex + 1;
			continue;
		}

		// PRIORITY 1d quater: blocs ```barres / ```circulaire — TOUJOURS un nœud (Q48)
		const statChartBlock = statChartBlocks.find(
			(range) => i >= range.startIndex && i <= range.endIndex
		);
		if (statChartBlock) {
			const original = originalStatChartBlocks[statChartBlocks.indexOf(statChartBlock)];
			blocks.push(
				original
					? parseStatChart(originalLines, original.startIndex, original.endIndex)
					: parseStatChart(lines, statChartBlock.startIndex, statChartBlock.endIndex)
			);
			i = statChartBlock.endIndex + 1;
			continue;
		}

		// PRIORITY 1e: Check if this line is part of a code block (highest priority)
		// Uses codeBlocks (from `lines`) for detection - indices match the loop variable `i`
		const codeBlock = codeBlocks.find((range) => i >= range.startIndex && i <= range.endIndex);
		if (codeBlock) {
			// Map to the corresponding block in originalLines for content extraction.
			// This ensures math expressions like $x^2$ are preserved verbatim in code,
			// not replaced with §M:N§ placeholders.
			const codeBlockIndex = codeBlocks.indexOf(codeBlock);
			const originalBlock = originalCodeBlocks[codeBlockIndex];
			if (originalBlock) {
				const code = parseCodeBlock(
					originalLines,
					originalBlock.startIndex,
					originalBlock.endIndex
				);
				if (code) {
					blocks.push(code);
				}
			} else {
				// Fallback: if mapping fails, parse from `lines` (may contain placeholders)
				const code = parseCodeBlock(lines, codeBlock.startIndex, codeBlock.endIndex);
				if (code) {
					blocks.push(code);
				}
			}
			i = codeBlock.endIndex + 1;
			continue;
		}

		// PRIORITY 2: Check if this line is part of a blockquote block
		const blockquoteBlock = blockquoteBlocks.find(([start, end]) => i >= start && i <= end);
		if (blockquoteBlock) {
			const [start, end] = blockquoteBlock;
			const blockquoteLines = lines.slice(start, end + 1);
			// Extract content without > markers
			// Encadré typé `> [!rappel]` : marqueur retiré du contenu (ADR 0017)
			const {
				callout,
				activity,
				lines: contentLines
			} = extractCalloutMarker(extractBlockquoteContent(blockquoteLines), options);
			// Parse the extracted content recursively
			const children = parseBlocks(contentLines, placeholders, options);

			// Create blockquote node with parsed children
			const processedBlockquote: BlockquoteNode = {
				type: 'blockquote',
				children,
				...(callout && { callout }),
				...(activity && { activity })
			};
			blocks.push(processedBlockquote);
			i = end + 1;
			continue;
		}

		// `:colonnes N` juste avant une liste : on le consomme et on l'applique à la liste
		const listAfterMarker = listAfterColumnsMarker(i);
		if (listAfterMarker !== null) {
			pendingColumns = parseColumnsMarker(lines[i]);
			i = listAfterMarker;
			continue;
		}

		// Check if this line is part of a list block
		const listBlock = listBlocks.find(([start, end]) => i >= start && i <= end);
		if (listBlock) {
			const [start, end] = listBlock;
			const listLines = lines.slice(start, end + 1);
			const lists = parseList(listLines);
			// Seule la première liste du bloc suit le marqueur ; `:colonnes 1` = liste normale
			if (pendingColumns !== null && pendingColumns > 1 && lists.length > 0) {
				lists[0].columns = pendingColumns;
			}
			pendingColumns = null;
			// Post-process lists to parse inline content
			const processedLists = lists.map((list) =>
				processListInlineContent(list, placeholders, options)
			);
			blocks.push(...processedLists);
			i = end + 1;
			continue;
		}

		// Check if this line is part of a table block (including :table-h directive)
		const tableBlock = tableBlocks.find(
			(block) => i >= (block.directiveIndex ?? block.startIndex) && i <= block.endIndex
		);
		if (tableBlock) {
			// Skip the :table-h directive line if we're on it
			if (tableBlock.directiveIndex !== undefined && i === tableBlock.directiveIndex) {
				i++;
				continue;
			}

			const tableLines = lines.slice(tableBlock.startIndex, tableBlock.endIndex + 1);
			const table = parseTable(tableLines, tableBlock.transpose, tableBlock.cross);
			if (table) {
				// Post-process table to restore math placeholders in cell content
				const processedTable = processTableCellContent(table, placeholders);
				blocks.push(processedTable);
			}
			i = tableBlock.endIndex + 1;
			continue;
		}

		// Check for standalone math placeholder (block or inline on its own line)
		if (isMathPlaceholder(line.trim())) {
			const placeholder = findPlaceholder(placeholders, line.trim());
			if (placeholder) {
				if (placeholder.isBlock) {
					// Block math: create a math-block node
					const exprInfo = extractExpressionMarker(placeholder.expression);
					blocks.push({
						type: 'math-block',
						expression: exprInfo.expression,
						syntax: placeholder.syntax,
						...(exprInfo.expressionName && { expressionName: exprInfo.expressionName })
					});
				} else {
					// Inline math on its own line: wrap in a paragraph
					const exprInfo = extractExpressionMarker(placeholder.expression);
					blocks.push({
						type: 'paragraph',
						children: [
							{
								type: 'math-inline',
								expression: exprInfo.expression,
								syntax: placeholder.syntax,
								...(exprInfo.expressionName && {
									expressionName: exprInfo.expressionName
								})
							}
						]
					});
				}
				i++;
				continue;
			}
		}

		// Check for image on its own line (linked or standard)
		const linkedImageMatch = line.match(LINKED_IMAGE_REGEX);
		const imageMatch = line.match(IMAGE_REGEX);
		if ((linkedImageMatch || imageMatch) && options.parseImages !== false) {
			const image = parseImageLine(line);
			if (image) {
				blocks.push(image);
				i++;
				continue;
			}
		}

		// Check for video on its own line (must start with !video[)
		const trimmedLine = line.trim();
		if (trimmedLine.startsWith('!video[')) {
			const video = parseVideoLine(trimmedLine);
			if (video) {
				blocks.push(video);
				i++;
				continue;
			}
		}

		// Check for heading
		const headingMatch = line.match(HEADING_REGEX);
		if (headingMatch) {
			const level = headingMatch[1].length; // Number of # characters
			const content = headingMatch[2].trim();
			const inlineContent = parseInlineContent(content, placeholders, options);

			blocks.push({
				type: 'heading',
				level: level as 1 | 2 | 3 | 4 | 5 | 6,
				children: inlineContent
			});
			i++;
			continue;
		}

		// Check for horizontal rule (ubumark uses -- not ---, ***, ___ which are bold+italic)
		if (/^-{2,}$/.test(line.trim())) {
			blocks.push({
				type: 'horizontal-rule'
			});
			i++;
			continue;
		}

		// Otherwise, collect paragraph lines
		//
		// ⚠️ La PREMIÈRE ligne est toujours prise (Q55) : arrivée ici, aucun bloc
		// ne l'a reconnue. Elle peut pourtant passer un garde d'arrêt ci-dessous
		// (`| a |` sans ligne d'alignement, ``` indenté…) ; sans cette prise,
		// rien n'était consommé et la boucle repartait sur la même ligne, sans fin.
		// Jamais vide : les lignes vides sont sautées en tête de boucle.
		const paragraphLines: string[] = [lines[i]];
		i++;
		while (
			i < lines.length &&
			lines[i].trim() !== '' &&
			!isCodeFence(lines[i]) &&
			!isBlockquoteLine(lines[i]) &&
			!isListItem(lines[i]) &&
			!isTableRow(lines[i]) &&
			!isAlignmentRow(lines[i]) &&
			!isHeading(lines[i]) &&
			!isHorizontalRule(lines[i]) &&
			!isMathPlaceholder(lines[i].trim()) &&
			listAfterColumnsMarker(i) === null
		) {
			paragraphLines.push(lines[i]);
			i++;
		}

		{
			const paragraphText = paragraphLines.join('\n');
			// Check if paragraph contains block math - if so, split into separate blocks
			if (containsBlockMath(paragraphText, placeholders)) {
				const splitBlocks = parseContentWithBlockMath(paragraphText, placeholders, options);
				blocks.push(...splitBlocks);
			} else {
				const paragraph = parseParagraph(paragraphText, placeholders, options);
				blocks.push(paragraph);
			}
		}
	}

	return blocks;
}

// ============================================================================
// PARAGRAPH PARSING
// ============================================================================

/**
 * Parse a paragraph (inline content)
 *
 * Handles:
 * - Bold, italic, code formatting
 * - Inline math (via placeholders)
 * - Plain text
 *
 * @param text - Paragraph text
 * @param placeholders - Math placeholders
 * @param options - Parse options
 * @returns ParagraphNode
 */
function parseParagraph(
	text: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): ParagraphNode {
	const children = parseInlineContent(text, placeholders, options);

	return {
		type: 'paragraph',
		children
	};
}

/**
 * Parse inline content (text with formatting)
 *
 * This is where we handle bold, italic, code, and math placeholders.
 *
 * IMPORTANT: We parse formatting FIRST on the full text (with placeholders intact),
 * then split text nodes that contain placeholders. This allows formatting to span
 * across math expressions, e.g., **bold $math$ text** works correctly.
 *
 * @param text - Text with inline formatting
 * @param placeholders - Math placeholders
 * @param options - Parse options
 * @returns Array of inline nodes
 */
function parseInlineContent(
	text: string,
	placeholders: MathPlaceholder[],
	_options: ParseOptions
): InlineNode[] {
	// Step 1: Parse formatting on the full text (placeholders are treated as regular text)
	const formattedNodes = parseTextFormatting(text);

	// Step 2: For each text node, split by placeholders if needed
	const nodes: InlineNode[] = [];

	for (const node of formattedNodes) {
		if (node.type === 'text') {
			// Check if this text node contains any placeholders
			const hasPlaceholders = placeholders.some((p) => node.content.includes(p.placeholder));

			if (hasPlaceholders) {
				// Split this text node by placeholders
				const segments = splitTextWithPlaceholders(node.content, placeholders);
				let unknownPlaced = false;

				for (const segment of segments) {
					if (typeof segment === 'string') {
						// Preserve formatting from the original node
						if (segment.length > 0) {
							nodes.push({
								type: 'text',
								content: segment,
								...(node.bold && { bold: true }),
								...(node.italic && { italic: true }),
								...(node.code && { code: true }),
								...(node.strikethrough && { strikethrough: true }),
								...(node.highlight && { highlight: true }),
								...(node.detail && { detail: node.detail }),
								...(node.lexicon && { lexicon: node.lexicon }),
								...(node.color && { color: node.color }),
								// Le message au prof ne se répète pas sur chaque morceau
								...(node.unknownClasses &&
									!unknownPlaced && { unknownClasses: node.unknownClasses })
							});
							if (node.unknownClasses) unknownPlaced = true;
						}
					} else {
						// Math placeholder → inline math node
						const exprInfo = extractExpressionMarker(segment.expression);
						nodes.push({
							type: 'math-inline',
							expression: exprInfo.expression,
							syntax: segment.syntax,
							...(exprInfo.expressionName && {
								expressionName: exprInfo.expressionName
							}),
							// Une formule dans un détail en ligne en hérite le type, et la couleur
							...(node.detail && { detail: node.detail }),
							...(node.color && { color: node.color }),
							// Dans du gras, elle est en gras (V401)
							...(node.bold && { bold: true })
						});
					}
				}
			} else {
				// No placeholders, keep node as-is
				nodes.push(node);
			}
		} else {
			// Non-text nodes (blank, link, hashtag, mention, line-break, etc.) pass through
			nodes.push(node);
		}
	}

	return nodes;
}

/**
 * Parse text for blanks ({{blank:N}})
 *
 * Extracts blank placeholders from text and returns an array of
 * text segments and BlankNodes. Text segments will be further processed
 * for formatting (bold, italic, code).
 *
 * @param text - Text possibly containing {{blank:N}} syntax
 * @returns Array of strings (text segments) and BlankNodes
 */
function parseTextForBlanks(text: string): (string | BlankNode)[] {
	if (!text) return [];

	const results: (string | BlankNode)[] = [];
	let position = 0;

	// Reset regex state for global matching
	const blankRegex = new RegExp(BLANK_REGEX.source, 'g');
	let match: RegExpExecArray | null;

	while ((match = blankRegex.exec(text)) !== null) {
		// Add text segment before this blank
		if (match.index > position) {
			results.push(text.substring(position, match.index));
		}

		// Add blank node with parsed index
		const index = parseInt(match[1], 10);
		results.push({
			type: 'blank',
			index
		});

		position = match.index + match[0].length;
	}

	// Add remaining text after last blank
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text for links ([text](url) or [text](url "title"))
 *
 * Extracts markdown links from text and returns an array of
 * text segments and LinkNodes. Text segments will be further processed
 * for formatting (bold, italic, code).
 *
 * Note: Uses negative lookbehind to not match images (![alt](url)).
 *
 * @param text - Text possibly containing [text](url) syntax
 * @returns Array of strings (text segments) and LinkNodes
 */
function parseTextForLinks(text: string): (string | LinkNode)[] {
	if (!text) return [];

	const results: (string | LinkNode)[] = [];
	let position = 0;

	// Reset regex state for global matching
	const linkRegex = new RegExp(LINK_REGEX.source, 'g');
	let match: RegExpExecArray | null;

	while ((match = linkRegex.exec(text)) !== null) {
		// Add text segment before this link
		if (match.index > position) {
			results.push(text.substring(position, match.index));
		}

		// Add link node
		const linkNode: LinkNode = {
			type: 'link',
			text: match[1], // link text
			url: match[2] // URL
		};

		// Add optional title if present
		if (match[3]) {
			linkNode.title = match[3];
		}

		results.push(linkNode);
		position = match.index + match[0].length;
	}

	// Add remaining text after last link
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text for hashtags (#tag)
 *
 * Extracts hashtag markers from text and returns an array of
 * text segments and HashtagNodes. Text segments will be further processed
 * for formatting (bold, italic, code).
 *
 * @param text - Text possibly containing #tag syntax
 * @returns Array of strings (text segments) and HashtagNodes
 */
function parseTextForHashtags(text: string): (string | HashtagNode)[] {
	if (!text) return [];

	const results: (string | HashtagNode)[] = [];
	let position = 0;

	// Reset regex state for global matching
	const hashtagRegex = new RegExp(HASHTAG_REGEX.source, 'g');
	let match: RegExpExecArray | null;

	while ((match = hashtagRegex.exec(text)) !== null) {
		// Add text segment before this hashtag
		if (match.index > position) {
			results.push(text.substring(position, match.index));
		}

		// Add hashtag node
		const hashtagNode: HashtagNode = {
			type: 'hashtag',
			tag: match[1] // tag name without #
		};

		results.push(hashtagNode);
		position = match.index + match[0].length;
	}

	// Add remaining text after last hashtag
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text for mentions (@username)
 *
 * Extracts mention markers from text and returns an array of
 * text segments and MentionNodes. Text segments will be further processed
 * for formatting (bold, italic, code).
 *
 * Note: Uses negative lookbehind to not match emails (user@example.com).
 *
 * @param text - Text possibly containing @username syntax
 * @returns Array of strings (text segments) and MentionNodes
 */
function parseTextForMentions(text: string): (string | MentionNode)[] {
	if (!text) return [];

	const results: (string | MentionNode)[] = [];
	let position = 0;

	// Reset regex state for global matching
	const mentionRegex = new RegExp(MENTION_REGEX.source, 'g');
	let match: RegExpExecArray | null;

	while ((match = mentionRegex.exec(text)) !== null) {
		// Add text segment before this mention
		if (match.index > position) {
			results.push(text.substring(position, match.index));
		}

		// Add mention node
		const mentionNode: MentionNode = {
			type: 'mention',
			username: match[1] // username without @
		};

		results.push(mentionNode);
		position = match.index + match[0].length;
	}

	// Add remaining text after last mention
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text for hint references ({{hint:id}})
 *
 * Extracts hint reference markers from text and returns an array of
 * text segments and HintReferenceNodes. Text segments will be further processed
 * for formatting (bold, italic, code).
 *
 * @param text - Text possibly containing {{hint:id}} syntax
 * @returns Array of strings (text segments) and HintReferenceNodes
 */
function parseTextForHints(text: string): (string | HintReferenceNode)[] {
	if (!text) return [];

	const results: (string | HintReferenceNode)[] = [];
	let position = 0;

	// Reset regex state for global matching
	const hintRegex = new RegExp(HINT_REFERENCE_REGEX.source, 'g');
	let match: RegExpExecArray | null;

	while ((match = hintRegex.exec(text)) !== null) {
		// Add text segment before this hint reference
		if (match.index > position) {
			results.push(text.substring(position, match.index));
		}

		// Add hint reference node
		const hintNode: HintReferenceNode = {
			type: 'hint-reference',
			hintId: match[1] // hint ID without "hint:" prefix
		};

		results.push(hintNode);
		position = match.index + match[0].length;
	}

	// Add remaining text after last hint reference
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text for internal links ([[type:uuid|label]])
 *
 * Extracts internal link markers from text and returns an array of
 * text segments and InternalLinkNodes. Only valid reference types
 * (chapter, document, exercise, assessment) and valid UUIDs are recognized.
 *
 * @param text - Text possibly containing [[type:uuid|label]] syntax
 * @returns Array of strings (text segments) and InternalLinkNodes
 */
function parseTextForInternalLinks(
	text: string
): (string | InternalLinkNode | CurriculumPointNode)[] {
	if (!text) return [];

	const results: (string | InternalLinkNode | CurriculumPointNode)[] = [];
	let position = 0;

	// Reset regex state for global matching
	const internalLinkRegex = new RegExp(INTERNAL_LINK_REGEX.source, 'gi');
	let match: RegExpExecArray | null;

	while ((match = internalLinkRegex.exec(text)) !== null) {
		const referenceType = match[1].toLowerCase();
		const uuid = match[2].toLowerCase();
		// Sélection d'exercices d'une fiche (`#3,5-7`), sans son `#`.
		const selection = match[3] ? match[3].slice(1) : undefined;
		const label = match[4];

		// Pastille de point du programme (cahier de texte) : même grammaire, autre nœud.
		if (referenceType === 'point' && !selection && label.trim().length > 0) {
			if (match.index > position) {
				results.push(text.substring(position, match.index));
			}
			const pointNode: CurriculumPointNode = { type: 'curriculum-point', uuid, label };
			results.push(pointNode);
			position = match.index + match[0].length;
			continue;
		}

		// Only parse if type is valid and label is not empty
		if (
			VALID_INTERNAL_LINK_TYPES.includes(referenceType as InternalLinkReferenceType) &&
			label.trim().length > 0
		) {
			// Add text segment before this internal link
			if (match.index > position) {
				results.push(text.substring(position, match.index));
			}

			// Add internal link node
			const internalLinkNode: InternalLinkNode = {
				type: 'internal-link',
				referenceType: referenceType as InternalLinkReferenceType,
				uuid,
				...(selection ? { selection } : {}),
				label
			};

			results.push(internalLinkNode);
			position = match.index + match[0].length;
		}
		// If invalid type or empty label, we skip this match and let it remain as plain text
	}

	// Add remaining text after last internal link
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text for hard line breaks
 *
 * Detects two syntaxes:
 * - Backslash at end of line: `\\\n` or `\\` at end of text
 * - Two or more spaces at end of line: `  \n`
 *
 * @param text - Text possibly containing hard break syntax
 * @returns Array of strings (text segments) and LineBreakNodes
 */
function parseTextForHardbreaks(text: string): (string | LineBreakNode)[] {
	if (!text) return [];

	const results: (string | LineBreakNode)[] = [];
	let position = 0;

	// Regex to find hard breaks:
	// - \\ followed by \n (backslash + newline)
	// - \\ at end of string (backslash at end)
	// - 2+ spaces followed by \n
	const hardbreakRegex = /\\(?:\n|$)|[ ]{2,}\n/g;
	let match: RegExpExecArray | null;

	while ((match = hardbreakRegex.exec(text)) !== null) {
		// Add text segment before this hard break
		if (match.index > position) {
			results.push(text.substring(position, match.index));
		}

		// Add hard break node
		const lineBreakNode: LineBreakNode = {
			type: 'line-break',
			hard: true
		};

		results.push(lineBreakNode);
		position = match.index + match[0].length;
	}

	// Add remaining text after last hard break
	if (position < text.length) {
		results.push(text.substring(position));
	}

	return results;
}

/**
 * Parse text formatting (bold, italic, code) for a single text segment
 *
 * Parses markdown inline formatting and returns text nodes with appropriate properties.
 * Priority order: code > bold > italic (to avoid conflicts)
 *
 * @param text - Plain text possibly with markdown formatting
 * @returns Array of text nodes with formatting
 */
function parseTextFormattingSegment(text: string): InlineNode[] {
	if (!text) return [];

	const nodes: InlineNode[] = [];
	let position = 0;

	// Combined regex to find all formatting markers
	// Matches: `code`, -/-strikethrough-/-, ==highlight==, ***bold+italic***, ___bold+italic___, **bold**, __bold__, *italic*, _italic_
	// Order matters: ***bold+italic*** and ___bold+italic___ must come before **bold**, __bold__, *italic*, _italic_
	// Gras et italique passent par-dessus un code entier : le `_` de `**voir `nb_termes`**` ne les
	// arrête pas (V368). Les trois branches s'excluent (un accent grave seul n'est lu que par la
	// dernière) : pas de retour en arrière exponentiel.
	const formatRegex =
		/(`[^`]+`)|(-\/-)(.+?)-\/-|(==)(.+?)==|(\*\*\*)(.+?)\*\*\*|(___)(.+?)___|(\*\*|__)((?:`[^`]+`|[^*_`]|`(?![^`]+`))+)\10|(\*|_)((?:`[^`]+`|[^*_`]|`(?![^`]+`))+)\12/g;
	let match: RegExpExecArray | null;

	/**
	 * Apply a set of inline-formatting flags to the parsed tree of `content`.
	 * Recurses so that an italic span (or bold, strike, highlight) containing
	 * `\`code\`` keeps the code formatting. Without this, the outer regex
	 * captures `*foo \`bar\` baz*` as a single italic text node and the
	 * backticks survive as literal text.
	 */
	const applyFormat = (
		content: string,
		flags: Partial<
			Pick<InlineNode & { type: 'text' }, 'bold' | 'italic' | 'strikethrough' | 'highlight'>
		>
	): InlineNode[] => {
		const inner = parseTextFormattingSegment(content);
		return inner.map((node) => (node.type === 'text' ? { ...node, ...flags } : node));
	};

	while ((match = formatRegex.exec(text)) !== null) {
		// Add unformatted text before this match
		if (match.index > position) {
			nodes.push({
				type: 'text',
				content: text.substring(position, match.index)
			});
		}

		if (match[1]) {
			// Code: `content` — leaf, never recurses (backtick content is literal)
			const content = match[1].slice(1, -1);
			nodes.push({
				type: 'text',
				content,
				code: true
			});
		} else if (match[2] && match[3]) {
			// Strikethrough: -/-content-/-
			nodes.push(...applyFormat(match[3], { strikethrough: true }));
		} else if (match[4] && match[5]) {
			// Highlight: ==content==
			nodes.push(...applyFormat(match[5], { highlight: true }));
		} else if (match[6] && match[7]) {
			// Bold+Italic: ***content***
			nodes.push(...applyFormat(match[7], { bold: true, italic: true }));
		} else if (match[8] && match[9]) {
			// Bold+Italic: ___content___
			nodes.push(...applyFormat(match[9], { bold: true, italic: true }));
		} else if (match[10] && match[11]) {
			// Bold: **content** or __content__
			nodes.push(...applyFormat(match[11], { bold: true }));
		} else if (match[12] && match[13]) {
			// Italic: *content* or _content_
			nodes.push(...applyFormat(match[13], { italic: true }));
		}

		position = match.index + match[0].length;
	}

	// Add remaining unformatted text
	if (position < text.length) {
		nodes.push({
			type: 'text',
			content: text.substring(position)
		});
	}

	return nodes.length > 0 ? nodes : [{ type: 'text', content: text }];
}

/**
 * Parse text formatting (bold, italic, code) with blank, hint, internal-link, link, hashtag, and mention support
 *
 * Processing pipeline:
 * 1. Extract {{blank:N}} placeholders
 * 2. Extract {{hint:id}} references
 * 3. Extract [[type:uuid|label]] internal links
 * 4. Extract [text](url) links
 * 5. Extract #hashtags
 * 6. Extract @mentions
 * 7. Extract hard line breaks
 * 8. Parse remaining text for formatting (bold, italic, code)
 *
 * Priority order: blanks > hints > internal-links > links > hashtags > mentions > hardbreaks > code > bold > italic
 *
 * @param text - Plain text possibly with markdown formatting, blanks, hints, internal links, links, hashtags, and mentions
 * @returns Array of inline nodes (text, blank, hint-reference, internal-link, link, hashtag, mention)
 */
function parseTextFormatting(text: string): InlineNode[] {
	// Étape 0 : marquages en ligne `[texte]{.classe …}` — détail de correction
	// (ADR 0017), mot du dictionnaire, couleur (ADR 0042). Deux passes du même
	// motif : la première lit le marquage extérieur, la seconde celui qu'il
	// contient (`[le [grand]{.rouge} cône]{.bleu}`). Le texte suit ensuite le
	// pipeline ordinaire, puis chaque nœud reçoit les marques.
	return parseWithSpanMarks(text, SPAN_MARK_REGEX, OUTER_BOUNDS, parseInnerSpanMarks, spanMarkOf);
}

/** Seconde passe de {@link parseTextFormatting} : le marquage intérieur. */
function parseInnerSpanMarks(text: string): InlineNode[] {
	return parseWithSpanMarks(
		text,
		SPAN_MARK_REGEX,
		INNER_BOUNDS,
		parseTextFormattingCore,
		spanMarkOf
	);
}

/**
 * Marque d'un marquage `{.…}`. Une marque déjà posée par un marquage
 * intérieur l'emporte (la couleur la plus proche gagne). Classe inconnue : le
 * texte est gardé sans crochets ni marque, et le premier nœud du passage
 * retient les classes inconnues pour le message au prof (Q1 du 2026-11-20).
 */
function spanMarkOf(match: RegExpExecArray): (node: TextNode) => TextNode {
	const { detail, lexicon, color, unknown } = parseSpanClasses(match[2]);
	let unknownPending = unknown.length > 0;
	return (node) => {
		const marked: TextNode = { ...node };
		if (detail && !marked.detail) marked.detail = detail;
		if (lexicon && !marked.lexicon) marked.lexicon = lexicon;
		if (color && !marked.color) marked.color = color;
		if (unknownPending) {
			marked.unknownClasses = [...(marked.unknownClasses ?? []), ...unknown];
			unknownPending = false;
		}
		return marked;
	};
}

/**
 * Plages de bornes (zone à usage privé d'Unicode), une par passe : un détail
 * peut contenir un mot marqué, les deux passes s'imbriquent. Dans une plage,
 * le premier code ferme, les suivants ouvrent (un par marquage).
 */
const OUTER_BOUNDS = 0xe000;
const INNER_BOUNDS = 0xe800;
const BOUNDS_SIZE = 0x800;

/**
 * Marquages `[texte]{.…}` lus SANS couper la mise en forme qui les entoure
 * (L16 : `**un [mot]{.def} pair**` restait en `**` littéraux). Chaque
 * marquage est remplacé par son texte entre deux bornes invisibles (zone à
 * usage privé d'Unicode) ; `parse` lit la mise en forme sur le texte entier ;
 * puis les nœuds texte sont redécoupés aux bornes et ceux du dedans reçoivent
 * la marque. Le code en ligne est masqué : un marqueur n'y est jamais lu. Une
 * borne restée dans un autre nœud (texte d'un lien) y est effacée.
 */
function parseWithSpanMarks(
	text: string,
	regex: RegExp,
	bounds: number,
	parse: (text: string) => InlineNode[],
	markOf: (match: RegExpExecArray) => ((node: TextNode) => TextNode) | null
): InlineNode[] {
	if (!text) return [];
	// Un caractère de la plage déjà présent dans la source serait pris pour une borne
	text = text.replace(boundsRegex(bounds), '');

	const marks: Array<(node: TextNode) => TextNode> = [];
	const masked = maskSpans(text, [INLINE_CODE_REGEX]);
	const markRegex = new RegExp(regex.source, regex.flags);
	let withBounds = '';
	let position = 0;
	let match: RegExpExecArray | null;
	while ((match = markRegex.exec(masked)) !== null) {
		const mark = markOf(match);
		if (!mark || marks.length + 1 >= BOUNDS_SIZE) continue;
		const inner = text.slice(match.index + 1, match.index + 1 + match[1].length);
		withBounds +=
			text.slice(position, match.index) +
			String.fromCharCode(bounds + 1 + marks.length) +
			inner +
			String.fromCharCode(bounds);
		marks.push(mark);
		position = match.index + match[0].length;
	}
	if (marks.length === 0) return parse(text);
	withBounds += text.slice(position);

	const nodes: InlineNode[] = [];
	let current: ((node: TextNode) => TextNode) | null = null;
	for (const node of parse(withBounds)) {
		if (node.type !== 'text') {
			nodes.push(stripSpanBounds(node, bounds));
			continue;
		}
		let segment = '';
		const flush = () => {
			if (segment.length === 0) return;
			const piece: TextNode = { ...node, content: segment };
			nodes.push(current ? current(piece) : piece);
			segment = '';
		};
		for (const char of node.content) {
			const code = char.charCodeAt(0);
			if (code === bounds) {
				flush();
				current = null;
			} else if (code > bounds && code < bounds + BOUNDS_SIZE) {
				flush();
				current = marks[code - bounds - 1] ?? null;
			} else {
				segment += char;
			}
		}
		flush();
	}
	return nodes;
}

/** Les caractères de la plage de bornes d'une passe. */
function boundsRegex(bounds: number): RegExp {
	const first = bounds.toString(16);
	const last = (bounds + BOUNDS_SIZE - 1).toString(16);
	return new RegExp(`[\\u{${first}}-\\u{${last}}]`, 'gu');
}

/** Efface les bornes d'une passe des chaînes d'un nœud non textuel. */
function stripSpanBounds(node: InlineNode, bounds: number): InlineNode {
	const own = boundsRegex(bounds);
	if (!own.test(JSON.stringify(node))) return node;
	const cleaned: Record<string, unknown> = {};
	for (const [key, value] of Object.entries(node)) {
		cleaned[key] = typeof value === 'string' ? value.replace(own, '') : value;
	}
	return cleaned as unknown as InlineNode;
}

/**
 * Pipeline ordinaire : trous, indices, liens, hashtags, mentions, mise en forme.
 */
function parseTextFormattingCore(text: string): InlineNode[] {
	if (!text) return [];

	// Step 1: Extract blanks first
	const blankSegments = parseTextForBlanks(text);

	// Step 2-8: Process each segment through the pipeline
	const nodes: InlineNode[] = [];
	for (const blankSegment of blankSegments) {
		if (typeof blankSegment === 'string') {
			// Step 2: Extract hint references from text segment
			const hintSegments = parseTextForHints(blankSegment);

			for (const hintSegment of hintSegments) {
				if (typeof hintSegment === 'string') {
					// Step 3: Extract internal links from text segment
					const internalLinkSegments = parseTextForInternalLinks(hintSegment);

					for (const internalLinkSegment of internalLinkSegments) {
						if (typeof internalLinkSegment === 'string') {
							// Step 4: Extract regular links from text segment
							const linkSegments = parseTextForLinks(internalLinkSegment);

							for (const linkSegment of linkSegments) {
								if (typeof linkSegment === 'string') {
									// Step 5: Extract hashtags from text segment
									const hashtagSegments = parseTextForHashtags(linkSegment);

									for (const hashtagSegment of hashtagSegments) {
										if (typeof hashtagSegment === 'string') {
											// Step 6: Extract mentions from text segment
											const mentionSegments = parseTextForMentions(hashtagSegment);

											for (const mentionSegment of mentionSegments) {
												if (typeof mentionSegment === 'string') {
													// Step 7: Extract hard breaks from text segment
													const hardbreakSegments = parseTextForHardbreaks(mentionSegment);

													for (const hardbreakSegment of hardbreakSegments) {
														if (typeof hardbreakSegment === 'string') {
															// Step 8: Parse text formatting on remaining text
															const formatted = parseTextFormattingSegment(hardbreakSegment);
															nodes.push(...formatted);
														} else {
															// LineBreakNode - add directly
															nodes.push(hardbreakSegment);
														}
													}
												} else {
													// MentionNode - add directly
													nodes.push(mentionSegment);
												}
											}
										} else {
											// HashtagNode - add directly
											nodes.push(hashtagSegment);
										}
									}
								} else {
									// LinkNode - add directly
									nodes.push(linkSegment);
								}
							}
						} else {
							// InternalLinkNode - add directly
							nodes.push(internalLinkSegment);
						}
					}
				} else {
					// HintReferenceNode - add directly
					nodes.push(hintSegment);
				}
			}
		} else {
			// BlankNode - add directly
			nodes.push(blankSegment);
		}
	}

	return nodes;
}

// ============================================================================
// LIST POST-PROCESSING
// ============================================================================

/** Les blocs spéciaux lus aussi dans les items de liste (Q66) */
const SPECIAL_BLOCK_KINDS = [
	{
		is: isVariationBlockStart,
		find: findVariationBlocks,
		parse: parseVariationTable,
		language: 'variation'
	},
	{
		is: isProbTreeBlockStart,
		find: findProbTreeBlocks,
		parse: parseProbabilityTree,
		language: 'probtree'
	},
	{
		is: isTrigCircleBlockStart,
		find: findTrigCircleBlocks,
		parse: parseTrigCircle,
		language: 'trig'
	},
	{
		is: isNumberLineBlockStart,
		find: findNumberLineBlocks,
		parse: parseNumberLine,
		language: 'line'
	},
	{
		is: isQrBlockStart,
		find: findQrBlocks,
		parse: parseQr,
		language: 'qr'
	},
	{
		is: isEngrenagesBlockStart,
		find: findEngrenagesBlocks,
		parse: parseEngrenages,
		language: 'engrenages'
	},
	{
		is: isTriBlockStart,
		find: findTriBlocks,
		parse: parseTri,
		language: 'tri'
	},
	{
		is: isScratchBlockStart,
		find: findScratchBlocks,
		parse: parseScratch,
		language: 'scratch'
	},
	{
		is: isHorlogeBlockStart,
		find: findHorlogeBlocks,
		parse: parseHorloge,
		language: 'horloge'
	},
	{
		is: isTortueBlockStart,
		find: findTortueBlocks,
		parse: parseTortue,
		language: 'tortue'
	},
	{
		is: isCalculBlockStart,
		find: findCalculBlocks,
		parse: parseCalcul,
		language: 'calcul'
	},
	{
		is: isRobotBlockStart,
		find: findRobotBlocks,
		parse: parseRobot,
		language: 'robot'
	},
	{
		is: isLabyrintheBlockStart,
		find: findLabyrintheBlocks,
		parse: parseLabyrinthe,
		language: 'labyrinthe'
	},
	{
		is: isRayerBlockStart,
		find: findRayerBlocks,
		parse: parseRayer,
		language: 'rayer'
	},
	{
		is: isTraverserBlockStart,
		find: findTraverserBlocks,
		parse: parseTraverser,
		language: 'traverser'
	},
	{
		is: isYohakuBlockStart,
		find: findYohakuBlocks,
		parse: parseYohaku,
		language: 'yohaku'
	},
	{
		is: isTableurBlockStart,
		find: findTableurBlocks,
		parse: parseTableur,
		language: 'tableur'
	},
	{
		is: isEchiquierBlockStart,
		find: findEchiquierBlocks,
		parse: parseEchiquier,
		language: 'echiquier'
	},
	{
		is: isMotifBlockStart,
		find: findMotifBlocks,
		parse: parseMotif,
		language: 'motif'
	},
	{
		is: isPythonAEcrireBlockStart,
		find: findPythonAEcrireBlocks,
		parse: parsePythonAEcrire,
		language: 'python-a-ecrire'
	},
	{
		is: isPartageBlockStart,
		find: findPartageBlocks,
		parse: parsePartage,
		language: 'partage'
	},
	{
		is: isEspaceBlockStart,
		find: findEspaceBlocks,
		parse: parseEspace,
		language: 'cubes'
	},
	{
		is: isOperationBlockStart,
		find: findOperationBlocks,
		parse: parseOperation,
		language: 'operation'
	},
	{
		is: isCollectionBlockStart,
		find: findCollectionBlocks,
		parse: parseCollection,
		language: 'collection'
	},
	{
		is: isMonnaieBlockStart,
		find: findMonnaieBlocks,
		parse: parseMonnaie,
		language: 'monnaie'
	},
	{
		is: isSchemaBarresBlockStart,
		find: findSchemaBarresBlocks,
		parse: parseSchemaBarres,
		language: 'schema-barres'
	},
	// Écart L89 : des étiquettes à ranger dans un item de liste sortaient en code brut
	{
		is: isRangerBlockStart,
		find: findRangerBlocks,
		parse: parseRangerBlock,
		language: 'ranger'
	}
] as const;

/** Blocs lus hors des listes seulement (`SPECIALS`) */
const HORS_LISTE_LANGUAGES = ['choix', 'associer', 'trous'] as const;

type SpecialBlockLanguage =
	(typeof SPECIAL_BLOCK_KINDS)[number]['language'] | (typeof HORS_LISTE_LANGUAGES)[number];

/**
 * Langages des blocs dont la source INVALIDE devient un bloc de code (Q64). Un
 * `code-block` de l'un d'eux est donc un bloc refusé : lu par `pnpm check:ubumark`.
 */
export const SPECIAL_BLOCK_LANGUAGES: readonly string[] = [
	...SPECIAL_BLOCK_KINDS.map((kind) => kind.language),
	...HORS_LISTE_LANGUAGES
];

/**
 * Les blocs ```variation / ```probtree / ```trig / ```line ouverts en tête de
 * `lines` (Q66 dans les listes) : leur fin selon leur repérage, et leur nœud
 * — ou leur source en bloc de code s'ils sont invalides (Q64). null sinon.
 */
function specialBlockFromLines(lines: string[]): { node: BlockNode; endIndex: number } | null {
	const opener = lines[0];
	const kind = SPECIAL_BLOCK_KINDS.find((k) => k.is(opener));
	if (!kind) return null;
	const endIndex = kind.find(lines)[0]?.endIndex ?? 0;
	// Les parseurs lisent jusqu'à `end` EXCLU (la fence de fin)
	const closed = endIndex > 0 && isSpecialBlockEnd(lines[endIndex]);
	const end = closed ? endIndex : endIndex + 1;
	const node: BlockNode = kind.parse(lines, 0, end).node ?? {
		type: 'code-block',
		language: kind.language,
		code: lines.slice(1, end).join('\n')
	};
	return { node, endIndex };
}

/**
 * Parse content that may contain code blocks into block nodes
 *
 * Handles cases where list item continuations contain fenced code blocks.
 * Returns an array of BlockNode (paragraphs, code blocks, variation tables, probability trees).
 *
 * Special handling for:
 * - ```variation blocks → parsed as variation-table nodes
 * - ```probtree blocks → parsed as probability-tree nodes
 * - ```trig blocks → parsed as trig-circle nodes
 * - Other code blocks → parsed as code-block nodes
 *
 * @param content - Text content that may contain code blocks
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @returns Array of block nodes
 */

/**
 * Le texte d'un item de liste entre deux blocs de code : paragraphes, mais
 * aussi blocs ```courbe / ```figure / statistiques NON FERMÉS — le motif des
 * blocs de code exige une clôture, et sans ce repérage leur texte s'affichait
 * brut, ``` compris (Q25). Ils deviennent un nœud en erreur « bloc non
 * fermé », comme au premier niveau.
 */
function textWithUnclosedBlocks(
	text: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): BlockNode[] {
	const lines = text.split('\n');
	const opens = (line: string) =>
		isCourbeBlockStart(line.trim()) ||
		isFigureBlockStart(line.trim()) ||
		isStatChartBlockStart(line.trim()) !== null ||
		SPECIAL_BLOCK_KINDS.some((kind) => kind.is(line.trim()));
	const start = lines.findIndex(opens);

	const paragraph = (raw: string): BlockNode[] => {
		const trimmed = raw.trim();
		if (!trimmed) return [];
		return [{ type: 'paragraph', children: parseInlineContent(trimmed, placeholders, options) }];
	};
	if (start === -1) return paragraph(text);

	// Le bloc et ce qui suit, formules rendues à leur texte (comme un bloc fermé)
	const rest = lines.slice(start).map((line) => restoreMathPlaceholders(line.trim(), placeholders));
	const opener = rest[0];
	let node: BlockNode;
	let endIndex: number;
	// Blocs spéciaux (Q66) : le retrait RELATIF est gardé (les lignes d'un
	// tableau de variations sont en retrait sous leur en-tête)
	const margin = lines[start].length - lines[start].trimStart().length;
	const special = specialBlockFromLines(
		lines.slice(start).map((line) =>
			// Formules EXACTEMENT écrites, comme au premier niveau (Q62, revue)
			restoreRawMath(
				line.slice(Math.min(margin, line.length - line.trimStart().length)).trimEnd(),
				placeholders
			)
		)
	);
	if (special) {
		({ node, endIndex } = special);
	} else if (isCourbeBlockStart(opener)) {
		endIndex = findCourbeBlocks(rest)[0]?.endIndex ?? 0;
		node = parseCourbe(rest, 0, endIndex);
	} else if (isFigureBlockStart(opener)) {
		endIndex = findFigureBlocks(rest)[0]?.endIndex ?? 0;
		node = parseFigure(rest, 0, endIndex);
	} else {
		endIndex = findStatChartBlocks(rest)[0]?.endIndex ?? 0;
		node = parseStatChart(rest, 0, endIndex);
	}

	const after = lines.slice(start + endIndex + 1).join('\n');
	return [
		...paragraph(lines.slice(0, start).join('\n')),
		node,
		...textWithUnclosedBlocks(after, placeholders, options)
	];
}

/**
 * Le motif des blocs de code a-t-il pris pour fermé un bloc ```courbe /
 * ```figure / statistique que la règle du premier niveau (Q47) dirait NON
 * fermé ? Le motif saute un ```python intermédiaire jusqu'au ``` suivant :
 * le bloc avalait alors le code (Q52).
 *
 * Les lignes ne sont PAS rognées : une ligne en retrait continue une
 * instruction pour `bodyOpensParagraph`. Un écart avec `textWithUnclosedBlocks`
 * (qui rogne) penche donc toujours vers « fermé », l'ancien comportement.
 */
function swallowsForeignBlock(
	opener: string,
	code: string,
	placeholders: MathPlaceholder[]
): boolean {
	const lines = [
		opener,
		...code.split('\n').map((line) => restoreMathPlaceholders(line, placeholders)),
		'```'
	];
	const ranges = isCourbeBlockStart(opener)
		? findCourbeBlocks(lines)
		: isFigureBlockStart(opener)
			? findFigureBlocks(lines)
			: isStatChartBlockStart(opener) !== null
				? findStatChartBlocks(lines)
				: null;
	if (ranges === null) {
		// ```variation / probtree / trig / line (Q66) : leur repérage n'a pas
		// d'indicateur « fermé », mais s'arrête AVANT la dernière ligne quand
		// le ``` trouvé ferait lire du texte comme contenu
		const special = specialBlockFromLines(lines);
		return special !== null && special.endIndex !== lines.length - 1;
	}
	return !(ranges[0]?.closed && ranges[0].endIndex === lines.length - 1);
}

function parseContentWithCodeBlocks(
	content: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): BlockNode[] {
	const blocks: BlockNode[] = [];

	// Regex to find fenced code blocks (``` or ~~~)
	// Important: Use [ \t]* instead of \s* to avoid consuming newlines between blocks
	// `[\w-]` : un langage peut porter un tiret (```frequences-cumulees, ```objective-c)
	const codeBlockRegex = /^(`{3,}|~{3,})([\w-]*)\n([\s\S]*?)\n\1[ \t]*$/gm;

	let lastIndex = 0;
	let match: RegExpExecArray | null;

	// Reset regex state
	codeBlockRegex.lastIndex = 0;

	while ((match = codeBlockRegex.exec(content)) !== null) {
		// Bloc non fermé (Q52) : la ligne d'ouverture reste dans le texte, où
		// `textWithUnclosedBlocks` la lit, et la recherche reprend juste après
		const opener = match[1] + match[2];
		if (swallowsForeignBlock(opener, match[3], placeholders)) {
			codeBlockRegex.lastIndex = match.index + opener.length;
			continue;
		}

		// Add paragraph for content before this code block
		if (match.index > lastIndex) {
			blocks.push(
				...textWithUnclosedBlocks(content.slice(lastIndex, match.index), placeholders, options)
			);
		}

		const language = match[2] || undefined;
		const code = match[3];

		// Check for special block types
		if (language === 'variation') {
			// Parse as variation table
			const lines = ['```variation', ...code.split('\n'), '```'];
			const result = parseVariationTable(lines, 0, lines.length - 1);
			// Invalide : sa source, plus un trou sans un mot (Q64)
			blocks.push(
				result.node ?? { type: 'code-block', language, code: restoreRawMath(code, placeholders) }
			);
		} else if (language === 'probtree') {
			// Parse as probability tree
			// IMPORTANT: Restore math placeholders to original expressions (e.g., §M:0§ -> $R_1$)
			// because probtree content may contain math in event labels that was extracted earlier
			const restoredCode = restoreMathPlaceholders(code, placeholders);
			const lines = ['```probtree', ...restoredCode.split('\n'), '```'];
			const result = parseProbabilityTree(lines, 0, lines.length - 1);
			// Invalide : sa source, plus un trou sans un mot (Q64)
			blocks.push(
				result.node ?? { type: 'code-block', language, code: restoreRawMath(code, placeholders) }
			);
		} else if (language === 'trig') {
			// Cercle trigonométrique dans un item de liste (sinon : code brut à l'écran et dans le PDF)
			const restoredCode = restoreMathPlaceholders(code, placeholders);
			const lines = ['```trig', ...restoredCode.split('\n'), '```'];
			const result = parseTrigCircle(lines, 0, lines.length - 1);
			if (result.node) {
				blocks.push(result.node);
			}
		} else if (language === 'line') {
			// Droite graduée dans un item de liste (sinon : code brut à l'écran et dans le PDF) ;
			// invalide : sa source, comme au premier niveau (Q64)
			const restoredCode = restoreMathPlaceholders(code, placeholders);
			const lines = ['```line', ...restoredCode.split('\n'), '```'];
			const result = parseNumberLine(lines, 0, lines.length - 1);
			blocks.push(
				result.node ?? { type: 'code-block', language, code: restoreRawMath(code, placeholders) }
			);
		} else if (language === 'scratch') {
			// Programme Scratch dans un item de liste : toujours un nœud, même en erreur
			blocks.push(parseScratchContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'qr') {
			// QR code dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseQrContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'engrenages') {
			// Engrenages dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseEngrenagesContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'tri') {
			// Tri animé dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseTriContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'horloge') {
			// Horloge dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseHorlogeContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'tortue') {
			// Programme tortue dans un item de liste : toujours un nœud, même en erreur (Q48) ;
			// sans case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseTortueContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'calcul') {
			// Programme de calcul dans un item de liste : toujours un nœud, même en erreur (Q48) ;
			// sans case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseCalculContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'robot') {
			// Robot dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans case
			// (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseRobotContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'labyrinthe') {
			// Labyrinthe dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseLabyrintheContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'rayer') {
			// Grille à rayer dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseRayerContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'traverser') {
			// Grille à traverser dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseTraverserContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'python-a-ecrire') {
			// Programme Python dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parsePythonAEcrireContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'yohaku') {
			// Grille yohaku dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseYohakuContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'tableur') {
			// Feuille de tableur dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseTableurContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'echiquier') {
			// Échiquier dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans
			// case (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseEchiquierContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'motif') {
			// Motif dans un item de liste : toujours un nœud, même en erreur (Q48) ; sans case
			// (bloc en retrait), l'élève n'y répond pas
			blocks.push(parseMotifContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'partage') {
			// Partage dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parsePartageContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'cubes' || language === 'solide' || language === 'patron') {
			// Assemblage de cubes dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseEspaceContent(restoreMathPlaceholders(code, placeholders), language));
		} else if (language === 'operation') {
			// Opération posée dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseOperationContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'collection') {
			// Collection dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseCollectionContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'monnaie') {
			// Monnaie dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseMonnaieContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'schema-barres') {
			// Schéma en barres dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseSchemaBarresContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'associer') {
			// Éléments à associer dans un item de liste (énoncé d'une série d'automatismes,
			// bloc sans case) : deux colonnes à relier, jamais du code
			blocks.push(parseAssocierContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'ranger') {
			// Étiquettes à ranger dans un item de liste (écart L89) : le bloc, jamais du code
			blocks.push(parseRangerContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'trous') {
			// Texte à trous dans un item de liste (énoncé d'une série d'automatismes, bloc
			// sans case) : le texte et sa réserve, jamais du code
			blocks.push(parseTrousContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'courbe') {
			// Courbe dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseCourbeContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'figure') {
			// Figure dans un item de liste : toujours un nœud, même en erreur (Q48)
			blocks.push(parseFigureContent(restoreMathPlaceholders(code, placeholders)));
		} else if (language === 'figure-a-completer' || language === 'figure-de-travail') {
			// Figure à compléter ou de travail dans un item de liste (série d'automatismes, outil
			// 112) : la figure de départ, et au corrigé (`solution: oui`) la construction attendue
			blocks.push(
				parseConstructionFigureContent(
					restoreMathPlaceholders(code, placeholders),
					language === 'figure-de-travail'
				)
			);
		} else if (isStatChartKind(language)) {
			// Diagramme statistique dans un item de liste : toujours un nœud (Q48)
			blocks.push(parseStatChartContent(language, restoreMathPlaceholders(code, placeholders)));
		} else {
			// Regular code block — formules rendues EXACTEMENT écrites (Q62) :
			// le contenu d'un item de liste a déjà été extrait
			blocks.push({
				type: 'code-block',
				language,
				code: restoreRawMath(code, placeholders)
			});
		}

		lastIndex = match.index + match[0].length;
	}

	// Add paragraph for remaining content after last code block
	if (lastIndex < content.length) {
		blocks.push(...textWithUnclosedBlocks(content.slice(lastIndex), placeholders, options));
	}

	return blocks;
}

/**
 * Check if content contains fenced code blocks
 */
function containsCodeBlocks(content: string): boolean {
	return /^(`{3,}|~{3,})/m.test(content);
}

/**
 * Check if content contains block math placeholders
 */
function containsBlockMath(content: string, placeholders: MathPlaceholder[]): boolean {
	return placeholders.some((p) => p.isBlock && content.includes(p.placeholder));
}

/**
 * Check if content contains a blockquote (line starting with >)
 */
function containsBlockquote(content: string): boolean {
	return /^>/m.test(content);
}

/**
 * Parse content that may contain blockquotes into block nodes
 *
 * Handles cases where list item content contains > blockquotes.
 * Returns an array of BlockNode (paragraphs and blockquotes).
 *
 * For roundtrip fidelity, consecutive blockquote lines (> Line1\n> Line2)
 * are treated as separate paragraphs, NOT as a single paragraph with soft breaks.
 * This preserves the multi-line structure when exporting.
 *
 * @param content - Text content that may contain blockquotes
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @returns Array of block nodes
 */
function parseContentWithBlockquote(
	content: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): BlockNode[] {
	const blocks: BlockNode[] = [];
	const lines = content.split('\n');

	let i = 0;
	while (i < lines.length) {
		const line = lines[i];

		// Check if this line starts a blockquote
		if (isBlockquoteLine(line)) {
			// Collect all consecutive blockquote lines
			const quoteLines: string[] = [];
			while (i < lines.length && isBlockquoteLine(lines[i])) {
				quoteLines.push(lines[i]);
				i++;
			}

			// Extract content without > markers (returns string[])
			const {
				callout,
				activity,
				lines: quoteContentLines
			} = extractCalloutMarker(extractBlockquoteContent(quoteLines), options);

			// For roundtrip fidelity: treat each line as a separate paragraph
			// within the blockquote (NOT CommonMark's default soft-break behavior)
			const quoteChildren: BlockNode[] = [];
			for (const contentLine of quoteContentLines) {
				if (contentLine.trim()) {
					// Check if this is a nested blockquote
					if (isBlockquoteLine(contentLine)) {
						// Recursively parse nested blockquote
						const nestedBlocks = parseContentWithBlockquote(contentLine, placeholders, options);
						quoteChildren.push(...nestedBlocks);
					} else {
						// Regular content line - parse as paragraph
						const parsedInline = parseInlineContent(contentLine, placeholders, options);
						quoteChildren.push({
							type: 'paragraph',
							children: parsedInline
						});
					}
				}
			}

			blocks.push({
				type: 'blockquote',
				children: quoteChildren,
				...(callout && { callout }),
				...(activity && { activity })
			});
		} else if (line.trim()) {
			// Non-empty, non-blockquote line - collect as paragraph
			const paraLines: string[] = [];
			while (i < lines.length && lines[i].trim() && !isBlockquoteLine(lines[i])) {
				paraLines.push(lines[i]);
				i++;
			}

			const paraContent = paraLines.join('\n').trim();
			if (paraContent) {
				const parsedInline = parseInlineContent(paraContent, placeholders, options);
				blocks.push({
					type: 'paragraph',
					children: parsedInline
				});
			}
		} else {
			// Empty line - skip
			i++;
		}
	}

	return blocks;
}

/**
 * Check if content contains images or videos on their own line
 *
 * Matches:
 * - Standard images: ![alt](url)
 * - Linked images: [![alt](url)](href)
 * - Videos: !video[alt](url)
 */
function containsImages(content: string): boolean {
	// Check for images or videos at the start of a line
	// Images: ![...](...)  or [![...](...)
	// Videos: !video[...](...)
	return /^(?:\[)?!\[|^!video\[/m.test(content);
}

/**
 * Check if content contains a markdown table
 *
 * A valid table requires:
 * 1. A header row: | Header1 | Header2 |
 * 2. An alignment row: |---|---| or |:---|:---:|
 *
 * Also checks for :table-h and :table-cross directives before tables.
 */
function containsTables(content: string): boolean {
	const lines = content.split('\n');
	for (let i = 0; i < lines.length - 1; i++) {
		const line = lines[i].trim();
		const nextLine = lines[i + 1]?.trim() || '';

		// Check for :table-h or :table-cross directive followed by table
		if (/^:table-(h|cross)$/i.test(line)) {
			// Check if next line is a table row and line after that is alignment row
			if (i + 2 < lines.length) {
				const tableRow = lines[i + 1]?.trim() || '';
				const alignRow = lines[i + 2]?.trim() || '';
				if (isTableRow(tableRow) && isAlignmentRow(alignRow)) {
					return true;
				}
			}
		}

		// Check for table row followed by alignment row
		if (isTableRow(line) && isAlignmentRow(nextLine)) {
			return true;
		}
	}
	return false;
}

/**
 * Parse content that may contain markdown tables into block nodes
 *
 * Handles cases where list item content contains GFM tables.
 * Returns an array of BlockNode (paragraphs and tables).
 *
 * @param content - Text content that may contain tables
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @returns Array of block nodes
 */
function parseContentWithTables(
	content: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): BlockNode[] {
	const blocks: BlockNode[] = [];
	const lines = content.split('\n');

	// Find table blocks using findTableBlocksWithDirective
	const tableBlockRanges = findTableBlocksWithDirective(lines);

	if (tableBlockRanges.length === 0) {
		// No tables found, parse as regular content
		const parsedInline = parseInlineContent(content, placeholders, options);
		if (parsedInline.length > 0) {
			blocks.push({
				type: 'paragraph',
				children: parsedInline
			});
		}
		return blocks;
	}

	let lastIndex = 0;
	for (const tableBlock of tableBlockRanges) {
		const startLine = tableBlock.directiveIndex ?? tableBlock.startIndex;

		// Add content before the table as paragraph
		if (startLine > lastIndex) {
			const beforeLines = lines.slice(lastIndex, startLine);
			const beforeText = beforeLines.join('\n').trim();
			if (beforeText) {
				// Recursively check if beforeText contains other block types
				if (containsCodeBlocks(beforeText)) {
					blocks.push(...parseContentWithCodeBlocks(beforeText, placeholders, options));
				} else if (containsBlockMath(beforeText, placeholders)) {
					blocks.push(...parseContentWithBlockMath(beforeText, placeholders, options));
				} else {
					const parsedInline = parseInlineContent(beforeText, placeholders, options);
					if (parsedInline.length > 0) {
						blocks.push({
							type: 'paragraph',
							children: parsedInline
						});
					}
				}
			}
		}

		// Parse the table
		const tableLines = lines.slice(tableBlock.startIndex, tableBlock.endIndex + 1);
		const table = parseTable(tableLines, tableBlock.transpose, tableBlock.cross);
		if (table) {
			// Process table cell content to restore math placeholders
			const processedTable = processTableCellContent(table, placeholders);
			blocks.push(processedTable);
		}

		lastIndex = tableBlock.endIndex + 1;
	}

	// Add content after the last table
	if (lastIndex < lines.length) {
		const afterLines = lines.slice(lastIndex);
		const afterText = afterLines.join('\n').trim();
		if (afterText) {
			// Recursively check if afterText contains other block types
			if (containsCodeBlocks(afterText)) {
				blocks.push(...parseContentWithCodeBlocks(afterText, placeholders, options));
			} else if (containsBlockMath(afterText, placeholders)) {
				blocks.push(...parseContentWithBlockMath(afterText, placeholders, options));
			} else if (containsTables(afterText)) {
				// There might be more tables
				blocks.push(...parseContentWithTables(afterText, placeholders, options));
			} else {
				const parsedInline = parseInlineContent(afterText, placeholders, options);
				if (parsedInline.length > 0) {
					blocks.push({
						type: 'paragraph',
						children: parsedInline
					});
				}
			}
		}
	}

	return blocks;
}

/**
 * Parse content that may contain block math into block nodes
 *
 * Handles cases where list item content contains $$...$$ display math.
 * Returns an array of BlockNode (paragraphs and math-blocks).
 *
 * @param content - Text content that may contain block math placeholders
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @returns Array of block nodes
 */
function parseContentWithBlockMath(
	content: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): BlockNode[] {
	const blocks: BlockNode[] = [];

	// Find all block math placeholders in this content
	const blockMathPlaceholders = placeholders.filter(
		(p) => p.isBlock && content.includes(p.placeholder)
	);

	if (blockMathPlaceholders.length === 0) {
		// No block math, parse as regular inline content
		const parsedInline = parseInlineContent(content, placeholders, options);
		if (parsedInline.length > 0) {
			blocks.push({
				type: 'paragraph',
				children: parsedInline
			});
		}
		return blocks;
	}

	// Split content by block math placeholders
	let remaining = content;
	for (const placeholder of blockMathPlaceholders) {
		const idx = remaining.indexOf(placeholder.placeholder);
		if (idx === -1) continue;

		// Content before this block math
		const before = remaining.slice(0, idx).trim();
		if (before) {
			const parsedInline = parseInlineContent(before, placeholders, options);
			if (parsedInline.length > 0) {
				blocks.push({
					type: 'paragraph',
					children: parsedInline
				});
			}
		}

		// The block math itself
		const exprInfo = extractExpressionMarker(placeholder.expression);
		blocks.push({
			type: 'math-block',
			expression: exprInfo.expression,
			syntax: placeholder.syntax,
			...(exprInfo.expressionName && { expressionName: exprInfo.expressionName })
		});

		// Continue with content after this placeholder
		remaining = remaining.slice(idx + placeholder.placeholder.length);
	}

	// Any remaining content after the last block math
	const after = remaining.trim();
	if (after) {
		const parsedInline = parseInlineContent(after, placeholders, options);
		if (parsedInline.length > 0) {
			blocks.push({
				type: 'paragraph',
				children: parsedInline
			});
		}
	}

	return blocks;
}

/**
 * Parse content that may contain images or videos into block nodes
 *
 * Handles cases where list item content contains images or videos on their own line.
 * Returns an array of BlockNode (paragraphs, images, videos).
 *
 * @param content - Text content that may contain images/videos
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @returns Array of block nodes
 */
function parseContentWithImages(
	content: string,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): BlockNode[] {
	const blocks: BlockNode[] = [];
	const lines = content.split('\n');

	let currentParagraphLines: string[] = [];

	const flushParagraph = () => {
		if (currentParagraphLines.length > 0) {
			const paragraphText = currentParagraphLines.join('\n').trim();
			if (paragraphText) {
				// Check for other block types in paragraph content
				if (containsCodeBlocks(paragraphText)) {
					blocks.push(...parseContentWithCodeBlocks(paragraphText, placeholders, options));
				} else if (containsBlockMath(paragraphText, placeholders)) {
					blocks.push(...parseContentWithBlockMath(paragraphText, placeholders, options));
				} else if (containsTables(paragraphText)) {
					blocks.push(...parseContentWithTables(paragraphText, placeholders, options));
				} else {
					const parsedInline = parseInlineContent(paragraphText, placeholders, options);
					if (parsedInline.length > 0) {
						blocks.push({
							type: 'paragraph',
							children: parsedInline
						});
					}
				}
			}
			currentParagraphLines = [];
		}
	};

	for (const line of lines) {
		const trimmedLine = line.trim();

		// Check for video first (more specific pattern)
		if (VIDEO_REGEX.test(trimmedLine)) {
			flushParagraph();
			const video = parseVideoLine(trimmedLine);
			if (video) {
				blocks.push(video);
			}
			continue;
		}

		// Check for linked image: [![alt](src)](href)
		if (trimmedLine.startsWith('[![')) {
			flushParagraph();
			const image = parseImageLine(trimmedLine);
			if (image) {
				blocks.push(image);
			}
			continue;
		}

		// Check for standard image: ![alt](src)
		if (trimmedLine.startsWith('![')) {
			flushParagraph();
			const image = parseImageLine(trimmedLine);
			if (image) {
				blocks.push(image);
			}
			continue;
		}

		// Regular line - add to current paragraph
		currentParagraphLines.push(line);
	}

	// Flush any remaining paragraph content
	flushParagraph();

	return blocks;
}

/**
 * Process list items to parse inline content (math, formatting)
 *
 * The list-parser creates simple text nodes with placeholders.
 * This function replaces those text nodes with properly parsed inline content.
 * Also handles code blocks, images, and videos that may appear in list item continuations.
 *
 * @param list - ListNode to process
 * @param placeholders - Math placeholders from extraction
 * @param options - Parse options
 * @returns Processed ListNode with inline content parsed
 */
function processListInlineContent(
	list: ListNode,
	placeholders: MathPlaceholder[],
	options: ParseOptions
): ListNode {
	return {
		...list,
		items: list.items.map((item) => ({
			...item,
			children: item.children.flatMap((child, childIndex) => {
				if (child.type === 'paragraph') {
					// Extract text content from the simple text nodes
					const textContent = child.children
						.filter((n) => n.type === 'text')
						.map((n) => (n.type === 'text' ? n.content : ''))
						.join('');

					// Check if content contains code blocks
					if (containsCodeBlocks(textContent)) {
						// Parse as blocks (may return multiple nodes)
						return parseContentWithCodeBlocks(textContent, placeholders, options);
					}

					// Check if content contains tables
					if (containsTables(textContent)) {
						// Parse as blocks (may return paragraphs and tables)
						return parseContentWithTables(textContent, placeholders, options);
					}

					// Check if content contains block math ($$...$$)
					if (containsBlockMath(textContent, placeholders)) {
						// Parse as blocks (may return paragraphs and math-blocks)
						return parseContentWithBlockMath(textContent, placeholders, options);
					}

					// Check if content contains blockquotes (> ...)
					//
					// Only treat the content as a real blockquote node when the
					// paragraph is NOT the first child of the item. A blockquote that
					// is the first child originates from the compact inline form
					// `- > quote` (the `>` sits on the marker line); that form must be
					// preserved as literal text so it round-trips back to `- > quote`.
					// A blockquote appearing as a subsequent indented block
					// (`- Item\n\n  > L1\n  > L2`) is a genuine blockquote and its lines
					// must be kept separate.
					if (childIndex > 0 && containsBlockquote(textContent)) {
						// Parse as blocks (may return paragraphs and blockquotes)
						return parseContentWithBlockquote(textContent, placeholders, options);
					}

					// Check if content contains images or videos
					if (containsImages(textContent)) {
						// Parse as blocks (may return paragraphs, images, and videos)
						return parseContentWithImages(textContent, placeholders, options);
					}

					// Parse inline content with placeholders
					const parsedInline = parseInlineContent(textContent, placeholders, options);

					return {
						type: 'paragraph' as const,
						children: parsedInline
					};
				} else if (child.type === 'list') {
					// Recursively process nested lists
					return processListInlineContent(child, placeholders, options);
				}
				return child;
			})
		}))
	};
}

// ============================================================================
// TABLE PROCESSING
// ============================================================================

/**
 * Restore math placeholders in a string to their original markdown syntax
 *
 * This converts §M:0§ back to $expression$ or ~expression~ etc.
 * Used for table cell content which stores strings, not parsed InlineNodes.
 *
 * @param text - Text with placeholders
 * @param placeholders - Math placeholders from extraction
 * @returns Text with placeholders restored to original syntax
 */
function restorePlaceholdersToMarkdown(text: string, placeholders: MathPlaceholder[]): string {
	let result = text;

	for (const p of placeholders) {
		if (result.includes(p.placeholder)) {
			// Restore to original markdown syntax based on type
			const [openDelim, closeDelim] = p.isBlock
				? p.syntax === 'latex'
					? ['$$', '$$']
					: ['~~', '~~']
				: p.syntax === 'latex'
					? ['$', '$']
					: ['~', '~'];

			result = result.replace(p.placeholder, `${openDelim}${p.expression}${closeDelim}`);
		}
	}

	return result;
}

/**
 * Process table to restore math placeholders in cell content
 *
 * Table cells store content as strings, so we restore placeholders
 * to their original markdown syntax for downstream processing.
 *
 * @param table - TableNode to process
 * @param placeholders - Math placeholders from extraction
 * @returns Processed TableNode with placeholders restored in cell content
 */
function processTableCellContent(
	table: import('../types').TableNode,
	placeholders: MathPlaceholder[]
): import('../types').TableNode {
	return {
		...table,
		header: table.header.map((cell) => ({
			...cell,
			content: restoreCellContent(cell.content, placeholders)
		})),
		rows: table.rows.map((row) =>
			row.map((cell) => ({
				...cell,
				content: restoreCellContent(cell.content, placeholders)
			}))
		)
	};
}

/**
 * Contenu d'une cellule, relu ensuite à l'affichage (`$…$` et `~…~`). Les
 * formules ont déjà été extraites : tout `~` restant est un `~` LITTÉRAL (un
 * `\~` de l'auteur, dés-échappé par l'extraction). On le ré-échappe en `\~`
 * avant de restituer les formules, sinon l'affichage le prendrait pour un
 * délimiteur de formule.
 */
function restoreCellContent(content: string, placeholders: MathPlaceholder[]): string {
	return restorePlaceholdersToMarkdown(content.replace(/~/g, '\\~'), placeholders);
}

// ============================================================================
// IMAGE PARSING
// ============================================================================

/**
 * Parsed image attributes from extended markdown syntax
 *
 * @internal Used by parseImageAttributes
 */
interface ParsedImageAttributes {
	sizeClass?: ImageSizeClass;
	widthPercent?: number;
	alignment?: ImageAlignment;
	caption?: string;
}

/**
 * Valid size class values for validation
 */
const VALID_SIZE_CLASSES: ImageSizeClass[] = ['inline', 'small', 'medium', 'large', 'full'];

/**
 * Valid alignment values for validation
 */
const VALID_ALIGNMENTS: ImageAlignment[] = ['left', 'center', 'right'];

/**
 * Parse image attributes from curly brace syntax
 *
 * Supports the following attributes:
 * - `size=<value>` or `size="<value>"` - Semantic size class (inline, small, medium, large, full)
 * - `width=<value>%` or `width="<value>%"` - Width percentage (0-100)
 * - `align=<value>` or `align="<value>"` - Alignment (left, center, right)
 * - `caption="<value>"` or `caption='<value>'` - Figure caption text
 *
 * @param attrString - Attribute string from inside curly braces (e.g., "size=medium align=center")
 * @returns Parsed attributes object
 *
 * @example Parse size class
 * ```typescript
 * parseImageAttributes('size=medium');
 * // { sizeClass: 'medium' }
 * ```
 *
 * @example Parse multiple attributes
 * ```typescript
 * parseImageAttributes('size=large align=center caption="Figure 1"');
 * // { sizeClass: 'large', alignment: 'center', caption: 'Figure 1' }
 * ```
 *
 * @example Parse width percentage
 * ```typescript
 * parseImageAttributes('width=60%');
 * // { widthPercent: 60 }
 * ```
 */
function parseImageAttributes(attrString: string | undefined): ParsedImageAttributes {
	if (!attrString) return {};

	const attrs: ParsedImageAttributes = {};

	// Parse size=medium or size="medium"
	const sizeMatch = attrString.match(/size=["']?(\w+)["']?/);
	if (sizeMatch) {
		const size = sizeMatch[1];
		if (VALID_SIZE_CLASSES.includes(size as ImageSizeClass)) {
			attrs.sizeClass = size as ImageSizeClass;
		}
	}

	// Parse width=60% or width="60%"
	const widthMatch = attrString.match(/width=["']?(\d+)%?["']?/);
	if (widthMatch) {
		const width = parseInt(widthMatch[1], 10);
		// Validate width is between 0 and 100
		if (width >= 0 && width <= 100) {
			attrs.widthPercent = width;
		}
	}

	// Parse align=center or align="center"
	const alignMatch = attrString.match(/align=["']?(\w+)["']?/);
	if (alignMatch) {
		const align = alignMatch[1];
		if (VALID_ALIGNMENTS.includes(align as ImageAlignment)) {
			attrs.alignment = align as ImageAlignment;
		}
	}

	// Parse caption="Figure 1" or caption='Figure 1'
	const captionMatch = attrString.match(/caption=["']([^"']+)["']/);
	if (captionMatch) {
		attrs.caption = captionMatch[1];
	}

	return attrs;
}

/**
 * Parse an image from a line
 *
 * Supports standard markdown, linked images, and extended syntax with attributes:
 * - Standard: `![alt](url "title")`
 * - Linked: `[![alt](url)](href)` or `[![alt](url "imgTitle")](href "linkTitle")`
 * - Extended: `![alt](url "title"){size=medium align=center caption="Figure 1"}`
 *
 * @param line - Line containing image markdown
 * @returns ImageNode or null if no valid image
 *
 * @example Standard markdown
 * ```typescript
 * parseImageLine('![A cat](cat.png "My cat")');
 * // { type: 'image', src: 'cat.png', alt: 'A cat', title: 'My cat' }
 * ```
 *
 * @example Linked image
 * ```typescript
 * parseImageLine('[![Click](cat.png)](https://example.com)');
 * // { type: 'image', src: 'cat.png', alt: 'Click', href: 'https://example.com' }
 * ```
 *
 * @example Extended syntax
 * ```typescript
 * parseImageLine('![Figure](graph.png){size=large align=center caption="Results"}');
 * // { type: 'image', src: 'graph.png', alt: 'Figure', sizeClass: 'large', alignment: 'center', caption: 'Results' }
 * ```
 */
function parseImageLine(line: string): ImageNode | null {
	// First, try to match linked image: [![alt](src)](href)
	const linkedRegex =
		/\[!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)(?:\{([^}]*)\})?/;
	const linkedMatch = line.match(linkedRegex);

	if (linkedMatch) {
		const [, alt, src, imgTitle, href, linkTitle, attrsStr] = linkedMatch;

		// Parse extended attributes if present
		const attrs = parseImageAttributes(attrsStr);

		// Build ImageNode with link fields
		const imageNode: ImageNode = {
			type: 'image',
			src: src.trim(),
			alt: alt?.trim() || undefined,
			title: imgTitle?.trim(),
			href: href.trim(),
			linkTitle: linkTitle?.trim()
		};

		// Add extended attributes if present
		if (attrs.sizeClass) imageNode.sizeClass = attrs.sizeClass;
		if (attrs.widthPercent !== undefined) imageNode.widthPercent = attrs.widthPercent;
		if (attrs.alignment) imageNode.alignment = attrs.alignment;
		if (attrs.caption) imageNode.caption = attrs.caption;

		return imageNode;
	}

	// Fall back to standard image: ![alt](src)
	const regex = /!\[([^\]]*)\]\(([^)\s]+)(?:\s+"([^"]*)")?\)(?:\{([^}]*)\})?/;
	const match = line.match(regex);
	if (!match) return null;

	const [, alt, src, title, attrsStr] = match;

	// Parse extended attributes if present
	const attrs = parseImageAttributes(attrsStr);

	// Build ImageNode with base fields
	const imageNode: ImageNode = {
		type: 'image',
		src: src.trim(),
		alt: alt?.trim() || undefined,
		title: title?.trim()
	};

	// Add extended attributes if present
	if (attrs.sizeClass) {
		imageNode.sizeClass = attrs.sizeClass;
	}
	if (attrs.widthPercent !== undefined) {
		imageNode.widthPercent = attrs.widthPercent;
	}
	if (attrs.alignment) {
		imageNode.alignment = attrs.alignment;
	}
	if (attrs.caption) {
		imageNode.caption = attrs.caption;
	}

	return imageNode;
}

// ============================================================================
// VIDEO PARSING
// ============================================================================

/**
 * Video provider detection result
 */
interface VideoProviderInfo {
	provider: 'html5' | 'youtube';
	videoId?: string;
}

/**
 * Detect video provider from URL
 *
 * Analyzes the URL to determine if it's a YouTube video or an HTML5 video file.
 * Extracts YouTube video ID if applicable.
 *
 * @param url - Video URL to analyze
 * @returns Provider information with optional video ID
 *
 * @example YouTube URLs
 * ```typescript
 * detectVideoProvider('https://youtube.com/watch?v=ABC123');
 * // { provider: 'youtube', videoId: 'ABC123' }
 *
 * detectVideoProvider('https://youtu.be/ABC123');
 * // { provider: 'youtube', videoId: 'ABC123' }
 *
 * detectVideoProvider('https://youtube.com/embed/ABC123');
 * // { provider: 'youtube', videoId: 'ABC123' }
 * ```
 *
 * @example HTML5 video files
 * ```typescript
 * detectVideoProvider('video.mp4');
 * // { provider: 'html5' }
 *
 * detectVideoProvider('/assets/demo.webm');
 * // { provider: 'html5' }
 * ```
 */
function detectVideoProvider(url: string): VideoProviderInfo {
	// YouTube patterns
	// Pattern 1: https://youtube.com/watch?v=VIDEO_ID or https://www.youtube.com/watch?v=VIDEO_ID
	const youtubeWatch = url.match(
		/(?:https?:\/\/)?(?:www\.)?youtube\.com\/watch\?v=([a-zA-Z0-9_-]+)/
	);
	if (youtubeWatch) {
		return { provider: 'youtube', videoId: youtubeWatch[1] };
	}

	// Pattern 2: https://youtu.be/VIDEO_ID
	const youtubeShort = url.match(/(?:https?:\/\/)?youtu\.be\/([a-zA-Z0-9_-]+)/);
	if (youtubeShort) {
		return { provider: 'youtube', videoId: youtubeShort[1] };
	}

	// Pattern 3: https://youtube.com/embed/VIDEO_ID
	const youtubeEmbed = url.match(/(?:https?:\/\/)?(?:www\.)?youtube\.com\/embed\/([a-zA-Z0-9_-]+)/);
	if (youtubeEmbed) {
		return { provider: 'youtube', videoId: youtubeEmbed[1] };
	}

	// Default: HTML5 video
	return { provider: 'html5' };
}

/**
 * Parsed video attributes from extended markdown syntax
 *
 * @internal Used by parseVideoAttributes
 */
interface ParsedVideoAttributes {
	sizeClass?: ImageSizeClass;
	widthPercent?: number;
	alignment?: ImageAlignment;
	controls?: boolean;
	autoplay?: boolean;
	loop?: boolean;
	muted?: boolean;
}

/**
 * Parse video attributes from curly brace syntax
 *
 * Supports the following attributes:
 * - `size=<value>` - Semantic size class (inline, small, medium, large, full)
 * - `width=<value>%` - Width percentage (0-100)
 * - `align=<value>` - Alignment (left, center, right)
 * - `controls` or `controls=true/false` - Show video controls (default: true)
 * - `autoplay` or `autoplay=true/false` - Auto-play video (default: false)
 * - `loop` or `loop=true/false` - Loop video (default: false)
 * - `muted` or `muted=true/false` - Mute video (default: false)
 *
 * @param attrString - Attribute string from inside curly braces
 * @returns Parsed video attributes object
 *
 * @example Boolean attributes
 * ```typescript
 * parseVideoAttributes('controls');
 * // { controls: true }
 *
 * parseVideoAttributes('controls=false');
 * // { controls: false }
 *
 * parseVideoAttributes('autoplay loop muted');
 * // { autoplay: true, loop: true, muted: true }
 * ```
 *
 * @example Combined attributes
 * ```typescript
 * parseVideoAttributes('size=large align=center controls autoplay');
 * // { sizeClass: 'large', alignment: 'center', controls: true, autoplay: true }
 * ```
 */
function parseVideoAttributes(attrString: string | undefined): ParsedVideoAttributes {
	if (!attrString) return { controls: true }; // Default: controls enabled

	const attrs: ParsedVideoAttributes = {};

	// Parse size (same as images)
	const sizeMatch = attrString.match(/size=["']?(\w+)["']?/);
	if (sizeMatch) {
		const size = sizeMatch[1];
		if (VALID_SIZE_CLASSES.includes(size as ImageSizeClass)) {
			attrs.sizeClass = size as ImageSizeClass;
		}
	}

	// Parse width percentage (same as images)
	const widthMatch = attrString.match(/width=["']?(\d+)%?["']?/);
	if (widthMatch) {
		const width = parseInt(widthMatch[1], 10);
		if (width >= 0 && width <= 100) {
			attrs.widthPercent = width;
		}
	}

	// Parse alignment (same as images)
	const alignMatch = attrString.match(/align=["']?(\w+)["']?/);
	if (alignMatch) {
		const align = alignMatch[1];
		if (VALID_ALIGNMENTS.includes(align as ImageAlignment)) {
			attrs.alignment = align as ImageAlignment;
		}
	}

	// Parse boolean attributes: controls, autoplay, loop, muted
	// Support both {controls} (implicit true) and {controls=false} (explicit false)
	const parseBooleanAttr = (name: string): boolean | undefined => {
		// Check for explicit value: attr=true or attr=false
		const explicitMatch = attrString.match(new RegExp(`${name}=["']?(true|false)["']?`));
		if (explicitMatch) {
			return explicitMatch[1] === 'true';
		}

		// Check for implicit true: just the attribute name present
		const implicitMatch = attrString.match(new RegExp(`\\b${name}\\b`));
		if (implicitMatch) {
			return true;
		}

		return undefined;
	};

	const controls = parseBooleanAttr('controls');
	const autoplay = parseBooleanAttr('autoplay');
	const loop = parseBooleanAttr('loop');
	const muted = parseBooleanAttr('muted');

	// Set controls with default value of true
	attrs.controls = controls !== undefined ? controls : true;

	// Only set other boolean attrs if explicitly specified
	if (autoplay !== undefined) attrs.autoplay = autoplay;
	if (loop !== undefined) attrs.loop = loop;
	if (muted !== undefined) attrs.muted = muted;

	return attrs;
}

/**
 * Parse a video from a line
 *
 * Supports video markdown syntax with attributes:
 * - Standard: `!video[alt](url "title")`
 * - Extended: `!video[alt](url "title"){size=medium controls autoplay}`
 *
 * Automatically detects YouTube vs HTML5 videos based on URL.
 *
 * @param line - Line containing video markdown
 * @returns VideoNode or null if no valid video
 *
 * @example HTML5 video
 * ```typescript
 * parseVideoLine('!video[Demo](demo.mp4){controls}');
 * // { type: 'video', src: 'demo.mp4', alt: 'Demo', provider: 'html5', controls: true }
 * ```
 *
 * @example YouTube video
 * ```typescript
 * parseVideoLine('!video[Tutorial](https://youtube.com/watch?v=ABC123){size=large}');
 * // { type: 'video', src: '...', alt: 'Tutorial', provider: 'youtube', videoId: 'ABC123', sizeClass: 'large' }
 * ```
 */
function parseVideoLine(line: string): VideoNode | null {
	const regex = new RegExp(VIDEO_REGEX.source);
	const match = line.match(regex);
	if (!match) return null;

	const [, alt, src, , attrsStr] = match;

	// Detect video provider
	const providerInfo = detectVideoProvider(src);

	// Parse attributes
	const attrs = parseVideoAttributes(attrsStr);

	// Build VideoNode
	const videoNode: VideoNode = {
		type: 'video',
		src: src.trim(),
		alt: alt?.trim() || undefined,
		provider: providerInfo.provider
	};

	// Add YouTube video ID if applicable
	if (providerInfo.videoId) {
		videoNode.videoId = providerInfo.videoId;
	}

	// Add sizing attributes
	if (attrs.sizeClass) videoNode.sizeClass = attrs.sizeClass;
	if (attrs.widthPercent !== undefined) videoNode.widthPercent = attrs.widthPercent;
	if (attrs.alignment) videoNode.alignment = attrs.alignment;

	// Add playback attributes
	if (attrs.controls !== undefined) videoNode.controls = attrs.controls;
	if (attrs.autoplay !== undefined) videoNode.autoplay = attrs.autoplay;
	if (attrs.loop !== undefined) videoNode.loop = attrs.loop;
	if (attrs.muted !== undefined) videoNode.muted = attrs.muted;

	return videoNode;
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Escape markdown special characters
 *
 * Useful for converting text to markdown safely.
 *
 * @param text - Text to escape
 * @returns Escaped text
 */
export function escapeMarkdown(text: string): string {
	const specialChars = /([\\`*_{}[\]()#+\-.!])/g;
	return text.replace(specialChars, '\\$1');
}

/**
 * Strip all markdown formatting from text
 *
 * Returns plain text without any markdown syntax.
 *
 * @param markdown - Markdown text
 * @returns Plain text
 */
export function stripMarkdown(markdown: string): string {
	let text = markdown;

	// Remove images
	text = text.replace(IMAGE_REGEX, '');

	// Remove links: [text](url) → text
	text = text.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');

	// Remove bold: **text** → text
	text = text.replace(/\*\*([^*]+)\*\*/g, '$1');
	text = text.replace(/__([^_]+)__/g, '$1');

	// Remove italic: *text* → text
	text = text.replace(/\*([^*]+)\*/g, '$1');
	text = text.replace(/_([^_]+)_/g, '$1');

	// Remove code: `code` → code
	text = text.replace(/`([^`]+)`/g, '$1');

	// Remove headings: # text → text
	text = text.replace(/^#+\s+/gm, '');

	// Remove `:colonnes N` list layout markers — only those followed by a list item
	// (the others stay visible in the rendered text, so they stay here too)
	text = text.replace(
		/^[ \t]*:colonnes[ \t]+[1-4][ \t]*\n(?=(?:[ \t]*\n)*[ \t]*(?:[-*+]|\d+[.)]|[a-z][.)])[ \t])/gm,
		''
	);

	// Remove list markers
	text = text.replace(/^\s*[-*+]\s+/gm, '');
	text = text.replace(/^\s*\d+[.)]\s+/gm, '');

	return text.trim();
}

/**
 * Count words in markdown text
 *
 * Strips markdown formatting and counts words.
 *
 * @param markdown - Markdown text
 * @returns Word count
 */
export function countWords(markdown: string): number {
	const plain = stripMarkdown(markdown);
	const words = plain.split(/\s+/).filter((w) => w.length > 0);
	return words.length;
}

/**
 * Get a plain text summary from markdown
 *
 * Strips markdown and truncates to specified length.
 *
 * @param markdown - Markdown text
 * @param maxLength - Maximum length of summary
 * @returns Plain text summary
 */
export function getSummary(markdown: string, maxLength: number = 100): string {
	const plain = stripMarkdown(markdown);

	if (plain.length <= maxLength) {
		return plain;
	}

	return plain.slice(0, maxLength - 3) + '...';
}

// ============================================================================
// AST TRAVERSAL
// ============================================================================

/**
 * Walk the AST and apply a function to each node
 *
 * Useful for transformations, validation, or analysis.
 *
 * @param ast - AST to traverse
 * @param visitor - Function to call on each node
 */
export function walkAST(ast: DocumentNode, visitor: (node: BlockNode) => void): void {
	for (const node of ast.children) {
		visitor(node);

		// Recursively walk nested structures
		if (node.type === 'list') {
			for (const item of node.items) {
				for (const child of item.children) {
					if (child.type === 'list') {
						walkAST({ type: 'document', children: [child] }, visitor);
					}
				}
			}
		} else if (node.type === 'blockquote') {
			// Blockquotes can contain other blocks
			walkAST({ type: 'document', children: node.children }, visitor);
		}
		// Note: Code blocks don't have nested content to walk
	}
}

/**
 * Find all nodes of a specific type in the AST
 *
 * @param ast - AST to search
 * @param type - Node type to find
 * @returns Array of matching nodes
 */
export function findNodes<T extends BlockNode>(ast: DocumentNode, type: string): T[] {
	const results: T[] = [];

	walkAST(ast, (node) => {
		if (node.type === type) {
			results.push(node as T);
		}
	});

	return results;
}
