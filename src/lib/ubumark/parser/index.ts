/**
 * Ubumark Parser - Barrel Export
 * =======================================
 *
 * Central export point for all markdown parsing utilities.
 * This module provides a complete markdown parsing solution with
 * support for math expressions, lists, tables, code blocks, and more.
 *
 * @module ubumark/parser
 */

// ============================================================================
// MAIN PARSER EXPORTS
// ============================================================================

export {
	// Main parse function
	parseMarkdown,
	// Utility functions
	escapeMarkdown,
	stripMarkdown,
	countWords,
	getSummary,
	// AST traversal
	walkAST,
	findNodes
} from './markdown-parser';

// ============================================================================
// MATH EXTRACTOR EXPORTS
// ============================================================================

export {
	// Core extraction
	extractMath,
	// Placeholder detection
	isMathPlaceholder,
	getPlaceholderIndex,
	// Restoration
	findPlaceholder,
	splitTextWithPlaceholders,
	// Utilities
	getMathStats
} from './math-extractor';

// ============================================================================
// SUB-PARSER EXPORTS (for advanced usage)
// ============================================================================

// List parser
export {
	parseList,
	findListBlocks,
	isListItem,
	getListType,
	countListItems,
	flattenList
} from './list-parser';

// Table parser
export {
	parseTable,
	findTableBlocks,
	findTableBlocksWithDirective,
	isTableRow,
	isAlignmentRow,
	isValidTable,
	isHorizontalTableDirective,
	getColumnCount,
	getRowCount,
	getCellValue,
	tableToArray,
	isEmptyTable
} from './table-parser';

// Table parser types
export type { TableBlockRange } from './table-parser';

// Code block parser
export {
	parseCodeBlock,
	findCodeBlocks,
	isCodeFence,
	containsMathPlaceholders,
	extractLanguage,
	isCodeBlockClosed,
	countCodeLines,
	getFenceStyle
} from './code-block-parser';

export type { CodeBlockRange } from './code-block-parser';

// Blockquote parser
export {
	parseBlockquote,
	findBlockquoteBlocks,
	isBlockquoteLine,
	extractBlockquoteContent,
	getBlockquoteLevel,
	hasNestedBlockquotes,
	normalizeBlockquoteLines
} from './blockquote-parser';

// Variation table parser
export {
	parseVariationTable,
	parseVariationTableContent,
	findVariationBlocks,
	isVariationBlockStart,
	isBlockEnd,
	hasSignRows,
	hasVariationRows,
	getSignRows,
	getVariationRows,
	getDomainPointCount
} from './variation-table-parser';

export type { VariationBlockRange } from './variation-table-parser';

// Number line parser
export {
	parseNumberLine,
	parseNumberLineContent,
	findNumberLineBlocks,
	isNumberLineBlockStart
} from './number-line-parser';

export type { NumberLineBlockRange } from '../types/number-line';

// Bloc ```qr
export { parseQr, parseQrContent, findQrBlocks, isQrBlockStart } from './qr-parser';
// Bloc ```scratch
export {
	parseScratch,
	parseScratchContent,
	findScratchBlocks,
	isScratchBlockStart
} from './scratch-parser';

// Bloc ```horloge
export {
	parseHorloge,
	parseHorlogeContent,
	findHorlogeBlocks,
	isHorlogeBlockStart
} from './horloge-parser';

// Bloc ```tortue
export {
	parseTortue,
	parseTortueContent,
	findTortueBlocks,
	isTortueBlockStart
} from './tortue-parser';

// Bloc ```calcul
export {
	parseCalcul,
	parseCalculContent,
	findCalculBlocks,
	isCalculBlockStart
} from './calcul-parser';

// Bloc ```python-a-ecrire
export {
	parsePythonAEcrire,
	parsePythonAEcrireContent,
	findPythonAEcrireBlocks,
	isPythonAEcrireBlockStart
} from './python-a-ecrire-parser';

// Bloc ```robot
export { parseRobot, parseRobotContent, findRobotBlocks, isRobotBlockStart } from './robot-parser';

