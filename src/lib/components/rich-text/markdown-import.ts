/**
 * Markdown to TipTap JSON Converter
 * ==================================
 *
 * Converts Markdown text to TipTap JSON format using the existing
 * ubumark parser. Handles all supported block and inline types.
 *
 * @module rich-text/markdown-import
 */

import type { JSONContent } from '@tiptap/core';
import { parseMarkdown } from '#lib/ubumark/parser/markdown-parser.ts';
import { editorColorValue } from './text-color';
import { parseCustomSafe, toLatex } from '#lib/mathAST/index.ts';
import type { GenericFunctionConfig } from '#lib/mathAST/parser/types.ts';
import type {
	DocumentNode,
	BlockNode,
	InlineNode,
	ParagraphNode,
	HeadingNode,
	ListNode,
	ListItemNode,
	BlockquoteNode,
	CodeBlockNode,
	MathBlockNode,
	TextNode,
	MathInlineNode,
	BlankNode,
	ImageNode,
	VideoNode,
	TableNode,
	LinkNode,
	HashtagNode,
	MentionNode,
	VariationTableNode,
	ProbabilityTreeNode
} from '#lib/ubumark/types/index.ts';
import type { FigureNode } from '#lib/ubumark/types/figure.ts';

// ============================================================================
// TEMPLATE DETECTION REGEX (same as template-extensions.ts)
// ============================================================================

/**
 * Regex patterns for detecting template syntax in text
 */
const TEMPLATE_PATTERNS = {
	// Variable: {{varName}} - letters/underscores only, NOT random/eval/blank
	variable: /^\{\{([a-zA-Z_][a-zA-Z0-9_]*)\}\}$/,

	// Random: {{1..10}}, {{random:...}}, {{a|b|c}}, {{2.3}}
	random:
		/^\{\{((?:random:)?(?:\d+(?:\.\d+)?\.{2}\d+(?:\.\d+)?(?::\d+(?:\.\d+)?)?(?:![^}]+)?(?:;[+-]+)?|\d+\.\d+|[^}|]+(?:\|[^}|]+)+))\}\}$/,

	// Eval: {{eval:expression}}
	eval: /^\{\{eval:([^}]+)\}\}$/,

	// Blank: {{blank:N}}
	blank: /^\{\{blank:(\d+)\}\}$/
};

/**
 * Classify a potential template string
 * Returns the type and extracted content, or null if not a template
 */
function classifyTemplate(
	text: string
): { type: 'variable' | 'random' | 'eval' | 'blank'; value: string } | null {
	// Check blank first (most specific)
	const blankMatch = text.match(TEMPLATE_PATTERNS.blank);
	if (blankMatch) {
		return { type: 'blank', value: blankMatch[1] };
	}

	// Check eval
	const evalMatch = text.match(TEMPLATE_PATTERNS.eval);
	if (evalMatch) {
		return { type: 'eval', value: evalMatch[1] };
	}

	// Check variable (must be just letters/underscores)
	const varMatch = text.match(TEMPLATE_PATTERNS.variable);
	if (varMatch) {
		return { type: 'variable', value: varMatch[1] };
	}

	// Check random (includes ranges, discrete lists, decimal digits)
	const randomMatch = text.match(TEMPLATE_PATTERNS.random);
	if (randomMatch) {
		return { type: 'random', value: randomMatch[1] };
	}

	return null;
}

// ============================================================================
// IMPORT OPTIONS & CONTEXT
// ============================================================================

/**
 * Options for markdown import
 */
export interface MarkdownImportOptions {
	/** Generic function configuration for math parsing (e.g., for C', P' notation) */
	genericFunctions?: GenericFunctionConfig;
	/** Encadrés d'activité du cahier (`> [!cours]`…) : lus seulement dans le cahier. */
	activityCallouts?: boolean;
	/** Pastilles de points `[[point:…]]` : lues seulement dans le cahier (sinon texte). */
	curriculumPoints?: boolean;
}

/**
 * Module-level context for current import operation.
 * This avoids passing options through every intermediate function.
 */
let currentImportContext: MarkdownImportOptions = {};

// ============================================================================
// MAIN CONVERTER
// ============================================================================

/**
 * Convert Markdown text to TipTap JSON format
 *
 * Uses the existing markdown parser to create an AST, then converts
 * that AST to TipTap's JSON structure.
 *
 * @param markdown - Markdown text to convert
 * @param options - Optional import options (e.g., genericFunctions for C'(x) notation)
 * @returns TipTap JSON document
 *
 * @example
 * const json = markdownToTipTap('Hello **world** with $x^2$');
 * // Returns: { type: 'doc', content: [...] }
 *
 * @example
 * // With generic functions for derivative notation
 * const json = markdownToTipTap('Calculate ~~C\'(x)~~', {
 *   genericFunctions: { names: ['C', 'P'], allowDerivatives: true }
 * });
 */
