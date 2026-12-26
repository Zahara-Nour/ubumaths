<!--
	Blockquote Component
	====================

	Renders a blockquote with:
	- Recursive support for nested blockquotes
	- Rich content support (paragraphs, lists, etc.)
	- Styled border and background
	- Accessible styling
	- Encadré typé `> [!méthode|rappel|attention]` (ADR 0017) : libellé visible,
	  couleurs du type ; le rappel porte `callout-reminder` (marge, cf. MarkdownRenderer)

	@see types.ts BlockquoteNode for the AST node type
-->
<script lang="ts">
	import type {
		ActivityKind,
		BlockNode,
		CalloutKind,
		InlineNode,
		ListItemNode
	} from '#lib/ubumark/index.ts';
	import { ACTIVITY_KIND_LABELS, detailKindLabel } from '#lib/ubumark/index.ts';
	import { readContentLocale } from '../content-locale';
	import {
		ACTIVITY_CALLOUT_CLASSES,
		ACTIVITY_LABEL_CLASSES,
		CALLOUT_CLASSES,
		CALLOUT_LABEL_CLASSES
	} from '../detail-styles';
	import ParagraphNode from './ParagraphNode.svelte';
	import HeadingNode from './HeadingNode.svelte';
	import MathBlock from './MathBlock.svelte';
	import ImageDisplay from './ImageDisplay.svelte';
	import VideoDisplay from './VideoDisplay.svelte';
	import ListNode from './ListNode.svelte';
	import TableNode from './TableNode.svelte';
	import HorizontalRule from './HorizontalRule.svelte';
	import CodeBlock from './CodeBlock.svelte';
	// Self-import for recursive rendering (Svelte 5 pattern)
	import Blockquote from './Blockquote.svelte';

	interface Props {
		children: BlockNode[];
		/** Encadré typé ; absent pour une citation ordinaire */
		callout?: CalloutKind;
		/** Encadré d'activité du cahier ; absent ailleurs */
		activity?: ActivityKind;
		class?: string;
	}

	let { children, callout, activity, class: className = '' }: Props = $props();

	// Langue du contenu : même source que le PDF (`detailKindLabel`)
	const locale = readContentLocale();

	/**
	 * Type guards for different block node types
	 */
	function isParagraphNode(node: BlockNode): node is { type: 'paragraph'; children: InlineNode[] } {
		return node.type === 'paragraph';
	}

	function isHeadingNode(
		node: BlockNode
	): node is { type: 'heading'; level: 1 | 2 | 3 | 4 | 5 | 6; children: InlineNode[] } {
		return node.type === 'heading';
	}

	function isMathBlockNode(
		node: BlockNode
	): node is { type: 'math-block'; expression: string; syntax: 'latex' | 'custom' } {
		return node.type === 'math-block';
	}

	function isListNode(
		node: BlockNode
	): node is { type: 'list'; ordered: boolean; start?: number; items: ListItemNode[] } {
		return node.type === 'list';
	}

	function isTableNode(node: BlockNode): node is {
		type: 'table';
		header: { content: string; align?: 'left' | 'center' | 'right' }[];
		rows: { content: string; align?: 'left' | 'center' | 'right' }[][];
		alignments: ('left' | 'center' | 'right')[];
		transpose?: boolean;
		cross?: boolean;
	} {
		return node.type === 'table';
	}

	function isImageNode(node: BlockNode): node is {
		type: 'image';
		src: string;
		alt?: string;
		title?: string;
		sizeClass?: 'inline' | 'small' | 'medium' | 'large' | 'full';
		widthPercent?: number;
		alignment?: 'left' | 'center' | 'right';
		caption?: string;
		originalWidth?: number;
		originalHeight?: number;
	} {
		return node.type === 'image';
	}

	function isBlockquoteNode(node: BlockNode): node is {
		type: 'blockquote';
		children: BlockNode[];
		callout?: CalloutKind;
		activity?: ActivityKind;
	} {
		return node.type === 'blockquote';
	}

	function isCodeBlockNode(
		node: BlockNode
	): node is { type: 'code-block'; code: string; language?: string } {
		return node.type === 'code-block';
	}
</script>

{#snippet content()}
	{#each children as child, index (index)}
		{#if isParagraphNode(child)}
			<ParagraphNode children={child.children} />
		{:else if isHeadingNode(child)}
			<HeadingNode level={child.level} children={child.children} />
		{:else if isMathBlockNode(child)}
			<MathBlock expression={child.expression} syntax={child.syntax} />
		{:else if isListNode(child)}
			<ListNode
				ordered={child.ordered}
				start={child.start}
				items={child.items}
				columns={child.columns}
			/>
		{:else if isTableNode(child)}
			<TableNode
				header={child.header}
				rows={child.rows}
				alignments={child.alignments}
				transpose={child.transpose}
				cross={child.cross}
			/>
		{:else if isImageNode(child)}
			<ImageDisplay
				src={child.src}
				alt={child.alt}
				title={child.title}
				sizeClass={child.sizeClass}
				widthPercent={child.widthPercent}
				alignment={child.alignment}
				caption={child.caption}
				originalWidth={child.originalWidth}
				originalHeight={child.originalHeight}
			/>
		{:else if child.type === 'video'}
			<VideoDisplay
				src={child.src}
				alt={child.alt}
				provider={child.provider}
				videoId={child.videoId}
				sizeClass={child.sizeClass}
				widthPercent={child.widthPercent}
				alignment={child.alignment}
				controls={child.controls}
				autoplay={child.autoplay}
				loop={child.loop}
				muted={child.muted}
			/>
		{:else if isBlockquoteNode(child)}
			<!-- Recursive blockquote rendering -->
			<Blockquote children={child.children} callout={child.callout} activity={child.activity} />
		{:else if isCodeBlockNode(child)}
			<CodeBlock code={child.code} language={child.language} />
		{:else if child.type === 'horizontal-rule'}
			<HorizontalRule />
		{/if}
	{/each}
{/snippet}

{#if activity}
	<div
		role="note"
		aria-label={ACTIVITY_KIND_LABELS[activity]}
		data-activity={activity}
		class="callout-activity my-4 rounded-md border-l-4 px-4 py-2 text-foreground {ACTIVITY_CALLOUT_CLASSES} {className}"
	>
		<p class="mb-1 text-sm font-semibold {ACTIVITY_LABEL_CLASSES}">
			{ACTIVITY_KIND_LABELS[activity]}
		</p>
		{@render content()}
	</div>
{:else if callout}
	<div
		role="note"
		aria-label={detailKindLabel(callout, locale())}
		data-callout={callout}
		class="callout callout-{callout} my-4 rounded-md border-l-4 px-4 py-2 text-foreground {CALLOUT_CLASSES[
			callout
		]} {className}"
	>
		<p class="mb-1 text-sm font-semibold {CALLOUT_LABEL_CLASSES[callout]}">
			{detailKindLabel(callout, locale())}
		</p>
		{@render content()}
	</div>
{:else}
	<blockquote
		class="my-4 border-l-4 border-muted-foreground/30 bg-muted/30 py-2 pl-4 text-foreground italic {className}"
	>
		{@render content()}
	</blockquote>
{/if}
