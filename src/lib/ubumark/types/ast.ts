/**
 * Ubumark AST - Type Definitions
 * =======================================
 *
 * Abstract Syntax Tree node types for the custom markdown parser.
 * Includes all node types for representing parsed markdown content.
 *
 * Node categories:
 * - Inline nodes: text, math-inline, line-break, blank
 * - Block nodes: paragraph, heading, list, table, math-block, image, etc.
 * - Special nodes: document (root), list-item
 *
 * @module ubumark/types/ast
 */

import type { CalloutKind, DetailKind } from '../utils/detail-kinds';
import type { ActivityKind } from '../utils/activity-kinds';
import type { NamedColor } from '#lib/theme/named-colors.ts';

// ============================================================================
// BASE NODE
// ============================================================================

/**
 * Base AST node
 */
export interface BaseNode {
	type: string;
}

// ============================================================================
// INLINE NODES
// ============================================================================

/**
 * Text node with optional formatting
 */
export interface TextNode extends BaseNode {
	type: 'text';
	content: string;
	bold?: boolean;
	italic?: boolean;
	code?: boolean;
	strikethrough?: boolean;
	highlight?: boolean;
	/** Détail de correction en ligne `[texte]{.rappel}` (ADR 0017) */
	detail?: DetailKind;
	/** Marquage à la main d'un mot du lexique : `[mot]{.def}`, `{.def=…}`, `{.nodef}` */
	lexicon?: LexiconMark;
	/** Texte coloré `[texte]{.orange}` : un nom de la palette des figures (ADR 0042) */
	color?: NamedColor;
	/**
	 * Classes inconnues d'un marquage `[texte]{.turquoise}` : le texte est rendu
	 * normalement, le prof voit un message. Posé sur le premier nœud du passage.
	 */
	unknownClasses?: string[];
	/**
	 * Mots du dictionnaire repérés dans ce texte (mots cliquables) : positions
	 * dans `content`. Le texte n'est pas découpé : l'arbre garde sa forme, et les
	 * champs de réponse voisins ne sont pas recréés quand le repérage arrive.
	 */
	terms?: TermRange[];
}

/** Marquage à la main d'un mot du lexique dans un texte. */
export interface LexiconMark {
	/** `force` : toujours cliquable ; `block` : jamais repéré automatiquement */
	mode: 'force' | 'block';
	/** Entrée visée par `{.def=carré (géométrie)}` */
	target?: string;
}

/** Un mot cliquable dans un texte, et les entrées qu'il ouvre (plusieurs pour un homonyme). */
export interface TermRange {
	/** Début et fin (exclue) du mot dans le texte */
	start: number;
	end: number;
	/** Nom de chaque entrée, suivi de son sens pour un homonyme : « carré (puissance) » */
	ids: string[];
}

/**
 * Inline math node ($...$)
 */
export interface MathInlineNode extends BaseNode {
	type: 'math-inline';
	/** Math expression in its original syntax (LaTeX or custom) */
	expression: string;
	/** Syntax used: 'latex' for $...$ or 'custom' for ~...~ */
	syntax: 'latex' | 'custom';
	/** If this node represents a named expression (convention: variable starting with "expression") */
	expressionName?: string;
	/** Détail de correction en ligne `[texte]{.rappel}` (ADR 0017) */
	detail?: DetailKind;
	/** Formule dans un texte coloré `[…]{.orange}` (ADR 0042) */
	color?: NamedColor;
	/** Formule dans du gras `**…**` : en gras elle aussi (V401) */
	bold?: boolean;
}

/**
 * Line break node (hard break with \\ or soft break)
 */
export interface LineBreakNode extends BaseNode {
	type: 'line-break';
	hard?: boolean; // true for hard break (\\), false for soft break
}

/**
 * Blank node - represents a fill-in-the-blank input field
 *
 * Syntax in markdown: {{blank:N}} where N is the 0-based index,
 * or [_] for positional shorthand (index assigned by assignBlankIndices).
 *
 * @example
 * ```markdown
 * Calculate $2 + 3$ = {{blank:0}}
 * ```
 */