export function markdownToTipTap(markdown: string, options?: MarkdownImportOptions): JSONContent {
	if (!markdown || markdown.trim() === '') {
		return { type: 'doc', content: [] };
	}

	// Set context for this import operation
	currentImportContext = options ?? {};

	try {
		// Parse markdown to AST using existing parser
		const ast = parseMarkdown(markdown, {
			activityCallouts: options?.activityCallouts,
			curriculumPoints: options?.curriculumPoints
		});

		// Convert AST to TipTap JSON
		return convertDocument(ast);
	} finally {
		// Clear context after import
		currentImportContext = {};
	}
}

// ============================================================================
// DOCUMENT CONVERSION
// ============================================================================

/**
 * Convert DocumentNode to TipTap doc
 */
function convertDocument(doc: DocumentNode): JSONContent {
	const content = doc.children
		.map((block) => convertBlock(block))
		.filter((node): node is JSONContent => node !== null);

	return {
		type: 'doc',
		content
	};
}

// ============================================================================
// BLOCK CONVERSION
// ============================================================================

/**
 * Convert a block node to TipTap JSON
 */
function convertBlock(block: BlockNode): JSONContent | null {
	switch (block.type) {
		case 'paragraph':
			return convertParagraph(block);

		case 'heading':
			return convertHeading(block);

		case 'list':
			return convertList(block);

		case 'blockquote':
			return convertBlockquote(block);

		case 'code-block':
			return convertCodeBlock(block);

		case 'math-block':
			return convertMathBlock(block);

		case 'horizontal-rule':
			return { type: 'horizontalRule' };

		case 'image':
			return convertImage(block as ImageNode);

		case 'video':
			return convertVideo(block as VideoNode);

		case 'table':
			return convertTable(block as TableNode);

		case 'variation-table':
			return convertVariationTable(block as VariationTableNode);

		// La droite graduée est reconstruite depuis son TEXTE SOURCE, que le
		// parser conserve désormais : le nœud ubumark est structuré, alors que
		// l'éditeur riche stocke la droite sous forme de texte.
		case 'number-line':
			return {
				type: 'numberLine',
				attrs: { content: (block as { source?: string }).source ?? '' }
			};

		case 'trig-circle':
			return {
				type: 'trigCircle',
				attrs: { content: (block as { source?: string }).source ?? '' }
			};

		case 'probability-tree':
			return convertProbabilityTree(block as ProbabilityTreeNode);

		// Pas de nœud TipTap dédié : un bloc de code `courbe` porte le texte
		// source, ce qui garde aussi un bloc en erreur (sinon il disparaîtrait).
		case 'courbe':
			return convertCodeBlock({ type: 'code-block', language: 'courbe', code: block.source });
		case 'figure':
			return convertCodeBlock({
				type: 'code-block',
				language: figureFence(block),
				code: block.source
			});
		case 'stat-chart':
			return convertCodeBlock({ type: 'code-block', language: block.kind, code: block.source });
		case 'qr':
			return convertCodeBlock({ type: 'code-block', language: 'qr', code: block.source });
		case 'engrenages':
			return convertCodeBlock({ type: 'code-block', language: 'engrenages', code: block.source });
		case 'tri':
			return convertCodeBlock({ type: 'code-block', language: 'tri', code: block.source });
		case 'scratch':
			return convertCodeBlock({ type: 'code-block', language: 'scratch', code: block.source });
		case 'horloge':
			return convertCodeBlock({ type: 'code-block', language: 'horloge', code: block.source });
		case 'tortue':
			return convertCodeBlock({ type: 'code-block', language: 'tortue', code: block.source });
		case 'calcul':
			return convertCodeBlock({ type: 'code-block', language: 'calcul', code: block.source });
		case 'robot':
			return convertCodeBlock({ type: 'code-block', language: 'robot', code: block.source });
		case 'labyrinthe':
			return convertCodeBlock({ type: 'code-block', language: 'labyrinthe', code: block.source });
		case 'rayer':
			return convertCodeBlock({ type: 'code-block', language: 'rayer', code: block.source });
		case 'traverser':
			return convertCodeBlock({ type: 'code-block', language: 'traverser', code: block.source });
		case 'yohaku':
			return convertCodeBlock({ type: 'code-block', language: 'yohaku', code: block.source });
		case 'tableur':
			return convertCodeBlock({ type: 'code-block', language: 'tableur', code: block.source });
		case 'echiquier':
			return convertCodeBlock({ type: 'code-block', language: 'echiquier', code: block.source });
		case 'motif':
			return convertCodeBlock({ type: 'code-block', language: 'motif', code: block.source });
		case 'python-a-ecrire':
			return convertCodeBlock({
				type: 'code-block',
				language: 'python-a-ecrire',
				code: block.source
			});
		case 'partage':
			return convertCodeBlock({ type: 'code-block', language: 'partage', code: block.source });
		case 'espace':
			return convertCodeBlock({ type: 'code-block', language: block.genre, code: block.source });
		case 'operation':
			return convertCodeBlock({ type: 'code-block', language: 'operation', code: block.source });
		case 'collection':
			return convertCodeBlock({ type: 'code-block', language: 'collection', code: block.source });
		case 'monnaie':
			return convertCodeBlock({ type: 'code-block', language: 'monnaie', code: block.source });
		case 'schema-barres':
			return convertCodeBlock({
				type: 'code-block',
				language: 'schema-barres',
				code: block.source
			});
		case 'choice':
			return convertCodeBlock({ type: 'code-block', language: 'choix', code: block.source });
		case 'ranger':
			return convertCodeBlock({ type: 'code-block', language: 'ranger', code: block.source });
		case 'associer':
			return convertCodeBlock({ type: 'code-block', language: 'associer', code: block.source });
		case 'trous':
			return convertCodeBlock({ type: 'code-block', language: 'trous', code: block.source });

		default:
			return null;
	}
}

