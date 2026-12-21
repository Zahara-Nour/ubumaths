<!--
	RichTextEditorUnified Component
	================================

	Unified rich text editor that combines RichTextEditor (chat mode) and
	FormRichTextEditor (form mode) into a single component.

	MODES:
	- 'form' (default): Bidirectional binding with htmlValue prop, no send button
	- 'chat': Send callback with JSON content, clears after send

	USAGE:
	<script>
		// Form mode (default)
		let content = $state('');
		<RichTextEditorUnified bind:htmlValue={content} />

		// Chat mode
		function handleSend(json) { ... }
		<RichTextEditorUnified mode="chat" onSend={handleSend} />
	</script>
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { lore } from '#lib/config/lore.ts';
	import { onMount, untrack } from 'svelte';
	import { Editor } from '@tiptap/core';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as DropdownMenu from '#lib/components/ui/dropdown-menu/index.ts';
	import { getListColumns } from '#lib/extensions/list-columns-extension.ts';
	import * as Tabs from '#lib/components/ui/tabs/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import {
		Bold,
		Italic,
		Underline as UnderlineIcon,
		Strikethrough,
		Code,
		Subscript as SubscriptIcon,
		Superscript as SuperscriptIcon,
		AlignLeft,
		AlignCenter,
		AlignRight,
		AlignJustify,
		List,
		ListOrdered,
		ListTodo,
		Columns2,
		Heading,
		Palette,
		Highlighter,
		Link as LinkIcon,
		Quote,
		CodeSquare,
		Minus,
		Sigma,
		Eraser,
		MoreHorizontal,
		Type,
		PilcrowSquare,
		Plus,
		Smile,
		Send,
		X,
		Braces,
		Eye,
		EyeOff,
		Maximize,
		Minimize,
		ImageIcon,
		FileCode,
		TrendingUp,
		GitBranch,
		CircleDot,
		Ruler,
		Table2,
		Grid3x3,
		LoaderCircle,
		QrCode
	} from '@lucide/svelte';
	import { QR_TEMPLATE } from '#lib/ubumark/parser/qr-parser.ts';
	import * as Dialog from '#lib/components/ui/dialog/index.ts';
	import ImageAttributePanel from '#lib/components/exercises/ImageAttributePanel.svelte';
	import ImageGalleryModal from './ImageGalleryModal.svelte';
	import type { GalleryImageInfo } from './types';
	import { parseMarkdown } from '#lib/ubumark/parser/index.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import { browser } from '$app/env';
	// Import NU : côté serveur, `mathlive` résout vers `mathlive-ssr`, qui n'exporte pas
	// `MathfieldElement` — un import nommé casserait le rendu serveur en build (garde :
	// `__tests__/mathlive-imports-ssr.test.ts`). La classe est prise dans `onMount`.
	import 'mathlive';

	// Shared configuration imports
	import {
		TEXT_COLORS,
		HIGHLIGHT_COLORS,
		EMOJI_CATEGORIES,
		MATH_TEMPLATES_FULL,
		MATH_TEMPLATES_BASIC,
		EDITOR_PRESETS
	} from './config';
	import { createEditorExtensions, getEditorProps } from './editor-config';
	import { tipTapToMarkdown } from './markdown-export';
	import { markdownToTipTap } from './markdown-import';
	import { ACTIVITY_KINDS, ACTIVITY_KIND_LABELS } from '#lib/ubumark/utils/activity-kinds.ts';
	import MarkdownRenderer from '#lib/components/markdown/MarkdownRenderer.svelte';
	import CodeEditor from '#lib/components/CodeEditor.svelte';
	import type { MarkdownDisplayMode } from '#lib/components/markdown/types.ts';
	import type {
		RichTextMode,
		MathTemplateLevel,
		ToolbarConfig,
		EditorPreset,
		ImageUploadConfig
	} from './types';
	import type { GenericFunctionConfig } from '#lib/mathAST/parser/types.ts';
	import type { ResourceSuggestions } from '#lib/resources/suggestions.ts';
	import type { PointCatalog } from '#lib/curriculum/point-catalog.ts';
	import {
		refreshReferencePoints,
		type PointsByReference
	} from '#lib/extensions/reference-points-extension.ts';

	// Component Props
	interface Props {
		mode?: RichTextMode;
		htmlValue?: string;
		jsonValue?: unknown;
		markdownValue?: string;
		onSend?: (content: unknown) => void;
		/** Editor preset - predefined configurations. Explicit props override preset values. */
		preset?: EditorPreset;
		mathTemplates?: MathTemplateLevel;
		toolbar?: ToolbarConfig;
		showSendButton?: boolean;
		showClearButton?: boolean;
		minHeight?: string;
		/** Max height - enables internal scrolling with sticky toolbar within the container */
		maxHeight?: string;
		disabled?: boolean;
		/** Image upload configuration - enables image button in toolbar when provided */
		imageUpload?: ImageUploadConfig;
		/**
		 * Configuration for generic function names in math parsing (for preview).
		 * Controls which identifiers are recognized as function calls (e.g., f(x), C'(x))
		 */
		genericFunctions?: GenericFunctionConfig | null;
		/** Callback called when content changes (user input, not programmatic updates) */
		onchange?: () => void;
		/** Send message on Enter key (Shift+Enter for new line). Only works in chat mode. */
		enterToSend?: boolean;
		/**
		 * Niveaux auxquels restreindre le sélecteur de ressources `[[`.
		 *
		 * Renseigné là où le contexte le dit — la séance du cahier de texte connaît
		 * la classe, donc son niveau. Ailleurs (éditeur d'exercices, chat), laisser
		 * vide : rien ne justifierait de filtrer.
		 */
		resourceGrades?: string[] | null;
		/**
		 * Ce que le sélecteur `[[` propose avant toute frappe : chapitres de la
		 * classe et ressources citées récemment. Fourni par la séance du cahier de
		 * texte ; vide ailleurs.
		 */
		resourceSuggestions?: ResourceSuggestions | null;
		/**
		 * Texte de contexte du sélecteur `[[`, lu à chaque requête : pour un travail
		 * à faire, le contenu de la séance, où le chapitre est cité.
		 */
		resourceContext?: (() => string) | null;
		/**
		 * Encadrés d'activité du cahier (`> [!cours]`…) : menu `/` en début de
		 * ligne et bouton « Activité ▾ ». Texte de la séance seulement.
		 */
		activityCallouts?: boolean;
		/**
		 * Points du programme de la séance : `[[point:` propose des pastilles, et
		 * chaque pastille affiche l'intitulé actuel de son point. `null` ailleurs.
		 */
		pointCatalog?: PointCatalog | null;
		/**
		 * Points apportés par chaque référence citée (dernier calcul du serveur) :
		 * montrés en pastilles pointillées derrière la référence. `null` ailleurs.
		 */
		referencePoints?: PointsByReference | null;
	}

	let {
		mode = 'form',
		htmlValue = $bindable(''),
		jsonValue = $bindable(undefined),
		markdownValue = $bindable(undefined as string | undefined),
		onSend,
		preset = 'full',
		mathTemplates: mathTemplatesOverride,
		toolbar: toolbarOverride,
		showSendButton,
		showClearButton = true,
		minHeight = '100px',
		maxHeight,
		disabled = false,
		imageUpload,
		genericFunctions,
		onchange,
		enterToSend = false,
		resourceGrades = null,
		resourceSuggestions = null,
		resourceContext = null,
		activityCallouts = false,
		pointCatalog = null,
		referencePoints = null
	}: Props = $props();

	// Pastilles `[[point:…]]` lues seulement là où le catalogue est fourni (cahier) :
	// ailleurs, le texte tapé reste visible (audit de la PR 3, chat).
	let curriculumPoints = $derived(pointCatalog !== null);

	// Resolve configuration: explicit props override preset values
	let resolvedToolbar = $derived(toolbarOverride ?? EDITOR_PRESETS[preset].toolbar);
	let resolvedMathTemplates = $derived(
		mathTemplatesOverride ?? EDITOR_PRESETS[preset].mathTemplates
	);

	// Computed toolbar visibility from resolved config
	let showText = $derived(resolvedToolbar.text ?? true);
	let showParagraph = $derived(resolvedToolbar.paragraph ?? true);
	let showInsertion = $derived(resolvedToolbar.insertion ?? true);
	let showFormula = $derived(resolvedToolbar.formula ?? true);
	let showTemplates = $derived(resolvedToolbar.templates ?? true);
	let showMore = $derived(resolvedToolbar.more ?? true);
	let showPreview = $derived(resolvedToolbar.preview ?? false);
	let showFullscreen = $derived(resolvedToolbar.fullscreen ?? true);

	// Computed defaults based on mode
	let effectiveShowSendButton = $derived(showSendButton ?? mode === 'chat');

	// Editor State
	let editorElement = $state<HTMLElement | null>(null);
	let editor = $state<Editor | null>(null);
	// Rendu serveur et hydratation : la barre est là mais aucun éditeur derrière
	// (plusieurs secondes sur une connexion lente) → « en-cours », barre inerte.
	// « erreur » : la création de l'éditeur a levé — dit plutôt qu'un éditeur muet.
	let chargement = $state<'en-cours' | 'pret' | 'erreur'>('en-cours');

	// Le sélecteur `[[` lit ce niveau au moment de chaque recherche. On l'écrit
	// dans le STOCKAGE de l'extension et non dans ses options, parce que
	// `createEditorExtensions()` partage un jeu d'extensions unique entre tous les
	// éditeurs de la page : une option serait commune à tous, et survivrait à une
	// navigation d'une classe vers une autre. Le stockage est par éditeur.
	$effect(() => {
		// Un préréglage sans l'extension n'a pas ce stockage : ne pas planter.
		const storage = editor?.storage.resourceLink;
		if (storage) {
			storage.grades = resourceGrades;
			storage.suggestions = resourceSuggestions;
			storage.context = resourceContext;
			storage.points = pointCatalog;
		}
		// Pastilles déjà affichées : redessinées avec le catalogue (intitulé actuel,
		// archivé, introuvable).
		const pointStorage = editor?.storage.curriculumPoint;
		if (pointStorage) {
			pointStorage.catalog = pointCatalog;
			pointStorage.refresh();
		}
		// Pastilles automatiques : points de chaque référence, intitulés du catalogue.
		const referenceStorage = editor?.storage.referencePoints;
		if (editor && referenceStorage) {
			referenceStorage.pointsByReference = referencePoints;
			referenceStorage.catalog = pointCatalog;
			refreshReferencePoints(editor);
		}
		// Même raison : extensions partagées, réglage par éditeur dans le stockage
		const activityStorage = editor?.storage.activityCallout;
		if (activityStorage) activityStorage.enabled = activityCallouts;
	});
	// Non-reactive flag to prevent update loops (NOT $state - just a guard)
	let isUpdatingFromProp = false;
	// Flag to track when editor is ready for user input (prevents onchange during init)
	let hasInitialized = false;

	// Toolbar Section State - only one section open at a time (accordion)
	type ToolbarSection = 'text' | 'paragraph' | 'insertion' | 'formula' | null;
	let openSection = $state<ToolbarSection>('text');

	// Toggle section: if already open, close it; otherwise open it (closes others)
	function toggleSection(section: ToolbarSection) {
		openSection = openSection === section ? null : section;
	}

	// Reactive formatting state
	let isBold = $state(false);
	let isItalic = $state(false);
	let isUnderline = $state(false);
	let isStrike = $state(false);
	let isCode = $state(false);
	let isSubscript = $state(false);
	let isSuperscript = $state(false);
	let isBulletList = $state(false);
	let isOrderedList = $state(false);
	/** Colonnes de la liste sous le curseur (1 = normale) ; null hors d'une liste */
	let listColumns = $state<number | null>(null);
	let isTaskList = $state(false);
	let isBlockquote = $state(false);
	let isCodeBlock = $state(false);
	let currentHeading = $state<number | null>(null);
	let currentAlignment = $state<string>('left');

	// Table state
	let isInTable = $state(false);
	let currentTableType = $state<'standard' | 'transpose' | 'cross'>('standard');

	// Link dialog state
	let showLinkDialog = $state(false);
	let linkUrl = $state('');

	// Emoji picker state
	let selectedEmojiCategory = $state('Smileys');

	// Image upload dialog state
	let imageDialogOpen = $state(false);
	let uploadedImageUrl = $state('');
	let uploadedImageAlt = $state('');
	let isUploadingImage = $state(false);

	// Image gallery state
	let galleryOpen = $state(false);
	let galleryImages = $state<GalleryImageInfo[]>([]);
	let isLoadingGallery = $state(false);

	// Preview and Fullscreen state
	let isPreviewMode = $state(false);
	let isFullscreen = $state(false);
	let previewMarkdown = $state('');
	let previewDisplayMode = $state<MarkdownDisplayMode>('rendered');
	let previewTimeout: ReturnType<typeof setTimeout> | null = null;
	const PREVIEW_DEBOUNCE_MS = 150;

	// Raw Markdown Edit Mode state
	let isMarkdownEditMode = $state(false);
	let rawMarkdownContent = $state('');

	// Scroll sync state (fullscreen preview mode)
	let editorPanelRef = $state<HTMLElement | null>(null);
	let previewPanelRef = $state<HTMLElement | null>(null);
	let isSyncingScroll = false; // Non-reactive guard to prevent infinite loops

	/**
	 * Handle scroll sync between editor and preview panels (fullscreen only)
	 */
	function handleScrollSync(source: 'editor' | 'preview') {
		if (!isFullscreen || !isPreviewMode || isSyncingScroll) return;

		const sourcePanel = source === 'editor' ? editorPanelRef : previewPanelRef;
		const targetPanel = source === 'editor' ? previewPanelRef : editorPanelRef;

		if (!sourcePanel || !targetPanel) return;

		const scrollableHeight = sourcePanel.scrollHeight - sourcePanel.clientHeight;
		if (scrollableHeight <= 0) return;

		const scrollPercent = sourcePanel.scrollTop / scrollableHeight;
		const targetScrollableHeight = targetPanel.scrollHeight - targetPanel.clientHeight;

		isSyncingScroll = true;
		targetPanel.scrollTop = scrollPercent * targetScrollableHeight;
		// Reset flag after a short delay to allow the scroll event to complete
		requestAnimationFrame(() => {
			isSyncingScroll = false;
		});
	}

	// Resize handle state (inline mode only)
	let containerRef = $state<HTMLElement | null>(null);
	let userHeight = $state<number | null>(null); // User-defined height in pixels (overrides maxHeight)
	let isResizing = $state(false);
	let resizeStartY = 0;
	let resizeStartHeight = 0;

	/**
	 * Start resizing on mousedown
	 */
	function handleResizeStart(e: MouseEvent) {
		if (isFullscreen || !containerRef) return;
		e.preventDefault();
		isResizing = true;
		resizeStartY = e.clientY;
		resizeStartHeight = containerRef.offsetHeight;
	}

	/**
	 * Handle resize mouse move (attached to document when resizing)
	 */
	function handleResizeMove(e: MouseEvent) {
		if (!isResizing) return;
		const delta = e.clientY - resizeStartY;
		const newHeight = Math.max(150, resizeStartHeight + delta); // Min 150px
		userHeight = newHeight;
	}

	/**
	 * End resizing on mouseup
	 */
	function handleResizeEnd() {
		isResizing = false;
	}

	// Computed height style for inline mode
	let containerHeight = $derived(
		isFullscreen ? undefined : userHeight ? `${userHeight}px` : maxHeight
	);

	/**
	 * Toggle preview display mode between rendered and raw
	 */
	function togglePreviewDisplayMode() {
		previewDisplayMode = previewDisplayMode === 'rendered' ? 'raw' : 'rendered';
	}

	// Markdown binding debounce
	const MARKDOWN_DEBOUNCE_MS = 150;
	let markdownTimeout: ReturnType<typeof setTimeout> | null = null;

	// Get math templates based on resolved level
	let mathTemplatesList = $derived(
		resolvedMathTemplates === 'full'
			? MATH_TEMPLATES_FULL
			: resolvedMathTemplates === 'basic'
				? MATH_TEMPLATES_BASIC
				: []
	);

	/**
	 * Update reactive formatting state based on current selection
	 */
	function updateFormattingState() {
		if (!editor) return;
		isBold = editor.isActive('bold');
		isItalic = editor.isActive('italic');
		isUnderline = editor.isActive('underline');
		isStrike = editor.isActive('strike');
		isCode = editor.isActive('code');
		isSubscript = editor.isActive('subscript');
		isSuperscript = editor.isActive('superscript');
		isBulletList = editor.isActive('bulletList');
		isOrderedList = editor.isActive('orderedList');
		listColumns = getListColumns(editor);
		isTaskList = editor.isActive('taskList');
		isBlockquote = editor.isActive('blockquote');
		isCodeBlock = editor.isActive('codeBlock');

		// Check heading level
		currentHeading = null;
		for (let i = 1; i <= 6; i++) {
			if (editor.isActive('heading', { level: i })) {
				currentHeading = i;
				break;
			}
		}

		// Check alignment
		if (editor.isActive({ textAlign: 'left' })) currentAlignment = 'left';
		else if (editor.isActive({ textAlign: 'center' })) currentAlignment = 'center';
		else if (editor.isActive({ textAlign: 'right' })) currentAlignment = 'right';
		else if (editor.isActive({ textAlign: 'justify' })) currentAlignment = 'justify';
		else currentAlignment = 'left';

		// Check if in table and get table type
		isInTable = editor.isActive('table');
		if (isInTable) {
			// Get table attributes from current selection
			const tableNode = findParentTable(editor);
			if (tableNode?.attrs?.cross) {
				currentTableType = 'cross';
			} else if (tableNode?.attrs?.transpose) {
				currentTableType = 'transpose';
			} else {
				currentTableType = 'standard';
			}
		} else {
			currentTableType = 'standard';
		}
	}

	/**
	 * Find the parent table node from current selection
	 */
	function findParentTable(
		editorInstance: Editor
	): { attrs?: { transpose?: boolean; cross?: boolean } } | null {
		const { selection } = editorInstance.state;
		let depth = selection.$from.depth;

		while (depth > 0) {
			const node = selection.$from.node(depth);
			if (node.type.name === 'table') {
				return node;
			}
			depth--;
		}
		return null;
	}

	/**
	 * Set the table type for the current table
	 */
	function setTableType(type: 'standard' | 'transpose' | 'cross') {
		if (!editor || !isInTable) return;

		const tableNode = findParentTable(editor);
		if (!tableNode) return;

		// Get position of table
		const { selection } = editor.state;
		let depth = selection.$from.depth;
		let tablePos = 0;

		while (depth > 0) {
			const node = selection.$from.node(depth);
			if (node.type.name === 'table') {
				tablePos = selection.$from.before(depth);
				break;
			}
			depth--;
		}

		// Update table attributes
		const attrs = {
			transpose: type === 'transpose',
			cross: type === 'cross'
		};

		editor
			.chain()
			.focus()
			.command(({ tr }) => {
				tr.setNodeMarkup(tablePos, undefined, attrs);
				return true;
			})
			.run();

		currentTableType = type;
	}

	/**
	 * Update markdown binding with debounce (only if bound)
	 */
	function updateMarkdownDebounced() {
		if (markdownTimeout) clearTimeout(markdownTimeout);
		markdownTimeout = setTimeout(() => {
			if (editor && markdownValue !== undefined) {
				markdownValue = tipTapToMarkdown(editor.getJSON());
			}
		}, MARKDOWN_DEBOUNCE_MS);
	}

	/**
	 * L'éditeur est-il créé ? Avant (import de MathLive en cours, ou échoué),
	 * `getMarkdown()` rend `''` : un appelant qui lit le contenu à l'envoi doit
	 * alors garder le sien, sous peine d'enregistrer un texte vide.
	 */
	export function isReady(): boolean {
		return editor !== null && editor !== undefined;
	}

	/**
	 * Get markdown content on-demand (exported method)
	 */
	export function getMarkdown(): string {
		if (!editor) return '';
		return tipTapToMarkdown(editor.getJSON());
	}

	/**
	 * Initialize TipTap Editor
	 */
	onMount(() => {
		if (!editorElement) return;
		// Démonté avant la fin de l'import : ne pas créer un éditeur orphelin
		let demonte = false;

		// Création après l'import de MathLive, comme toujours : la créer dès le montage
		// changeait le moment où l'éditeur apparaît (essayé, des tests cliquaient pendant
		// que la mise en page bougeait encore).
		(async () => {
			try {
				// Disable MathLive sounds globally (client-side only)
				const { MathfieldElement } = await import('mathlive');
				if (demonte) return;
				MathfieldElement.soundsDirectory = null;

				const extensions = createEditorExtensions({ headingLevels: 6 });
				const editorProps = getEditorProps({ minHeight });

				// Prevent reactive updates during initialization
				isUpdatingFromProp = true;

				// TipTap accepts both HTML string and JSON object for content
				// Priority: markdownValue > jsonValue (if object) > htmlValue (if string) > empty
				const initialContent =
					mode === 'form'
						? markdownValue !== undefined
							? markdownToTipTap(markdownValue, {
									genericFunctions: genericFunctions ?? undefined,
									activityCallouts,
									curriculumPoints
								})
							: jsonValue && typeof jsonValue === 'object'
								? jsonValue
								: htmlValue || ''
						: '';

				editor = new Editor({
					element: editorElement,
					extensions,
					content: initialContent,
					editorProps,
					editable: !disabled,
					onCreate: ({ editor: ed }) => {
						// TipTap signals it's fully initialized - now safe to track user changes
						hasInitialized = true;
						isUpdatingFromProp = false;
						syncJsonFromHtml(ed);
						updateFormattingState();
					},
					onUpdate: ({ editor: ed }) => {
						if (isUpdatingFromProp || !hasInitialized) return;

						// Update bound values in form mode
						if (mode === 'form') {
							htmlValue = ed.getHTML();
							if (jsonValue !== undefined) {
								jsonValue = ed.getJSON();
							}
							// Update markdown binding (debounced) - only if bound
							if (markdownValue !== undefined) {
								updateMarkdownDebounced();
							}
						}
						updateFormattingState();
						updatePreviewDebounced();

						// Notify parent of user-initiated change
						onchange?.();
					},
					onSelectionUpdate: () => {
						updateFormattingState();
					}
				});
				chargement = 'pret';
			} catch (erreur) {
				// Import de MathLive en échec, contenu illisible, extension qui lève… :
				// l'éditeur ne peut pas naître — le dire plutôt qu'un éditeur muet
				console.error('[RichTextEditor] création de l’éditeur impossible', erreur);
				isUpdatingFromProp = false;
				if (!demonte) chargement = 'erreur';
			}
		})();

		return () => {
			demonte = true;
			if (previewTimeout) {
				clearTimeout(previewTimeout);
				previewTimeout = null;
			}
			if (markdownTimeout) {
				clearTimeout(markdownTimeout);
				markdownTimeout = null;
			}
			editor?.destroy();
		};
	});

	/**
	 * Sync external htmlValue changes (form mode only)
	 */
	$effect(() => {
		if (mode !== 'form' || !editor || !htmlValue) return;

		// Avoid infinite loops
		const currentHtml = editor.getHTML();
		if (currentHtml !== htmlValue) {
			isUpdatingFromProp = true;
			editor.commands.setContent(htmlValue);
			isUpdatingFromProp = false;
			const ed = editor;
			untrack(() => syncJsonFromHtml(ed));
		}
	});

	/**
	 * Contenu posé depuis `htmlValue` (brouillon repris) : aucun événement d'édition
	 * ne suit, donc `jsonValue` resterait vide tant que personne ne tape. Si la page
	 * le lie (valeur `null`, pas `undefined`), on lui donne le document de l'éditeur.
	 */
	function syncJsonFromHtml(ed: Editor): void {
		if (mode === 'form' && jsonValue === null && htmlValue) {
			jsonValue = ed.getJSON();
		}
	}

	/**
	 * Sync external jsonValue changes (form mode only)
	 * This is used when content is set programmatically via JSON (e.g., from markdown import)
	 */
	$effect(() => {
		if (mode !== 'form' || !editor || !jsonValue || typeof jsonValue !== 'object') return;

		// Compare JSON to avoid infinite loops
		const currentJson = editor.getJSON();
		if (JSON.stringify(currentJson) !== JSON.stringify(jsonValue)) {
			isUpdatingFromProp = true;
			editor.commands.setContent(jsonValue);
			isUpdatingFromProp = false;
		}
	});

	/**
	 * Sync external markdownValue changes (form mode only)
	 */
	$effect(() => {
		if (mode !== 'form' || !editor || markdownValue === undefined) return;

		// Compare with current markdown to avoid infinite loops
		const currentMd = tipTapToMarkdown(editor.getJSON());
		if (currentMd !== markdownValue) {
			isUpdatingFromProp = true;
			const json = markdownToTipTap(markdownValue, {
				genericFunctions: genericFunctions ?? undefined,
				activityCallouts,
				curriculumPoints
			});
			editor.commands.setContent(json);
			isUpdatingFromProp = false;
		}
	});

	/**
	 * Handle editor disabled state changes
	 * Only call setEditable if the value actually changed
	 */
	$effect(() => {
		if (editor && editor.isEditable !== !disabled) {
			isUpdatingFromProp = true;
			editor.setEditable(!disabled);
			isUpdatingFromProp = false;
		}
	});

	/**
	 * Handle Send Button (chat mode)
	 */
	function handleSend() {
		if (!editor) return;

		const content = editor.getJSON();

		// Check if content is empty
		if (
			!content.content ||
			content.content.length === 0 ||
			(content.content.length === 1 &&
				content.content[0].type === 'paragraph' &&
				!content.content[0].content)
		) {
			return;
		}

		onSend?.(content);
		editor.commands.clearContent();
	}

	/**
	 * Handle Clear Button
	 */
	function handleClear() {
		editor?.commands.clearContent();
		if (mode === 'form') {
			htmlValue = '';
		}
	}

	/**
	 * Insert Math Formulas using custom commands
	 */
	function insertMathInline(latex: string = '') {
		// Custom Tiptap command from math extension
		(editor?.commands as unknown as Record<string, (arg?: string) => boolean>).insertMathInline?.(
			latex
		);
		editor?.commands.focus();
	}

	function insertMathBlock(latex: string = '') {
		// Custom Tiptap command from math extension
		(editor?.commands as unknown as Record<string, (arg?: string) => boolean>).insertMathBlock?.(
			latex
		);
		editor?.commands.focus();
	}

	function insertCalculAligne() {
		(editor?.commands as unknown as Record<string, () => boolean>).insertCalculAligne?.();
	}

	/**
	 * Set Heading Level
	 */
	function setHeading(level: number) {
		if (currentHeading === level) {
			editor?.chain().focus().setParagraph().run();
		} else {
			editor
				?.chain()
				.focus()
				.setHeading({ level: level as 1 | 2 | 3 | 4 | 5 | 6 })
				.run();
		}
	}

	/**
	 * Toggle Link
	 */
	function toggleLink() {
		if (editor?.isActive('link')) {
			editor?.chain().focus().unsetLink().run();
		} else {
			showLinkDialog = true;
			const previousUrl = editor?.getAttributes('link').href;
			linkUrl = previousUrl || '';
		}
	}

	function setLink() {
		if (linkUrl) {
			editor?.chain().focus().extendMarkRange('link').setLink({ href: linkUrl }).run();
		}
		showLinkDialog = false;
		linkUrl = '';
	}

	/**
	 * Set Text Color
	 */
	function setColor(color: string) {
		editor?.chain().focus().setColor(color).run();
	}

	/**
	 * Set Highlight Color
	 */
	function setHighlight(color: string | null) {
		if (color) {
			editor?.chain().focus().setHighlight({ color }).run();
		} else {
			editor?.chain().focus().unsetHighlight().run();
		}
	}

	/**
	 * Insert Emoji
	 */
	function insertEmoji(emoji: string) {
		editor?.chain().focus().insertContent(emoji).run();
	}

	/**
	 * Insert Template Elements using custom commands
	 */
	function insertVariable() {
		// Custom Tiptap command from template extension
		(
			editor?.commands as unknown as Record<string, (arg?: string) => boolean>
		).insertTemplateVariable?.('var');
		editor?.commands.focus();
	}

	function insertRandom() {
		// Custom Tiptap command from template extension
		(
			editor?.commands as unknown as Record<string, (arg?: string) => boolean>
		).insertTemplateRandom?.('1..10');
		editor?.commands.focus();
	}

	function insertEval() {
		// Custom Tiptap command from template extension
		(editor?.commands as unknown as Record<string, (arg?: string) => boolean>).insertTemplateEval?.(
			'a+b'
		);
		editor?.commands.focus();
	}

	function insertBlank() {
		// Custom Tiptap command from blank extension
		(editor?.commands as unknown as Record<string, (arg?: string) => boolean>).insertBlankField?.(
			'?'
		);
		editor?.commands.focus();
	}

	/**
	 * Handle Image Upload button click
	 * If gallery listing is available, shows gallery first. Otherwise opens file picker directly.
	 */
	async function handleImageUpload() {
		if (!imageUpload || isUploadingImage) return; // Guard against duplicate calls

		// If listing function is available, show gallery first
		if (imageUpload.listExistingImages) {
			isLoadingGallery = true;
			galleryOpen = true;

			try {
				galleryImages = await imageUpload.listExistingImages();
			} catch (err) {
				console.error('Error loading gallery images:', err);
				galleryImages = [];
			} finally {
				isLoadingGallery = false;
			}
			return;
		}

		// No gallery available, open file picker directly
		openFilePicker();
	}

	/**
	 * Open file picker and handle upload
	 */
	function openFilePicker() {
		if (!imageUpload) return;

		const input = document.createElement('input');
		input.type = 'file';
		input.accept = 'image/*';

		input.onchange = async () => {
			const file = input.files?.[0];
			if (!file) return;

			isUploadingImage = true;
			try {
				const result = await imageUpload.uploadFn(file);
				if (result.success && result.url) {
					uploadedImageUrl = result.url;
					uploadedImageAlt = file.name.replace(/\.[^/.]+$/, '').replace(/[-_]/g, ' ');
					imageDialogOpen = true;
					// Show warning if filename was auto-incremented
					if (result.warning) {
						toaster.warning(result.warning);
					}
				} else {
					toaster.error(result.error || "Erreur lors de l'upload de l'image");
				}
			} catch (err) {
				console.error('Image upload error:', err);
				toaster.error("Erreur lors de l'upload de l'image");
			} finally {
				isUploadingImage = false;
			}
		};

		input.click();
	}

	/**
	 * Handle selecting an existing image from the gallery
	 */
	function handleGallerySelectImage(image: GalleryImageInfo) {
		galleryOpen = false;
		// Pre-fill the config dialog with selected image
		uploadedImageUrl = image.url;
		uploadedImageAlt = image.name.replace(/\.[^/.]+$/, '').replace(/[-_]/g, ' ');
		imageDialogOpen = true;
	}

	/**
	 * Handle upload new button from gallery
	 */
	function handleGalleryUploadNew() {
		galleryOpen = false;
		openFilePicker();
	}

	/**
	 * Handle gallery close
	 */
	function handleGalleryClose() {
		galleryOpen = false;
	}

	/**
	 * Handle image insertion from ImageAttributePanel
	 * Parses the markdown to extract image attributes and inserts via TipTap
	 */
	function handleImageInsert(markdown: string) {
		if (!editor) return;

		try {
			// Parse the markdown to extract image node attributes
			const ast = parseMarkdown(markdown);
			const imageNode = ast.children.find((n) => n.type === 'image');

			if (imageNode && imageNode.type === 'image') {
				// Insert image with all attributes using TipTap's setImage command
				// Use type assertion for custom image attributes not in the base type
				editor
					.chain()
					.focus()
					.setImage({
						src: imageNode.src,
						alt: imageNode.alt || '',
						title: imageNode.title || undefined
					} as Parameters<typeof editor.commands.setImage>[0] & {
						sizeClass?: string;
						widthPercent?: number;
						alignment?: string;
						caption?: string;
					})
					.run();

				// If we have custom attributes, update the node
				if (
					imageNode.sizeClass ||
					imageNode.widthPercent ||
					imageNode.alignment ||
					imageNode.caption
				) {
					editor.commands.updateAttributes('image', {
						sizeClass: imageNode.sizeClass || undefined,
						widthPercent: imageNode.widthPercent || undefined,
						alignment: imageNode.alignment || undefined,
						caption: imageNode.caption || undefined
					});
				}
			}
		} catch (err) {
			console.error('Error parsing image markdown:', err);
			toaster.error("Erreur lors de l'insertion de l'image");
		}

		// Close dialog and reset state
		imageDialogOpen = false;
		uploadedImageUrl = '';
		uploadedImageAlt = '';
	}

	/**
	 * Close image dialog and reset state
	 */
	function closeImageDialog() {
		imageDialogOpen = false;
		uploadedImageUrl = '';
		uploadedImageAlt = '';
	}

	/**
	 * Insert a variation table at the current position
	 */
	/**
	 * Insère une droite graduée.
	 *
	 * L'extension était enregistrée dans editor-config.ts (v29) et le NodeView
	 * complet, mais aucun bouton n'appelait `insertNumberLine` : la
	 * fonctionnalité était inatteignable depuis l'éditeur.
	 */
	/**
	 * Arbre de probabilité et cercle trigonométrique.
	 *
	 * Les deux étaient rendus depuis toujours dans l'affichage markdown, mais
	 * aucune extension TipTap ne permettait d'en insérer : il fallait écrire le
	 * bloc ```probtree / ```trig à la main dans la vue markdown.
	 */
	function insertProbabilityTree() {
		(editor?.commands as unknown as Record<string, () => boolean>).insertProbabilityTree?.();
	}

	function insertTrigCircle() {
		(editor?.commands as unknown as Record<string, () => boolean>).insertTrigCircle?.();
	}

	function insertNumberLine() {
		if (disabled) return;
		(editor?.commands as unknown as Record<string, () => boolean>).insertNumberLine?.();
	}

	/**
	 * Bloc ```qr (lot 2 des QR codes) : pas de nœud TipTap dédié, un bloc de
	 * code `qr` prérempli, comme ```courbe.
	 */
	function insertQrCode() {
		if (disabled || !editor) return;
		editor
			.chain()
			.focus()
			.insertContent({
				type: 'codeBlock',
				attrs: { language: 'qr' },
				content: [{ type: 'text', text: QR_TEMPLATE }]
			})
			.run();
	}

	function insertVariationTable() {
		// Custom TipTap command from variation-table-extension
		(editor?.commands as unknown as Record<string, () => boolean>).insertVariationTable?.();
		editor?.commands.focus();
	}

	/**
	 * Update preview markdown with debounce (150ms)
	 */
	function updatePreviewDebounced() {
		if (!isPreviewMode) return;
		if (previewTimeout) clearTimeout(previewTimeout);
		previewTimeout = setTimeout(() => {
			if (editor) {
				try {
					previewMarkdown = tipTapToMarkdown(editor.getJSON());
				} catch (error) {
					console.error('Preview conversion failed:', error);
					previewMarkdown = '_Erreur de conversion_';
				}
			}
		}, PREVIEW_DEBOUNCE_MS);
	}

	/**
	 * Toggle preview mode and immediately update preview when enabling
	 */
	function togglePreview() {
		isPreviewMode = !isPreviewMode;
		if (isPreviewMode && editor) {
			// Immediately update preview when enabling
			try {
				previewMarkdown = tipTapToMarkdown(editor.getJSON());
			} catch (error) {
				console.error('Preview conversion failed:', error);
				previewMarkdown = '_Erreur de conversion_';
			}
		} else if (previewTimeout) {
			// Clear pending timeout when disabling preview
			clearTimeout(previewTimeout);
			previewTimeout = null;
		}
	}

	/**
	 * Toggle fullscreen mode
	 */
	function toggleFullscreen() {
		isFullscreen = !isFullscreen;
	}

	/**
	 * Toggle raw markdown edit mode
	 * When enabling: export current TipTap content to markdown
	 * When disabling: import markdown back to TipTap
	 */
	function toggleMarkdownEditMode() {
		if (!editor) return;

		if (isMarkdownEditMode) {
			// Exiting markdown edit mode - import markdown back to TipTap
			try {
				const json = markdownToTipTap(rawMarkdownContent, {
					genericFunctions: genericFunctions ?? undefined,
					activityCallouts,
					curriculumPoints
				});
				isUpdatingFromProp = true;
				editor.commands.setContent(json);
				isUpdatingFromProp = false;

				// Update bound values
				if (mode === 'form') {
					htmlValue = editor.getHTML();
					if (jsonValue !== undefined) {
						jsonValue = editor.getJSON();
					}
					if (markdownValue !== undefined) {
						markdownValue = rawMarkdownContent;
					}
				}
			} catch (error) {
				console.error('Error importing markdown:', error);
				toaster.error("Erreur lors de l'import du markdown");
				return; // Don't exit edit mode if import failed
			}
		} else {
			// Entering markdown edit mode - export TipTap to markdown
			try {
				rawMarkdownContent = tipTapToMarkdown(editor.getJSON());
			} catch (error) {
				console.error('Error exporting to markdown:', error);
				toaster.error("Erreur lors de l'export en markdown");
				return; // Don't enter edit mode if export failed
			}
		}

		isMarkdownEditMode = !isMarkdownEditMode;
	}

	/**
	 * Handle ESC key for fullscreen exit
	 */
	function handleFullscreenKeydown(event: KeyboardEvent) {
		if (event.key === 'Escape' && isFullscreen) {
			isFullscreen = false;
		}
	}

	/**
	 * Body scroll lock when fullscreen
	 */
	$effect(() => {
		if (!browser) return;
		document.body.style.overflow = isFullscreen ? 'hidden' : '';
		return () => {
			document.body.style.overflow = '';
		};
	});

	/**
	 * Prevent text selection and show resize cursor during resize
	 */
	$effect(() => {
		if (!browser) return;
		if (isResizing) {
			document.body.style.userSelect = 'none';
			document.body.style.cursor = 'ns-resize';
		} else {
			document.body.style.userSelect = '';
			document.body.style.cursor = '';
		}
		return () => {
			document.body.style.userSelect = '';
			document.body.style.cursor = '';
		};
	});