export interface BlankNode extends BaseNode {
	type: 'blank';
	/** 0-based index of the blank (corresponds to the N in {{blank:N}}) */
	index: number;
}

/**
 * Link node - represents a hyperlink
 *
 * Syntax in markdown: [text](url) or [text](url "title")
 *
 * @example
 * ```markdown
 * Visit [our site](https://example.com)
 * Check [documentation](https://docs.example.com "Official docs")
 * ```
 */
export interface LinkNode extends BaseNode {
	type: 'link';
	/** The visible link text */
	text: string;
	/** The URL/href of the link */
	url: string;
	/** Optional title attribute (shown on hover) */
	title?: string;
}

/**
 * Hashtag node - represents a hashtag for categorization
 *
 * Syntax in markdown: #tag (must start with letter, supports accents)
 *
 * @example
 * ```markdown
 * Exercice de #mathematiques niveau #facile
 * #equation-second-degre #algebre_II
 * ```
 */
export interface HashtagNode extends BaseNode {
	type: 'hashtag';
	/** The tag name without the # prefix */
	tag: string;
}

/**
 * Mention node - represents a user mention
 *
 * Syntax in markdown: @username (must start with letter)
 *
 * @example
 * ```markdown
 * Bravo @alice pour cette solution !
 * Assigné à @jean.dupont et @user_123
 * ```
 */
export interface MentionNode extends BaseNode {
	type: 'mention';
	/** The username without the @ prefix */
	username: string;
}

/**
 * Hint reference node - renders as expandable hint button
 *
 * Syntax in markdown: {{hint:id}} where id references a hint in the exercise variation
 *
 * The hint ID must:
 * - Start with a letter (a-zA-Z)
 * - Can contain letters, numbers, dashes, underscores
 *
 * @example
 * ```markdown
 * Calculate the derivative. {{hint:derivative-rule}} Then simplify.
 * Use the formula {{hint:formula1}} to solve this equation.
 * ```
 */
export interface HintReferenceNode extends BaseNode {
	type: 'hint-reference';
	/** The hint ID (without "hint:" prefix) */
	hintId: string;
}

/**
 * Valid reference types for internal links
 */
export type InternalLinkReferenceType =
	| 'chapter'
	| 'document'
	| 'exercise'
	| 'assessment'
	| 'series'
	| 'question'
	| 'worksheet'
	| 'worksheet_exercise'
	| 'python_exercise'
	| 'python_notebook'
	| 'construction'
	| 'blockly_exercise';

/**
 * Internal link node - references internal resources
 *
 * Syntax in markdown: [[type:uuid|label]]
 *
 * Supported types:
 * - chapter: Link to a chapter/lesson
 * - document: Link to a document
 * - exercise: Link to an exercise
 * - assessment: Link to an assessment
 * - question: Link to a question template
 *
 * @example
 * ```markdown
 * Voir le [[chapter:550e8400-e29b-41d4-a716-446655440000|Chapitre Fractions]] pour plus de details.
 * Exercice similaire: [[exercise:123e4567-e89b-12d3-a456-426614174000|Exercice 5]]
 * ```
 */
export interface InternalLinkNode extends BaseNode {
	type: 'internal-link';
	/** The type of resource being referenced */
	referenceType: InternalLinkReferenceType;
	/** UUID of the referenced resource */
	uuid: string;
	/**
	 * Sélection d'exercices d'une fiche, sans le `#` : `"3,5-7"`.
	 *
	 * Absente pour tous les autres types, et pour une fiche citée entière.
	 */
	selection?: string;
	/** Display label for the link */
	label: string;
}

/**
 * Pastille de point du programme : `[[point:<uuid>|<intitulé>]]`
 *
 * Écrite par le prof dans une séance du cahier de texte pour dire qu'un point
 * du programme y a été travaillé. Ce n'est PAS un lien : elle ne s'affiche que
 * dans l'éditeur du prof ; partout ailleurs (élève, lien public, aperçus) elle
 * ne rend rien. `label` n'est qu'un repère : l'identifiant fait foi.
 */
