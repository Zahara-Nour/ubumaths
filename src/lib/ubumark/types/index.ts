/**
 * Ubumark Types - Barrel Export
 * ======================================
 *
 * Central export point for all custom markdown types.
 * Re-exports types from ast, parser, template, and parameterization modules.
 *
 * @module ubumark/types
 */

// ============================================================================
// AST TYPES
// ============================================================================

export type {
	// Base
	BaseNode,
	// Inline nodes
	TextNode,
	MathInlineNode,
	LineBreakNode,
	BlankNode,
	LinkNode,
	HashtagNode,
	MentionNode,
	HintReferenceNode,
	InternalLinkNode,
	CurriculumPointNode,
	InternalLinkReferenceType,
	InlineNode,
	// Block nodes
	ParagraphNode,
	HeadingNode,
	ListItemNode,
	ListNode,
	TableCellNode,
	TableNode,
	MathBlockNode,
	ImageNode,
	VideoNode,
	HorizontalRuleNode,
	BlockquoteNode,
	CodeBlockNode,
	VariationTableNode,
	ProbabilityTreeNode,
	TrigCircleNode,
	NumberLineNode,
	BlockNode,
	// Composite
	ASTNode,
	DocumentNode,
	// Image types
	ImageSizeClass,
	ImageAlignment,
	ImageSizeMapping,
	// Video types
	VideoProvider,
	// Input state
	InputState,
	// Lexique (mots cliquables)
	LexiconMark,
	TermRange
} from './ast';

export { DEFAULT_IMAGE_SIZE_MAPPINGS } from './ast';

// ============================================================================
// VARIATION TABLE TYPES
// ============================================================================

export type {
	// Position and markers
	VariationPosition,
	VariationMarker,
	// Sign row types
	SignValueSign,
	SignValueMarker,
	SignValue,
	SignRow,
	// Variation row types
	LimitValue,
	LimitSide,
	VariationValue,
	VariationRow,
	// Domain types
	DomainPoint,
	// Utility types
	TableRow,
	VariationTableParseError,
	VariationTableParseResult
} from './variation-table';

// ============================================================================
// PROBABILITY TREE TYPES
// ============================================================================

export type {
	// Probability value
	ProbabilityFormat,
	ProbabilityValue,
	// Tree structure
	ProbTreeBranch,
	ProbTreeNode,
	// Configuration
	ProbTreeConfig,
	// Parser types
	ProbTreeParseError,
	ProbTreeParseWarning,
	ProbTreeParseResult,
	ProbTreeBlockRange,
	// Utility types
	TreePath,
	CumulativeProbability
} from './probability-tree';

// ============================================================================
// TRIG CIRCLE TYPES
// ============================================================================

export type {
	// Angle types
	TrigPreset,
	TrigAngle,
	// Equation types
	TrigFunction,
	TrigOperator,
	TrigEquation,
	// Solution types
	TrigArc,
	TrigSolution,
	TrigNamedPoint,
	// Display types
	TrigDisplayMode,
	TrigDisplayType,
	TrigCircleConfig,
	// Parser types
	TrigCircleParseError,
	TrigCircleParseWarning,
	TrigCircleParseResult,
	TrigCircleBlockRange
} from './trig-circle';

export { DEFAULT_TRIG_CIRCLE_CONFIG, REMARKABLE_ANGLES, getPresetAngles } from './trig-circle';

// ============================================================================
// NUMBER LINE TYPES
// ============================================================================

export type {
	// Value types
	NumberLineValue,
	NumberLinePoint,
	NumberLineSegment,
	// Configuration
	NumberLineScale,
	NumberLineConfig,
	// AST node (already exported above via ast module — re-export removed to avoid duplicate)
	// Parser types
	NumberLineParseError,
	NumberLineParseWarning,
	NumberLineParseResult,
	NumberLineBlockRange
} from './number-line';

// ============================================================================
// COURBE (bloc ```courbe)
// ============================================================================

export type {
	CourbeNode,
	CourbeSpec,
	CourbeFunction,
	CourbeSequence,
	CourbeSequenceTerm,
	CourbeStaircase,
	CourbePoint,
	CourbeIssue,
	CourbeLabel,
	CourbeColor,
	CourbeSize
} from './courbe';

// ============================================================================
// DIAGRAMMES STATISTIQUES (blocs ```barres, ```circulaire)
// ============================================================================

export type {
	StatChartNode,
	StatChartSpec,
	StatChartDatum,
	StatChartIssue,
	StatChartKind,
	StatChartLabels,
	StatChartUnit
} from './stat-chart';

// ============================================================================
// FIGURE (bloc ```figure)
// ============================================================================

export type { FigureNode, FigureHeader, FigureIssue, FigureSize, FigureWindow } from './figure';