/**
 * Convert ParagraphNode to TipTap paragraph
 */
function convertParagraph(para: ParagraphNode): JSONContent | null {
	const content = convertInlineNodes(para.children);

	// Skip empty paragraphs
	if (content.length === 0) {
		return null;
	}

	return {
		type: 'paragraph',
		content
	};
}

/**
 * Convert HeadingNode to TipTap heading
 */
function convertHeading(heading: HeadingNode): JSONContent {
	const content = convertInlineNodes(heading.children);

	return {
		type: 'heading',
		attrs: { level: heading.level },
		content
	};
}

/**
 * Convert ListNode to TipTap bulletList or orderedList
 */
/** `[ ] ` ou `[x] ` en tête d'un élément de liste : une case à cocher. */
const TASK_PREFIX = /^\[([ xX])\]\s+/;

function convertList(list: ListNode): JSONContent {
	// Une liste dont TOUS les éléments portent une case est une liste de tâches.
	// Ubumark n'a pas de grammaire pour ça : on la reconnaît ici, à l'import
	// TipTap, plutôt que de toucher au parser partagé avec les exercices.
	if (!list.ordered && list.items.length > 0) {
		const taches = list.items.map((item) => convertTaskItem(item));
		if (taches.every((tache): tache is JSONContent => tache !== null)) {
			return { type: 'taskList', content: taches };
		}
	}

	const type = list.ordered ? 'orderedList' : 'bulletList';

	const content = list.items.map((item) => convertListItem(item));

	const result: JSONContent = {
		type,
		content
	};

	// Add start attribute for ordered lists that don't start at 1
	if (list.ordered && list.start && list.start !== 1) {
		result.attrs = { start: list.start };
	}

	// `:colonnes N` devient un attribut de la liste (réécrit à l'export)
	if (list.columns && list.columns > 1) {
		result.attrs = { ...result.attrs, columns: list.columns };
	}

	return result;
}

/**
 * Convert ListItemNode to TipTap listItem
 *
 * IMPORTANT: TipTap's ListItem schema is `content: 'paragraph block*'`
 * This means a listItem MUST start with a paragraph, followed by zero or more blocks.
 * If the first child is NOT a paragraph, we must insert an empty paragraph first.
 */
/**
 * Un élément de liste en case à cocher, ou `null` s'il n'en est pas une.
 *
 * Le préfixe est retiré du premier nœud texte : le laisser afficherait
 * « [x] Fait » à l'intérieur de la case.
 */
function convertTaskItem(item: ListItemNode): JSONContent | null {
	const converti = convertListItem(item);
	const premier = converti.content?.[0];
	const texte = premier?.content?.[0];
	if (typeof texte?.text !== 'string') return null;

	const marque = texte.text.match(TASK_PREFIX);
	if (!marque) return null;

	texte.text = texte.text.slice(marque[0].length);
	return {
		type: 'taskItem',
		attrs: { checked: marque[1].toLowerCase() === 'x' },
		content: converti.content
	};
}