export interface CurriculumPointNode extends BaseNode {
	type: 'curriculum-point';
	uuid: string;
	label: string;
}

/**
 * Union of inline nodes (can appear within paragraphs, headings, etc.)
 */
export type InlineNode =
	| TextNode
	| MathInlineNode
	| LineBreakNode
	| BlankNode
	| LinkNode
	| HashtagNode
	| MentionNode
	| HintReferenceNode
	| InternalLinkNode
	| CurriculumPointNode;

// ============================================================================
// BLOCK NODES
// ============================================================================

/**
 * Paragraph node (container for inline content)
 */
export interface ParagraphNode extends BaseNode {
	type: 'paragraph';
	children: InlineNode[];
}

/**
 * Heading node (# to ######)
 */
export interface HeadingNode extends BaseNode {
	type: 'heading';
	level: 1 | 2 | 3 | 4 | 5 | 6;
	children: InlineNode[];
}

/**
 * List item node
 */
export interface ListItemNode extends BaseNode {
	type: 'list-item';
	children: ASTNode[]; // Can contain nested lists, paragraphs, etc.
	/** True if there's a blank line between content and nested items (loose list) */
	loose?: boolean;
}

/**
 * List node (ordered or unordered)
 */
export interface ListNode extends BaseNode {
	type: 'list';
	ordered: boolean; // true for numbered lists, false for bullet lists
	start?: number; // Starting number for ordered lists (default: 1)
	/** Nombre de colonnes (2 à 4), posé par le marqueur `:colonnes N` ; absent = une colonne */
	columns?: number;
	items: ListItemNode[];
}

/**
 * Table cell node
 */
export interface TableCellNode {
	content: string; // Can contain inline markdown (text, math, etc.)
	align?: 'left' | 'center' | 'right';
}

/**
 * Table node (GFM-style)
 *
 * Supports transposition via the `:table-h` directive:
 * - When `transpose: false` (default): Normal table with headers in first row
 * - When `transpose: true`: Table is transposed for display (rows become columns)
 *   The original header cells become the first column (displayed as headers)
 *
 * Supports double-entry tables via the `:table-cross` directive:
 * - When `cross: true`: Both first row AND first column are headers
 *   This is useful for multiplication tables, cross-reference tables, etc.
 *   The corner cell (row 0, col 0) is styled based on whether it has content.
 *
 * The AST stores the table as written in markdown. Transposition/cross is done by renderers.
 */
export interface TableNode extends BaseNode {
	type: 'table';
	header: TableCellNode[];
	rows: TableCellNode[][];
	alignments: ('left' | 'center' | 'right')[];
	/** When true, renderers transpose the table (headers become first column) */
	transpose?: boolean;
	/** When true, renderers treat first row AND first column as headers (double-entry table) */
	cross?: boolean;
}

/**
 * Block math node ($$...$$)
 */
export interface MathBlockNode extends BaseNode {
	type: 'math-block';
	/** Math expression in its original syntax (LaTeX or custom) */
	expression: string;
	/** Syntax used: 'latex' for $$...$$ or 'custom' for ~~...~~ */
	syntax: 'latex' | 'custom';
	/** If this node represents a named expression (convention: variable starting with "expression") */
	expressionName?: string;
}

// ============================================================================
// IMAGE NODE & TYPES
// ============================================================================

/**
 * Classes of semantic sizes for images
 *
 * Used to define responsive sizing strategies for different contexts.
 * Each class maps to specific dimensions in HTML, LaTeX, and Typst formats.
 */
export type ImageSizeClass = 'inline' | 'small' | 'medium' | 'large' | 'full';

/**
 * Alignment options for images
 *
 * Controls how images are positioned within their container
 */
export type ImageAlignment = 'left' | 'center' | 'right';

/**
 * Mapping of image dimensions by output format
 *
 * Defines how a semantic size class translates to actual dimensions
 * in different output formats (HTML, LaTeX, Typst)
 */
