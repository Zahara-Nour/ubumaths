/**
 * TipTap Editor Configuration Factory
 * =====================================
 *
 * Provides shared extension instances for TipTap editors.
 * CRITICAL: Extensions with ProseMirror plugins must be instantiated ONCE
 * at module level to avoid "duplicate keyed plugin" errors when multiple
 * editors exist on the same page.
 *
 * @see https://tiptap.dev/docs/editor/extensions/custom-extensions
 */

import type { Extensions, EditorOptions } from '@tiptap/core';
import StarterKit from '@tiptap/starter-kit';
import TextAlign from '@tiptap/extension-text-align';
import { TextStyle } from '@tiptap/extension-text-style';
import Color from '@tiptap/extension-color';
import Highlight from '@tiptap/extension-highlight';
import Subscript from '@tiptap/extension-subscript';
import Superscript from '@tiptap/extension-superscript';
import TaskList from '@tiptap/extension-task-list';
import TaskItem from '@tiptap/extension-task-item';
import { TableRow } from '@tiptap/extension-table';
import {
	CustomTable,
	CustomTableHeader,
	CustomTableCell
} from '#lib/extensions/table-extension.ts';
import { CustomImage } from '#lib/extensions/image-extension.ts';
import { CustomLink } from '#lib/extensions/link-extension.ts';
import { Video } from '#lib/extensions/video-extension.ts';
import { MathInline, MathBlock } from '#lib/extensions/math-extension.ts';
import {
	TemplateVariable,
	TemplateRandom,
	TemplateEval
} from '#lib/extensions/template-extensions.ts';
import { BlankField } from '#lib/extensions/blank-extension.ts';
import { Hashtag } from '#lib/extensions/hashtag-extension.ts';
import { ResourceLink } from '#lib/extensions/resource-link-extension.ts';
import { ActivityCallout } from '#lib/extensions/activity-callout-extension.ts';
import { CurriculumPoint } from '#lib/extensions/curriculum-point-extension.ts';
import { ReferencePoints } from '#lib/extensions/reference-points-extension.ts';
import { Mention } from '#lib/extensions/mention-extension.ts';
import { MarkdownPaste } from './markdown-paste-extension';
import { CustomCode, CustomCodeBlock } from '#lib/extensions/code-extension.ts';
import { CustomStrike } from '#lib/extensions/strike-extension.ts';
import { VariationTableExtension } from '#lib/extensions/variation-table-extension.ts';
import { NumberLineExtension } from '#lib/extensions/number-line-extension.ts';
import { ProbabilityTreeExtension } from '#lib/extensions/probability-tree-extension.ts';
import { TrigCircleExtension } from '#lib/extensions/trig-circle-extension.ts';
import { CustomListItem } from '#lib/extensions/list-item-extension.ts';
import { ListColumns } from '#lib/extensions/list-columns-extension.ts';

// Note: Underline is included in StarterKit v3
// Link is disabled in StarterKit and replaced with CustomLink to preserve title attribute
// Code and CodeBlock are disabled and replaced with CustomCode/CustomCodeBlock for input rules
// Strike is disabled and replaced with CustomStrike for ==text== input rule
// ListItem is disabled and replaced with CustomListItem for Mod+Enter paragraph support

/**
 * Module-level extension instances (singleton pattern)
 * ====================================================
 *
 * These are created ONCE and shared across all editor instances.
 * This prevents "duplicate keyed plugin" errors from extensions
 * that create ProseMirror plugins with PluginKeys (like Link).
 *
 * Each extension with a PluginKey MUST be instantiated only once
 * per page, otherwise ProseMirror throws:
 * "RangeError: Adding different instances of a keyed plugin"
 */

// Cache for extension instances by heading level config
const extensionsCache = new Map<string, Extensions>();

/**
 * Create a cache key from options
 * Updated cache key to invalidate old editor instances after markdown paste extension fixed
 */
function getCacheKey(headingLevels: number): string {
	return `h${headingLevels}-v33`; // v33: pastilles automatiques (ReferencePoints)
}

/**
 * Create TipTap editor extensions array (internal, uncached)
 */