function convertListItem(item: ListItemNode): JSONContent {
	const content: JSONContent[] = [];

	for (const child of item.children) {
		if (child.type === 'paragraph') {
			const para = convertParagraph(child);
			if (para) content.push(para);
		} else if (child.type === 'list') {
			content.push(convertList(child));
		} else if (child.type === 'code-block') {
			const code = convertCodeBlock(child);
			if (code) content.push(code);
		} else if (child.type === 'math-block') {
			content.push(convertMathBlock(child));
		} else if (child.type === 'blockquote') {
			content.push(convertBlockquote(child));
		} else if (child.type === 'table') {
			content.push(convertTable(child));
		} else if (child.type === 'variation-table') {
			content.push(convertVariationTable(child as VariationTableNode));
		} else if (child.type === 'probability-tree') {
			content.push(convertProbabilityTree(child as ProbabilityTreeNode));
		} else if (child.type === 'courbe') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'courbe', code: child.source })
			);
		} else if (child.type === 'figure') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: figureFence(child), code: child.source })
			);
		} else if (child.type === 'stat-chart') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: child.kind, code: child.source })
			);
		} else if (child.type === 'qr') {
			content.push(convertCodeBlock({ type: 'code-block', language: 'qr', code: child.source }));
		} else if (child.type === 'engrenages') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'engrenages', code: child.source })
			);
		} else if (child.type === 'tri') {
			content.push(convertCodeBlock({ type: 'code-block', language: 'tri', code: child.source }));
		} else if (child.type === 'scratch') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'scratch', code: child.source })
			);
		} else if (child.type === 'horloge') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'horloge', code: child.source })
			);
		} else if (child.type === 'tortue') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'tortue', code: child.source })
			);
		} else if (child.type === 'calcul') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'calcul', code: child.source })
			);
		} else if (child.type === 'robot') {
			content.push(convertCodeBlock({ type: 'code-block', language: 'robot', code: child.source }));
		} else if (child.type === 'labyrinthe') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'labyrinthe', code: child.source })
			);
		} else if (child.type === 'rayer') {
			content.push(convertCodeBlock({ type: 'code-block', language: 'rayer', code: child.source }));
		} else if (child.type === 'traverser') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'traverser', code: child.source })
			);
		} else if (child.type === 'tableur') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'tableur', code: child.source })
			);
		} else if (child.type === 'yohaku') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'yohaku', code: child.source })
			);
		} else if (child.type === 'echiquier') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'echiquier', code: child.source })
			);
		} else if (child.type === 'motif') {
			content.push(convertCodeBlock({ type: 'code-block', language: 'motif', code: child.source }));
		} else if (child.type === 'python-a-ecrire') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'python-a-ecrire', code: child.source })
			);
		} else if (child.type === 'operation') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'operation', code: child.source })
			);
		} else if (child.type === 'collection') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'collection', code: child.source })
			);
		} else if (child.type === 'monnaie') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'monnaie', code: child.source })
			);
		} else if (child.type === 'schema-barres') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'schema-barres', code: child.source })
			);
		} else if (child.type === 'ranger') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'ranger', code: child.source })
			);
		} else if (child.type === 'associer') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'associer', code: child.source })
			);
		} else if (child.type === 'trous') {
			content.push(convertCodeBlock({ type: 'code-block', language: 'trous', code: child.source }));
		} else if (child.type === 'partage') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: 'partage', code: child.source })
			);
		} else if (child.type === 'espace') {
			content.push(
				convertCodeBlock({ type: 'code-block', language: child.genre, code: child.source })
			);
		} else if (child.type === 'image') {
			content.push(convertImage(child as ImageNode));
		} else if (child.type === 'video') {
			content.push(convertVideo(child as VideoNode));
		}
	}

	// Ensure listItem starts with a paragraph (TipTap schema requirement)
	// If the first child is not a paragraph, insert an empty paragraph at the start
	if (content.length === 0 || content[0].type !== 'paragraph') {
		content.unshift({ type: 'paragraph', content: [] });
	}

	// Remove hardBreaks at block boundaries to prevent visual double line breaks in TipTap
	// 1. Remove trailing hardBreak from paragraphs when followed by a block
	// 2. Remove leading hardBreak from paragraphs when preceded by a block
	const blockTypes = [
		'mathBlock',
		'codeBlock',
		'bulletList',
		'orderedList',
		'blockquote',
		'table',
		'variationTable',
		'probabilityTree',
		'image',
		'video'
	];

	for (let i = 0; i < content.length; i++) {
		const current = content[i];
		const prev = i > 0 ? content[i - 1] : null;
		const next = content[i + 1];

		if (current.type === 'paragraph' && current.content && Array.isArray(current.content)) {
			// Remove trailing hardBreak if followed by a block
			if (next && blockTypes.includes(next.type || '')) {
				const lastChild = current.content[current.content.length - 1];
				if (lastChild && lastChild.type === 'hardBreak') {
					current.content.pop();
				}
			}

			// Remove leading hardBreak if preceded by a block
			if (prev && blockTypes.includes(prev.type || '')) {
				const firstChild = current.content[0];
				if (firstChild && firstChild.type === 'hardBreak') {
					current.content.shift();
				}
			}
		}
	}

	return {
		type: 'listItem',
		content,
		attrs: item.loose ? { loose: true } : undefined
	};
}

/**
 * Convert BlockquoteNode to TipTap blockquote
 */
function convertBlockquote(quote: BlockquoteNode): JSONContent {
	const content = quote.children
		.map((block) => convertBlock(block))
		.filter((node): node is JSONContent => node !== null);

	// Encadré typé (ADR 0017) ou d'activité (cahier) : porté par un attribut,
	// réécrit en `> [!mot]` à l'export
	const attrs = {
		...(quote.callout && { callout: quote.callout }),
		...(quote.activity && { activity: quote.activity })
	};
	return {
		type: 'blockquote',
		...(Object.keys(attrs).length > 0 && { attrs }),
		// Marqueur seul (`> [!cours]` sans texte) : la citation TipTap exige un bloc
		content: content.length > 0 ? content : [{ type: 'paragraph' }]
	};
}