export interface ImageSizeMapping {
	html: {
		width: string;
		maxWidth?: string;
		maxHeight?: string;
	};
	latex: string;
	typst: string;
}

/**
 * Default image size mappings by semantic class
 *
 * Provides standard dimension mappings for each size class across all formats.
 * Can be customized per document or exercise as needed.
 *
 * @example Using in rendering
 * ```typescript
 * const imageNode: ImageNode = { type: 'image', src: 'img.png', sizeClass: 'medium' };
 * const dimensions = DEFAULT_IMAGE_SIZE_MAPPINGS[imageNode.sizeClass || 'medium'];
 * // dimensions = { html: { width: '50%', maxWidth: '600px' }, latex: '0.5\\textwidth', typst: '50%' }
 * ```
 */
export const DEFAULT_IMAGE_SIZE_MAPPINGS: Record<ImageSizeClass, ImageSizeMapping> = {
	inline: {
		html: { width: '1.5em', maxHeight: '1.5em' },
		latex: '1em',
		typst: '1em'
	},
	small: {
		html: { width: '25%', maxWidth: '300px' },
		latex: '0.25\\textwidth',
		typst: '25%'
	},
	medium: {
		html: { width: '50%', maxWidth: '600px' },
		latex: '0.5\\textwidth',
		typst: '50%'
	},
	large: {
		html: { width: '75%', maxWidth: '900px' },
		latex: '0.75\\textwidth',
		typst: '75%'
	},
	full: {
		html: { width: '100%', maxWidth: '1200px' },
		latex: '\\textwidth',
		typst: '100%'
	}
};

/**
 * Image node
 *
 * Supports both standalone images and linked images (clickable).
 *
 * @example Standalone image
 * ```markdown
 * ![alt](image.png "title")
 * ```
 *
 * @example Linked image (clickable)
 * ```markdown
 * [![alt](image.png)](https://example.com)
 * [![alt](image.png "img title")](https://example.com "link title")
 * ```
 */
export interface ImageNode extends BaseNode {
	type: 'image';
	src: string; // URL (relative or absolute)
	alt?: string; // Alt text for accessibility
	title?: string; // Optional title
	// Multi-format sizing support
	sizeClass?: ImageSizeClass;
	widthPercent?: number; // 0-100, percentage of text width
	alignment?: ImageAlignment;
	caption?: string;
	originalWidth?: number; // Original image width in pixels
	originalHeight?: number; // Original image height in pixels
	// Link support (for clickable images)
	href?: string; // Link URL when image is clickable
	linkTitle?: string; // Link title attribute (shown on hover)
}

// ============================================================================
// VIDEO NODE
// ============================================================================

/**
 * Video provider type
 *
 * Determines how the video should be rendered:
 * - 'html5': Native HTML5 video element for local/direct video files
 * - 'youtube': YouTube embed via iframe
 */
export type VideoProvider = 'html5' | 'youtube';

/**
 * Video node
 *
 * Supports HTML5 video files and YouTube embeds.
 * Uses the same sizing system as images (sizeClass, widthPercent, alignment).
 *
 * @example HTML5 video
 * ```markdown
 * !video[Demo](video.mp4){controls}
 * !video[Animation](animation.webm){autoplay loop muted size=medium}
 * ```
 *
 * @example YouTube embed
 * ```markdown
 * !video[Tutorial](https://youtube.com/watch?v=VIDEO_ID){size=large}
 * !video[Course](https://youtu.be/VIDEO_ID){align=center}
 * ```
 */
export interface VideoNode extends BaseNode {
	type: 'video';
	/** Video source URL (file path or YouTube URL) */
	src: string;
	/** Alt text for accessibility */
	alt?: string;

	// Provider detection (auto-detected from URL)
	/** Video provider: 'html5' for direct files, 'youtube' for YouTube */
	provider?: VideoProvider;
	/** YouTube video ID (extracted from URL if provider is 'youtube') */
	videoId?: string;