function createExtensionsInternal(headingLevels: number): Extensions {
	// Build heading levels array [1, 2, 3, ...] up to headingLevels
	const levels = Array.from({ length: headingLevels }, (_, i) => i + 1) as (
		1 | 2 | 3 | 4 | 5 | 6
	)[];

	return [
		// Core editing features (StarterKit v3 includes Link and Underline)
		StarterKit.configure({
			heading: {
				levels
			},
			// Disable StarterKit's Link - we use CustomLink to preserve title attribute
			link: false,
			// Disable StarterKit's Code/CodeBlock - we use CustomCode/CustomCodeBlock for input rules
			code: false,
			codeBlock: false,
			// Disable StarterKit's Strike - we use CustomStrike for ==text== input rule
			strike: false,
			// Disable StarterKit's ListItem - we use CustomListItem for Mod+Enter paragraph support
			listItem: false
			// Underline uses default configuration
		}),

		// Custom ListItem with Mod+Enter to create new paragraph in same item
		CustomListItem.configure({}),

		// `:colonnes N` : attribut `columns` des listes, conservé par le schéma
		ListColumns,

		// Custom Code extensions with backtick input rules
		CustomCode.configure({}),
		CustomCodeBlock.configure({}),

		// Custom Strike extension with ==text== input rule
		CustomStrike.configure({}),

		// Custom Link extension that preserves title attribute for roundtrip
		CustomLink.configure({
			openOnClick: false,
			HTMLAttributes: {
				class: 'text-primary underline cursor-pointer'
			}
		}),

		// Text formatting (NOT in StarterKit)
		TextStyle.configure({}),
		Color.configure({}),
		Highlight.configure({
			multicolor: true
		}),

		// Paragraph features
		TextAlign.configure({
			types: ['heading', 'paragraph']
		}),

		// Subscript and superscript
		Subscript.configure({}),
		Superscript.configure({}),

		// Task lists
		TaskList.configure({
			HTMLAttributes: {
				class: 'task-list'
			}
		}),
		TaskItem.configure({
			nested: true
		}),

		// Math formulas
		MathInline.configure({}),
		MathBlock.configure({}),

		// Template syntax
		TemplateVariable.configure({}),
		TemplateRandom.configure({}),
		TemplateEval.configure({}),
		BlankField.configure({}),

		// Social features
		Hashtag.configure({}),
		// `[[` ouvre la recherche de ressources et insère la syntaxe ubumark.
		ResourceLink.configure({}),
		ActivityCallout,
		// Pastille `[[point:…]]` : dans tous les éditeurs, pour que l'import réussisse partout.
		CurriculumPoint,
		// Pastilles automatiques derrière une référence : décorations, inertes sans
		// le calcul que pose la page (cahier de texte seulement).
		ReferencePoints,
		Mention.configure({}),

		// Markdown paste support - converts pasted Markdown to rich text
		MarkdownPaste.configure({ enabled: true }),

		// Images with extended attributes (sizeClass, widthPercent, alignment, caption)
		CustomImage.configure({
			inline: false,
			allowBase64: true
		}),

		// Videos with extended attributes (HTML5 and YouTube support)
		Video.configure({}),

		// Tables (CustomTable supports transpose attribute for :table-h)
		CustomTable.configure({
			resizable: false,
			HTMLAttributes: {
				class: 'border-collapse border border-border my-4'
			}
		}),
		TableRow.configure({
			HTMLAttributes: {
				class: 'border-b border-border'
			}
		}),
		CustomTableHeader.configure({
			HTMLAttributes: {
				class: 'border border-border bg-muted px-3 py-2 text-left font-semibold'
			}
		}),
		CustomTableCell.configure({
			HTMLAttributes: {
				class: 'border border-border px-3 py-2'
			}
		}),

		// Variation tables (sign/variation tables)
		VariationTableExtension.configure({}),

		// Number lines (droites graduées)
		NumberLineExtension.configure({}),

		// Arbres de probabilité et cercles trigonométriques : rendus depuis toujours
		// dans l'affichage markdown, mais jusqu'ici impossibles à insérer.
		ProbabilityTreeExtension.configure({}),
		TrigCircleExtension.configure({})
	];
}

/**
 * Options for editor extensions configuration
 */
export interface EditorExtensionsOptions {
	/** Heading levels to enable (1-6). Default: 6 (all levels) */
	headingLevels?: number;
}

/**
 * Get TipTap editor extensions array (cached singleton)
 *
 * IMPORTANT: Returns the SAME extension instances for the same options.
 * This is required to avoid "duplicate keyed plugin" errors when
 * multiple editors exist on the same page.
 *
 * @param options - Configuration options
 * @returns Array of TipTap extensions (cached)
 */
export function createEditorExtensions(options: EditorExtensionsOptions = {}): Extensions {
	const { headingLevels = 6 } = options;
	const cacheKey = getCacheKey(headingLevels);

	// Return cached instance if it exists
	let extensions = extensionsCache.get(cacheKey);
	if (!extensions) {
		// Create new instance and cache it
		extensions = createExtensionsInternal(headingLevels);
		extensionsCache.set(cacheKey, extensions);
	}

	return extensions;
}

/**
 * Options for editor props configuration
 */
export interface EditorPropsOptions {
	/** Minimum height CSS value. Default: '100px' */
	minHeight?: string;
}

/**
 * Get editor props object for TipTap editor
 *
 * @param options - Configuration options
 * @returns Editor props object
 */
export function getEditorProps(options: EditorPropsOptions = {}): EditorOptions['editorProps'] {
	const { minHeight = '100px' } = options;

	return {
		attributes: {
			class: 'prose prose-sm max-w-none dark:prose-invert focus:outline-none p-3',
			style: `min-height: ${minHeight}`
		}
	};
}