/** Mot d'ouverture d'un nœud figure : ```figure-a-completer et ```figure-de-travail gardent le leur */
function figureFence(node: FigureNode): 'figure' | 'figure-a-completer' | 'figure-de-travail' {
	if (node.construction?.work) return 'figure-de-travail';
	return node.construction ? 'figure-a-completer' : 'figure';
}

/**
 * Convert CodeBlockNode to TipTap codeBlock
 */
function convertCodeBlock(code: CodeBlockNode): JSONContent {
	const result: JSONContent = {
		type: 'codeBlock',
		content: [{ type: 'text', text: code.code }]
	};

	if (code.language) {
		result.attrs = { language: code.language };
	}

	return result;
}

/**
 * Convert MathBlockNode to TipTap mathBlock
 */
function convertMathBlock(math: MathBlockNode): JSONContent {
	// For custom syntax, transpile to LaTeX
	let latex = math.expression;
	if (math.syntax === 'custom') {
		// Use genericFunctions from context for derivative notation (C'(x), P'(x), etc.)
		const parseResult = parseCustomSafe(math.expression, {
			genericFunctions: currentImportContext.genericFunctions
		});
		if (parseResult.ast) {
			latex = toLatex(parseResult.ast);
		}
	}

	return {
		type: 'mathBlock',
		attrs: {
			latex,
			syntax: math.syntax,
			originalExpression: math.expression
		}
	};
}

/**
 * Convert ImageNode to TipTap image
 * Supports extended attributes: sizeClass, widthPercent, alignment, caption
 * Also supports linked images with href and linkTitle
 */
function convertImage(img: ImageNode): JSONContent {
	const attrs: Record<string, unknown> = {
		src: img.src,
		alt: img.alt || '',
		title: img.title || null
	};

	// Add extended attributes if present
	if (img.sizeClass) attrs.sizeClass = img.sizeClass;
	if (img.widthPercent !== undefined) attrs.widthPercent = img.widthPercent;
	if (img.alignment) attrs.alignment = img.alignment;
	if (img.caption) attrs.caption = img.caption;

	// Add link attributes for linked images
	if (img.href) attrs.href = img.href;
	if (img.linkTitle) attrs.linkTitle = img.linkTitle;

	return {
		type: 'image',
		attrs
	};
}

/**
 * Convert VideoNode to TipTap video
 */
function convertVideo(video: VideoNode): JSONContent {
	return {
		type: 'video',
		attrs: {
			src: video.src,
			alt: video.alt || '',
			provider: video.provider || 'html5',
			videoId: video.videoId || null,
			sizeClass: video.sizeClass || null,
			widthPercent: video.widthPercent,
			alignment: video.alignment || null,
			controls: video.controls ?? true,
			autoplay: video.autoplay ?? false,
			loop: video.loop ?? false,
			muted: video.muted ?? false
		}
	};
}

/**
 * Convert VariationTableNode to TipTap variationTable node
 *
 * We serialize the parsed AST node back to the original markdown syntax
 * and store it in the content attribute. The VariationTableNodeView
 * will parse and render it.
 */
function convertVariationTable(node: VariationTableNode): JSONContent {
	// Cases cachées (`?`) : la structure range les valeurs sans le `?`, la resérialiser
	// le perdrait. Comme la droite graduée, on repart du texte source.
	if (node.source !== undefined && node.cases && node.cases.length > 0) {
		return { type: 'variationTable', attrs: { content: node.source } };
	}

	const lines: string[] = [];

	// Variable line
	lines.push(`variable: ${node.variable}`);

	// Domain line
	const domainParts = node.domain.map((point) => {
		if (point.open === true) {
			return `]${point.expression}[`;
		}
		return point.expression;
	});
	lines.push(`domain: ${domainParts.join(', ')}`);

	// Rows
	for (const row of node.rows) {
		lines.push(''); // Blank line before each row

		if (row.type === 'sign') {
			lines.push(`sign: ${row.label}`);
			for (const [key, value] of row.values) {
				if (value.type === 'sign') {
					lines.push(`  ${key}: ${value.value}`);
				} else {
					// Marker
					const markerMap: Record<string, string> = {
						zero: 'z',
						asymptote: '||',
						forbidden: '|h|',
						discontinuity: 'd'
					};
					lines.push(`  ${key}: ${markerMap[value.marker] || value.marker}`);
				}
			}
		} else {
			// Variation row
			lines.push(`variation: ${row.label}`);
			for (const [key, value] of row.values) {
				let lineContent = `  ${key}: `;
				if (value.marker === 'asymptote' && value.limits) {
					// Asymptote with two limits: ||, leftExpr, leftPos, rightExpr, rightPos
					const left = value.limits[0];
					const right = value.limits[1];
					lineContent += `||, ${left.expression}, ${left.position}, ${right.expression}, ${right.position}`;
				} else if (value.marker === 'asymptote' && value.limitSide) {
					// Asymptote with single limit: ||, left/right, expr, pos
					lineContent += `||, ${value.limitSide}, ${value.expression}, ${value.position}`;
				} else if (value.marker) {
					// Other markers (zero, forbidden, discontinuity, or asymptote without limits)
					const markerMap: Record<string, string> = {
						zero: 'z',
						asymptote: '||',
						forbidden: '|h|',
						discontinuity: 'd'
					};
					lineContent += markerMap[value.marker] || value.marker;
				} else {
					// Normal value with position
					lineContent += `${value.expression}, ${value.position}`;
				}
				lines.push(lineContent);
			}
		}
	}

	return {
		type: 'variationTable',
		attrs: {
			content: lines.join('\n'),
			hasError: false,
			errorMessage: null
		}
	};
}