</script>

<!--
	ESC key handler for fullscreen exit
-->
<svelte:window
	onkeydown={handleFullscreenKeydown}
	onmousemove={handleResizeMove}
	onmouseup={handleResizeEnd}
/>

<!--
	Editor Container
	- Fullscreen: fixed positioning, full viewport
	- Inline with resize: flex column with fixed height
	- Inline without resize: auto height
-->
<div
	bind:this={containerRef}
	class={isFullscreen
		? 'fixed inset-0 z-50 flex flex-col bg-background'
		: containerHeight
			? 'relative flex flex-col rounded-lg border border-border bg-card'
			: 'overflow-clip rounded-lg border border-border bg-card'}
	style={!isFullscreen && containerHeight ? `height: ${containerHeight}` : undefined}
>
	<!-- Scrollable wrapper for inline mode with resize -->
	<div
		class={!isFullscreen && containerHeight
			? 'flex min-h-0 flex-1 flex-col overflow-y-auto'
			: 'contents'}
	>
		<!-- Toolbar : inerte tant que l'éditeur n'existe pas (ses boutons n'agiraient sur rien) -->
		<div
			class="border-b border-border bg-muted transition-opacity {chargement === 'pret'
				? ''
				: 'opacity-50'}"
			inert={chargement !== 'pret'}
		>
			<!-- Main Toolbar Row -->
			<div class="flex flex-wrap items-center gap-1 p-2">
				<!-- Text Section Toggle -->
				{#if showText}
					<Button
						type="button"
						variant={openSection === 'text' ? 'secondary' : 'ghost'}
						size="icon"
						onclick={() => toggleSection('text')}
						{disabled}
						title="Texte"
					>
						<Type class="h-4 w-4" />
					</Button>
				{/if}

				<!-- Paragraph Section Toggle -->
				{#if showParagraph}
					<Button
						type="button"
						variant={openSection === 'paragraph' ? 'secondary' : 'ghost'}
						size="icon"
						onclick={() => toggleSection('paragraph')}
						{disabled}
						title="Paragraphe"
					>
						<PilcrowSquare class="h-4 w-4" />
					</Button>
				{/if}

				<!-- Insert Section Toggle -->
				{#if showInsertion}
					<Button
						type="button"
						variant={openSection === 'insertion' ? 'secondary' : 'ghost'}
						size="icon"
						onclick={() => toggleSection('insertion')}
						{disabled}
						title="Insertion"
					>
						<Plus class="h-4 w-4" />
					</Button>
				{/if}

				<!-- Formule Section Toggle (only if showFormula and resolvedMathTemplates !== 'none') -->
				{#if showFormula && resolvedMathTemplates !== 'none'}
					<Button
						type="button"
						variant={openSection === 'formula' ? 'secondary' : 'ghost'}
						size="icon"
						onclick={() => toggleSection('formula')}
						{disabled}
						title="Formule"
					>
						<Sigma class="h-4 w-4" />
					</Button>
				{/if}

				<!-- Encadrés d'activité du cahier (le menu `/` en début de ligne fait de même) -->
				{#if activityCallouts}
					<DropdownMenu.Root>
						<DropdownMenu.Trigger {disabled}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									title="Encadré d’activité (ou « / » en début de ligne)"
									class="inline-flex h-9 cursor-pointer items-center justify-center rounded-md px-2 text-sm font-medium transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50"
								>
									Activité ▾
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<!-- Focus rendu à l'éditeur, pas au bouton : sinon la première
						     lettre tapée dans l'encadré neuf est perdue -->
						<DropdownMenu.Content
							onCloseAutoFocus={(event) => {
								event.preventDefault();
								editor?.commands.focus();
							}}
						>
							{#each ACTIVITY_KINDS as kind (kind)}
								<DropdownMenu.Item
									onclick={() => editor?.chain().focus().setActivityCallout(kind).run()}
								>
									{ACTIVITY_KIND_LABELS[kind]}
								</DropdownMenu.Item>
							{/each}
						</DropdownMenu.Content>
					</DropdownMenu.Root>
				{/if}

				<!-- More Dropdown (Advanced Features + Templates) -->
				{#if showMore}
					<DropdownMenu.Root>
						<DropdownMenu.Trigger {disabled}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									title="Plus"
									class="inline-flex h-9 w-9 cursor-pointer items-center justify-center rounded-md transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50"
								>
									<MoreHorizontal class="h-4 w-4" />
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<DropdownMenu.Content>
							<DropdownMenu.Label>Blocs spéciaux</DropdownMenu.Label>
							<DropdownMenu.Item
								onclick={() => editor?.chain().focus().toggleBlockquote().run()}
								class={isBlockquote ? 'bg-accent' : ''}
							>
								<Quote class="mr-2 h-4 w-4" />
								Citation
							</DropdownMenu.Item>
							<DropdownMenu.Item
								onclick={() => editor?.chain().focus().toggleCodeBlock().run()}
								class={isCodeBlock ? 'bg-accent' : ''}
							>
								<CodeSquare class="mr-2 h-4 w-4" />
								Bloc de code
							</DropdownMenu.Item>
							<DropdownMenu.Item onclick={() => editor?.chain().focus().setHorizontalRule().run()}>
								<Minus class="mr-2 h-4 w-4" />
								Ligne horizontale
							</DropdownMenu.Item>

							{#if showTemplates}
								<DropdownMenu.Separator />
								<DropdownMenu.Label>Templates UbuMark</DropdownMenu.Label>
								<DropdownMenu.Item onclick={insertVariable}>
									<Braces class="mr-2 h-4 w-4" />
									<span class="font-mono">{'{{x}}'}</span>
									<span class="ml-2 text-muted-foreground">Variable</span>
								</DropdownMenu.Item>
								<DropdownMenu.Item onclick={insertRandom}>
									<Braces class="mr-2 h-4 w-4" />
									<span class="font-mono">{'{{1..10}}'}</span>
									<span class="ml-2 text-muted-foreground">Aléatoire</span>
								</DropdownMenu.Item>
								<DropdownMenu.Item onclick={insertEval}>
									<Braces class="mr-2 h-4 w-4" />
									<span class="font-mono">{'{{eval:}}'}</span>
									<span class="ml-2 text-muted-foreground">Calcul</span>
								</DropdownMenu.Item>
								<DropdownMenu.Item onclick={insertBlank}>
									<Braces class="mr-2 h-4 w-4" />
									<span class="font-mono">[____]</span>
									<span class="ml-2 text-muted-foreground">Champ réponse</span>
								</DropdownMenu.Item>
							{/if}
						</DropdownMenu.Content>
					</DropdownMenu.Root>
				{/if}

				<!-- Spacer -->
				<div class="flex-1"></div>

				<!-- Right-side buttons: Preview, Clear, Fullscreen -->
				{#if showPreview}
					<Button
						type="button"
						variant={isPreviewMode ? 'secondary' : 'ghost'}
						size="icon"
						onclick={togglePreview}
						{disabled}
						title={isPreviewMode ? "Masquer l'aperçu" : "Afficher l'aperçu"}
						aria-label={isPreviewMode ? "Masquer l'aperçu" : "Afficher l'aperçu"}
					>
						{#if isPreviewMode}
							<EyeOff class="h-4 w-4" aria-hidden="true" />
						{:else}
							<Eye class="h-4 w-4" aria-hidden="true" />
						{/if}
					</Button>
				{/if}

				{#if showClearButton}
					<Button
						type="button"
						variant="ghost"
						size="icon"
						onclick={handleClear}
						{disabled}
						title="Effacer"
					>
						<Eraser class="h-4 w-4" />
					</Button>
				{/if}

				{#if showFullscreen}
					<Button
						type="button"
						variant={isFullscreen ? 'secondary' : 'ghost'}
						size="icon"
						onclick={toggleFullscreen}
						{disabled}
						title={isFullscreen ? 'Quitter le plein écran' : 'Plein écran'}
						aria-label={isFullscreen ? 'Quitter le plein écran' : 'Plein écran'}
					>
						{#if isFullscreen}
							<Minimize class="h-4 w-4" aria-hidden="true" />
						{:else}
							<Maximize class="h-4 w-4" aria-hidden="true" />
						{/if}
					</Button>
				{/if}

				{#if effectiveShowSendButton}
					<Button type="button" size="icon" onclick={handleSend} {disabled} title="Envoyer">
						<Send class="h-4 w-4" />
					</Button>
				{/if}
			</div>

			<!-- Text Section (Collapsible) -->
			{#if showText && openSection === 'text'}
				<div class="flex flex-wrap items-center gap-1 border-t border-border/50 px-2 pt-2 pb-2">
					<Button
						type="button"
						variant={isBold ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleBold().run()}
						{disabled}
						title="Gras"
					>
						<Bold class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isItalic ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleItalic().run()}
						{disabled}
						title="Italique"
					>
						<Italic class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isUnderline ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleUnderline().run()}
						{disabled}
						title="Souligné"
					>
						<UnderlineIcon class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isStrike ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleStrike().run()}
						{disabled}
						title="Barré"
					>
						<Strikethrough class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isCode ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleCode().run()}
						{disabled}
						title="Code inline"
					>
						<Code class="h-4 w-4" />
					</Button>

					<div class="mx-1 h-6 w-px bg-border"></div>

					<Button
						type="button"
						variant={isSubscript ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleSubscript().run()}
						{disabled}
						title="Indice"
					>
						<SubscriptIcon class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isSuperscript ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleSuperscript().run()}
						{disabled}
						title="Exposant"
					>
						<SuperscriptIcon class="h-4 w-4" />
					</Button>
				</div>
			{/if}

			<!-- Paragraph Section (Collapsible) -->
			{#if showParagraph && openSection === 'paragraph'}
				<div class="flex flex-wrap items-center gap-1 border-t border-border/50 px-2 pt-2 pb-2">
					<!-- Headings Dropdown -->
					<DropdownMenu.Root>
						<DropdownMenu.Trigger {disabled}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									class="inline-flex h-9 cursor-pointer items-center justify-center gap-2 rounded-md px-3 text-sm font-medium whitespace-nowrap transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50 {currentHeading
										? 'bg-accent'
										: ''}"
								>
									<Heading class="mr-1 h-4 w-4" />
									{#if currentHeading}
										<span>H{currentHeading}</span>
									{:else}
										<span>Titre</span>
									{/if}
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<DropdownMenu.Content>
							<DropdownMenu.Item onclick={() => editor?.chain().focus().setParagraph().run()}>
								Paragraphe
							</DropdownMenu.Item>
							<DropdownMenu.Separator />
							{#each [1, 2, 3, 4, 5, 6] as level (level)}
								<DropdownMenu.Item onclick={() => setHeading(level)}>
									Titre {level}
								</DropdownMenu.Item>
							{/each}
						</DropdownMenu.Content>
					</DropdownMenu.Root>

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Text Alignment -->
					<Button
						type="button"
						variant={currentAlignment === 'left' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().setTextAlign('left').run()}
						{disabled}
						title="Aligner à gauche"
					>
						<AlignLeft class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={currentAlignment === 'center' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().setTextAlign('center').run()}
						{disabled}
						title="Centrer"
					>
						<AlignCenter class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={currentAlignment === 'right' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().setTextAlign('right').run()}
						{disabled}
						title="Aligner à droite"
					>
						<AlignRight class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={currentAlignment === 'justify' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().setTextAlign('justify').run()}
						{disabled}
						title="Justifier"
					>
						<AlignJustify class="h-4 w-4" />
					</Button>
				</div>
			{/if}

			<!-- Insert Section (Collapsible) -->
			{#if showInsertion && openSection === 'insertion'}
				<div class="flex flex-wrap items-center gap-1 border-t border-border/50 px-2 pt-2 pb-2">
					<!-- Lists -->
					<Button
						type="button"
						variant={isBulletList ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleBulletList().run()}
						{disabled}
						title="Liste à puces"
					>
						<List class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isOrderedList ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleOrderedList().run()}
						{disabled}
						title="Liste numérotée"
					>
						<ListOrdered class="h-4 w-4" />
					</Button>

					<Button
						type="button"
						variant={isTaskList ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => editor?.chain().focus().toggleTaskList().run()}
						{disabled}
						title="Liste de tâches"
					>
						<ListTodo class="h-4 w-4" />
					</Button>

					<!-- Colonnes de la liste sous le curseur (marqueur ubumark `:colonnes N`) -->
					<DropdownMenu.Root>
						<DropdownMenu.Trigger disabled={disabled || listColumns === null}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									title="Colonnes de la liste"
									aria-label="Colonnes de la liste"
									class="inline-flex h-9 cursor-pointer items-center justify-center gap-1 rounded-md px-3 text-sm font-medium whitespace-nowrap transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50 {listColumns !==
										null && listColumns > 1
										? 'bg-secondary'
										: ''}"
								>
									<Columns2 class="h-4 w-4" />
									{#if listColumns !== null && listColumns > 1}
										<span class="text-xs">{listColumns}</span>
									{/if}
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<DropdownMenu.Content>
							<DropdownMenu.Label>Colonnes de la liste</DropdownMenu.Label>
							<DropdownMenu.RadioGroup value={String(listColumns ?? 1)}>
								{#each [1, 2, 3, 4] as n (n)}
									<DropdownMenu.RadioItem
										value={String(n)}
										onclick={() => editor?.chain().focus().setListColumns(n).run()}
									>
										{n === 1 ? '1 (liste normale)' : `${n} colonnes`}
									</DropdownMenu.RadioItem>
								{/each}
							</DropdownMenu.RadioGroup>
						</DropdownMenu.Content>
					</DropdownMenu.Root>

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Color Picker -->
					<DropdownMenu.Root>
						<DropdownMenu.Trigger {disabled}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									class="inline-flex h-9 cursor-pointer items-center justify-center gap-2 rounded-md px-3 text-sm font-medium whitespace-nowrap transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50"
								>
									<Palette class="h-4 w-4" />
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<DropdownMenu.Content>
							<DropdownMenu.Label>Couleur du texte</DropdownMenu.Label>
							<div class="grid grid-cols-4 gap-1 p-2">
								{#each TEXT_COLORS as color (color.value)}
									<button
										type="button"
										onclick={() => setColor(color.value)}
										class="h-8 w-8 rounded border-2 border-border transition-transform hover:scale-110"
										style="background-color: {color.value}"
										title={color.name}
										aria-label={color.name}
									></button>
								{/each}
							</div>
						</DropdownMenu.Content>
					</DropdownMenu.Root>

					<!-- Highlight Picker -->
					<DropdownMenu.Root>
						<DropdownMenu.Trigger {disabled}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									class="inline-flex h-9 cursor-pointer items-center justify-center gap-2 rounded-md px-3 text-sm font-medium whitespace-nowrap transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50"
								>
									<Highlighter class="h-4 w-4" />
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<DropdownMenu.Content>
							<DropdownMenu.Label>Surlignage</DropdownMenu.Label>
							<div class="grid grid-cols-4 gap-1 p-2">
								{#each HIGHLIGHT_COLORS as color, i (i)}
									<button
										type="button"
										onclick={() => setHighlight(color.value)}
										class="flex h-8 w-8 items-center justify-center rounded border-2 border-border transition-transform hover:scale-110"
										style="background-color: {color.value || 'transparent'}"
										title={color.name}
										aria-label={color.name}
									>
										{#if color.value === null}
											<X class="h-4 w-4 text-muted-foreground" />
										{/if}
									</button>
								{/each}
							</div>
						</DropdownMenu.Content>
					</DropdownMenu.Root>

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Link -->
					<Button
						type="button"
						variant={editor?.isActive('link') ? 'secondary' : 'ghost'}
						size="sm"
						onclick={toggleLink}
						{disabled}
						title="Lien"
					>
						<LinkIcon class="h-4 w-4" />
					</Button>

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Emoji Picker with Tabs -->
					<DropdownMenu.Root>
						<DropdownMenu.Trigger {disabled}>
							{#snippet child({ props })}
								<button
									{...props}
									type="button"
									class="inline-flex h-9 cursor-pointer items-center justify-center gap-2 rounded-md px-3 text-sm font-medium whitespace-nowrap transition-colors hover:bg-accent hover:text-accent-foreground focus-visible:ring-1 focus-visible:ring-ring focus-visible:outline-none disabled:pointer-events-none disabled:opacity-50"
								>
									<Smile class="h-4 w-4" />
								</button>
							{/snippet}
						</DropdownMenu.Trigger>
						<DropdownMenu.Content class="w-80 p-0">
							<Tabs.Root bind:value={selectedEmojiCategory} class="w-full">
								<Tabs.List class="grid h-auto w-full grid-cols-4 rounded-none border-b">
									{#each EMOJI_CATEGORIES.slice(0, 4) as category (category.name)}
										<Tabs.Trigger value={category.name} class="px-2 py-1.5 text-xs">
											{category.name.slice(0, 4)}
										</Tabs.Trigger>
									{/each}
								</Tabs.List>
								<Tabs.List class="grid h-auto w-full grid-cols-4 rounded-none border-b">
									{#each EMOJI_CATEGORIES.slice(4, 8) as category (category.name)}
										<Tabs.Trigger value={category.name} class="px-2 py-1.5 text-xs">
											{category.name.slice(0, 4)}
										</Tabs.Trigger>
									{/each}
								</Tabs.List>
								{#each EMOJI_CATEGORIES as category (category.name)}
									<Tabs.Content value={category.name} class="mt-0 p-2">
										<div class="grid max-h-48 grid-cols-8 gap-1 overflow-y-auto">
											{#each category.emojis as emoji (emoji)}
												<button
													type="button"
													onclick={() => insertEmoji(emoji)}
													class="rounded p-1 text-xl transition-colors hover:bg-accent"
													title={emoji}
												>
													{emoji}
												</button>
											{/each}
										</div>
									</Tabs.Content>
								{/each}
							</Tabs.Root>
						</DropdownMenu.Content>
					</DropdownMenu.Root>

					<!-- Image Upload Button (only if imageUpload is provided) -->
					{#if imageUpload}
						<div class="mx-1 h-6 w-px bg-border"></div>

						<Button
							type="button"
							variant="ghost"
							size="sm"
							onclick={handleImageUpload}
							disabled={disabled || isUploadingImage}
							title="Insérer une image"
						>
							{#if isUploadingImage}
								<span class="h-4 w-4 animate-spin">⏳</span>
							{:else}
								<ImageIcon class="h-4 w-4" />
							{/if}
						</Button>
					{/if}

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Number Line Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={insertNumberLine}
						{disabled}
						title="Insérer une droite graduée"
						aria-label="Insérer une droite graduée"
					>
						<Ruler class="h-4 w-4" />
					</Button>

					<!-- Variation Table Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={insertVariationTable}
						{disabled}
						title="Insérer un tableau de variation"
						aria-label="Insérer un tableau de variation"
					>
						<TrendingUp class="h-4 w-4" />
					</Button>

					<!-- Probability Tree Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={insertProbabilityTree}
						{disabled}
						title="Insérer un arbre de probabilité"
						aria-label="Insérer un arbre de probabilité"
					>
						<GitBranch class="h-4 w-4" />
					</Button>

					<!-- Trig Circle Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={insertTrigCircle}
						{disabled}
						title="Insérer un cercle trigonométrique"
						aria-label="Insérer un cercle trigonométrique"
					>
						<CircleDot class="h-4 w-4" />
					</Button>

					<!-- QR Code Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={insertQrCode}
						{disabled}
						title="Insérer un QR code"
						aria-label="Insérer un QR code"
					>
						<QrCode class="h-4 w-4" />
					</Button>
				</div>
			{/if}

			<!-- Table Type Section (Contextual) - Only when cursor is in a table -->
			{#if isInTable}
				<div
					class="flex flex-wrap items-center gap-1 border-t border-border/50 bg-muted/30 px-2 pt-2 pb-2"
				>
					<span class="mr-2 text-xs font-medium text-muted-foreground">Type de tableau :</span>

					<!-- Standard Table -->
					<Button
						type="button"
						variant={currentTableType === 'standard' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => setTableType('standard')}
						{disabled}
						title="Tableau standard"
						class="gap-1"
					>
						<Table2 class="h-4 w-4" />
						<span class="text-xs">Standard</span>
					</Button>

					<!-- Transposed Table -->
					<Button
						type="button"
						variant={currentTableType === 'transpose' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => setTableType('transpose')}
						{disabled}
						title="Tableau transposé (en-têtes en colonne)"
						class="gap-1"
					>
						<Table2 class="h-4 w-4 rotate-90" />
						<span class="text-xs">Transposé</span>
					</Button>

					<!-- Cross Table (Double Entry) -->
					<Button
						type="button"
						variant={currentTableType === 'cross' ? 'secondary' : 'ghost'}
						size="sm"
						onclick={() => setTableType('cross')}
						{disabled}
						title="Tableau à double entrée (en-têtes en ligne ET colonne)"
						class="gap-1"
					>
						<Grid3x3 class="h-4 w-4" />
						<span class="text-xs">Double entrée</span>
					</Button>
				</div>
			{/if}

			<!-- Formule Section (Collapsible) - Only if showFormula and resolvedMathTemplates !== 'none' -->
			{#if showFormula && openSection === 'formula' && resolvedMathTemplates !== 'none'}
				<div class="flex flex-wrap items-center gap-1 border-t border-border/50 px-2 pt-2 pb-2">
					<!-- Empty Formula Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={() => insertMathInline()}
						{disabled}
						title="Formule vide"
						class="font-mono"
					>
						$$
					</Button>

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Math Template Buttons -->
					{#each mathTemplatesList as template (template.latex)}
						<Button
							type="button"
							variant="ghost"
							size="sm"
							onclick={() => insertMathInline(template.latex)}
							{disabled}
							title={template.title}
							class="font-mono text-base"
						>
							{template.icon}
						</Button>
					{/each}

					<div class="mx-1 h-6 w-px bg-border"></div>

					<!-- Block Formula Button -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={() => insertMathBlock()}
						{disabled}
						title="Bloc de formule (centré)"
						class="font-mono"
					>
						$$...$$
					</Button>

					<!-- Calcul aligné : une ligne par étape, alignées sur leur relation -->
					<Button
						type="button"
						variant="ghost"
						size="sm"
						onclick={insertCalculAligne}
						{disabled}
						title="Calcul aligné — Cmd+Entrée (Ctrl+Entrée) dans la formule pour ajouter une ligne"
					>
						Calcul aligné
					</Button>
				</div>
			{/if}
		</div>

		<!-- Link Dialog -->
		{#if showLinkDialog}
			<div class="flex items-center gap-2 border-b border-border bg-muted/50 p-3">
				<Input
					type="url"
					bind:value={linkUrl}
					placeholder="https://exemple.com"
					class="flex-1"
					onkeydown={(e) => {
						if (e.key === 'Enter') {
							setLink();
						} else if (e.key === 'Escape') {
							showLinkDialog = false;
							linkUrl = '';
						}
					}}
				/>
				<Button type="button" size="sm" onclick={setLink}>Valider</Button>
				<Button
					type="button"
					size="sm"
					variant="ghost"
					onclick={() => {
						showLinkDialog = false;
						linkUrl = '';
					}}>{lore.actions.cancel}</Button
				>
			</div>
		{/if}

		<!-- Editor Content Area with Split View -->
		<div
			class="relative flex min-h-0 flex-1 {isPreviewMode ? 'flex-col md:flex-row' : ''}"
			style={isFullscreen ? '' : `min-height: ${minHeight}`}
		>
			<!-- Région toujours présente : un lecteur d'écran n'annonce que ce qui CHANGE
			     dans une région déjà montée -->
			<span role="status" class="sr-only">
				{chargement === 'en-cours' ? 'Chargement de l’éditeur…' : ''}
			</span>
			<!-- Éditeur pas encore créé ou en échec. Posé ICI, sur la zone qui a la hauteur
			     minimale : le panneau de l'éditeur, vide, fait 0 px et cachait l'indicateur -->
			{#if chargement === 'en-cours'}
				<div
					aria-hidden="true"
					data-chargement
					class="pointer-events-none absolute inset-0 flex items-center justify-center gap-2 text-sm text-muted-foreground"
				>
					<LoaderCircle class="h-4 w-4 animate-spin" />
					Chargement de l’éditeur…
				</div>
			{:else if chargement === 'erreur'}
				<div
					role="alert"
					class="absolute inset-0 z-20 flex flex-col items-center justify-center gap-2 bg-background p-4 text-center text-sm"
				>
					<p>L’éditeur n’a pas pu se charger.</p>
					<Button type="button" size="sm" variant="outline" onclick={() => location.reload()}>
						Recharger la page
					</Button>
				</div>
			{/if}
			<!-- Editor Panel -->
			<div
				bind:this={editorPanelRef}
				onscroll={() => handleScrollSync('editor')}
				class="relative min-h-0 overflow-y-auto {isPreviewMode
					? 'h-1/2 md:h-full md:w-1/2 md:border-r md:border-border'
					: 'h-full w-full'}"
			>
				<!-- Floating markdown edit mode toggle button -->
				<button
					type="button"
					onclick={toggleMarkdownEditMode}
					class="absolute top-2 right-2 z-10 flex h-8 w-8 items-center justify-center rounded-md border border-border bg-background shadow-sm transition-colors hover:bg-muted {isMarkdownEditMode
						? 'bg-secondary'
						: ''}"
					title={isMarkdownEditMode ? 'Retour à l’éditeur' : 'Éditer le markdown'}
					aria-label={isMarkdownEditMode ? 'Retour à l’éditeur' : 'Éditer le markdown brut'}
					disabled={disabled || chargement !== 'pret'}
				>
					<FileCode class="h-4 w-4" />
				</button>

				<!-- TipTap editor - always in DOM, hidden when in markdown mode -->
				<!-- svelte-ignore a11y_no_static_element_interactions -->
				<div
					bind:this={editorElement}
					class="h-full bg-background {isMarkdownEditMode ? 'hidden' : ''}"
					onkeydown={(e) => {
						if (enterToSend && mode === 'chat' && e.key === 'Enter' && !e.shiftKey) {
							e.preventDefault();
							handleSend();
						}
					}}
				></div>

				<!-- CodeMirror markdown editor - shown only in markdown mode -->
				{#if isMarkdownEditMode}
					<div class="h-full pt-10">
						<CodeEditor
							bind:value={rawMarkdownContent}
							{disabled}
							language="markdown"
							ariaLabel="Éditeur Markdown"
							placeholder="Entrez votre markdown ici..."
						/>
					</div>
				{/if}
			</div>

			<!-- Preview Panel -->
			{#if isPreviewMode}
				<div
					bind:this={previewPanelRef}
					onscroll={() => handleScrollSync('preview')}
					class="rich-text-preview relative h-1/2 overflow-y-auto border-t border-border bg-muted/20 p-4 md:h-full md:w-1/2 md:border-t-0"
				>
					<!-- Floating toggle button -->
					<button
						type="button"
						onclick={togglePreviewDisplayMode}
						class="absolute top-2 right-2 z-10 flex h-8 w-8 items-center justify-center rounded-md border border-border bg-background shadow-sm transition-colors hover:bg-muted"
						title={previewDisplayMode === 'rendered' ? 'Voir le source' : 'Voir le rendu'}
						aria-label={previewDisplayMode === 'rendered'
							? 'Voir le source markdown'
							: 'Voir le rendu'}
					>
						{#if previewDisplayMode === 'rendered'}
							<FileCode class="h-4 w-4" />
						{:else}
							<Eye class="h-4 w-4" />
						{/if}
					</button>

					<MarkdownRenderer
						content={previewMarkdown}
						mode={previewDisplayMode}
						parseOptions={{ activityCallouts, curriculumPoints }}
						{genericFunctions}
						showAuthoringErrors
					/>
				</div>
			{/if}
		</div>
		<!-- Close scrollable wrapper -->
	</div>

	<!-- Resize Handle (inline mode only) -->
	{#if !isFullscreen && containerHeight}
		<!-- svelte-ignore a11y_no_noninteractive_tabindex, a11y_no_noninteractive_element_interactions -->
		<div
			role="separator"
			aria-orientation="horizontal"
			aria-label="Redimensionner l'éditeur"
			tabindex="0"
			onmousedown={handleResizeStart}
			onkeydown={(e) => {
				if (e.key === 'ArrowUp') {
					e.preventDefault();
					userHeight = Math.max(150, (userHeight ?? containerRef?.offsetHeight ?? 300) - 20);
				} else if (e.key === 'ArrowDown') {
					e.preventDefault();
					userHeight = (userHeight ?? containerRef?.offsetHeight ?? 300) + 20;
				}
			}}
			class="group flex h-3 w-full cursor-ns-resize items-center justify-center border-t border-border bg-muted/50 transition-colors hover:bg-muted {isResizing
				? 'bg-muted'
				: ''}"
		>
			<div
				class="h-1 w-12 rounded-full bg-border transition-colors group-hover:bg-primary/50 {isResizing
					? 'bg-primary/50'
					: ''}"
			></div>
		</div>
	{/if}
</div>

<!-- Image Gallery Modal -->
{#if imageUpload}
	<ImageGalleryModal
		bind:open={galleryOpen}
		images={galleryImages}
		isLoading={isLoadingGallery}
		onSelectImage={handleGallerySelectImage}
		onUploadNew={handleGalleryUploadNew}
		onClose={handleGalleryClose}
	/>
{/if}

<!-- Image Configuration Dialog -->
{#if imageUpload}
	<Dialog.Root
		bind:open={imageDialogOpen}
		onOpenChange={(open) => {
			if (!open) closeImageDialog();
		}}
	>
		<Dialog.Content class="max-h-[90vh] max-w-2xl overflow-y-auto">
			<Dialog.Header>
				<Dialog.Title>Configurer l'image</Dialog.Title>
				<Dialog.Description>
					Ajustez les paramètres d'affichage de votre image avant de l'insérer.
				</Dialog.Description>
			</Dialog.Header>

			<ImageAttributePanel
				initialUrl={uploadedImageUrl}
				initialAlt={uploadedImageAlt}
				onInsert={handleImageInsert}
			/>
		</Dialog.Content>
	</Dialog.Root>
{/if}

<style>
	/* Task list styling */
	:global(.task-list) {
		list-style: none;
		padding-left: 0;
	}

	:global(.task-list li) {
		display: flex;
		align-items: flex-start;
		gap: 0.5rem;
	}

	:global(.task-list li > label) {
		margin-top: 0.25rem;
	}

	:global(.task-list li > div) {
		flex: 1;
	}

	/*
	 * MathLive Integration - Seamless Inline Math
	 * ============================================
	 * Make math-field blend with surrounding text by removing all chrome
	 * and targeting MathLive's internal padding.
	 */

	/* Inline math wrapper - blend with text */
	:global(.math-inline-wrapper math-field) {
		display: inline-block;
		vertical-align: baseline;
		margin: 0 2px;
		font-size: inherit;
		line-height: 1;
		border: none;
		background: transparent;
		padding: 0;
		/* MathLive internal CSS variables */
		--_padding-vertical: 0;
		--_padding-horizontal: 0;
	}

	/* Hide MathLive UI buttons (menu and keyboard toggle) */
	:global(.math-inline-wrapper math-field::part(menu-toggle)),
	:global(.math-inline-wrapper math-field::part(virtual-keyboard-toggle)) {
		display: none;
	}

	/* Target MathLive internal elements to remove padding */
	:global(.math-inline-wrapper math-field::part(container)) {
		padding: 0 !important;
		margin: 0 !important;
	}

	:global(.math-inline-wrapper math-field .ML__container) {
		padding: 0 !important;
	}

	:global(.math-inline-wrapper math-field .ML__base) {
		padding: 0 !important;
	}

	/* Focus state - subtle underline */
	:global(.math-inline-wrapper math-field:focus) {
		outline: none;
		box-shadow: 0 2px 0 0 var(--color-primary, #3b82f6);
	}

	/* Block math - keep visually distinct */
	:global(.math-block-wrapper math-field) {
		display: block;
		width: 100%;
		border: 1px dashed var(--color-border, #e5e7eb);
		border-radius: 4px;
		margin: 0.5rem 0;
		padding: 0.75rem;
		background: var(--color-muted, #f9fafb);
		text-align: center;
		font-size: 1.2em;
	}

	/* Hide MathLive UI buttons in block math too */
	:global(.math-block-wrapper math-field::part(menu-toggle)),
	:global(.math-block-wrapper math-field::part(virtual-keyboard-toggle)) {
		display: none;
	}

	:global(.math-block-wrapper math-field:focus) {
		outline: 2px solid var(--color-ring, #3b82f6);
		outline-offset: 2px;
		border-color: var(--color-primary, #3b82f6);
		background: var(--color-background, #ffffff);
	}

	/*
	 * Transposed Table Indicator
	 * ==========================
	 * Shows a visual badge for tables with data-transpose="true"
	 * Actual transposition is only visible in MarkdownRenderer preview.
	 */
	:global(table[data-transpose='true']) {
		position: relative;
		border: 2px dashed color-mix(in srgb, var(--color-primary) 40%, transparent) !important;
		margin-top: 1.75rem !important;
	}

	:global(table[data-transpose='true'])::before {
		content: '↔ Transposé (voir aperçu)';
		position: absolute;
		top: -1.25rem;
		left: 0;
		padding: 0.125rem 0.5rem;
		font-size: 0.625rem;
		font-weight: 500;
		color: var(--color-primary-foreground);
		background: var(--color-primary);
		border-radius: 0.25rem;
		white-space: nowrap;
	}

	/*
	 * Cross Table (Double Entry) Indicator
	 * =====================================
	 * Shows a visual badge and highlights first column for tables with data-cross="true"
	 * Note: This only affects TipTap editor tables, not MarkdownRenderer output.
	 */
	:global(.ProseMirror table[data-cross='true']) {
		position: relative;
		border: 2px dashed hsl(142 76% 36% / 0.4) !important;
		margin-top: 1.75rem !important;
	}

	:global(.ProseMirror table[data-cross='true'])::before {
		content: '⊞ Double entrée';
		position: absolute;
		top: -1.25rem;
		left: 0;
		padding: 0.125rem 0.5rem;
		font-size: 0.625rem;
		font-weight: 500;
		color: white;
		background: hsl(142 76% 36%);
		border-radius: 0.25rem;
		white-space: nowrap;
	}

	/* First column cells styled as headers in cross tables (TipTap only) */
	:global(table[data-cross='true'] td:first-of-type) {
		background-color: var(--color-muted) !important;
		font-weight: 600 !important;
	}
</style>