// ============================================================================
// QR CODE (bloc ```qr)
// ============================================================================

export type { QrNode, QrIssue } from './qr';

// PROGRAMME SCRATCH (bloc ```scratch)
export type { ScratchNode, ScratchIssue } from './scratch';

// ============================================================================
// HORLOGE (bloc ```horloge)
// ============================================================================

export type { HorlogeNode, HorlogeIssue, HorlogeSpec, HorlogeTime } from './horloge';

// TORTUE (bloc ```tortue)
export type { TortueNode, TortueIssue, TortueSpec } from './tortue';

// CALCUL (bloc ```calcul)
export type { CalculNode, CalculIssue, CalculSpec } from './calcul';

// ROBOT (bloc ```robot)
export type { RobotNode, RobotIssue, RobotSpec, RobotScene, Instruction } from './robot';

// LABYRINTHE (bloc ```labyrinthe)
export type { LabyrintheNode, LabyrintheIssue, LabyrintheSpec, Regle } from './labyrinthe';

// RAYER (bloc ```rayer)
export type { RayerNode, RayerIssue, RayerSpec, Nombres } from './rayer';
// TRAVERSER (bloc ```traverser)
export type { TraverserNode, TraverserIssue, TraverserSpec } from './traverser';

// ENGRENAGES (bloc ```engrenages)
export type { EngrenagesNode, EngrenagesIssue, EngrenagesWheel } from './engrenages';

// TRI (bloc ```tri)
export type { TriNode, TriIssue, TriMethod } from './tri';

// YOHAKU (bloc ```yohaku)
export type { YohakuNode, YohakuIssue, YohakuSpec, YohakuCase, YohakuOperation } from './yohaku';

// TABLEUR (bloc ```tableur)
export type { TableurNode, TableurIssue, TableurSpec } from './tableur';
// ÉCHIQUIER (bloc ```echiquier)
export type { EchiquierNode, EchiquierIssue, EchiquierSpec } from './echiquier';

// MOTIF (bloc ```motif)
export type { MotifNode, MotifIssue, MotifSpec, MotifGrille, MotifPieces } from './motif';

// PYTHON À ÉCRIRE (bloc ```python-a-ecrire)
export type {
	PythonAEcrireNode,
	PythonAEcrireIssue,
	PythonAEcrireSpec,
	PythonExigence
} from './python-a-ecrire';

// ============================================================================
// PARTAGE (bloc ```partage)
// ============================================================================

export type { PartageNode, PartageSpec, PartageShape } from './partage';

// ============================================================================
// ESPACE (blocs ```cubes, puis ```solide et ```patron)
// ============================================================================

export type { EspaceNode, EspaceSpec, EspaceKind, CubesView } from './espace';

// ============================================================================
// OPÉRATION POSÉE (bloc ```operation)
// ============================================================================

export type { OperationNode, OperationIssue, OperationSpec, OperationTerm } from './operation';

// ============================================================================
// COLLECTION (bloc ```collection)
// ============================================================================

export type { CollectionNode, CollectionIssue, CollectionSpec, CollectionSet } from './collection';

// ============================================================================
// MONNAIE (bloc ```monnaie)
// ============================================================================

export type { MonnaieNode, MonnaieIssue, MonnaieSpec, MonnaieSet } from './monnaie';

// ============================================================================
// SCHÉMA EN BARRES (bloc ```schema-barres)
// ============================================================================

export type {
	SchemaBarresNode,
	SchemaBarresSpec,
	SchemaBarresBar,
	SchemaBarresSegment
} from './schema-barres';

// ============================================================================
// PARSER TYPES
// ============================================================================

export type { ParseOptions, ParseResult, MathPlaceholder, RenderOptions } from './parser';

// ============================================================================
// TEMPLATE TYPES (Branded Types)
// ============================================================================

export type { TemplateMarkdown, ResolvedMarkdown, MarkdownContent } from './template';

export {
	// Helper functions
	templateMarkdown,
	resolvedMarkdown,
	// Type guards
	hasUnresolvedSyntax,
	isTemplateMarkdown,
	isResolvedMarkdown,
	// Utility functions
	tryAsResolved,
	extractPlaceholders,
	getPlaceholderTypes
} from './template';

// ============================================================================
// PARAMETERIZATION TYPES
// ============================================================================

export type {
	// Tokens
	Token,
	// Variables
	Variable,
	ResolvedVariable,
	// Random
	NumberOrVariable,
	ArithmeticExclusion,
	Exclusion,
	RandomSpec,
	// Eval
	EvalModifiers,
	ParsedEvalExpression,
	// Resolution
	ResolutionContext,
	ValidationResult,
	ValidationError,
	// Display
	DisplayOptions
} from './parameterization';