/**
 * Convert ProbabilityTreeNode to TipTap codeBlock with language='probtree'
 *
 * Since TipTap doesn't have a native probability tree extension,
 * we serialize the parsed node back to the probtree block syntax
 * and display it as a code block.
 */
function convertProbabilityTree(node: ProbabilityTreeNode): JSONContent {
	const lines: string[] = [];

	// Config lines
	if (node.config.rootLabel) {
		lines.push(`root: ${node.config.rootLabel}`);
	}
	if (node.config.showOutcomes) {
		lines.push(`outcomes: true`);
	}
	if (node.config.showIntersection) {
		lines.push(`intersection: true`);
	}

	// Add blank line before branches if we have config
	if (lines.length > 0) {
		lines.push('');
	}

	// Serialize branches recursively
	function serializeBranches(
		branches: ProbabilityTreeNode['root']['branches'],
		indent: number
	): void {
		const indentStr = '  '.repeat(indent);
		for (const branch of branches) {
			let line = `${indentStr}${branch.eventLabel}:${branch.probability.display}`;
			if (branch.child.outcome) {
				line += `, ${branch.child.outcome}`;
			}
			lines.push(line);

			// Recurse for children
			if (branch.child.branches.length > 0) {
				serializeBranches(branch.child.branches, indent + 1);
			}
		}
	}

	if (node.root) {
		serializeBranches(node.root.branches, 0);
	}

	// Le TEXTE SOURCE prime sur cette re-sérialisation : elle reconstruit le bloc
	// depuis la structure, donc perd tout ce que le parser n'a pas retenu. Elle
	// reste le repli pour un nœud produit avant que la source soit conservée.
	return {
		type: 'probabilityTree',
		attrs: { content: node.source ?? lines.join('\n') }
	};
}

/**
 * Parse inline markdown content from a string (for table cells)
 * Handles both LaTeX ($...$) and custom (~...~) math expressions
 */