// Bloc ```labyrinthe
export {
	parseLabyrinthe,
	parseLabyrintheContent,
	findLabyrintheBlocks,
	isLabyrintheBlockStart
} from './labyrinthe-parser';

// Bloc ```rayer
export { parseRayer, parseRayerContent, findRayerBlocks, isRayerBlockStart } from './rayer-parser';
// Bloc ```traverser
export {
	parseTraverser,
	parseTraverserContent,
	findTraverserBlocks,
	isTraverserBlockStart
} from './traverser-parser';

// Bloc ```engrenages
export {
	parseEngrenages,
	parseEngrenagesContent,
	findEngrenagesBlocks,
	isEngrenagesBlockStart
} from './engrenages-parser';

// Bloc ```tri
export { parseTri, parseTriContent, findTriBlocks, isTriBlockStart } from './tri-parser';

// Bloc ```yohaku
export {
	parseYohaku,
	parseYohakuContent,
	findYohakuBlocks,
	isYohakuBlockStart
} from './yohaku-parser';

// Bloc ```tableur
export {
	parseTableur,
	parseTableurContent,
	findTableurBlocks,
	isTableurBlockStart
} from './tableur-parser';
// Bloc ```echiquier
export {
	parseEchiquier,
	parseEchiquierContent,
	findEchiquierBlocks,
	isEchiquierBlockStart
} from './echiquier-parser';

// Bloc ```motif
export { parseMotif, parseMotifContent, findMotifBlocks, isMotifBlockStart } from './motif-parser';

// Bloc ```partage
export {
	parsePartage,
	parsePartageContent,
	findPartageBlocks,
	isPartageBlockStart
} from './partage-parser';

// Blocs d'espace (```cubes)
export {
	parseEspace,
	parseEspaceContent,
	findEspaceBlocks,
	isEspaceBlockStart
} from './espace-parser';

// Bloc ```operation
export {
	parseOperation,
	parseOperationContent,
	findOperationBlocks,
	isOperationBlockStart
} from './operation-parser';

// Bloc ```collection
export {
	parseCollection,
	parseCollectionContent,
	findCollectionBlocks,
	isCollectionBlockStart
} from './collection-parser';

// Bloc ```monnaie
export {
	parseMonnaie,
	parseMonnaieContent,
	findMonnaieBlocks,
	isMonnaieBlockStart
} from './monnaie-parser';

// Bloc ```schema-barres
export {
	parseSchemaBarres,
	parseSchemaBarresContent,
	findSchemaBarresBlocks,
	isSchemaBarresBlockStart
} from './schema-barres-parser';

// Bloc ```courbe
export {
	parseCourbe,
	parseCourbeContent,
	findCourbeBlocks,
	isCourbeBlockStart
} from './courbe-parser';

// Blocs ```barres, ```circulaire
export {
	parseStatChart,
	parseStatChartContent,
	findStatChartBlocks,
	isStatChartBlockStart
} from './stat-chart-parser';

// Bloc ```figure
export {
	parseFigure,
	parseFigureContent,
	findFigureBlocks,
	isFigureBlockStart
} from './figure-parser';

// ============================================================================
// TYPE RE-EXPORTS (for convenience)
// ============================================================================

export type {
	// AST Node types
	ASTNode,
	BlockNode,
	InlineNode,
	// Block nodes
	ParagraphNode,
	HeadingNode,
	CodeBlockNode,
	BlockquoteNode,
	ListNode,
	ListItemNode,
	HorizontalRuleNode,
	ImageNode,
	TableNode,
	TableCellNode,
	MathBlockNode,
	VariationTableNode,
	NumberLineNode,
	// Inline nodes
	TextNode,
	MathInlineNode,
	LineBreakNode,
	BlankNode,
	// Document
	DocumentNode,
	// Parser types
	ParseOptions,
	MathPlaceholder,
	// Image types
	ImageSizeClass,
	ImageAlignment,
	// Variation table types
	VariationPosition,
	VariationMarker,
	SignValue,
	SignRow,
	VariationValue,
	VariationRow,
	DomainPoint,
	TableRow,
	VariationTableParseError,
	VariationTableParseResult
} from '../types';