	// Sizing (same pattern as images)
	/** Semantic size class */
	sizeClass?: ImageSizeClass;
	/** Width as percentage (0-100) */
	widthPercent?: number;
	/** Horizontal alignment */
	alignment?: ImageAlignment;

	// Playback options
	/** Show video controls (default: true) */
	controls?: boolean;
	/** Auto-play video (default: false, requires muted in most browsers) */
	autoplay?: boolean;
	/** Loop video playback (default: false) */
	loop?: boolean;
	/** Mute video audio (default: false) */
	muted?: boolean;
}

/**
 * Horizontal rule node (---, ***, ___)
 */
export interface HorizontalRuleNode extends BaseNode {
	type: 'horizontal-rule';
}

/**
 * Blockquote node (> content)
 * Can contain any block content (paragraphs, lists, nested blockquotes)
 */
export interface BlockquoteNode extends BaseNode {
	type: 'blockquote';
	children: BlockNode[]; // Can contain paragraphs, lists, nested blockquotes
	/** Encadré typé `> [!méthode]` (ADR 0017) ; absent pour une citation ordinaire */
	callout?: CalloutKind;
	/** Encadré d'activité du cahier `> [!cours]` (option `activityCallouts`) */
	activity?: ActivityKind;
}

/**
 * Code block node (```language\ncode\n```)
 * Contains raw code with optional language identifier
 */
export interface CodeBlockNode extends BaseNode {
	type: 'code-block';
	code: string; // Raw code content (preserves all formatting)
	language?: string; // Optional language identifier (e.g., 'typescript', 'python')
}

// ============================================================================
// VARIATION TABLE NODE (imported from variation-table.ts)
// ============================================================================

// Re-export VariationTableNode for inclusion in BlockNode union
export type { VariationTableNode } from './variation-table';

// Re-export ProbabilityTreeNode for inclusion in BlockNode union
export type { ProbabilityTreeNode } from './probability-tree';

// Re-export TrigCircleNode for inclusion in BlockNode union
export type { TrigCircleNode } from './trig-circle';

// Re-export NumberLineNode for inclusion in BlockNode union
export type { NumberLineNode } from './number-line';

// Re-export CourbeNode for inclusion in BlockNode union
export type { CourbeNode } from './courbe';
export type { FigureNode } from './figure';
export type { StatChartNode } from './stat-chart';
export type { QrNode } from './qr';
export type { EngrenagesNode } from './engrenages';
export type { TriNode } from './tri';
export type { ScratchNode } from './scratch';
export type { HorlogeNode } from './horloge';
export type { TortueNode } from './tortue';
export type { CalculNode } from './calcul';
export type { RobotNode } from './robot';
export type { LabyrintheNode } from './labyrinthe';
export type { RayerNode } from './rayer';
export type { TraverserNode } from './traverser';
export type { YohakuNode } from './yohaku';
export type { TableurNode } from './tableur';
export type { EchiquierNode } from './echiquier';
export type { MotifNode } from './motif';
export type { PythonAEcrireNode } from './python-a-ecrire';
export type { PartageNode } from './partage';
export type { EspaceNode } from './espace';
export type { OperationNode } from './operation';
export type { CollectionNode } from './collection';
export type { MonnaieNode } from './monnaie';
export type { SchemaBarresNode } from './schema-barres';
export type { ChoiceNode } from './choix';
export type { RangerNode } from './ranger';
export type { AssocierNode } from './associer';
export type { TrousNode } from './trous';