function parseInlineMarkdownString(text: string): JSONContent[] {
	if (!text) return [];

	const segments: JSONContent[] = [];

	// Combined regex for all inline formatting:
	// - `code` (backticks)
	// - $math$ (LaTeX) or ~math~ (custom)
	// - -/-strikethrough-/-
	// - **bold** or __bold__
	// - *italic* or _italic_
	// Order matters: code first (to protect backtick content), then math, then strikethrough, then bold (before italic)
	const inlineRegex =
		/(`[^`]+`)|(\$[^$\n]+\$|~[^~\n]+~)|(-\/-)(.+?)-\/-|(\*\*|__)([^*_]+)\5|(\*|_)([^*_]+)\7/g;
	let lastIndex = 0;
	let match: RegExpExecArray | null;

	while ((match = inlineRegex.exec(text)) !== null) {
		// Add plain text before this match
		if (match.index > lastIndex) {
			const beforeText = text.substring(lastIndex, match.index);
			if (beforeText) {
				segments.push({ type: 'text', text: beforeText });
			}
		}

		if (match[1]) {
			// Code: `content`
			const content = match[1].slice(1, -1); // Remove backticks
			segments.push({
				type: 'text',
				text: content,
				marks: [{ type: 'code' }]
			});
		} else if (match[2]) {
			// Math: $latex$ or ~custom~
			const fullMatch = match[2];
			const isLatex = fullMatch.startsWith('$');
			const expression = fullMatch.slice(1, -1); // Remove delimiters

			// For custom syntax, convert to LaTeX
			let latex = expression;
			if (!isLatex) {
				const parseResult = parseCustomSafe(expression);
				if (parseResult.ast) {
					latex = toLatex(parseResult.ast);
				}
			}

			segments.push({
				type: 'mathInline',
				attrs: {
					latex,
					syntax: isLatex ? 'latex' : 'custom',
					originalExpression: expression
				}
			});
		} else if (match[3] && match[4]) {
			// Strikethrough: -/-content-/-
			segments.push({
				type: 'text',
				text: match[4],
				marks: [{ type: 'strike' }]
			});
		} else if (match[5] && match[6]) {
			// Bold: **content** or __content__
			segments.push({
				type: 'text',
				text: match[6],
				marks: [{ type: 'bold' }]
			});
		} else if (match[7] && match[8]) {
			// Italic: *content* or _content_
			segments.push({
				type: 'text',
				text: match[8],
				marks: [{ type: 'italic' }]
			});
		}

		lastIndex = match.index + match[0].length;
	}

	// Add remaining text after last match
	if (lastIndex < text.length) {
		const remainingText = text.substring(lastIndex);
		if (remainingText) {
			segments.push({ type: 'text', text: remainingText });
		}
	}

	// If nothing found, return the whole text
	if (segments.length === 0 && text) {
		segments.push({ type: 'text', text });
	}

	return segments;
}

/**
 * Convert TableNode to TipTap table
 * TipTap table structure: table > tableRow > (tableHeader | tableCell)
 * Preserves column alignment from GFM syntax (:---, :---:, ---:)
 */
function convertTable(table: TableNode): JSONContent {
	const rows: JSONContent[] = [];
	const alignments = table.alignments || [];

	// Convert header row
	const headerRow: JSONContent = {
		type: 'tableRow',
		content: table.header.map((cell, index) => {
			const align = alignments[index] || 'left';
			return {
				type: 'tableHeader',
				attrs: {
					colspan: 1,
					rowspan: 1,
					colwidth: null,
					textAlign: align
				},
				content: [
					{
						type: 'paragraph',
						content: parseInlineMarkdownString(cell.content)
					}
				]
			};
		})
	};
	rows.push(headerRow);

	// Convert data rows
	for (const row of table.rows) {
		const tableRow: JSONContent = {
			type: 'tableRow',
			content: row.map((cell, index) => {
				const align = alignments[index] || 'left';
				return {
					type: 'tableCell',
					attrs: {
						colspan: 1,
						rowspan: 1,
						colwidth: null,
						textAlign: align
					},
					content: [
						{
							type: 'paragraph',
							content: parseInlineMarkdownString(cell.content)
						}
					]
				};
			})
		};
		rows.push(tableRow);
	}

	// Build table attrs based on flags
	const attrs: Record<string, boolean> | undefined =
		table.transpose || table.cross
			? {
					...(table.transpose && { transpose: true }),
					...(table.cross && { cross: true })
				}
			: undefined;

	return {
		type: 'table',
		attrs,
		content: rows
	};
}

// ============================================================================
// INLINE CONVERSION
// ============================================================================

/**
 * Convert array of InlineNodes to TipTap content
 *
 * This function handles the complexity of:
 * 1. Converting text nodes with formatting marks
 * 2. Extracting template syntax from text ({{var}}, {{1..10}}, etc.)
 * 3. Converting math nodes
 * 4. Converting blank nodes
 */
function convertInlineNodes(nodes: InlineNode[]): JSONContent[] {
	const result: JSONContent[] = [];

	for (const node of nodes) {
		const converted = convertInlineNode(node);
		result.push(...converted);
	}

	return result;
}

/**
 * Convert a single inline node to TipTap content
 * May return multiple nodes (e.g., when extracting templates from text)
 */
function convertInlineNode(node: InlineNode): JSONContent[] {
	switch (node.type) {
		case 'text':
			return convertTextNode(node);

		case 'math-inline':
			return [convertMathInline(node)];

		case 'blank':
			return [convertBlankNode(node)];

		case 'line-break': {
			// Distinguish between hard breaks (explicit \) and soft breaks (natural line continuation)
			const isHard = (node as { hard?: boolean }).hard !== false;
			return [{ type: 'hardBreak', attrs: { soft: !isHard } }];
		}

		case 'link':
			return [convertLinkNode(node)];

		case 'hashtag':
			return [convertHashtagNode(node)];

		case 'mention':
			return [convertMentionNode(node)];

		// Ces deux-là n'ont PAS de nœud TipTap : ce sont du texte, et c'est un
		// choix — la syntaxe survit ainsi à l'aller-retour markdown sans qu'on ait
		// à écrire de nœud personnalisé. Encore faut-il la réécrire ici : elles
		// tombaient dans le `default` ci-dessous, donc DISPARAISSAIENT dès qu'on
		// basculait en vue markdown et qu'on revenait.
		case 'internal-link': {
			// La sélection fait partie de la référence : l'oublier ici la ferait
			// disparaître au premier aller-retour markdown.
			const selection = node.selection ? `#${node.selection}` : '';
			return [
				{ type: 'text', text: `[[${node.referenceType}:${node.uuid}${selection}|${node.label}]]` }
			];
		}

		case 'hint-reference':
			return [{ type: 'text', text: `{{hint:${node.hintId}}}` }];

		// Pastille de point du programme : un nœud atomique (on l'efface d'un bloc).
		case 'curriculum-point':
			return [{ type: 'curriculumPoint', attrs: { id: node.uuid, label: node.label } }];

		default:
			return [];
	}
}

/**
 * Convert TextNode to TipTap text nodes
 *
 * This function also extracts template syntax from text content,
 * as the markdown parser doesn't handle templates natively.
 */
function convertTextNode(node: TextNode): JSONContent[] {
	const results: JSONContent[] = [];

	// Extract templates from text content
	const segments = extractTemplatesFromText(node.content);

	for (const segment of segments) {
		if (typeof segment === 'string') {
			// Plain text - apply formatting if needed
			if (segment.length > 0) {
				const textNode: JSONContent = {
					type: 'text',
					text: segment
				};

				// Apply marks from the original node
				const marks: NonNullable<JSONContent['marks']> = [];
				if (node.bold) marks.push({ type: 'bold' });
				if (node.italic) marks.push({ type: 'italic' });
				if (node.code) marks.push({ type: 'code' });
				if (node.strikethrough) marks.push({ type: 'strike' });
				if (node.highlight) marks.push({ type: 'highlight' });
				if (node.color) {
					marks.push({ type: 'textStyle', attrs: { color: editorColorValue(node.color) } });
				}

				if (marks.length > 0) {
					textNode.marks = marks;
				}

				results.push(textNode);
			}
		} else {
			// Template node
			results.push(segment);
		}
	}

	return results;
}

/**
 * Extract template syntax from text content
 *
 * Looks for patterns like {{varName}}, {{1..10}}, {{eval:expr}}, {{blank:N}}
 * and returns an array of strings and template nodes.
 */
function extractTemplatesFromText(text: string): Array<string | JSONContent> {
	const results: Array<string | JSONContent> = [];

	// Regex to find any {{...}} pattern
	const templateRegex = /\{\{([^}]+)\}\}/g;
	let lastIndex = 0;
	let match: RegExpExecArray | null;

	while ((match = templateRegex.exec(text)) !== null) {
		// Add text before this match
		if (match.index > lastIndex) {
			results.push(text.substring(lastIndex, match.index));
		}

		// Classify the template
		const fullMatch = match[0];
		const classified = classifyTemplate(fullMatch);

		if (classified) {
			switch (classified.type) {
				case 'variable':
					results.push({
						type: 'templateVariable',
						attrs: { name: classified.value }
					});
					break;

				case 'random':
					results.push({
						type: 'templateRandom',
						attrs: { spec: classified.value }
					});
					break;

				case 'eval':
					results.push({
						type: 'templateEval',
						attrs: { expression: classified.value }
					});
					break;

				case 'blank':
					results.push({
						type: 'blankField',
						attrs: { number: parseInt(classified.value, 10) }
					});
					break;
			}
		} else {
			// Not a recognized template, keep as text
			results.push(fullMatch);
		}

		lastIndex = match.index + match[0].length;
	}

	// Add remaining text after last match
	if (lastIndex < text.length) {
		results.push(text.substring(lastIndex));
	}

	return results;
}

/**
 * Convert MathInlineNode to TipTap mathInline
 */
function convertMathInline(node: MathInlineNode): JSONContent {
	// For custom syntax, transpile to LaTeX
	let latex = node.expression;
	if (node.syntax === 'custom') {
		// Use genericFunctions from context for derivative notation (C'(x), P'(x), etc.)
		const parseResult = parseCustomSafe(node.expression, {
			genericFunctions: currentImportContext.genericFunctions
		});
		if (parseResult.ast) {
			latex = toLatex(parseResult.ast);
		}
	}

	return {
		type: 'mathInline',
		attrs: {
			latex,
			syntax: node.syntax,
			originalExpression: node.expression
		},
		// Formule dans un texte coloré `[$x$]{.orange}` (ADR 0042)
		...(node.color && {
			marks: [{ type: 'textStyle', attrs: { color: editorColorValue(node.color) } }]
		})
	};
}

/**
 * Convert BlankNode to TipTap blankField
 */
function convertBlankNode(node: BlankNode): JSONContent {
	return {
		type: 'blankField',
		attrs: {
			number: node.index
		}
	};
}

/**
 * Convert LinkNode to TipTap text with link mark
 *
 * In TipTap, links are represented as text nodes with a 'link' mark
 * that contains the href and optional title attributes.
 */
function convertLinkNode(node: LinkNode): JSONContent {
	const linkMark: { type: 'link'; attrs: { href: string; title?: string | null } } = {
		type: 'link',
		attrs: {
			href: node.url,
			title: node.title || null
		}
	};

	return {
		type: 'text',
		text: node.text,
		marks: [linkMark]
	};
}

/**
 * Convert HashtagNode to TipTap hashtag node
 *
 * Hashtags are inline atomic nodes that display as chips/badges.
 */
function convertHashtagNode(node: HashtagNode): JSONContent {
	return {
		type: 'hashtag',
		attrs: {
			tag: node.tag
		}
	};
}

/**
 * Convert MentionNode to TipTap mention node
 *
 * Mentions are inline atomic nodes that display as chips/badges.
 */
function convertMentionNode(node: MentionNode): JSONContent {
	return {
		type: 'mention',
		attrs: {
			username: node.username
		}
	};
}