// Import the types for use in BlockNode union
import type { VariationTableNode } from './variation-table';
import type { ProbabilityTreeNode } from './probability-tree';
import type { TrigCircleNode } from './trig-circle';
import type { NumberLineNode } from './number-line';
import type { CourbeNode } from './courbe';
import type { FigureNode } from './figure';
import type { StatChartNode } from './stat-chart';
import type { QrNode } from './qr';
import type { EngrenagesNode } from './engrenages';
import type { TriNode } from './tri';
import type { ScratchNode } from './scratch';
import type { HorlogeNode } from './horloge';
import type { TortueNode } from './tortue';
import type { CalculNode } from './calcul';
import type { RobotNode } from './robot';
import type { LabyrintheNode } from './labyrinthe';
import type { RayerNode } from './rayer';
import type { TraverserNode } from './traverser';
import type { YohakuNode } from './yohaku';
import type { TableurNode } from './tableur';
import type { EchiquierNode } from './echiquier';
import type { MotifNode } from './motif';
import type { PythonAEcrireNode } from './python-a-ecrire';
import type { PartageNode } from './partage';
import type { EspaceNode } from './espace';
import type { OperationNode } from './operation';
import type { CollectionNode } from './collection';
import type { MonnaieNode } from './monnaie';
import type { SchemaBarresNode } from './schema-barres';
import type { ChoiceNode } from './choix';
import type { RangerNode } from './ranger';
import type { AssocierNode } from './associer';
import type { TrousNode } from './trous';

/**
 * Union of block nodes (top-level document structure)
 */
export type BlockNode =
	| ParagraphNode
	| HeadingNode
	| ListNode
	| TableNode
	| MathBlockNode
	| ImageNode
	| VideoNode
	| HorizontalRuleNode
	| BlockquoteNode
	| CodeBlockNode
	| VariationTableNode
	| ProbabilityTreeNode
	| TrigCircleNode
	| NumberLineNode
	| CourbeNode
	| FigureNode
	| StatChartNode
	| QrNode
	| EngrenagesNode
	| TriNode
	| ScratchNode
	| HorlogeNode
	| TortueNode
	| CalculNode
	| RobotNode
	| LabyrintheNode
	| RayerNode
	| TraverserNode
	| YohakuNode
	| TableurNode
	| EchiquierNode
	| MotifNode
	| PythonAEcrireNode
	| PartageNode
	| EspaceNode
	| OperationNode
	| CollectionNode
	| MonnaieNode
	| SchemaBarresNode
	| ChoiceNode
	| RangerNode
	| AssocierNode
	| TrousNode;

// ============================================================================
// COMPOSITE NODES
// ============================================================================

/**
 * Union of all AST nodes
 */
export type ASTNode = InlineNode | BlockNode | ListItemNode;

/**
 * Document root (array of block nodes)
 */
export interface DocumentNode {
	type: 'document';
	children: BlockNode[];
}

// ============================================================================
// INPUT STATE
// ============================================================================

/**
 * Unified state for all input fields (text blanks and math prompts)
 *
 * Used by MarkdownRenderer to manage fill-in-the-blank inputs.
 * The `type` discriminant allows validation logic to differentiate
 * between text (from {{blank:N}}) and math (from \placeholder[N]{}) inputs.
 *
 * @example Text input state
 * ```typescript
 * const textInput: InputState = {
 *   index: 1,
 *   value: '42',
 *   type: 'text',
 *   isCorrect: true
 * };
 * ```
 *
 * @example Math input state
 * ```typescript
 * const mathInput: InputState = {
 *   index: 2,
 *   value: 'x^2 + 1',
 *   type: 'math',
 *   isCorrect: null // not yet validated
 * };
 * ```
 */
export interface InputState {
	/** 0-based index identifying the input field */
	index: number;
	/** Current value (text or LaTeX depending on type) */
	value: string;
	/**
	 * Discriminant: 'text' for {{blank:N}}, 'math' for \placeholder[N]{}, 'graphical' for graphical tools,
	 * 'choice' pour une case « choix » (bloc ```choix ; valeur : indices d'origine cochés, « 0;2 »)
	 */
	type: 'text' | 'math' | 'graphical' | 'choice';
	/** Validation state: true=correct, false=incorrect, null=not validated */
	isCorrect: boolean | null;
	/**
	 * Juste mais forme non optimale (R12, ambre) : n'a d'effet qu'avec
	 * `isCorrect: true`. Absent = comportement historique (vert / rouge).
	 */
	unoptimal?: boolean;
	/** Case texte : mots proposés pendant la frappe (`questions/word-pool.ts`) */
	suggestions?: string[];
}
